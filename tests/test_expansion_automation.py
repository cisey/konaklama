"""Bounded pilot-only regression cases for preparation and scale improvements."""
import json,sys,tempfile,unittest,random
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from boundaries import DistrictIndex,inside,distance_m,upstream_manifest,verify_blob
from manage_provinces import fetch_boundaries,download_boundary,UPSTREAM_COMMIT
from validate import P,validate_production
from audit import audit_documents
from atlas_bridge import _bridge_validated

class ExpansionAutomation(unittest.TestCase):
    def test_source_manifest_and_scope(self):
        m=upstream_manifest();self.assertEqual(len(m['files']),81)
        with tempfile.TemporaryDirectory() as td,patch('manage_provinces.urllib.request.urlopen') as network:
            target=Path(td)
            with self.assertRaisesRegex(ValueError,'scope approval'):fetch_boundaries(target,['41'])
            with self.assertRaisesRegex(ValueError,'unknown'):fetch_boundaries(target,['99'],approved_scope=True)
            network.assert_not_called()
        for code in ('41','54'):
            raw=(ROOT/'data/boundaries'/f'{code}.topo.json').read_bytes()
            self.assertEqual(verify_blob(raw,code,m['files'][code]),raw)
            with self.assertRaises(ValueError):verify_blob(raw+b' ',code,m['files'][code])
    def test_download_then_reuse_without_network(self):
        raw=(ROOT/'data/boundaries/41.topo.json').read_bytes()
        url=f'https://raw.githubusercontent.com/topografya/veri/{UPSTREAM_COMMIT}/sinirlar/ilce/41.topo.json'
        with tempfile.TemporaryDirectory() as td,patch('manage_provinces.urllib.request.urlopen') as network:
            resp=network.return_value.__enter__.return_value;resp.geturl.return_value=url;resp.read.return_value=raw
            target=Path(td)
            result=fetch_boundaries(target,['41'],approved_scope=True)
            self.assertEqual(result['downloaded'],1);self.assertEqual(result['reused'],0)
            self.assertEqual(network.call_args.args[0].full_url,url)
            self.assertEqual((target/'41.topo.json').read_bytes(),raw)
            self.assertEqual(json.loads((target/'manifest.json').read_text())['commit'],UPSTREAM_COMMIT)
            result=fetch_boundaries(target,['41'],approved_scope=True)
            self.assertEqual(result['reused'],1);network.assert_called_once()
            (target/'41.topo.json').write_bytes(b'bad')
            with self.assertRaisesRegex(ValueError,'blob/size'):fetch_boundaries(target,['41'],approved_scope=True)
            network.assert_called_once()
    def test_optimized_geometry_matches_reference(self):
        rng=random.Random(41)
        for code in ('41','54'):
            index=DistrictIndex(code,P[code]['districts'])
            doc=json.loads((ROOT/'data/osm'/f'{code}.json').read_text())
            points=[(r['lat'],r['lon']) for r in doc['records']]
            points.extend((rng.uniform(40.3,41.3),rng.uniform(29.2,31.0)) for _ in range(25))
            for lat,lon in points:
                point=(lon,lat);hits=[(pr,poly) for pr,poly in index.entries if inside(point,poly)]
                if len(hits)!=1:
                    dist=min(distance_m(point,p) for _,p in index.entries)
                    expected=(None,'boundary_review' if len(hits)>1 or dist<=30 else 'outside_boundary',round(dist,1))
                else:
                    pr,poly=hits[0];dist=distance_m(point,poly)
                    expected=(None,'boundary_review',round(dist,1)) if dist<=30 else (pr['ilce_adi'],'polygon_match',round(dist,1))
                self.assertEqual(index.match(lat,lon),expected)
    def test_single_validated_dataset_reused(self):
        docs=validate_production()
        report=audit_documents(docs)
        with patch('validate.DistrictIndex',side_effect=AssertionError('unexpected second validation')):
            bridge=_bridge_validated('a'*40,docs,verify_git=False)
        self.assertEqual(report['summary']['records'],bridge['summary']['raw'])
        self.assertEqual(report['summary']['review_required'],0)
        self.assertEqual(bridge['summary']['route_eligible'],0)
