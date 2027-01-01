"""Explicit human-approved setup and promotion. Pinned boundary acquisition, no automatic publication or commit."""
import argparse, hashlib, json, re, urllib.request
from pathlib import Path
from boundaries import decode, canonical_district, bbox, VERSION, UPSTREAM_COMMIT, blob, upstream_manifest, verify_blob
from validate import ROOT,P
from audit import audit_documents,load_documents
from regions import select_region
from candidate_paths import candidate_directory, outside_data

def sha(data):return hashlib.sha256(data).hexdigest()
def dump(obj):return (json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()

def write_plan(changes):
    # Preflight before any write; restore changed files on a normal write error.
    original={p:p.read_bytes() if p.exists() else None for p in changes}
    try:
        for p,content in changes.items():
            tmp=p.with_suffix(p.suffix+'.tmp')
            if tmp.exists():raise ValueError(f'stale temporary file: {tmp}')
            tmp.write_bytes(content);tmp.replace(p)
    except Exception:
        for p,content in original.items():
            if content is None:p.unlink(missing_ok=True)
            else:p.write_bytes(content)
        raise

UPSTREAM_RAW='https://raw.githubusercontent.com/topografya/veri/'
def checked_boundary(raw,code,meta):
    verify_blob(raw,code,meta)
    entries=list(decode(json.loads(raw)))
    if not entries or any(pr['il_kodu']!=code for pr,_ in entries):raise ValueError(f'{code}: boundary province mismatch')
    return raw

def download_boundary(code,meta):
    url=f'{UPSTREAM_RAW}{UPSTREAM_COMMIT}/sinirlar/ilce/{code}.topo.json'
    request=urllib.request.Request(url,headers={'User-Agent':'Konaklama-Atlasi-boundary-fetch/1'})
    with urllib.request.urlopen(request,timeout=30) as response:
        if response.geturl()!=url:raise ValueError('unexpected boundary redirect')
        raw=response.read(meta['size']+1)
    return checked_boundary(raw,code,meta)

def fetch_boundaries(directory,codes,*,approved_scope=False):
    # No network before explicit operator scope confirmation.
    if not approved_scope:raise ValueError('explicit human scope approval required')
    directory=candidate_directory(directory)
    m=upstream_manifest()
    if not codes or len(set(codes))!=len(codes) or any(c not in m['files'] for c in codes):
        raise ValueError('unknown or duplicate province')
    result={'version':VERSION,'commit':UPSTREAM_COMMIT,'blobs':{}}
    changes={};reused=downloaded=0
    for code in codes:
        meta=m['files'][code];path=directory/f'{code}.topo.json'
        outside_data(path)
        if path.exists():
            raw=checked_boundary(path.read_bytes(),code,meta);reused+=1
        else:
            raw=download_boundary(code,meta);downloaded+=1
            changes[path]=raw
        result['blobs'][code]=blob(raw)
    manifest=directory/'manifest.json';outside_data(manifest)
    changes[manifest]=dump(result)
    directory.mkdir(parents=True,exist_ok=True)
    write_plan(changes)
    return {'provinces':codes,'downloaded':downloaded,'reused':reused,'manifest':str(manifest)}

def prepare(directory,manifest,codes):
    """Manifest maps approved codes to Git blob SHA from Topografya VERSION."""
    m=json.loads(manifest.read_text())
    if m['version']!=VERSION or m.get('commit')!=UPSTREAM_COMMIT:raise ValueError('wrong boundary version or commit')
    pinned=upstream_manifest()['files']
    provinces=dict(P);changes={}
    lp=ROOT/'data/boundaries/LICENSE.txt';license=lp.read_text()
    for code in codes:
        if not re.fullmatch(r'0[1-9]|[1-7][0-9]|8[01]',code) or code in provinces:raise ValueError('invalid or already configured province')
        raw=(directory/f'{code}.topo.json').read_bytes()
        digest=blob(raw)
        if m['blobs'][code]!=digest:raise ValueError('boundary blob hash mismatch')
        checked_boundary(raw,code,pinned[code])
        entries=list(decode(json.loads(raw)))
        names={pr['il_adi'] for pr,_ in entries}
        if len(names)!=1 or any(pr['il_kodu']!=code for pr,_ in entries):raise ValueError('boundary province mismatch')
        name=names.pop();districts=sorted({canonical_district(pr['ilce_adi'],name) for pr,_ in entries})
        if len(districts)!=len(entries):raise ValueError('duplicate district')
        x,y,X,Y=bbox([poly for _,polys in entries for poly in polys])
        provinces[code]={'name':name,'districts':districts,'center':[round((y+Y)/2,5),round((x+X)/2,5)],'osm_available':False,'demo_available':False,'review_available':False}
        changes[ROOT/'data/boundaries'/f'{code}.topo.json']=raw
        license+=f'{code}.topo.json Git blob {digest}\n'
    changes[lp]=license.encode();changes[ROOT/'data/provinces.json']=dump(provinces)
    return changes

def promote(directory,report_path,codes,region,approved_report_sha):
    directory=candidate_directory(directory)
    select_region(region,codes)
    reviewed=report_path.read_bytes()
    if sha(reviewed)!=approved_report_sha:raise ValueError('approval report hash mismatch')
    report=json.loads(reviewed)
    if report['review_required'] or set(report['candidate_sha256'])!=set(codes):raise ValueError('report blocked or wrong scope')
    docs=load_documents(directory,codes=codes);baseline=load_documents(ROOT/'data/osm')
    fresh=audit_documents(docs,baseline)
    if fresh['review_required']:raise ValueError('fresh audit blocked')
    for section in ('provinces','summary','duplicate_candidates','spatial_cluster_review','review_required'):
        if fresh[section]!=report[section]:raise ValueError(f'fresh report mismatch: {section}')
    if report.get('baseline_sha256')!={c:sha((ROOT/'data/osm'/f'{c}.json').read_bytes()) for c in baseline}:raise ValueError('baseline changed')
    if 'extraction_summary_sha256' in report and sha((directory/'extraction-summary.json').read_bytes())!=report['extraction_summary_sha256']:raise ValueError('extraction summary changed')
    # Validate the entire prospective production snapshot before any write.
    merged={**baseline,**docs}
    final=audit_documents(merged,baseline)
    if final['review_required']:raise ValueError(f'combined production audit blocked: {final["review_required"]}')
    changes={};provinces={c:dict(p) for c,p in P.items()}
    for code in codes:
        raw=(directory/f'{code}.json').read_bytes()
        if sha(raw)!=report['candidate_sha256'][code]:raise ValueError('candidate changed')
        changes[ROOT/'data/osm'/f'{code}.json']=raw
        provinces[code]['osm_available']=True
    changes[ROOT/'data/provinces.json']=dump(provinces)
    return changes

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    fetch=sub.add_parser('fetch-boundaries');fetch.add_argument('--provinces',nargs='+',required=True);fetch.add_argument('--directory',type=Path,required=True);fetch.add_argument('--approved-scope',action='store_true')
    for command in ('prepare','promote'):
        p=sub.add_parser(command);p.add_argument('--provinces',nargs='+',required=True);p.add_argument('--directory',type=Path,required=True)
        p.add_argument('--apply-approved',action='store_true',help='Only after explicit human approval; otherwise dry run')
        if command=='prepare':p.add_argument('--manifest',type=Path,required=True)
        else:
            p.add_argument('--region',required=True);p.add_argument('--report',type=Path,required=True);p.add_argument('--approved-report-sha',required=True)
    a=parser.parse_args()
    if len(set(a.provinces))!=len(a.provinces):parser.error('duplicate province')
    if a.command=='fetch-boundaries':
        print(json.dumps(fetch_boundaries(a.directory,a.provinces,approved_scope=a.approved_scope),ensure_ascii=False));return
    changes=prepare(a.directory,a.manifest,a.provinces) if a.command=='prepare' else promote(a.directory,a.report,a.provinces,a.region,a.approved_report_sha)
    for p,b in changes.items():print(p.relative_to(ROOT),sha(b))
    if a.apply_approved:write_plan(changes)
    else:print('DRY RUN — nothing written')
if __name__=='__main__':main()
