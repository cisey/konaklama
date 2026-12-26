import sys,unittest,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from atlas_bridge import bridge
class BridgeTests(unittest.TestCase):
    def test_candidate_only_and_favorite_identity(self):
        rev='a'*40;doc=bridge(rev,verify_git=False);self.assertFalse(doc['publication_approved']);self.assertEqual(doc['format'],'konaklama-atlas-integration-candidates-v2')
        rows=[r for p in doc['parts'] for r in p['records']]
        excluded={r['id'] for f in (ROOT/'data/reviews').glob('*.json') for r in json.loads(f.read_text())['reviews']}
        excluded|={i for rows in json.loads((ROOT/'data/quality-index.json').read_text())['provinces'].values() for i,q in rows.items() if q.get('flags')}
        quality=json.loads((ROOT/'data/quality-index.json').read_text())['provinces']
        for f in (ROOT/'data/osm').glob('*.json'):
            excluded|={r['id'] for r in json.loads(f.read_text())['records'] if quality[f.stem].get(r['id'],{}).get('type',r['type'])=='yurt'}
        self.assertTrue(all(r['type']!='yurt' for r in rows))
        total=sum(p['raw_count'] for p in doc['parts'])
        self.assertEqual(doc['summary'],{'raw':total,'excluded':len(excluded),'candidates':total-len(excluded),'route_eligible':0})
        self.assertFalse(excluded&{r['source_id'] for r in rows});self.assertEqual(len({r['source_id'] for r in rows}),total-len(excluded))
        self.assertEqual(sum(bool(r['duplicate_reasons']) for r in rows),907)
        self.assertEqual(sum('school_pension_hint' in r['review_hints'] for r in rows),15)
        for r in rows:
            entry=quality[r['province_code']].get(r['source_id'],{})
            self.assertEqual(r['duplicate_reasons'],entry.get('duplicate_reasons',[]))
            self.assertEqual(r['review_hints'],entry.get('review_hints',[]))
            self.assertEqual(r['source_ref'],['konaklama',r['province'],rev,r['source_id']])
            self.assertIsNone(r['lat']);self.assertIsNone(r['lon']);self.assertFalse(r['route_eligible']);self.assertEqual(r['access_points'],[])
            self.assertEqual(r['source_license'],'ODbL-1.0');self.assertFalse(r['source_id'].startswith('demo:'))
        for p in doc['parts']:self.assertEqual(p['sha256'],hashlib.sha256((ROOT/p['path']).read_bytes()).hexdigest())
    def test_requires_pinned_revision(self):
        with self.assertRaises(ValueError):bridge('main')
if __name__=='__main__':unittest.main()
