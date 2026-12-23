"""Offline, repeatable full-region candidate preparation; never writes production.

The operator must separately approve new source acquisition and publication.
This report binds exact candidate and production bytes, identifies differences,
and checks the final mixed-region view. It does not authorize any source edit.
"""
import argparse, hashlib, json
from pathlib import Path
from audit import load_documents, audit_documents
from validate import ROOT, timestamp
from regions import select_region
from candidate_paths import candidate_directory
from manage_provinces import dump

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def prepare(region,directory,baseline_dir=ROOT/'data/osm'):
    directory=candidate_directory(directory)
    plan=select_region(region)
    codes=set(plan['province_codes'])
    baseline=load_documents(baseline_dir)
    candidates=load_documents(directory,codes=sorted(codes))
    if set(candidates)!=codes or not codes<=set(baseline):
        raise ValueError('full-region candidate coverage required')
    sources=[]
    for c,d in candidates.items():
        m=d.get('extraction_source')
        if not m or m['url']!=plan['source_url']:raise ValueError(f'{c}: full PBF provenance required')
        sources.append((m['snapshot'],m['pbf_md5']))
        if timestamp(m['snapshot'])<timestamp(baseline[c].get('contact_source',{}).get('snapshot',baseline[c]['retrieved_at'])):
            raise ValueError(f'{c}: stale source snapshot')
    if len(set(sources))!=1:raise ValueError('regional snapshot mismatch')
    merged={**baseline,**candidates}
    audit=audit_documents(merged,baseline)
    return {'format':'konaklama-regional-refresh-review-v1','region':region,
            'codes':sorted(codes),'source_snapshot':sources[0][0],'pbf_md5':sources[0][1],
            'baseline_sha256':{c:digest(baseline_dir/f'{c}.json') for c in sorted(baseline)},
            'candidate_sha256':{c:digest(directory/f'{c}.json') for c in sorted(candidates)},
            'audit':audit,'publication_authorized':False}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--region',required=True);p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    output=candidate_directory(a.output);report=prepare(a.region,a.input)
    output.parent.mkdir(parents=True,exist_ok=True);output.write_bytes(dump(report))
    print('DRY RUN:',report['audit']['summary'],'report sha256:',digest(output))
    if report['audit']['review_required']:raise SystemExit(2)
