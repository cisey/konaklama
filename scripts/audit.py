"""Offline release-candidate report; never edits or publishes source data."""
import argparse, hashlib, json, math, pathlib
from collections import Counter, defaultdict
from adapters.osm import norm,SERVICE_TAGS,duplicate_ids,nearby_pairs
from validate import ROOT, P, validate, timestamp, check_directory
from candidate_paths import outside_data
from editorial_rules import editorial_state,review_hints

MISSING=('district','address','lat','phone','website','hotel_stars','certificate_status','last_verified')

ROUNDING_TOLERANCE_M=0.02
TRACKED_FIELDS=('address','phone','website','hotel_stars')

def source_date(doc):
    return doc.get('contact_source',{}).get('snapshot',doc['retrieved_at'])

def precise_distance_m(a,b):
    if any(r.get(k) is None for r in (a,b) for k in ('lat','lon')):
        return None
    lat=math.radians((a['lat']+b['lat'])/2)
    return math.hypot((a['lat']-b['lat'])*110574,(a['lon']-b['lon'])*111320*math.cos(lat))

def distance_m(a,b):
    value=precise_distance_m(a,b)
    return None if value is None else round(value,1)

def audit_documents(docs, baseline=None):
    """Input documents have already passed schema/geometry validation."""
    report={'provinces':{},'duplicate_candidates':[],'spatial_cluster_review':[],'review_required':[]}
    all_names=defaultdict(list)
    has_baseline=baseline is not None
    baseline=baseline or {}
    baseline_owner={r["id"]:c for c,d in baseline.items() for r in d["records"]}
    official_ids={r["id"] for c,p in P.items() if p.get("review_available") for r in json.loads((ROOT/"data/reviews"/f"{c}.json").read_text(encoding="utf-8"))["reviews"] if r["status"]=="not_lodging"}
    for code,doc in sorted(docs.items()):
        records=doc['records']; previous=baseline.get(code,{}).get('records',[])
        ids={r['id'] for r in records}; old={r['id'] for r in previous}
        district_groups=defaultdict(list)
        for r in records:
            name=norm(r['name'])
            district_groups[(name,r['district'])].append(r)
            all_names[name].append((code,r))
        groups=[v for (_,district),v in district_groups.items() if district and len(v)>1]
        expected=duplicate_ids(records)
        contact_groups=defaultdict(list)
        for r in records:
            for field in ('phone','website'):
                if r.get(field):contact_groups[field,r[field]].append(r['id'])
        for (field,_),ids_shared in contact_groups.items():
            if len(ids_shared)>1:report['duplicate_candidates'].append({'ids':ids_shared,'provinces':[code],'reason':'shared_'+field})
        neighbors=defaultdict(set)
        for a,b,dist in nearby_pairs(records,100):
            if a['type']==b['type'] and {a['id'].split(':')[1],b['id'].split(':')[1]}=={'node','way'} and norm(a['name'])!=norm(b['name']) and dist<=25:
                report['duplicate_candidates'].append({'ids':[a['id'],b['id']],'provinces':[code],'distance_m':dist,'reason':'nearby_node_way'})
            if a['type']==b['type'] and a['type'] in ('dag_evi','bungalov','kamp','karavan'):
                neighbors[a['id']].add(b['id']);neighbors[b['id']].add(a['id'])
        clusters={tuple(sorted({i}|near)) for i,near in neighbors.items() if len(near)>=3}
        for group in sorted(clusters,key=lambda g:(-len(g),g)):
            if not any(set(group)<=set(x['ids']) for x in report['spatial_cluster_review'] if x['province']==code):
                report['spatial_cluster_review'].append({'province':code,'ids':list(group)})
        mismatched=[r['id'] for r in records if bool(r.get('duplicate_review'))!=(r['id'] in expected)]
        if mismatched: raise ValueError(f'{code}: duplicate flags do not match groups: {mismatched}')
        removed=sorted(old-ids)
        changed=[];rounding=[];field_changes=[];losses=[];editorial_changes=[];name_review=[]
        old_records={r['id']:r for r in previous}
        for r in records:
            if (hints:=review_hints(r)):name_review.append({'id':r['id'],'hints':hints})
            if r['id'] in old_records:
                old_r=old_records[r['id']]
                fields=[k for k in ('name','type','district','lat','lon') if r.get(k)!=old_r.get(k)]
                before=editorial_state(old_r,r['id'] in official_ids);after=editorial_state(r,r['id'] in official_ids)
                if before!=after:
                    editorial_changes.append({'id':r['id'],'before':before,'after':after})
                    fields.append('editorial_state')
                # Changes in district confidence are real review exceptions even
                # if the rounded distance-to-border field is unchanged.
                for k in ('status','conflict','osm_declared_district','osm_declared_source'):
                    if r['district_assignment'].get(k)!=old_r['district_assignment'].get(k):fields.append('district_assignment.'+k)
                for field in TRACKED_FIELDS:
                    if r.get(field)!=old_r.get(field):
                        kind='added' if old_r.get(field) is None else 'lost' if r.get(field) is None else 'changed'
                        item={'id':r['id'],'field':field,'change':kind}
                        field_changes.append(item)
                        if kind=='lost':losses.append(item)
                for key in SERVICE_TAGS:
                    prev=old_r.get('osm_services',{}).get(key);curr=r.get('osm_services',{}).get(key)
                    if prev!=curr:
                        kind='added' if prev is None else 'lost' if curr is None else 'changed'
                        item={'id':r['id'],'field':'osm_services.'+key,'change':kind}
                        field_changes.append(item)
                        if kind=='lost':losses.append(item)
                move=precise_distance_m(r,old_r)
                if fields and set(fields)<= {'lat','lon'} and move is not None and move<=ROUNDING_TOLERANCE_M:
                    rounding.append({'id':r['id'],'fields':fields,'distance_m':round(move,4)})
                elif fields:changed.append({'id':r['id'],'fields':fields})
        review=[{'id':r['id'],'name':r['name'],'status':r['district_assignment']['status'],'distance_m':r['district_assignment']['boundary_distance_m']} for r in records if r['district_assignment']['status']!='polygon_match' or r['district_assignment']['conflict']]
        stats={'records':len(records),'missing':{k:sum(r.get(k) is None for r in records) for k in MISSING},'civilian_unknown':sum(r['civilian_access']=='unknown' for r in records),'types':dict(Counter(r['type'] for r in records)),'district_assignment':dict(Counter(r['district_assignment']['status'] for r in records)),'district_review':review,'same_name_district_groups':len(groups),'same_name_district_records':len(expected),'source_snapshot':doc.get('contact_source',{}).get('snapshot'),'retrieved_at':doc['retrieved_at'],'added_ids':sorted(ids-old) if has_baseline else [],'removed_ids':removed,'identity_field_changes':changed,'coordinate_rounding_only':rounding}
        stats['service_tag_counts']={key:dict(Counter(r.get('osm_services',{}).get(key) for r in records if key in r.get('osm_services',{}))) for key in SERVICE_TAGS}
        stats['field_changes']=field_changes
        stats['editorial_changes']=editorial_changes
        stats['name_review_hints']=name_review
        report['provinces'][code]=stats
        if losses:report['review_required'].append({'province':code,'reason':'source_field_loss','count':len(losses)})
        if code in baseline and timestamp(source_date(doc))<timestamp(source_date(baseline[code])):
            report['review_required'].append({'province':code,'reason':'source_snapshot_regressed'})
        # No automatic destructive publication; missing data and review flags are reported,
        # not treated as false facts. Empty datasets and lost identities require review.
        bad=[r['id'] for r in records if r.get('lat') is None or r.get('lon') is None or r['district_assignment']['status'] in ('outside_boundary','unknown')]
        if bad:report['review_required'].append({'province':code,'reason':'outside_or_missing_geometry','ids':bad})
        if removed and P.get(code,{}).get('review_available'):
            reviewed={r['id'] for r in json.loads((ROOT/'data/reviews'/f'{code}.json').read_text())['reviews']}
            if reviewed.intersection(removed):report['review_required'].append({'province':code,'reason':'editorial_identity_removed','ids':sorted(reviewed.intersection(removed))})
        if not records:report['review_required'].append({'province':code,'reason':'empty_dataset'})
        if removed:report['review_required'].append({'province':code,'reason':'removed_ids','count':len(removed)})
        if changed:report['review_required'].append({'province':code,'reason':'identity_fields_changed','count':len(changed)})
        moved=[{'id':i,'previous_province':baseline_owner[i]} for i in sorted(ids) if i in baseline_owner and baseline_owner[i]!=code]
        if moved:report['review_required'].append({'province':code,'reason':'cross_province_identity','records':moved})
    for group in all_names.values():
        if len(group)<2:continue
        # Only same-district pairs and geographically nearby pairs can be emitted.
        # Common names across 81 provinces no longer require all-pairs distances.
        district_members=defaultdict(list);positions={r['id']:i for i,(_,r) in enumerate(group)}
        for i,(code,r) in enumerate(group):
            if r['district']:district_members[(code,r['district'])].append(i)
        pairs={(i,j) for members in district_members.values() for n,i in enumerate(members) for j in members[n+1:]}
        for a,b,dist in nearby_pairs((r for _,r in group),250.05):
            if dist<=250:pairs.add(tuple(sorted((positions[a['id']],positions[b['id']]))))
        for i,j in sorted(pairs):
            ac,a=group[i];bc,b=group[j]
            dist=distance_m(a,b)
            same=ac==bc and bool(a['district']) and a['district']==b['district']
            report['duplicate_candidates'].append({'ids':[a['id'],b['id']],'name':a['name'],'provinces':[ac,bc],'distance_m':dist,'reason':'same_name_district' if same else 'same_name_nearby'})
    # A regional discovery batch cannot claim different snapshots/checksums for the same extract.
    extracts=defaultdict(set)
    for doc in docs.values():
        if (meta:=doc.get('extraction_source')):
            extracts[meta['url']].add((meta['snapshot'],meta['pbf_md5']))
    for url,versions in extracts.items():
        if len(versions)>1:report['review_required'].append({'reason':'inconsistent_regional_snapshot','source':url})
    report['summary']={'provinces':len(docs),'records':sum(p['records'] for p in report['provinces'].values()),'district_review':sum(len(p['district_review']) for p in report['provinces'].values()),'duplicate_pairs':len(report['duplicate_candidates']),'review_required':len(report['review_required']),'coordinate_rounding_only':sum(len(p['coordinate_rounding_only']) for p in report['provinces'].values())}
    report['summary']['editorial_changes']=sum(len(p['editorial_changes']) for p in report['provinces'].values())
    report['summary']['name_review_hints']=sum(len(p['name_review_hints']) for p in report['provinces'].values())
    report['summary']['source_field_changes']=sum(len(p['field_changes']) for p in report['provinces'].values())
    report['summary']['added_ids']=sum(len(p['added_ids']) for p in report['provinces'].values())
    report['summary']['removed_ids']=sum(len(p['removed_ids']) for p in report['provinces'].values())
    return report

