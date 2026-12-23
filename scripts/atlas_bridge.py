"""Read-only integration rehearsal; not an atlas-data-v1 release or a route feed."""
import argparse,hashlib,json,os,re
from pathlib import Path
from validate import ROOT,P,validate_province_config
from audit import load_documents
from candidate_paths import outside_data

def bridge(revision, data_dir=ROOT/'data/osm',review_dir=ROOT/'data/reviews'):
    if not re.fullmatch(r'[0-9a-f]{40}',revision):raise ValueError('full immutable Git commit required')
    docs=load_documents(data_dir)
    parts=[];total=excluded=0
    for code,d in sorted(docs.items()):
        raw=(data_dir/f'{code}.json').read_bytes()
        review_path=review_dir/f'{code}.json'
        reviews={}
        review_sha=None
        if P[code]['review_available']:
            content=review_path.read_bytes();review_sha=hashlib.sha256(content).hexdigest()
            obj=json.loads(content)
            if obj['province_code']!=code:raise ValueError('review province mismatch')
            reviews={r['id']:r for r in obj['reviews']}
            if any(r['status']!='not_lodging' for r in reviews.values()) or not set(reviews)<={r['id'] for r in d['records']}:raise ValueError('invalid editorial exclusions')
        rows=[]
        for r in d['records']:
            total+=1
            if r['id'] in reviews:
                excluded+=1;continue
            rows.append({'source_ref':['konaklama',d['province'],revision,r['id']],
                         'source_id':r['id'],'name':r['name'],'category':'konaklama','type':r['type'],
                         'province_code':code,'province':d['province'],
                         'candidate_district':r['district'],'district_assignment':r['district_assignment'],
                         'source_point':{'lat':r['lat'],'lon':r['lon'],'status':r['location_status']},
                         'lat':None,'lon':None,'access_points':[],'route_eligible':False,
                         'source_url':r['source']['url'],'source_license':r['source']['license'],
                         'candidate_hotel_stars':r['hotel_stars'],'civilian_access':r['civilian_access'],
                         'certificate_status':r['certificate_status']})
        parts.append({'province_code':code,'path':f'data/osm/{code}.json','sha256':hashlib.sha256(raw).hexdigest(),
                      'review_sha256':review_sha,'raw_count':len(d['records']),'candidate_count':len(rows),'records':rows})
    return {'format':'konaklama-atlas-integration-candidates-v1','publication_approved':False,
            'source_repository':'cisey/konaklama','source_revision':revision,'license':'ODbL-1.0',
            'attribution':'© OpenStreetMap contributors','attribution_url':'https://www.openstreetmap.org/copyright',
            'summary':{'raw':total,'excluded':excluded,'candidates':total-excluded,'route_eligible':0},
            'parts':parts}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--revision',default=os.environ.get('GITHUB_SHA',''))
    a.add_argument('--output',type=Path,default=ROOT/'candidates/atlas-integration.json')
    args=a.parse_args();validate_province_config();doc=bridge(args.revision)
    target=outside_data(args.output);target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(doc['summary']))
if __name__=='__main__':main()
