"""Pilot-only candidate extraction from an ODbL regional PBF, prefiltered to OSM XML.

No network or implicit publication. The Actions job verifies/downloads the PBF
and uses osmium tags-filter to retain referenced geometry. Only candidate
records in approved province polygons are written, never raw XML or other provinces.
"""
import argparse, datetime, json, math, pathlib, re, time, sys, xml.etree.ElementTree as ET
from collections import Counter
try:
    import resource
except ImportError:
    resource=None
from adapters.osm import TYPES, annotate_duplicates, clean, convert, military_excluded, accommodation_type
from boundaries import bbox_contains, DistrictIndex, inside, source
from validate import ROOT, P

from regions import select_region
from candidate_paths import candidate_directory, outside_data

def province_indexes(plan):
    return {c:DistrictIndex(c,P[c]['districts']) for c in plan['province_codes']}

def pilot_indexes():
    return province_indexes(select_region())

def bbox(indexes):
    pts=[pt for index in indexes.values() for _,polygons in index.entries for poly in polygons for ring in poly for pt in ring]
    # small prior extraction buffer for boundaries and approximate geometry
    return (min(x for x,y in pts)-.02,min(y for x,y in pts)-.02,max(x for x,y in pts)+.02,max(y for x,y in pts)+.02)

def merge_bounds(parts):
    if not parts or any(p is None for p in parts):return None
    return (min(p[0] for p in parts),min(p[1] for p in parts),max(p[2] for p in parts),max(p[3] for p in parts))

def point_bounds(lat,lon):
    if not all(math.isfinite(v) for v in (lat,lon)) or not (-90<=lat<=90 and -180<=lon<=180):return None
    return (lat,lon,lat,lon)

def read_geometry(path,excluded_counts=None,*,exclude_police=True):
    """Return only tagged candidates with complete bbox or explicit unknown geometry.
    Referenced nodes/ways/relations are held transiently; unrelated tags are never emitted.
    """
    nodes={};ways={};relations={};candidates={}
    for _,e in ET.iterparse(path,events=('end',)):
        kind=e.tag
        if kind not in ('node','way','relation'):continue
        i=int(e.attrib['id']);key=(kind,i)
        if kind=='node':
            try:nodes[i]=point_bounds(float(e.attrib['lat']),float(e.attrib['lon']))
            except (KeyError,ValueError):nodes[i]=None
        elif kind=='way':ways[i]=[int(n.attrib['ref']) for n in e.findall('nd')]
        else:relations[i]=[(m.attrib['type'],int(m.attrib['ref'])) for m in e.findall('member')]
        tags={t.attrib['k']:t.attrib['v'] for t in e.findall('tag')}
        if tags.get('tourism') in TYPES and clean(tags.get('name')):
            if military_excluded(tags) or (exclude_police and accommodation_type(tags)=="polisevi"):
                if excluded_counts is not None:excluded_counts['scope_excluded']+=1
                e.clear();continue
            if key in candidates:raise ValueError(f'duplicate source object {key}')
            candidates[key]=tags
        e.clear()
    cache={}
    def bounds(key,visiting):
        if key in cache:return cache[key]
        if key in visiting or len(visiting)>=32:return None
        kind,i=key
        if kind=='node':value=nodes.get(i)
        elif kind=='way':value=merge_bounds([nodes.get(ref) for ref in ways.get(i,[])])
        elif kind=='relation':value=merge_bounds([bounds(ref,visiting|{key}) for ref in relations.get(i,[])])
        else:value=None
        cache[key]=value
        return value
    for key,tags in candidates.items():
        box=bounds(key,set())
        pos=None if box is None else (round((box[0]+box[2])/2,7),round((box[1]+box[3])/2,7))
        yield key,tags,pos

def assign_province(pos,indexes,old_code=None):
    if pos is None:return None,'missing_geometry'
    lat,lon=pos;point=(lon,lat)
    hits=[code for code,index in indexes.items() if any(bbox_contains(point,box) and inside(point,polygons) for (_,polygons),box in zip(index.entries,index.boxes))]
    if len(hits)==1:return hits[0],'polygon'
    if len(hits)>1:return None,'overlapping_provinces'
    # An existing identity near its original province border can be retained as
    # a flagged source candidate; new identities outside polygons are not guessed.
    if old_code in indexes and indexes[old_code].match(lat,lon)[1]=='boundary_review':
        return old_code,'existing_boundary_review'
    # Do not copy names/details for regional records outside the selected pilots.
    return None,'outside_pilots'

