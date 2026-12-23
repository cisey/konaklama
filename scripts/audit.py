"""Offline release-candidate report; never edits or publishes source data."""
import argparse, json, math, pathlib
from collections import Counter, defaultdict
from adapters.osm import norm
from validate import ROOT, P, validate

MISSING=('district','address','lat','phone','website','hotel_stars','certificate_status','last_verified')

ROUNDING_TOLERANCE_M=0.02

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
    report={'provinces':{},'duplicate_candidates':[],'review_required':[]}
    all_names=defaultdict(list)
    has_baseline=baseline is not None
    baseline=baseline or {}
    baseline_owner={r["id"]:c for c,d in baseline.items() for r in d["records"]}
    for code,doc in sorted(docs.items()):
        records=doc['records']; previous=baseline.get(code,{}).get('records',[])
        ids={r['id'] for r in records}; old={r['id'] for r in previous}
        district_groups=defaultdict(list)
        for r in records:
            name=norm(r['name'])
            district_groups[(name,r['district'])].append(r)
            all_names[name].append((code,r))
        groups=[v for v in district_groups.values() if len(v)>1]
        expected={r['id'] for group in groups for r in group}
        mismatched=[r['id'] for r in records if bool(r.get('duplicate_review'))!=(r['id'] in expected)]
        if mismatched: raise ValueError(f'{code}: duplicate flags do not match groups: {mismatched}')
        removed=sorted(old-ids)
        changed=[];rounding=[]
        old_records={r['id']:r for r in previous}
        for r in records:
            if r['id'] in old_records:
                old_r=old_records[r['id']]
                fields=[k for k in ('name','type','district','lat','lon') if r.get(k)!=old_r.get(k)]
                # Changes in district confidence are real review exceptions even
                # if the rounded distance-to-border field is unchanged.
                for k in ('status','conflict','osm_declared_district'):
                    if r['district_assignment'].get(k)!=old_r['district_assignment'].get(k):fields.append('district_assignment.'+k)
                move=precise_distance_m(r,old_r)
                if fields and set(fields)<= {'lat','lon'} and move is not None and move<=ROUNDING_TOLERANCE_M:
                    rounding.append({'id':r['id'],'fields':fields,'distance_m':round(move,4)})
                elif fields:changed.append({'id':r['id'],'fields':fields})
        review=[{'id':r['id'],'name':r['name'],'status':r['district_assignment']['status'],'distance_m':r['district_assignment']['boundary_distance_m']} for r in records if r['district_assignment']['status']!='polygon_match' or r['district_assignment']['conflict']]
        stats={'records':len(records),'missing':{k:sum(r.get(k) is None for r in records) for k in MISSING},'civilian_unknown':sum(r['civilian_access']=='unknown' for r in records),'types':dict(Counter(r['type'] for r in records)),'district_assignment':dict(Counter(r['district_assignment']['status'] for r in records)),'district_review':review,'same_name_district_groups':len(groups),'same_name_district_records':len(expected),'source_snapshot':doc.get('contact_source',{}).get('snapshot'),'retrieved_at':doc['retrieved_at'],'added_ids':sorted(ids-old) if has_baseline else [],'removed_ids':removed,'identity_field_changes':changed,'coordinate_rounding_only':rounding}
        report['provinces'][code]=stats
        # No automatic destructive publication; missing data and review flags are reported,
        # not treated as false facts. Empty datasets and lost identities require review.
        if not records:report['review_required'].append({'province':code,'reason':'empty_dataset'})
        if removed:report['review_required'].append({'province':code,'reason':'removed_ids','count':len(removed)})
        if changed:report['review_required'].append({'province':code,'reason':'identity_fields_changed','count':len(changed)})
        moved=[{'id':i,'previous_province':baseline_owner[i]} for i in sorted(ids) if i in baseline_owner and baseline_owner[i]!=code]
        if moved:report['review_required'].append({'province':code,'reason':'cross_province_identity','records':moved})
    for group in all_names.values():
        for i,(ac,a) in enumerate(group):
            for bc,b in group[i+1:]:
                dist=distance_m(a,b)
                same=ac==bc and a['district']==b['district']
                if same or (dist is not None and dist<=250):
                    report['duplicate_candidates'].append({'ids':[a['id'],b['id']],'name':a['name'],'provinces':[ac,bc],'distance_m':dist,'reason':'same_name_district' if same else 'same_name_nearby'})
    report['summary']={'provinces':len(docs),'records':sum(p['records'] for p in report['provinces'].values()),'district_review':sum(len(p['district_review']) for p in report['provinces'].values()),'duplicate_pairs':len(report['duplicate_candidates']),'review_required':len(report['review_required']),'coordinate_rounding_only':sum(len(p['coordinate_rounding_only']) for p in report['provinces'].values())}
    return report

def load_documents(directory,allow_missing=False,codes=None):
    if not directory.is_dir():raise ValueError(f'not a dataset directory: {directory}')
    seen=set();docs={}
    for code in (P if codes is None else codes):
        path=directory/f'{code}.json'
        if not path.exists() and (allow_missing or (codes is None and not P[code]['osm_available'])):continue
        validate(path,'osm',code,seen)
        docs[code]=json.loads(path.read_text())
    if not docs:raise ValueError(f'no configured province documents: {directory}')
    return docs

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=pathlib.Path,default=ROOT/'data/osm')
    parser.add_argument('--baseline',type=pathlib.Path,default=None)
    parser.add_argument('--provinces',nargs='+',default=None)
    parser.add_argument('--output',type=pathlib.Path,default=ROOT/'candidates/quality-report.json')
    args=parser.parse_args()
    if args.provinces is not None and (len(set(args.provinces))!=len(args.provinces) or any(c not in P for c in args.provinces)):parser.error('unknown or duplicated province')
    docs=load_documents(args.input,codes=args.provinces)
    baseline=load_documents(args.baseline,allow_missing=True) if args.baseline else None
    report=audit_documents(docs,baseline)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report['summary'],ensure_ascii=False))
    if report['review_required']:raise SystemExit(2)

if __name__=='__main__':main()
