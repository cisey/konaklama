"""Deterministic, separate OSM-derived editorial leads; not verified closure or access."""
import argparse,json,re,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from adapters.osm import norm
from validate import ROOT,validate_production
from audit import audit_documents

PATH=ROOT/'data/quality-index.json'
DORM=re.compile(r'\b(?:ogrenci|talebe|kiz|erkek|yuksekokulu|universitesi)\b.{0,60}\byurd(?:u|lari)?\b|\b(?:kyk|dormitory)\b|\byurt(?:u)?$|\bogrenci\s+(?:pansiyon\w*|ev\w*|apart\w*)\b|\byurt\s+mudurlugu\b')
CLOSED=re.compile(r'\b(?:closed|abandoned|yikildi|kapandi|terk edilmis)\b')
SUBPOI=re.compile(r'\b(?:otopark|parking|guvenlik girisi|security entrance)\b')
# Only name-level review cues: a named entrance is not an independently verified lodging POI.
ENTRANCE=re.compile(r'\b(?:entrance|giris(?:i)?)\s*$')
# A pool-only name or a terminal explicit indoor/outdoor pool description can denote a
# hotel amenity rather than the hotel itself. Preserve mixed lodging + pool names.
POOL=re.compile(r'\b(?:pool|havuz(?:u)?)(?:\s+[0-9]+)?\s*$')
EXPLICIT_POOL=re.compile(r'\b(?:acik ve kapali havuz(?:u)?|indoor and outdoor pool)\s*$')
RESTAURANT=re.compile(r'\b(?:restaurant|restoran(?:i)?|lokanta(?:si)?)\s*$')
# Include common English/Turkish variants and misspellings ("pansion"), otherwise a
# name describing both accommodation and a restaurant/pool may be falsely separated.
LODGING=re.compile(r'\b(?:otel\w*|hotel\w*|motel\w*|hostel\w*|resort\w*|pansiyon\w*|pension\w*|pansion\w*|apart\w*|camp\w*|kamp\w*|mocamp\w*|karavan\w*|caravan\w*|bungal(?:ov|ow)\w*|chalet\w*|villa\w*|cabin\w*|guest\s*house\w*|konuk\s*evi|misafirhane\w*|house\w*|home\w*|lodge\w*|dag\s*evi|yurt\w*|dorm\w*|ogretmen\s*evi|konaklama\w*)\b')
CAMP=re.compile(r'^\d+(?:\s+(?:tent|tents|cadir)(?:\b.*)?)?$')
def classify(r):
    name=norm(r['name']);flags=[];kind=None
    if r['type']!='yurt' and r['osm_tourism'] in ('hotel','motel','hostel','guest_house','apartment') and (DORM.search(name) or r.get('osm_student_evidence')):
        kind='yurt'
    if 'yurt mudurlugu' in name:flags.append('subpoi_hint')
    if CLOSED.search(name):flags.append('closure_hint')
    if 'subpoi_hint' not in flags and SUBPOI.search(name) and not (re.search(r'\b(?:camping|kamp)\b',name) and '&' in name):flags.append('subpoi_hint')
    if 'subpoi_hint' not in flags and (ENTRANCE.search(name) or EXPLICIT_POOL.search(name) or (POOL.search(name) and not LODGING.search(name))):
        flags.append('subpoi_hint')
    if RESTAURANT.search(name) and not LODGING.search(name):flags.append('nonlodging_hint')
    if r['type'] in ('kamp','karavan') and CAMP.fullmatch(name):flags.append('camp_point_hint')
    return kind,flags

def build(docs,report,source_root=ROOT):
    duplicates=defaultdict(set)
    for item in report['duplicate_candidates']:
        for i in item['ids']:duplicates[i].add(item['reason'])
    parts={};counts=Counter()
    for c,d in sorted(docs.items()):
        rows={}
        for r in d['records']:
            kind,flags=classify(r)
            dup=sorted(duplicates[r['id']])
            if kind or flags or dup:
                row={}
                if kind:row['type']=kind;counts['reclassified']+=1
                if flags:row['flags']=flags;counts['review_candidates']+=1
                if dup:row['duplicate_reasons']=dup;counts['duplicate_ids']+=1
                rows[r['id']]=row
        parts[c]=rows
    return {'schema_version':1,'license':'ODbL-1.0','method':'osm-name-and-audit-v1','source_sha256':{c:hashlib.sha256((source_root/'data/osm'/f'{c}.json').read_bytes()).hexdigest() for c in sorted(docs)},'counts':dict(counts),'provinces':parts}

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
