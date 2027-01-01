"""One controlled nationwide rollout; source candidates remain separate until all gates pass."""
import argparse, hashlib, json, shutil, subprocess, sys
from pathlib import Path
from manage_provinces import prepare, write_plan, dump
from validate import ROOT, P
from candidate_paths import candidate_directory
from regions import select_region

GROUPS={
    'aegean': ('Ege','03 09 20 35 43 45 48 64'),
    'mediterranean': ('Akdeniz','01 07 15 31 32 33 46 80'),
    'central_anatolia': ('İç Anadolu','06 18 26 38 40 42 50 51 58 66 68 70 71'),
    'black_sea': ('Karadeniz','05 08 14 19 28 29 37 52 53 55 57 60 61 67 69 74 78 81'),
    'eastern_anatolia': ('Doğu Anadolu','04 12 13 23 24 25 30 36 44 49 62 65 75 76'),
    'southeastern_anatolia': ('Güneydoğu Anadolu','02 21 27 47 56 63 72 73 79'),
}
BASE={'10','11','16','17','22','34','39','41','54','59','77'}
def codes(region):return GROUPS[region][1].split()
def spec(region):return {'provider':'osm-france-extract','label':GROUPS[region][0],'license':'ODbL-1.0','source_slug':region,'approved_provinces':codes(region)}
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def scope_check():
    all_codes=[c for region in GROUPS for c in codes(region)]+sorted(BASE)
    if len(all_codes)!=81 or set(all_codes)!={f'{i:02d}' for i in range(1,82)}:raise ValueError('national scope mismatch')
def run(*args):
    subprocess.run([sys.executable,*map(str,args)],cwd=ROOT,check=True)
def config():
    return json.loads((ROOT/'data/regions.json').read_text())
def prepare_region(region,directory):
    scope_check()
    if set(P)!=BASE:raise ValueError('unexpected baseline')
    directory=candidate_directory(directory)
    run('scripts/manage_provinces.py','fetch-boundaries','--directory',directory,'--provinces',*codes(region),'--approved-scope')
    run('scripts/manage_provinces.py','prepare','--directory',directory,'--manifest',directory/'manifest.json','--provinces',*codes(region),'--apply-approved')
    cfg=config()
    if region in cfg['regions']:raise ValueError('region already configured')
    cfg['regions'][region]=spec(region)
    write_plan({ROOT/'data/regions.json':dump(cfg)})
def stage(directory):
    scope_check()
    if set(P)!=BASE:raise ValueError('unexpected baseline provinces')
    directory=candidate_directory(directory)
    base_hash={c:sha(ROOT/'data/osm'/f'{c}.json') for c in BASE}
    cfg=config()
    merged=directory/'combined';merged.mkdir(exist_ok=True)
    boundaries=directory/'boundaries';boundaries.mkdir(exist_ok=True)
    manifest=None; counts={};report_hash={}
    for region in GROUPS:
        r=directory/region/'records';p=directory/region/'prepared'
        report=json.loads((r/'quality-report.json').read_text())
        report_hash[region]=sha(r/'quality-report.json')
        if region=='aegean' and report_hash[region]!='792c556bcc6cbb861679070393492211a30aad28db4c71b8be08135967af50b8':raise ValueError('Ege report changed')
        if report['review_required'] or set(report['candidate_sha256'])!=set(codes(region)) or report['baseline_sha256']!=base_hash:raise ValueError(f'{region}: blocked, wrong scope or baseline changed')
        if sha(r/'extraction-summary.json')!=report['extraction_summary_sha256']:raise ValueError('extraction summary changed')
        m=json.loads((p/'manifest.json').read_text())
        if manifest is None:manifest={**m,'blobs':{}}
        if (m['version'],m['commit'])!=(manifest['version'],manifest['commit']) or set(m['blobs'])!=set(codes(region)):raise ValueError('boundary manifest mismatch')
        for code in codes(region):
            f=r/f'{code}.json'
            if sha(f)!=report['candidate_sha256'][code]:raise ValueError('candidate changed')
            if (merged/f.name).exists():raise ValueError('duplicate province')
            shutil.copyfile(f,merged/f.name);shutil.copyfile(p/f'{code}.topo.json',boundaries/f'{code}.topo.json')
            manifest['blobs'][code]=m['blobs'][code]
        counts[region]=report['summary']
        if region in cfg['regions']:raise ValueError('region already configured')
        cfg['regions'][region]=spec(region)
    (boundaries/'manifest.json').write_bytes(dump(manifest))
    new_codes=sorted(set(manifest['blobs']))
    changes=prepare(boundaries,boundaries/'manifest.json',new_codes)
    changes[ROOT/'data/regions.json']=dump(cfg)
    write_plan(changes)
    # Separate process reloads the new scope; combined candidate check catches cross-region IDs.
    run('scripts/audit.py','--input',merged,'--baseline',ROOT/'data/osm','--provinces',*new_codes,'--output',directory/'combined-report.json','--markdown',directory/'combined-review.md')
    joint=json.loads((directory/'combined-report.json').read_text())
    if joint['review_required'] or joint['baseline_sha256']!=base_hash:raise ValueError('combined candidate blocked')
    provinces=json.loads((ROOT/'data/provinces.json').read_text())
    changes={}
    for code in new_codes:
        f=merged/f'{code}.json'
        if sha(f)!=joint['candidate_sha256'][code]:raise ValueError('combined candidate changed')
        changes[ROOT/'data/osm'/f.name]=f.read_bytes()
        provinces[code]['osm_available']=True
    changes[ROOT/'data/provinces.json']=dump(provinces)
    write_plan(changes)
    if any(sha(ROOT/'data/osm'/f'{c}.json')!=h for c,h in base_hash.items()):raise ValueError('baseline changed')
    run('scripts/audit.py','--output',directory/'production-report.json','--markdown',directory/'production-review.md')
    report=json.loads((directory/'production-report.json').read_text())
    if report['review_required'] or set(report['candidate_sha256'])!={f'{i:02d}' for i in range(1,82)}:raise ValueError('national production blocked')
    summary={'regions':counts,'report_sha256':report_hash,'combined_sha256':sha(directory/'combined-report.json'),'quality':report['summary'],'province_counts':{c:v['records'] for c,v in report['provinces'].items()}}
    (directory/'rollout-summary.json').write_bytes(dump(summary))
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['prepare-region','stage']);p.add_argument('directory',type=Path);p.add_argument('--region',choices=GROUPS)
    a=p.parse_args()
    if a.command=='prepare-region':prepare_region(a.region,a.directory)
    else:stage(a.directory)
