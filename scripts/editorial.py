"""Deterministic, separate OSM-derived editorial leads; not verified closure or access."""
import argparse,json,re,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from adapters.osm import norm
from validate import ROOT,validate_production
from audit import audit_documents

PATH=ROOT/'data/quality-index.json'
from editorial_rules import classify,review_hints

def build(docs,report,source_root=ROOT):
    duplicates=defaultdict(set)
    for item in report['duplicate_candidates']:
        for i in item['ids']:duplicates[i].add(item['reason'])
    parts={};counts=Counter()
    for c,d in sorted(docs.items()):
        rows={}
        for r in d['records']:
            kind,flags=classify(r)
            dup=sorted(duplicates[r['id']]);hints=review_hints(r)
            if kind or flags or dup or hints:
                row={}
                if kind:row['type']=kind;counts['reclassified']+=1
                if flags:row['flags']=flags;counts['review_candidates']+=1
                if hints:row['review_hints']=hints;counts['review_hint_ids']+=1
                if dup:row['duplicate_reasons']=dup;counts['duplicate_ids']+=1
                rows[r['id']]=row
        parts[c]=rows
    return {'schema_version':1,'license':'ODbL-1.0','method':'osm-name-and-audit-v2','source_sha256':{c:hashlib.sha256((source_root/'data/osm'/f'{c}.json').read_bytes()).hexdigest() for c in sorted(docs)},'counts':dict(counts),'provinces':parts}

def serialized(index):return json.dumps(index,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n'
def verify(docs,report):
    expected=serialized(build(docs,report))
    if PATH.read_text()!=expected:raise ValueError('stale or modified quality index')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');a=p.parse_args()
    docs=validate_production();report=audit_documents(docs)
    if report['review_required']:raise SystemExit('blocked source')
    index=build(docs,report)
    if a.write:PATH.write_text(serialized(index))
    else:verify(docs,report)
    print(index['counts'])
