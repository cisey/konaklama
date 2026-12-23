"""Pilot-only OSM extraction; writes candidate files to a separate directory."""
import json, pathlib, urllib.request, urllib.parse, urllib.error, datetime, sys, unicodedata
from collections import Counter
ROOT=pathlib.Path(__file__).resolve().parents[1]
PROVINCES=json.loads((ROOT/'data/provinces.json').read_text())
from adapters.osm import TYPES, convert, annotate_duplicates, norm, military_excluded
from boundaries import DistrictIndex, source
from candidate_paths import candidate_directory, outside_data
def _historical_import():
    output=candidate_directory(sys.argv[1] if len(sys.argv)>1 else 'candidates')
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
        index=DistrictIndex(code,p['districts'])
        records=list({x['id']:x for x in (convert(e,p,index) for e in raw['elements'] if not military_excluded(e.get('tags',{})))}.values())
        if not records: raise RuntimeError(f'{code}: empty extraction; review boundary query')
        records.sort(key=lambda x:x['id'])
        annotate_duplicates(records)
        snapshot=raw.get('osm3s',{}).get('timestamp_osm_base')
        if not snapshot:raise RuntimeError(f'{code}: missing OSM source snapshot; no candidate published')
        doc=dict(schema_version=1,province_code=code,province=p['name'],dataset='osm',district_source=source(code),retrieved_at=snapshot,records=records)
        outside_data(output/f'{code}.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
        duplicate=Counter((norm(x['name']),norm(x['district'] or '')) for x in records)
        summary[code]={'records':len(records),'missing':{k:sum(x[k] is None for x in records) for k in ['district','address','lat','phone','website','certificate_status','last_verified']},'same_name_district_groups':sum(n>1 for n in duplicate.values()),'types':dict(Counter(x['type'] for x in records)),'district_assignment':dict(Counter(x['district_assignment']['status'] for x in records)),'district_conflicts':sum(x['district_assignment']['conflict'] for x in records)}
    outside_data(output/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
def main():
    raise SystemExit('Historical Overpass importer retired; use explicitly approved regional PBF discovery.')

if __name__=='__main__':main()
