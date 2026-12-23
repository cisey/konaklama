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
    def test_centimetre_rounding_is_reported_without_hard_gate(self):
        changed=copy.deepcopy(self.docs)
        r=changed['41']['records'][0];r['lat']+=0.0000001
        result=audit_documents(changed,self.docs)
        self.assertEqual(result['summary']['coordinate_rounding_only'],1)
        self.assertEqual(result['review_required'],[])
        self.assertEqual(result['provinces']['41']['coordinate_rounding_only'][0]['id'],r['id'])
    def test_district_confidence_change_is_not_ignored(self):
        changed=copy.deepcopy(self.docs)
        r=changed['41']['records'][0];r['lat']+=0.0000001;r['district_assignment']['conflict']=not r['district_assignment']['conflict']
        result=audit_documents(changed,self.docs)
        self.assertEqual(result['review_required'][0]['reason'],'identity_fields_changed')
        self.assertEqual(result['summary']['coordinate_rounding_only'],0)

    def test_cross_province_identity_requires_review(self):
        changed=copy.deepcopy(self.docs['41'])
        r=copy.deepcopy(self.docs['54']['records'][0]);changed['records'].append(r)
        annotate_duplicates(changed['records'])
        result=audit_documents({'41':changed},self.docs)
        self.assertIn(r['id'],result['provinces']['41']['added_ids'])
        self.assertIn('cross_province_identity',[x['reason'] for x in result['review_required']])
    def test_new_province_has_added_ids(self):
        result=audit_documents({'54':self.docs['54']},{'41':self.docs['41']})
        self.assertEqual(len(result['provinces']['54']['added_ids']),len(self.docs['54']['records']))
    def test_identity_field_change_requires_review(self):
        changed=copy.deepcopy(self.docs)
        changed['41']['records'][0]['lat']+=0.001
        result=audit_documents(changed,self.docs)
        self.assertEqual(result['review_required'][0]['reason'],'identity_fields_changed')

if __name__=='__main__':unittest.main()
