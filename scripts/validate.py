import pathlib,json,math,re,unicodedata,sys,datetime,urllib.parse
ROOT=pathlib.Path(__file__).resolve().parents[1]
P=json.loads((ROOT/'data/provinces.json').read_text())
from boundaries import DistrictIndex,source
from adapters.osm import phone_value,website_value,TYPES,accommodation_type,SERVICE_TAGS,military_excluded
T=set(["otel","motel","apart","butik","tatil_koyu","pansiyon","hostel","yurt","ogretmenevi","polisevi","misafirhane","sosyal_tesis","bungalov","dag_evi","kamp","karavan","diger"])
def timestamp(value):
    assert isinstance(value,str) and 'T' in value,'missing source timestamp'
    date=datetime.datetime.fromisoformat(value.replace('Z','+00:00'))
    assert date.tzinfo is not None,'source timestamp must include timezone'
    return date

def validate_osm_metadata(d,code):
    from regions import select_region
    timestamp(d['retrieved_at'])
    contact=d.get('contact_source')
    extraction=d.get('extraction_source')
    if contact is not None:
        assert set(contact)=={'provider','url','license','snapshot'},code
        cfg=json.loads((ROOT/'data/regions.json').read_text())
        allowed=[select_region(key,[code],config=cfg) for key,spec in cfg['regions'].items() if code in spec['approved_provinces']]
        assert any(contact['url']==p['source_url'] and contact['provider']==p['provider'] and contact['license']==p['license'] for p in allowed),code
        timestamp(contact['snapshot'])
    if extraction is not None:
        assert contact is not None and set(extraction)==set(contact)|{'pbf_md5','geometry'},code
        assert all(extraction[k]==v for k,v in contact.items()),code
        assert re.fullmatch(r'[0-9a-f]{32}',extraction['pbf_md5']) and extraction['geometry']=='node_or_complete_bbox_center',code
        assert timestamp(d['retrieved_at'])==timestamp(contact['snapshot']),code

FIELD_TAGS={'address':{'addr:full','addr:neighbourhood','addr:suburb','addr:street','addr:place','addr:housenumber','addr:postcode'},'phone':{'contact:phone','phone'},'website':{'contact:website','website'}}
REPORT_NAMES={'extraction-summary.json','summary.json','quality-report.json'}
def check_directory(directory,codes,*,reports=False,allow_missing=False):
    expected={f'{c}.json' for c in codes}
    actual={p.name for p in directory.glob('*.json')}-(REPORT_NAMES if reports else set())
    if actual-expected:raise ValueError(f'{directory}: unexpected JSON: {sorted(actual-expected)}')
    if not allow_missing and expected-actual:raise FileNotFoundError(f'{directory}: missing JSON: {sorted(expected-actual)}')
    return sorted(p[:-5] for p in actual)

