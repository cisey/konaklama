"""K01-K05/K07 regressions. Fixture reductions are in-memory only."""
import copy,json,sys,unittest
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from adapters.osm import convert,annotate_duplicates
from audit import audit_documents
from editorial_rules import classify,editorial_state,normal_candidate,review_hints
from refresh_approval import plan,canonical,EMPTY
from regions import select_region
from validate import P
from boundaries import DistrictIndex

class AuditFollowup(unittest.TestCase):
    def test_name_hints_not_type_or_visibility(self):
        for name,hint in [('Örnek Anadolu Lisesi Pansiyonu','school_pension_hint'),
                          ('Örnek YİBO Pansiyonu','school_pension_hint'),
                          ('Örnek Apartotel','apart_spelling_hint'),
                          ('Örnek Aparthotel','apart_spelling_hint'),
                          ('Örnek Öğretmenler Evi','teacher_spelling_hint')]:
            r=dict(name=name,type='otel',osm_tourism='hotel')
            self.assertEqual(review_hints(r),[hint])
            self.assertEqual(classify(r),(None,[]))
            self.assertEqual(editorial_state(r)['visibility'],'normal')
        for name in ['Deniz Pansiyonu','Okul Sokak Oteli','Öğretmenler Parkı Otel','Apart Otel']:
            self.assertEqual(review_hints(dict(name=name,type='otel',osm_tourism='hotel')),[])
        q=json.loads((ROOT/'data/quality-index.json').read_bytes())
        counts=Counter()
        for f in (ROOT/'data/osm').glob('*.json'):
            for r in json.loads(f.read_bytes())['records']:
                for h in review_hints(r):
                    self.assertIn(h,q['provinces'][f.stem][r['id']]['review_hints'])
                    counts[h,editorial_state(r)['visibility']]+=1
        self.assertEqual(counts['school_pension_hint','normal'],15)
        self.assertEqual(counts['apart_spelling_hint','normal'],3)
        self.assertEqual(counts['teacher_spelling_hint','normal'],1)

    def test_declared_district_precision(self):
        p=P['39'];idx=DistrictIndex('39',p['districts'])
        src=next(r for r in json.loads((ROOT/'data/osm/39.json').read_bytes())['records'] if r['district']=='Vize')
        tags=dict(name='Sentetik Otel',tourism='hotel')
        def fixture(extra):
            return convert(dict(type='node',id=123,lat=src['lat'],lon=src['lon'],tags={**tags,**extra}),p,idx)['district_assignment']
        ambiguous=fixture({'addr:city':'Kırklareli'})
        self.assertIsNone(ambiguous['osm_declared_district']);self.assertIsNone(ambiguous['osm_declared_source']);self.assertFalse(ambiguous['conflict'])
        explicit=fixture({'addr:city':'Kırklareli','addr:district':'Vize'})
        self.assertEqual(explicit['osm_declared_district'],'Vize');self.assertEqual(explicit['osm_declared_source'],'addr:district');self.assertFalse(explicit['conflict'])
        central=fixture({'addr:district':'Kırklareli'})
        self.assertEqual(central['osm_declared_district'],'Merkez');self.assertTrue(central['conflict'])
        city=fixture({'addr:city':'Vize'})
        self.assertEqual(city['osm_declared_district'],'Vize');self.assertEqual(city['osm_declared_source'],'addr:city')

    @classmethod
    def setUpClass(cls):
        cls.old={}
        for f in (ROOT/'data/osm').glob('*.json'):
            d=json.loads(f.read_bytes())
            rows=d['records']
            if f.stem=='09':
                motel=next(r for r in rows if r['type']=='motel' and normal_candidate(r))
                apart=next(r for r in rows if r['type']=='apart' and r['osm_tourism']=='hotel')
                cls.motel=motel['id'];cls.apart=apart['id'];d['records']=[motel,apart]
            elif f.stem=='03':
                allowed=[r for r in rows if normal_candidate(r)]
                dorm=next(r for r in rows if editorial_state(r)['visibility']=='excluded_dorm')
                cls.removed,cls.valid,cls.hidden=[r['id'] for r in (allowed[0],allowed[1],dorm)]
                d['records']=[allowed[0],allowed[1],dorm]
            else:d['records']=rows[:3]
            annotate_duplicates(d['records']);cls.old[f.stem]=canonical(d)
    @staticmethod
    def refresh(old,day):
        out=dict(old);future=f'2027-01-{day:02d}T00:00:00Z'
        for c in select_region('aegean')['province_codes']:
            d=json.loads(out[c])
            d['retrieved_at']=future
            d['contact_source']['snapshot']=future
            d['extraction_source']['snapshot']=future
            out[c]=canonical(d)
        return out
    @staticmethod
    def modify(docs,code,ident,fn):
        docs=dict(docs);d=json.loads(docs[code]);r=next(r for r in d['records'] if r['id']==ident);fn(r)
        annotate_duplicates(d['records']);docs[code]=canonical(d);return docs
    @staticmethod
    def decision(id,kind='changed',target=None):
        return {id:{'kind':kind,'reason':'synthetic exact ID review','replacement_id':target}}
    def test_both_visibility_directions_require_exact_review(self):
        new=self.modify(self.refresh(self.old,1),'09',self.motel,lambda r:r.update(osm_student_evidence={'building':'dormitory'}))
        with self.assertRaisesRegex(ValueError,'exact per-ID'):plan('aegean','a'*40,self.old,new,EMPTY,{})
        _,_,report=plan('aegean','a'*40,self.old,new,EMPTY,self.decision(self.motel))
        item=report['provinces']['09']['editorial_changes'][0]
        self.assertEqual(item['before']['visibility'],'normal')
        self.assertEqual(item['after']['visibility'],'excluded_dorm')
        self.assertEqual(item['after']['osm_student_evidence'],{'building':'dormitory'})
        restored=self.modify(self.refresh(new,2),'09',self.motel,lambda r:r.pop('osm_student_evidence'))
        with self.assertRaisesRegex(ValueError,'exact per-ID'):plan('aegean','b'*40,new,restored,EMPTY,{})
        _,_,report=plan('aegean','b'*40,new,restored,EMPTY,self.decision(self.motel))
        self.assertEqual(report['provinces']['09']['editorial_changes'][0]['after']['visibility'],'normal')
    def test_source_tourism_change_requires_review_even_same_type(self):
        new=self.modify(self.refresh(self.old,1),'09',self.apart,lambda r:r.update(osm_tourism='apartment'))
        with self.assertRaisesRegex(ValueError,'exact per-ID'):plan('aegean','a'*40,self.old,new,EMPTY,{})
        _,_,report=plan('aegean','a'*40,self.old,new,EMPTY,self.decision(self.apart))
        item=report['provinces']['09']['editorial_changes'][0]
        self.assertEqual(item['before']['type'],item['after']['type'])
        self.assertNotEqual(item['before']['osm_tourism'],item['after']['osm_tourism'])
    def test_hidden_alias_and_later_invisibility_refused(self):
        new=self.refresh(self.old,1)
        d=json.loads(new['03']);d['records']=[r for r in d['records'] if r['id']!=self.removed];annotate_duplicates(d['records']);new['03']=canonical(d)
        with self.assertRaisesRegex(ValueError,'replacement must'):plan('aegean','a'*40,self.old,new,EMPTY,self.decision(self.removed,'removed',self.hidden))
        _,retired,_=plan('aegean','a'*40,self.old,new,EMPTY,self.decision(self.removed,'removed',self.valid))
        self.assertEqual(retired['records'][self.removed]['replacement_id'],self.valid)
        updated=self.modify(self.refresh(new,2),'03',self.valid,lambda r:r.update(name='Örnek Otel Girişi'))
        with self.assertRaisesRegex(ValueError,'retirement target disappeared or is not a normal candidate'):
            plan('aegean','b'*40,new,updated,retired,self.decision(self.valid))
        # A null retirement is still legal and preserves the old favorite key.
        _,retired,_=plan('aegean','a'*40,self.old,new,EMPTY,self.decision(self.removed,'removed',None))
        self.assertIn(self.removed,retired['records'])
        self.assertIsNone(retired['records'][self.removed]['replacement_id'])
