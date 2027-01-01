"""Regression cases for Carbon B-01..B-09; no network."""
import copy,hashlib,json,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from audit import audit_documents,load_documents
from validate import validate,validate_official_links
from adapters.osm import accommodation_type,hotel_stars,service_tags
from adapters.official import links
from boundaries import canonical_district
from atlas_bridge import bridge
from manage_provinces import promote,prepare,blob

class CarbonRegression(unittest.TestCase):
    def setUp(self):
        self.docs={c:json.loads((ROOT/'data/osm'/f'{c}.json').read_text()) for c in ('41','54')}
    def test_geometry_gate(self):
        for lat,lon,status,dist in [(None,None,'unknown',None),(39.9208,32.8541,'outside_boundary',238216.6)]:
            d=copy.deepcopy(self.docs['41']);r=d['records'][0]
            from boundaries import DistrictIndex
            from validate import P
            _,status,dist=DistrictIndex('41',P['41']['districts']).match(lat,lon)
            r.update(lat=lat,lon=lon,district=None,location_status='unknown' if lat is None else 'source_unverified',district_assignment={'status':status,'boundary_distance_m':dist,'osm_declared_district':None,'conflict':False})
            from adapters.osm import annotate_duplicates
            annotate_duplicates(d['records'])
            with tempfile.TemporaryDirectory() as td:
                path=Path(td)/'41.json';path.write_text(json.dumps(d))
                with self.assertRaises(AssertionError):validate(path,'osm','41',set())
            self.assertIn('outside_or_missing_geometry',[x['reason'] for x in audit_documents({'41':d})['review_required']])
    def test_scope(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/'41.json').write_text(json.dumps(self.docs['41']))
            self.assertEqual(set(load_documents(p,codes=['41'])),{'41'})
            (p/'99.json').write_text('{bad')
            for codes in (None,['41']):
                with self.assertRaises(ValueError):load_documents(p,codes=codes)
    def test_official_and_center(self):
        validate_official_links()
        self.assertEqual(links('77'),links('00'))
        self.assertEqual(canonical_district('Yalova Merkez','Yalova'),'Merkez')
        self.assertEqual(canonical_district('Başiskele','Kocaeli'),'Başiskele')
    def test_classification_and_service(self):
        for name,raw,kind in [('Apart Oteli','hotel','apart'),('Boutique Hotel','hotel','butik'),('Bungalovları','chalet','bungalov'),('Öğrenci Yurdu','guest_house','yurt'),('Sosyal Tesisi','guest_house','sosyal_tesis')]:
            self.assertEqual(accommodation_type({'name':name,'tourism':raw}),kind)
        self.assertEqual(accommodation_type({'name':'Örnek','tourism':'apartment','building':'dormitory'}),'yurt')
        self.assertEqual(hotel_stars({'tourism':'resort','stars':'5'},'tatil_koyu'),5)
        self.assertEqual(service_tags({'internet_access':'wlan;wired'}),{'internet_access':'wlan;wired'})
    def test_actual_duplicate_evidence(self):
        result=audit_documents(self.docs)
        self.assertTrue(any(set(x['ids'])=={'osm:node:14226008435','osm:way:1568735979'} for x in result['duplicate_candidates']))
        self.assertTrue(any(len(x['ids'])>=12 for x in result['spatial_cluster_review']))
    def test_git_binding(self):
        with self.assertRaises(ValueError):bridge('deadbeef'*5)
        with patch('atlas_bridge.git',side_effect=[b'commit\n',b'wrong bytes']):
            with self.assertRaisesRegex(ValueError,'revision mismatch'):bridge('a'*40)
    def test_promotion_hash_guard(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);report_path=p/'quality-report.json'
            for c,d in self.docs.items():(p/f'{c}.json').write_text(json.dumps(d))
            baseline=load_documents(ROOT/'data/osm')
            report=audit_documents(self.docs,baseline)
            report['candidate_sha256']={c:hashlib.sha256((p/f'{c}.json').read_bytes()).hexdigest() for c in self.docs}
            report['baseline_sha256']={c:hashlib.sha256((ROOT/'data/osm'/f'{c}.json').read_bytes()).hexdigest() for c in baseline}
            report_path.write_text(json.dumps(report));digest=hashlib.sha256(report_path.read_bytes()).hexdigest()
            changes=promote(p,report_path,['41','54'],'marmara',digest)
            self.assertEqual(len(changes),3)
            with self.assertRaisesRegex(ValueError,'approval report hash'):promote(p,report_path,['41','54'],'marmara','0'*64)
            with (p/'41.json').open('a') as f:f.write(' ')
            with self.assertRaisesRegex(ValueError,'candidate changed'):promote(p,report_path,['41','54'],'marmara',digest)
    def test_prepare_no_writes(self):
        # Re-label an existing topology as a synthetic province; no source download.
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);d=json.loads((ROOT/'data/boundaries/41.topo.json').read_text())
            for g in d['objects']['ilce']['geometries']:g['properties'].update(il_kodu='77',il_adi='Örnek')
            raw=json.dumps(d).encode();(p/'77.topo.json').write_bytes(raw)
            m=p/'manifest.json';m.write_text(json.dumps({'version':'v2026.10.0','commit':'51ae45cfd56a685cfb9661353b0e04e9e56bd5e3','blobs':{'77':blob(raw)}}))
            fake=p/'fixture-root';(fake/'data/boundaries').mkdir(parents=True);(fake/'data/boundaries/LICENSE.txt').write_text('fixture\n')
            with patch('manage_provinces.ROOT',fake),patch('manage_provinces.P',{}),patch('manage_provinces.upstream_manifest',return_value={'files':{'77':{'blob':blob(raw),'size':len(raw)}}}):
                changes=prepare(p,m,['77'])
            self.assertFalse(json.loads(changes[fake/'data/provinces.json'])['77']['osm_available'])
            self.assertFalse((fake/'data/boundaries/77.topo.json').exists())