def validate(path,kind,code,seen):
    d=json.loads(path.read_text()); assert d['schema_version']==1 and d['dataset']==kind and d['province_code']==code and d['province']==P[code]['name'],path
    base_doc={'schema_version','dataset','province_code','province','retrieved_at','records'}
    allowed_doc=base_doc|({'district_source','contact_source','extraction_source'} if kind=='osm' else set())
    assert base_doc<=d.keys()<=allowed_doc, (path,'unexpected document fields')
    names=set(); warnings=0
    index=DistrictIndex(code,P[code]["districts"]) if kind=="osm" else None
    if index:
        assert d["district_source"]==source(code),path
        validate_osm_metadata(d,code)
    for r in d['records']:
        required={'id','name','type','province','district','address','lat','lon','location_status','phone','website','certificate_type','certificate_status','civilian_access','features','source','last_verified'}
        osm_required={'osm_tourism','hotel_stars','hotel_stars_source','district_assignment','duplicate_review','field_sources'}
        optional={'osm_services','osm_student_evidence'}
        if kind=='osm':required |= osm_required
        assert required<=r.keys()<=required|(optional if kind=='osm' else set()),(path,'unexpected record fields')
        assert set(r['source'])=={'provider','license','url'},(path,'unexpected source fields')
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
            assert not military_excluded({'name':r['name']}),'facility outside civilian accommodation scope'
            assert re.fullmatch(r'osm:(node|way|relation):[1-9][0-9]*',ident) and r['source']['provider']=='osm' and r['source']['license']=='ODbL-1.0',ident
            _,typ,num=ident.split(':');assert r['source']['url']==f'https://www.openstreetmap.org/{typ}/{num}',ident
            assert d['retrieved_at'],ident
            evidence=r.get('osm_student_evidence',{})
            assert isinstance(evidence,dict) and all(k in {'amenity':'student_accommodation','building':'dormitory'} and v=={'amenity':'student_accommodation','building':'dormitory'}[k] for k,v in evidence.items()),ident
            assert r['osm_tourism'] in TYPES and (r['type']==accommodation_type({'tourism':r['osm_tourism'],'name':r['name'],**evidence}) or r['type']=='yurt' and r['osm_tourism']=='hostel'),ident
            services=r.get('osm_services',{})
            assert isinstance(services,dict) and all(k in SERVICE_TAGS and isinstance(v,str) and v in SERVICE_TAGS[k] for k,v in services.items()),ident
            assert not ({'meal_plans','board_basis','room_types','breakfast_included'} & r.keys()),ident
            assert r['type']!='polisevi' or not services,ident
            stars=r['hotel_stars']; assert stars is None or (type(stars) is int and 1<=stars<=5 and r['type'] in ('otel','butik','apart','tatil_koyu') and r['osm_tourism'] in ('hotel','resort')),ident
            assert r['hotel_stars_source']==('osm:stars' if stars else None),ident
            ds=r['district_assignment']; required_ds={'status','boundary_distance_m','osm_declared_district','conflict'}
            assert required_ds<=set(ds)<=required_ds|{'osm_declared_source'},ident
            if 'osm_declared_source' in ds:
                assert (ds['osm_declared_source'] in ('addr:district','addr:city') if ds['osm_declared_district'] is not None else ds['osm_declared_source'] is None),ident
            assert type(r['duplicate_review']) is bool,ident
            district,status,dist=index.match(r['lat'],r['lon'])
            assert (r['district'],ds['status'],ds['boundary_distance_m'])==(district,status,dist),ident
            assert r['lat'] is not None and status not in ('outside_boundary','unknown'),(ident,'outside_or_missing_geometry')
            assert set(r['field_sources'])=={'address','phone','website'},ident
            for field in ['address','phone','website']:
                tags=r['field_sources'][field]
                assert isinstance(tags,list) and len(tags)==len(set(tags)) and set(tags)<=FIELD_TAGS[field],ident
                assert bool(r[field])==bool(tags),ident
            assert r['location_status']!='verified' and r['civilian_access']=='unknown' and r['certificate_type'] is None and r['certificate_status'] is None and r['last_verified'] is None and all(v is None for v in r['features'].values()),ident
            declared=ds['osm_declared_district'];assert declared is None or declared in P[code]['districts'],ident
            assert type(ds['conflict']) is bool and ds['conflict']==bool(declared and district and declared!=district),ident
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
    return d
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
def validate_official_links():
    d=json.loads((ROOT/'data/official-links.json').read_text())
    assert set(d)=={'national','provinces','teacher_references'}
    assert set(d['provinces'])<=set(P) and set(d['teacher_references'])<=set(P)
    def entry(e):
        assert set(e)=={'provider','kind','label','url','reuse'}
        assert e['kind'] in ('ktb','meb','egm','university','public','independent')
        assert isinstance(e['provider'],str) and e['provider'].strip() and isinstance(e['label'],str) and e['label'].strip()
        u=urllib.parse.urlsplit(e['url'])
        assert u.scheme=='https' and u.hostname and not u.username and not u.password and e['reuse']=='link-only'
    for e in d['national']:entry(e)
    for rows in d['provinces'].values():
        assert isinstance(rows,list)
        for e in rows:entry(e)
    for e in d['teacher_references'].values():entry(e)

def validate_production():
    validate_province_config()
    validate_official_links()
    seen=set();docs={}
    for kind in ['osm','demo','reviews']:
        flag='review_available' if kind=='reviews' else kind+'_available'
        check_directory(ROOT/'data'/kind,[c for c,p in P.items() if p[flag]])
    for kind in ['osm','demo']:
        for code,p in P.items():
            if p[kind+'_available']:
                doc=validate(ROOT/'data'/kind/f'{code}.json',kind,code,seen)
                if kind=='osm':docs[code]=doc
    return docs

def main():
    if len(sys.argv)>1:
        validate_province_config()
        validate_official_links()
        directory=pathlib.Path(sys.argv[1])
        codes=check_directory(directory,P,reports=True,allow_missing=True)
        if not codes:raise ValueError('empty candidate directory')
        seen=set()
        for code in codes:validate(directory/f'{code}.json','osm',code,seen)
    else:validate_production()
if __name__=='__main__':main()