def snapshot(state):
    value=next((l.split('=',1)[1].replace('\\:',':') for l in state.read_text().splitlines() if l.startswith('timestamp=')),None)
    if not value or datetime.datetime.fromisoformat(value.replace('Z','+00:00')).tzinfo is None:raise ValueError('missing/invalid source timestamp')
    return value

def discover(xml,state,checksum,output,plan=None,*,exclude_police=True):
    started=time.perf_counter()
    plan=plan or select_region()
    # Revalidate scope rather than trusting caller-provided plan data.
    plan=select_region(plan["region"],plan["province_codes"])
    codes=plan["province_codes"]
    output=candidate_directory(output)
    if not re.fullmatch(r'[0-9a-fA-F]{32}',checksum):raise ValueError('invalid PBF checksum')
    indexes=province_indexes(plan); stamp=snapshot(state)
    baseline={r['id']:c for c in codes if (ROOT/'data/osm'/f'{c}.json').is_file() for r in json.loads((ROOT/'data/osm'/f'{c}.json').read_text())['records']}
    if output.exists() and any(p.stem not in codes for p in output.glob('[0-9][0-9].json')):raise ValueError('candidate directory contains another province group')
    rows={c:[] for c in codes};counts=Counter();unassigned_known=[]
    for (kind,i),tags,pos in read_geometry(xml,counts,exclude_police=exclude_police):
        ident=f'osm:{kind}:{i}'
        code,reason=assign_province(pos,indexes,baseline.get(ident))
        counts[reason]+=1
        if code is None:
            if ident in baseline:unassigned_known.append({'id':ident,'previous_province':baseline[ident],'reason':reason})
            continue
        lat,lon=pos
        r=convert({'type':kind,'id':i,'tags':tags,'lat':lat,'lon':lon},P[code],indexes[code])
        rows[code].append(r)
    output.mkdir(parents=True,exist_ok=True)
    for c,records in rows.items():
        records.sort(key=lambda r:r['id']);annotate_duplicates(records)
        meta={'provider':plan['provider'],'url':plan['source_url'],'license':plan['license'],'snapshot':stamp}
        doc={'schema_version':1,'province_code':c,'province':P[c]['name'],'dataset':'osm','district_source':source(c),'retrieved_at':stamp,'contact_source':meta,'extraction_source':{**meta,'pbf_md5':checksum.lower(),'geometry':'node_or_complete_bbox_center'},'records':records}
        outside_data(output/f'{c}.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
    report={'snapshot':stamp,'pbf_md5':checksum.lower(),'region':plan['region'],'province_codes':codes,'counts':dict(counts),'candidate_counts':{c:len(v) for c,v in rows.items()},'unassigned_existing':unassigned_known,'performance':{'extract_seconds':round(time.perf_counter()-started,4),'peak_rss_kib_linux':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource and sys.platform.startswith("linux") else None}}
    outside_data(output/'extraction-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    for command in ('plan','bbox','filter','extract'):
        p=sub.add_parser(command)
        p.add_argument('--region',default=None);p.add_argument('--provinces',nargs='+',default=None)
        if command=='extract':
            p.add_argument('xml',type=pathlib.Path);p.add_argument('state',type=pathlib.Path);p.add_argument('checksum');p.add_argument('output',type=pathlib.Path);p.add_argument('--exclude-police',action='store_true',help='Legacy compatibility flag; deferred police lodging is always excluded by CLI')
    a=parser.parse_args()
    plan=select_region(a.region,a.provinces)
    if a.command=='plan':
        plan['bbox']=','.join(f'{n:.6f}' for n in bbox(province_indexes(plan)))
        plan['filter']='nwr/tourism='+','.join(TYPES);print(json.dumps(plan,ensure_ascii=False))
    elif a.command=='bbox':print(','.join(f'{n:.6f}' for n in bbox(province_indexes(plan))))
    elif a.command=='filter':print('nwr/tourism='+','.join(TYPES))
    else:discover(a.xml,a.state,a.checksum,a.output,plan,exclude_police=True)
if __name__=='__main__':main()
