"""Read-only integration rehearsal; not an atlas-data-v1 release or a route feed."""
import argparse,hashlib,json,os,re,subprocess
from pathlib import Path
from validate import ROOT,P,validate_province_config
from audit import load_documents
from candidate_paths import outside_data
from editorial import PATH as QUALITY_PATH

def git(*args):
    try:return subprocess.check_output(['git','-C',str(ROOT),*args],stderr=subprocess.DEVNULL)
    except (OSError,subprocess.CalledProcessError) as e:raise ValueError('Git revision or tracked file unavailable') from e

def verify_bytes(revision,path,relative):
    if git('show',f'{revision}:{relative}')!=path.read_bytes():raise ValueError(f'revision mismatch: {relative}')

def bridge(revision, data_dir=ROOT/'data/osm',review_dir=ROOT/'data/reviews',*,verify_git=True):
    return _bridge_validated(revision,load_documents(data_dir),data_dir,review_dir,verify_git=verify_git)

def _bridge_validated(revision,docs,data_dir=ROOT/'data/osm',review_dir=ROOT/'data/reviews',*,verify_git=True):
    # Internal path: caller must supply documents from full validation in the same process.
    if not re.fullmatch(r'[0-9a-f]{40}',revision):raise ValueError('full immutable Git commit required')
    if verify_git:
        if git('cat-file','-t',revision).strip()!=b'commit':raise ValueError('not a Git commit')
        verify_bytes(revision,ROOT/'data/provinces.json','data/provinces.json')
    if verify_git:verify_bytes(revision,QUALITY_PATH,"data/quality-index.json")
    quality_raw=QUALITY_PATH.read_bytes();quality=json.loads(quality_raw)
    parts=[];total=excluded=0
    for code,d in sorted(docs.items()):
        raw=(data_dir/f'{code}.json').read_bytes()
        if json.loads(raw)!=d:raise ValueError(f'{code}: dataset changed after validation')
        if verify_git:
            verify_bytes(revision,data_dir/f'{code}.json',f'data/osm/{code}.json')
            verify_bytes(revision,ROOT/'data/boundaries'/f'{code}.topo.json',f'data/boundaries/{code}.topo.json')
        if quality["source_sha256"].get(code)!=hashlib.sha256(raw).hexdigest():raise ValueError("quality source mismatch")
        quality_rows=quality["provinces"][code]
        review_path=review_dir/f'{code}.json'
        reviews={}
        review_sha=None
        if P[code]['review_available']:
            if verify_git:verify_bytes(revision,review_path,f'data/reviews/{code}.json')
            content=review_path.read_bytes();review_sha=hashlib.sha256(content).hexdigest()
            obj=json.loads(content)
            if obj['province_code']!=code:raise ValueError('review province mismatch')
            reviews={r['id']:r for r in obj['reviews']}
            if any(r['status']!='not_lodging' for r in reviews.values()) or not set(reviews)<={r['id'] for r in d['records']}:raise ValueError('invalid editorial exclusions')
        rows=[]
        for r in d['records']:
            total+=1
            q=quality_rows.get(r['id'],{})
            if r['id'] in reviews or q.get('flags') or q.get('type',r['type'])=='yurt':
                excluded+=1;continue
            rows.append({'source_ref':['konaklama',d['province'],revision,r['id']],
                         'source_id':r['id'],'name':r['name'],'category':'konaklama','type':q.get('type',r['type']),
                         'province_code':code,'province':d['province'],
                         'candidate_district':r['district'],'district_assignment':r['district_assignment'],
                         'source_point':{'lat':r['lat'],'lon':r['lon'],'status':r['location_status']},
                         'lat':None,'lon':None,'access_points':[],'route_eligible':False,
                         'source_url':r['source']['url'],'source_license':r['source']['license'],
                         'candidate_hotel_stars':None if q.get('type') else r['hotel_stars'],'civilian_access':r['civilian_access'],
                         'duplicate_reasons':q.get('duplicate_reasons',[]),'review_hints':q.get('review_hints',[]),
                         'certificate_status':r['certificate_status']})
        parts.append({'province_code':code,'path':f'data/osm/{code}.json','sha256':hashlib.sha256(raw).hexdigest(),
                      'review_sha256':review_sha,'raw_count':len(d['records']),'candidate_count':len(rows),'records':rows})
    return {'format':'konaklama-atlas-integration-candidates-v2','publication_approved':False,
            'quality_index_sha256':hashlib.sha256(quality_raw).hexdigest(),'source_repository':'cisey/konaklama','source_revision':revision,'license':'ODbL-1.0',
            'attribution':'© OpenStreetMap contributors','attribution_url':'https://www.openstreetmap.org/copyright',
            'summary':{'raw':total,'excluded':excluded,'candidates':total-excluded,'route_eligible':0},
            'parts':parts}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--revision',default=os.environ.get('GITHUB_SHA',''))
    a.add_argument('--output',type=Path,default=ROOT/'candidates/atlas-integration.json')
    args=a.parse_args();validate_province_config();doc=bridge(args.revision or git('rev-parse','HEAD').decode().strip())
    target=outside_data(args.output);target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(doc['summary']))
if __name__=='__main__':main()
