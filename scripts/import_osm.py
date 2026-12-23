"""Pilot-only OSM extraction; writes candidate files to a separate directory."""
import json, pathlib, urllib.request, urllib.parse, urllib.error, datetime, sys, unicodedata
from collections import Counter
ROOT=pathlib.Path(__file__).resolve().parents[1]
PROVINCES=json.loads((ROOT/'data/provinces.json').read_text())
TYPES={'hotel':'otel','motel':'motel','guest_house':'pansiyon','hostel':'hostel','apartment':'apart','chalet':'dag_evi','camp_site':'kamp','caravan_site':'karavan','resort':'tatil_koyu'}
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ı','i')) if not unicodedata.combining(c))
def optional(t,*keys):
    return next((t[k] for k in keys if t.get(k)),None)
def convert(e,p):
    t=e['tags']; pos=e if 'lat' in e else e.get('center',{})
    lat,lon=pos.get('lat'),pos.get('lon')
    if lat is None or lon is None: lat=lon=None
    d=optional(t,'addr:district','addr:city')
    district=next((x for x in p['districts'] if d and norm(x)==norm(d)),None)
    typ=TYPES[t['tourism']]
    return dict(id=f"osm:{e['type']}:{e['id']}",name=t['name'],type=typ,province=p['name'],district=district,address=None,lat=lat,lon=lon,location_status='source_unverified' if lat is not None else 'unknown',phone=None,website=None,certificate_type=None,certificate_status=None,civilian_access='unknown',features=dict(parking=None,accessibility=None,family=None),source=dict(provider='osm',url=f"https://www.openstreetmap.org/{e['type']}/{e['id']}",license='ODbL-1.0'),last_verified=None)
def main():
    output=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'candidates')
    output.mkdir(parents=True,exist_ok=True)
    summary={}
    for code,p in PROVINCES.items():
        q=f'[out:json][timeout:60];area["ISO3166-2"="TR-{code}"]["boundary"="administrative"]->.a;nwr["tourism"~"^({"|".join(TYPES)})$"]["name"](area.a);out center tags;'
        endpoints=['https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter']
        for endpoint in endpoints:
            req=urllib.request.Request(endpoint+'?'+urllib.parse.urlencode({'data':q}),headers={'User-Agent':'Konaklama-Atlas pilot (github.com/cisey/konaklama)'})
            try:
                with urllib.request.urlopen(req,timeout=80) as r: raw=json.load(r)
                break
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
                print(f'{code}: {endpoint}: {exc}',flush=True)
        else: raise RuntimeError(f'{code}: both public OSM endpoints unavailable')
        if raw.get('remark'): raise RuntimeError(raw['remark'])
        records=list({x['id']:x for x in (convert(e,p) for e in raw['elements'])}.values())
        if not records: raise RuntimeError(f'{code}: empty extraction; review boundary query')
        records.sort(key=lambda x:x['id'])
        groups=Counter((norm(x['name']),norm(x['district'] or '')) for x in records)
        for x in records: x['duplicate_review']=groups[(norm(x['name']),norm(x['district'] or ''))]>1
        doc=dict(schema_version=1,province_code=code,province=p['name'],dataset='osm',retrieved_at=raw.get('osm3s',{}).get('timestamp_osm_base') or datetime.datetime.now(datetime.timezone.utc).isoformat(),records=records)
        (output/f'{code}.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
        duplicate=Counter((norm(x['name']),norm(x['district'] or '')) for x in records)
        summary[code]={'records':len(records),'missing':{k:sum(x[k] is None for x in records) for k in ['district','address','lat','phone','website','certificate_status','last_verified']},'same_name_district_groups':sum(n>1 for n in duplicate.values()),'types':dict(Counter(x['type'] for x in records))}
    (output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