def load_documents(directory,allow_missing=False,codes=None):
    if not directory.is_dir():raise ValueError(f'not a dataset directory: {directory}')
    seen=set();docs={}
    expected=list(codes) if codes is not None else list(P)
    actual=check_directory(directory,expected,reports=True,allow_missing=True)
    required=set(expected) if codes is not None else {c for c in P if P[c]['osm_available']}
    if not allow_missing and required-set(actual):raise FileNotFoundError(f'missing province files: {sorted(required-set(actual))}')
    for code in actual:
        path=directory/f'{code}.json'
        if not path.exists() and (allow_missing or (codes is None and not P[code]['osm_available'])):continue
        docs[code]=validate(path,'osm',code,seen)
    if not docs:raise ValueError(f'no configured province documents: {directory}')
    return docs

def review_markdown(report):
    lines=['# Konaklama Atlası — aday inceleme özeti','','Otomatik yayın izni değildir. Kaynak verisi fiziksel doğrulama anlamına gelmez.','','| İl | Kayıt | Yeni ID | Silinen ID | Kimlik farkı | Alan farkı | İlçe bayrağı |','|---|---:|---:|---:|---:|---:|---:|']
    for code,p in report['provinces'].items():
        lines.append(f"| {code} | {p['records']} | {len(p['added_ids'])} | {len(p['removed_ids'])} | {len(p['identity_field_changes'])} | {len(p['field_changes'])} | {len(p['district_review'])} |")
    lines+=['',f"Muhtemel mükerrer inceleme girdisi: {report['summary']['duplicate_pairs']}; sert inceleme engeli: {len(report['review_required'])}.",'','## İnceleme engelleri']
    lines += [f"- {x.get('province','Bölge')}: {x['reason']}" for x in report['review_required']] or ['- Yok; insan onayı yine gereklidir.']
    lines+=['',f"Yoğun konaklama kümeleri: {len(report.get('spatial_cluster_review',[]))}. (otomatik birleştirilmez)"]
    lines+=['',f"Etkin tür/görünürlük/kanıt değişimi: {report['summary'].get('editorial_changes',0)}; isim inceleme işareti: {report['summary'].get('name_review_hints',0)}. Kimlik bazlı öncesi/sonrası ve gerekçeler JSON raporundadır."]
    if report.get('extraction_counts') is not None:lines+=['','## Çıkarım metrikleri',*[f'- {k}: {v}' for k,v in sorted(report['extraction_counts'].items())]]
    lines+=['','## Aday dosya SHA-256']
    lines += [f'- {c}.json: `{h}`' for c,h in report.get('candidate_sha256',{}).items()]
    lines+=['','Kimlik/alan listesinin tamamı ve baz dosya SHA-256 değerleri eşlik eden JSON raporundadır.','']
    return '\n'.join(lines)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=pathlib.Path,default=ROOT/'data/osm')
    parser.add_argument('--baseline',type=pathlib.Path,default=None)
    parser.add_argument('--provinces',nargs='+',default=None)
    parser.add_argument('--markdown',type=pathlib.Path,default=None,help='Compact human approval sheet')
    parser.add_argument('--output',type=pathlib.Path,default=ROOT/'candidates/quality-report.json')
    args=parser.parse_args()
    if args.provinces is not None and (len(set(args.provinces))!=len(args.provinces) or any(c not in P for c in args.provinces)):parser.error('unknown or duplicated province')
    args.output=outside_data(args.output)
    if args.markdown:args.markdown=outside_data(args.markdown)
    targets=[p for p in (args.output,args.markdown) if p is not None]
    if len(set(targets))!=len(targets) or any(p.name in {f'{code}.json' for code in P} and p.parent in {d.resolve() for d in (args.input,args.baseline) if d is not None} for p in targets):
        parser.error('report cannot overwrite an input dataset or another report')
    docs=load_documents(args.input,codes=args.provinces)
    baseline=load_documents(args.baseline) if args.baseline else None
    report=audit_documents(docs,baseline)
    extraction=args.input/'extraction-summary.json'
    if extraction.exists():
        meta=json.loads(extraction.read_text())
        if set(meta['province_codes'])!=set(docs):raise ValueError('extraction summary scope mismatch')
        report['extraction_counts']=meta['counts']
        report['extraction_summary_sha256']=hashlib.sha256(extraction.read_bytes()).hexdigest()
    # Hash exact validated bytes to bind the review to these specific local files.
    report['candidate_sha256']={code:hashlib.sha256((args.input/f'{code}.json').read_bytes()).hexdigest() for code in docs}
    if baseline is not None:
        report['baseline_sha256']={code:hashlib.sha256((args.baseline/f'{code}.json').read_bytes()).hexdigest() for code in baseline}
    if args.markdown:
        args.markdown.parent.mkdir(parents=True,exist_ok=True)
        args.markdown.write_text(review_markdown(report))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report['summary'],ensure_ascii=False))
    if report['review_required']:raise SystemExit(2)

if __name__=='__main__':main()
