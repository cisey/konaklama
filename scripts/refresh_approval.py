"""Build a review-bound regional release plan; never grant repository approval.

A repository administrator separately approves the exact staged Git commit via
KONAKLAMA_APPROVED_DATA_REVISION. Unreviewed removals/changes fail closed.
"""
import hashlib,json,re,subprocess
from pathlib import Path
from validate import ROOT,P
from audit import audit_documents
from editorial_rules import normal_candidate
from regions import select_region
from manage_provinces import dump

RELEASE='data/refresh-release.json'
RETIREMENTS='data/favorite-retirements.json'
EMPTY={'schema_version':1,'records':{}}
ID=re.compile(r'osm:(node|way|relation):[1-9][0-9]*$')
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()

def plan(region,base_revision,baseline,current,old_retirements,decisions):
    """baseline/current are code-> exact JSON bytes; validate geometry before calling."""
    if not re.fullmatch('[0-9a-f]{40}',base_revision):raise ValueError('immutable base revision required')
    codes=set(select_region(region)['province_codes'])
    if set(baseline)!=set(current) or set(current)!=set(P):raise ValueError('national coverage changed')
    changed={c for c in current if baseline[c]!=current[c]}
    if not changed or not changed<=codes:raise ValueError('no change or wrong region')
    old={c:json.loads(b) for c,b in baseline.items()}
    new={c:json.loads(b) for c,b in current.items()}
    metas=[new[c].get('extraction_source',{}) for c in codes]
    if any(not m or m.get('url')!=select_region(region)['source_url'] for m in metas):raise ValueError('full region provenance required')
    if len({(m['snapshot'],m['pbf_md5']) for m in metas})!=1:raise ValueError('regional snapshot mismatch')
    from validate import timestamp
    for c in codes:
        previous=old[c].get('contact_source',{}).get('snapshot',old[c]['retrieved_at'])
        if timestamp(new[c]['extraction_source']['snapshot'])<=timestamp(previous):raise ValueError('newer snapshot required for complete region')
    report=audit_documents(new,old)
    # Structural/scope/source failures never override. Only explicit semantic changes.
    allowed={'removed_ids','identity_fields_changed','source_field_loss'}
    if any(r['reason'] not in allowed for r in report['review_required']):raise ValueError('non-overridable audit failure')
    old_ids={r['id']:(c,r) for c,d in old.items() for r in d['records']}
    new_ids={r['id']:(c,r) for c,d in new.items() for r in d['records']}
    if any(r['type']=='polisevi' and (i not in old_ids or old_ids[i][1]!=r) for i,(c,r) in new_ids.items()):raise ValueError('police scope frozen')
    if any(r['type']=='polisevi' and i not in new_ids for i,(c,r) in old_ids.items()):raise ValueError('police scope frozen')
    official_ids={r["id"] for c,p in P.items() if p.get("review_available") for r in json.loads((ROOT/"data/reviews"/f"{c}.json").read_text(encoding="utf-8"))["reviews"] if r["status"]=="not_lodging"}
    def valid_target(target,code):
        return isinstance(target,str) and target in new_ids and new_ids[target][0]==code and normal_candidate(new_ids[target][1],target in official_ids)
    expected={}
    for c,s in report['provinces'].items():
        for i in s['removed_ids']:expected[i]='removed'
        for r in s['identity_field_changes']:expected.setdefault(r['id'],'changed')
        for r in s['field_changes']:
            if r['change'] in ('lost','changed'):expected.setdefault(r['id'],'changed')
    if set(decisions)!=set(expected):raise ValueError('exact per-ID review decisions required')
    if set(old_retirements)!={'schema_version','records'} or old_retirements['schema_version']!=1:raise ValueError('invalid retirements')
    retired=dict(old_retirements['records'])
    for i,d in decisions.items():
        if not ID.fullmatch(i) or not isinstance(d,dict) or set(d)!={'kind','reason','replacement_id'} or d['kind']!=expected[i] or not isinstance(d['reason'],str) or not d['reason'].strip():raise ValueError('invalid decision')
        target=d['replacement_id']
        if d['kind']=='changed':
            if target is not None:raise ValueError('changed ID cannot have alias')
            continue
        c,r=old_ids[i]
        if target is not None and not valid_target(target,c):
            raise ValueError('replacement must be a current same-province civilian candidate')
        retired[i]={'province_code':c,'replacement_id':target}
    # Never silently resurrect or redirect an earlier retirement; explicit future
    # migration support is required for reappearance or a target that disappears.
    for i,r in retired.items():
        if not ID.fullmatch(i) or set(r)!={'province_code','replacement_id'} or r['province_code'] not in P or i in new_ids:raise ValueError('retired ID conflicts with current source')
        target=r['replacement_id']
        if target is not None and not valid_target(target,r['province_code']):raise ValueError('retirement target disappeared or is not a normal candidate')
    out={'schema_version':1,'records':retired}
    manifest={'format':'konaklama-regional-release-v2','region':region,'base_revision':base_revision,
              'baseline_sha256':{c:sha(b) for c,b in sorted(baseline.items())},
              'result_sha256':{c:sha(b) for c,b in sorted(current.items())},
              'audit_sha256':sha(canonical(report)),'decisions':decisions,'retirements_sha256':sha(canonical(out))}
    return manifest,out,report

def stage(region,directory,report_path,approved_report_sha,base_revision,decisions,output):
    from regional_refresh import prepare
    from candidate_paths import candidate_directory
    from published_baseline import git
    from editorial import build,serialized
    directory=candidate_directory(directory);output=candidate_directory(output)
    if output.exists():raise ValueError('staging directory already exists')
    if sha(report_path.read_bytes())!=approved_report_sha:raise ValueError('report approval hash mismatch')
    fresh=prepare(region,directory)
    if json.loads(report_path.read_bytes())!=fresh:raise ValueError('stale report or candidate changed')
    base={c:git(ROOT,'show',f'{base_revision}:data/osm/{c}.json') for c in P} if re.fullmatch('[0-9a-f]{40}',base_revision) else {}
    if not base or {c:sha(b) for c,b in base.items()}!=fresh['baseline_sha256']:raise ValueError('Git baseline mismatch')
    try:old_retired=json.loads(git(ROOT,'show',f'{base_revision}:{RETIREMENTS}'))
    except subprocess.CalledProcessError:old_retired=EMPTY
    current={**base,**{c:(directory/f'{c}.json').read_bytes() for c in fresh['codes']}}
    manifest,retirements,audit=plan(region,base_revision,base,current,old_retired,decisions)
    # Output contains a complete staged source tree, not an automatic commit.
    osm=output/'data/osm';osm.mkdir(parents=True)
    for c,b in current.items():(osm/f'{c}.json').write_bytes(b)
    index=build({c:json.loads(b) for c,b in current.items()},audit,source_root=output)
    (output/RELEASE).write_bytes(canonical(manifest))
    (output/RETIREMENTS).write_bytes(canonical(retirements))
    (output/'data/quality-index.json').write_text(serialized(index))
    print('STAGED ONLY; administrator approval still required',sha(canonical(manifest)))

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('region','approved-report-sha','base-revision'):p.add_argument('--'+arg,required=True)
    for arg in ('input','report','decisions','output'):p.add_argument('--'+arg,type=Path,required=True)
    a=p.parse_args();stage(a.region,a.input,a.report,a.approved_report_sha,a.base_revision,json.loads(a.decisions.read_text()),a.output)
