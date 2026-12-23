import pathlib,json,math,re,unicodedata,sys,datetime,urllib.parse
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=json.loads((ROOT/'data/provinces.json').read_text())
from boundaries import DistrictIndex,source
from adapters.osm import phone_value,website_value,TYPES,accommodation_type
T=set(["otel","motel","apart","butik","tatil_koyu","pansiyon","hostel","yurt","ogretmenevi","polisevi","misafirhane","sosyal_tesis","bungalov","dag_evi","kamp","karavan","diger"])
def validate(path,kind,code,seen):
    d=json.loads(path.read_text()); assert d['schema_version']==1 and d['dataset']==kind and d['province_code']==code and d['province']==P[code]['name'],path
    names=set(); warnings=0
    index=DistrictIndex(code,P[code]["districts"]) if kind=="osm" else None
    if index:assert d["district_source"]==source(code),path
    for r in d['records']:
        required={'id','name','type','province','district','address','lat','lon','location_status','phone','website','certificate_type','certificate_status','civilian_access','features','source','last_verified'}
        assert required<=r.keys(),(path,r)
        ident=r['id']; assert ident not in seen and isinstance(r['name'],str) and r['name'].strip() and r['type'] in T,ident;seen.add(ident)
        assert r['province']==d['province'] and (r['district'] is None or r['district'] in P[code]['districts']),ident
        assert r['civilian_access'] in ('unknown','public','restricted') and r['location_status'] in ('unknown','source_unverified','verified'),ident
        assert (r['lat'] is None)==(r['lon'] is None),ident
        if r['lat'] is not None:
            assert all(type(v) in (int,float) and math.isfinite(v) for v in [r['lat'],r['lon']]),ident
            assert 35<=r['lat']<=43 and 25<=r['lon']<=46,ident  # coarse Türkiye sanity check; district polygon checked below
            assert r['location_status']!='unknown',ident
        else: assert r['location_status']=='unknown',ident
        if kind=='osm':
            assert re.fullmatch(r'osm:(node|way|relation):[1-9][0-9]*',ident) and r['source']['provider']=='osm' and r['source']['license']=='ODbL-1.0',ident
            _,typ,num=ident.split(':');assert r['source']['url']==f'https://www.openstreetmap.org/{typ}/{num}',ident
            assert d['retrieved_at'],ident
            assert r['osm_tourism'] in TYPES and (r['type']==accommodation_type({'tourism':r['osm_tourism'],'name':r['name']}) or r['type']=='yurt' and r['osm_tourism']=='hostel'),ident
            stars=r['hotel_stars']; assert stars is None or (type(stars) is int and 1<=stars<=5 and r['type'] in ('otel','butik','apart') and r['osm_tourism']=='hotel'),ident
            assert r['hotel_stars_source']==('osm:stars' if stars else None),ident
            ds=r['district_assignment']; district,status,dist=index.match(r['lat'],r['lon'])
            assert (r['district'],ds['status'],ds['boundary_distance_m'])==(district,status,dist),ident
            assert set(r['field_sources'])=={'address','phone','website'},ident
            for field in ['address','phone','website']:
                assert bool(r[field])==bool(r['field_sources'][field]),ident
            assert r['phone'] is None or phone_value(r['phone'])==r['phone'],ident
            assert r['website'] is None or website_value(r['website'])==r['website'],ident
            assert not ({'rating','review_count','google_rating','google_reviews','place_id'} & r.keys()),ident
        else: assert ident.startswith('demo:'+code+':') and r['source']['provider']=='demo' and r['lat'] is None and r['phone'] is None and r['website'] is None,ident
        for x in ['phone','website','address','certificate_type','certificate_status','last_verified']:assert r[x] is None or isinstance(r[x],str),ident
        assert set(r['features'])=={'parking','accessibility','family'} and all(v is None or type(v) is bool for v in r['features'].values()),ident
        n=(unicodedata.normalize('NFC',r['name']).casefold().replace('ı','i').replace('i\u0307','i'),r['district'])
        if n in names: warnings+=1
        names.add(n)
    print(f'{path}: {len(d["records"])} kayıt, {warnings} aynı ad/ilçe inceleme adayı')
def validate_province_config():
    assert P
    for code,p in P.items():
        assert re.fullmatch(r'[0-9]{2}',code) and isinstance(p['name'],str) and p['name'].strip()
        assert isinstance(p['districts'],list) and p['districts'] and len(set(p['districts']))==len(p['districts'])
        assert len(p['center'])==2 and all(type(v) in (int,float) and math.isfinite(v) for v in p['center'])
        for flag in ('osm_available','demo_available','review_available'):assert type(p[flag]) is bool,(code,flag)
        assert not p['review_available'] or p['osm_available'],code
        if p['review_available']:
            review=json.loads((ROOT/'data/reviews'/f'{code}.json').read_text())
            assert review['province_code']==code
            ids={r['id'] for r in json.loads((ROOT/'data/osm'/f'{code}.json').read_text())['records']}
            seen=set()
            for r in review['reviews']:
                assert set(r)=={'id','status','note','source_url','reviewed_at'}
                assert r['id'] in ids and r['id'] not in seen and r['status']=='not_lodging'
                seen.add(r['id'])
                assert r['note'].strip() and urllib.parse.urlsplit(r['source_url']).scheme=='https'
                datetime.date.fromisoformat(r['reviewed_at'])
def main():
    validate_province_config()
    seen=set()
    if len(sys.argv)>1:
        for code in P:validate(pathlib.Path(sys.argv[1])/f'{code}.json','osm',code,seen)
    else:
        for kind in ['osm','demo']:
            for code,p in P.items():
                if p[kind+'_available']:validate(ROOT/'data'/kind/f'{code}.json',kind,code,seen)
if __name__=='__main__':main()
