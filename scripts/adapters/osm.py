"""OpenStreetMap-only provider adapter. Only public business POI tags are selected."""
import re, unicodedata, urllib.parse, ipaddress
from collections import Counter
TYPES={'hotel':'otel','motel':'motel','guest_house':'pansiyon','hostel':'hostel','apartment':'apart','chalet':'dag_evi','camp_site':'kamp','caravan_site':'karavan','resort':'tatil_koyu'}
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ı','i')) if not unicodedata.combining(c))
def accommodation_type(tags):
    raw=tags.get('tourism')
    name=norm(tags.get('name',''))
    if raw=='hostel' and (tags.get('amenity')=='student_accommodation' or re.search(r'\bogrenci\s+yurd(?:u|lari)?\b|\bkyk\b',name)):
        return 'yurt'
    # Explicit facility descriptors only; original OSM tourism value remains unchanged.
    if raw in ('hotel','motel','guest_house','hostel','apartment','chalet'):
        for kind,pattern in (
            ('ogretmenevi',r'\bogretmen\s*evi\b'),
            ('polisevi',r'\bpolis\s*evi\b'),
            ('misafirhane',r'\bmisafirhane(?:si)?\b|\bkonuk\s*evi\b'),
            ('bungalov',r'\bbungal(?:ov|ow)s?\b'),
            ('apart',r'\bapart\s+otel\b'),
            ('butik',r'\bbutik\s+otel\b'),
            ('pansiyon',r'\bpansiyon\b'),
        ):
            if re.search(pattern,name):
                if kind=='pansiyon' and re.search(r'\b(?:otel|hotel)\b',name):continue
                return kind
    return TYPES[raw]
def hotel_stars(tags,kind):
    value=tags.get('stars')
    return int(value) if kind in ('otel','butik','apart') and tags.get('tourism')=='hotel' and isinstance(value,str) and re.fullmatch(r'[1-5]',value) else None
def clean(value):
    if not isinstance(value,str):return None
    value=' '.join(value.split())
    return value if 0<len(value)<=400 and not any(ord(c)<32 for c in value) else None
def phone_value(value):
    if not isinstance(value,str):return None
    # Do not combine or choose between multiple numbers in a single tag.
    if not re.fullmatch(r'\+?[\d\s().-]{7,25}',value.strip(),re.ASCII):return None
    x=re.sub(r'[^0-9+]','',value)
    if x.startswith('0090'):x='+90'+x[4:]
    if x.startswith('0') and len(x)==11:x='+90'+x[1:]
    if len(x)==10 and x.isdigit():x='+90'+x
    return x if re.fullmatch(r'(?:\+90[2-58][0-9]{9}|444[0-9]{4})',x) else None
def website_value(value):
    if not isinstance(value,str) or len(value)>500 or any(c.isspace() for c in value):return None
    try:
        u=urllib.parse.urlsplit(value); host=u.hostname
        if u.scheme not in ('http','https') or not host or u.username or u.password or '.' not in host or host.endswith(('.local','.localhost','.internal')):return None
        try: ipaddress.ip_address(host);return None
        except ValueError: pass
        if not re.fullmatch(r'[a-zA-Z0-9.-]+',host):return None
        return value
    except ValueError:return None
def pick(tags,keys,parser):
    for k in keys:
        if (v:=parser(tags.get(k))) is not None:return v,[k]
    return None,[]
def address_value(tags):
    full=clean(tags.get('addr:full'))
    if full:return full,['addr:full']
    keys=[];parts=[]
    for group in [('addr:neighbourhood','addr:suburb'),('addr:street','addr:place'),('addr:housenumber',),('addr:postcode',)]:
        value,used=pick(tags,group,clean)
        if value:parts.append(value);keys+=used
    # A postcode alone is not a useful street address.
    if not any(k!='addr:postcode' for k in keys):return None,[]
    return ', '.join(parts),keys
# A service offered by a property is not a room tariff or a package.
SERVICE_TAGS={'breakfast':{'yes','no'},'internet_access':{'yes','no','wlan'},'wheelchair':{'yes','no','limited'}}
def service_tags(tags):
    return {key:tags[key] for key,values in SERVICE_TAGS.items() if isinstance(tags.get(key),str) and tags[key] in values}
def convert(e,p,index):
    t=e['tags'];pos=e if 'lat' in e else e.get('center',{})
    lat,lon=pos.get('lat'),pos.get('lon')
    if lat is None or lon is None:lat=lon=None
    district,status,distance=index.match(lat,lon)
    declared,_=pick(t,['addr:district','addr:city'],clean)
    declared=next((x for x in p['districts'] if declared and norm(x)==norm(declared)),None)
    address,address_tags=address_value(t)
    phone,phone_tags=pick(t,['contact:phone','phone'],phone_value)
    website,website_tags=pick(t,['contact:website','website'],website_value)
    src={'provider':'osm','url':f"https://www.openstreetmap.org/{e['type']}/{e['id']}",'license':'ODbL-1.0'}
    return dict(id=f"osm:{e['type']}:{e['id']}",name=t['name'],type=accommodation_type(t),osm_tourism=t['tourism'],hotel_stars=hotel_stars(t,accommodation_type(t)),hotel_stars_source='osm:stars' if hotel_stars(t,accommodation_type(t)) else None,province=p['name'],district=district,address=address,lat=lat,lon=lon,location_status='source_unverified' if lat is not None else 'unknown',phone=phone,website=website,certificate_type=None,certificate_status=None,civilian_access='unknown',features=dict(parking=None,accessibility=None,family=None),source=src,last_verified=None,field_sources={'address':address_tags,'phone':phone_tags,'website':website_tags},osm_services=service_tags(t) if accommodation_type(t)!='polisevi' else {},district_assignment={'status':status,'boundary_distance_m':distance,'osm_declared_district':declared,'conflict':bool(declared and district and declared!=district)})
def annotate_duplicates(records):
    same=Counter((norm(x['name']),norm(x['district'] or '')) for x in records)
    for x in records:x['duplicate_review']=same[(norm(x['name']),norm(x['district'] or ''))]>1
