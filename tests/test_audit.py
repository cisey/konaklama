import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from audit import audit_documents
from adapters.osm import annotate_duplicates

class QualityReport(unittest.TestCase):
    def setUp(self):
        self.docs={c:json.loads((ROOT/'data/osm'/f'{c}.json').read_text()) for c in ('41','54')}
    def test_pilot_report(self):
        result=audit_documents(self.docs)
        records=[r for d in self.docs.values() for r in d['records']]
        self.assertEqual(result['summary']['records'],len(records))
        self.assertEqual(result['summary']['district_review'],sum(r['district_assignment']['status']!='polygon_match' or r['district_assignment']['conflict'] for r in records))
        self.assertEqual(sum(p['missing']['hotel_stars'] for p in result['provinces'].values()),sum(r.get('hotel_stars') is None for r in records))
        self.assertEqual(result['review_required'],[])
    def test_lost_id_requires_review(self):
        changed=copy.deepcopy(self.docs)
        r=changed['41']['records'].pop()
        annotate_duplicates(changed['41']['records'])
        result=audit_documents(changed,self.docs)
        self.assertIn(r['id'],result['provinces']['41']['removed_ids'])
        self.assertEqual(result['review_required'][0]['reason'],'removed_ids')
    def test_unmarked_duplicate_rejected(self):
        records=self.docs['41']['records']
        duplicate=copy.deepcopy(records[0]);duplicate['id']='osm:node:999999999999999'
        records.append(duplicate);annotate_duplicates(records)
        duplicate['duplicate_review']=False
        with self.assertRaises(ValueError):audit_documents(self.docs)
    def test_identity_field_change_requires_review(self):
        changed=copy.deepcopy(self.docs)
        changed['41']['records'][0]['lat']+=0.001
        result=audit_documents(changed,self.docs)
        self.assertEqual(result['review_required'][0]['reason'],'identity_fields_changed')

if __name__=='__main__':unittest.main()
