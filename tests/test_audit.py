import copy,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from audit import audit_documents,review_markdown,load_documents
from validate import validate
from candidate_paths import outside_data,candidate_directory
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
    def test_lost_field_blocks_but_new_field_is_visible(self):
        changed=copy.deepcopy(self.docs)
        old=next(r for r in changed['41']['records'] if r['phone'])
        old['phone']=None
        new=next(r for r in changed['41']['records'] if r['website'] is None)
        new['website']='https://example.org/'
        report=audit_documents(changed,self.docs)
        self.assertIn('source_field_loss',[x['reason'] for x in report['review_required']])
        self.assertEqual(report['summary']['source_field_changes'],2)
        self.assertIn({'id':new['id'],'field':'website','change':'added'},report['provinces']['41']['field_changes'])
    def test_service_loss_and_unknown(self):
        changed=copy.deepcopy(self.docs);r=changed['41']['records'][0];r['osm_services']={**r.get('osm_services',{}),'breakfast':'yes'}
        report=audit_documents(changed,self.docs)
        self.assertEqual(report['provinces']['41']['service_tag_counts']['breakfast'],{'yes':1})
        self.assertEqual(report['summary']['source_field_changes'],1)
        reversed_report=audit_documents(self.docs,changed)
        self.assertIn('source_field_loss',[x['reason'] for x in reversed_report['review_required']])
    def test_snapshot_regression(self):
        changed=copy.deepcopy(self.docs)
        changed['41']['contact_source']['snapshot']='2025-01-01T00:00:00Z'
        report=audit_documents(changed,self.docs)
        self.assertIn('source_snapshot_regressed',[x['reason'] for x in report['review_required']])
    def test_mixed_regional_snapshots(self):
        changed=copy.deepcopy(self.docs)
        for code,d in changed.items():
            d['extraction_source']={**d['contact_source'],'pbf_md5':code*16}
        self.assertIn('inconsistent_regional_snapshot',[x['reason'] for x in audit_documents(changed,self.docs)['review_required']])
    def test_markdown_binds_hash_and_warns(self):
        report=audit_documents(self.docs,self.docs);report['candidate_sha256']={'41':'abc'}
        page=review_markdown(report)
        self.assertIn('otomatik yayın izni değildir',page.lower())
        self.assertIn('`abc`',page);self.assertIn(f"| 41 | {len(self.docs['41']['records'])} |",page)
    def test_invalid_provenance_and_unverified_claims_rejected(self):
        mutations=[
            lambda d:d['contact_source'].update(license='unknown'),
            lambda d:d['contact_source'].update(url='https://example.org/marmara.osm.pbf'),
            lambda d:d['contact_source'].update(snapshot='2026-12-23'),
            lambda d:d['records'][0]['field_sources'].update(phone=['google:phone']),
            lambda d:d['records'][0].update(civilian_access='public'),
            lambda d:d['records'][0].update(location_status='verified'),
        ]
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'41.json'
            for mutate in mutations:
                d=copy.deepcopy(self.docs['41']);mutate(d);path.write_text(json.dumps(d))
                with self.assertRaises(AssertionError):validate(path,'osm','41',set())
    def test_baseline_missing_published_province_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td);(path/'41.json').write_text(json.dumps(self.docs['41']))
            with self.assertRaises(FileNotFoundError):load_documents(path)
    def test_production_data_paths_are_blocked(self):
        with self.assertRaises(ValueError):outside_data(ROOT/'data/osm/41.json')
        with self.assertRaises(ValueError):candidate_directory(ROOT)
        with tempfile.TemporaryDirectory() as td:
            alias=Path(td)/'production';alias.symlink_to(ROOT/'data',target_is_directory=True)
            with self.assertRaises(ValueError):candidate_directory(alias/'osm')
            target=Path(td)/'41.json';target.symlink_to(ROOT/'data/osm/41.json')
            with self.assertRaises(ValueError):outside_data(target)
    def test_identity_field_change_requires_review(self):
        changed=copy.deepcopy(self.docs)
        changed['41']['records'][0]['lat']+=0.001
        result=audit_documents(changed,self.docs)
        self.assertEqual(result['review_required'][0]['reason'],'identity_fields_changed')

if __name__=='__main__':unittest.main()
