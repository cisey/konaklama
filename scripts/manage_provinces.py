"""Explicit human-approved setup and promotion. No automatic download or commit."""
import argparse, hashlib, json, re
from pathlib import Path
from boundaries import decode, canonical_district, bbox, VERSION
from validate import ROOT,P
from audit import audit_documents,load_documents
from regions import select_region
from candidate_paths import candidate_directory

def sha(data):return hashlib.sha256(data).hexdigest()
def blob(data):return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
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

def prepare(directory,manifest,codes):
    """Manifest maps approved codes to Git blob SHA from Topografya VERSION."""
    m=json.loads(manifest.read_text())
    if m['version']!=VERSION:raise ValueError('wrong boundary version')
    provinces=dict(P);changes={}
    lp=ROOT/'data/boundaries/LICENSE.txt';license=lp.read_text()
    for code in codes:
        if not re.fullmatch(r'0[1-9]|[1-7][0-9]|8[01]',code) or code in provinces:raise ValueError('invalid or already configured province')
        raw=(directory/f'{code}.topo.json').read_bytes()
        digest=blob(raw)
        if m['blobs'][code]!=digest:raise ValueError('boundary blob hash mismatch')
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
    for command in ('prepare','promote'):
        p=sub.add_parser(command);p.add_argument('--provinces',nargs='+',required=True);p.add_argument('--directory',type=Path,required=True)
        p.add_argument('--apply-approved',action='store_true',help='Only after explicit human approval; otherwise dry run')
        if command=='prepare':p.add_argument('--manifest',type=Path,required=True)
        else:
            p.add_argument('--region',required=True);p.add_argument('--report',type=Path,required=True);p.add_argument('--approved-report-sha',required=True)
    a=parser.parse_args()
    if len(set(a.provinces))!=len(a.provinces):parser.error('duplicate province')
    changes=prepare(a.directory,a.manifest,a.provinces) if a.command=='prepare' else promote(a.directory,a.report,a.provinces,a.region,a.approved_report_sha)
    for p,b in changes.items():print(p.relative_to(ROOT),sha(b))
    if a.apply_approved:write_plan(changes)
    else:print('DRY RUN — nothing written')
if __name__=='__main__':main()
