"""One-shot, exact-ID enrichment from a licensed regional OSM PBF.
Usage: ids <file> OR enrich <filtered.osm> <state.txt> <output-dir>.
Raw extract/XML is never published; only allowed tags enter the ODbL records.
"""
import pathlib,sys,json,xml.etree.ElementTree as ET
from adapters.osm import TYPES,accommodation_type,hotel_stars,norm,pick,phone_value,website_value,address_value,service_tags,military_excluded
from candidate_paths import candidate_directory, outside_data
ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCE='https://download.openstreetmap.fr/extracts/europe/turkey/marmara.osm.pbf'
CODES=('41','54')
def documents():
    return {c:json.loads((ROOT/'data/osm'/f'{c}.json').read_text()) for c in CODES}
def ids(path):
    rs=[r for d in documents().values() for r in d['records']]
    prefix={'node':'n','way':'w','relation':'r'}
    outside_data(path).write_text(''.join(f"{prefix[t]}{i}\n" for _,t,i in (r['id'].split(':') for r in rs)))
def extract(xml):
    records={}
    for _,e in ET.iterparse(xml,events=('end',)):
        if e.tag not in ('node','way','relation'):continue
        tags={t.attrib['k']:t.attrib['v'] for t in e.findall('tag')}
        records[f"osm:{e.tag}:{e.attrib['id']}"]=tags
        e.clear()
    return records
def enrich(xml,state,output):
    out=candidate_directory(output);tags=extract(xml);out.mkdir(parents=True,exist_ok=True)
    # replication state is source timestamp, not physical verification.
    timestamp=next((l.split('=',1)[1].replace('\\:',':') for l in pathlib.Path(state).read_text().splitlines() if l.startswith('timestamp=')),None)
    if not timestamp:raise ValueError('missing snapshot timestamp')
    summary={}
    for code,d in documents().items():
        d['contact_source']={'provider':'osm-france-extract','url':SOURCE,'license':'ODbL-1.0','snapshot':timestamp}
        counts={'matched':0,'missing_or_changed':0,'address':0,'phone':0,'website':0,'hotel_stars':0,'service_records':0}
        for r in d['records']:
            t=tags.get(r['id'])
            if not t or military_excluded(t) or not t.get('name') or norm(t['name'])!=norm(r['name']) or t.get('tourism')!=r.get('osm_tourism',t.get('tourism')) or t.get('tourism') not in TYPES or accommodation_type(t)!=r['type']:
                counts['missing_or_changed']+=1;continue
            counts['matched']+=1
            if r['type']!='polisevi':
                r['osm_services']=service_tags(t);counts['service_records']+=bool(r['osm_services'])
            r['hotel_stars']=hotel_stars(t,r['type']);r['hotel_stars_source']='osm:stars' if r['hotel_stars'] else None;counts['hotel_stars']+=bool(r['hotel_stars'])
            for field,result in [('address',address_value(t)),('phone',pick(t,['contact:phone','phone'],phone_value)),('website',pick(t,['contact:website','website'],website_value))]:
                v,keys=result;r[field]=v;r['field_sources'][field]=keys;counts[field]+=bool(v)
        if counts['missing_or_changed'] or not counts['matched']:
            raise RuntimeError(f'{code}: {counts["missing_or_changed"]} identities missing/changed; use discovery and review instead of claiming a new contact snapshot')
        summary[code]=counts
        outside_data(out/f'{code}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
    outside_data(out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='ids':ids(sys.argv[2])
    elif sys.argv[1]=='enrich':enrich(*sys.argv[2:])
    else:raise ValueError('unknown command')
