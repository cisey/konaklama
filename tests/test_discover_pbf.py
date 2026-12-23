import json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from discover_pbf import read_geometry,assign_province,province_indexes,discover
from regions import select_region

class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.xml=self.root/'fixture.osm'
        # Synthetic fixture; two pilot points, out-of-scope point and incomplete way.
        self.xml.write_text('''<osm version="0.6">
        <node id="900000001" lat="40.765" lon="29.94"><tag k="tourism" v="hotel"/><tag k="name" v="TEST Kocaeli"/><tag k="stars" v="4"/><tag k="rating" v="5"/></node>
        <node id="900000002" lat="40.78" lon="30.40"/>
        <node id="900000003" lat="40.7802" lon="30.4002"/>
        <node id="900000004" lat="41.02" lon="28.97"><tag k="tourism" v="hotel"/><tag k="name" v="TEST Outside"/></node>
        <way id="900000005"><nd ref="900000002"/><nd ref="900000003"/><tag k="tourism" v="guest_house"/><tag k="name" v="TEST Sakarya"/></way>
        <way id="900000006"><nd ref="900000002"/><nd ref="999999999"/><tag k="tourism" v="hotel"/><tag k="name" v="TEST Missing"/></way>
        <relation id="900000007"><member type="way" ref="900000005" role="outer"/><tag k="tourism" v="hotel"/><tag k="name" v="TEST Relation"/></relation>
        <relation id="900000008"><member type="relation" ref="900000008" role="outer"/><tag k="tourism" v="hotel"/><tag k="name" v="TEST Cycle"/></relation>
        </osm>''')
        self.state=self.root/'state.txt';self.state.write_text('timestamp=2026-12-23T03:02:50Z\n')
    def tearDown(self):self.tmp.cleanup()
    def test_complete_geometry_only(self):
        values={key:pos for key,t,pos in read_geometry(self.xml)}
        self.assertEqual(values['node',900000001],(40.765,29.94))
        self.assertEqual(values['way',900000005],(40.7801,30.4001))
        self.assertEqual(values['relation',900000007],(40.7801,30.4001))
        self.assertIsNone(values['way',900000006])
        self.assertIsNone(values['relation',900000008])
    def test_no_guessed_province(self):
        ix=province_indexes(select_region('marmara',['41','54']))
        self.assertEqual(assign_province((40.765,29.94),ix)[0],'41')
        self.assertEqual(assign_province((40.78,30.4),ix)[0],'54')
        self.assertEqual(assign_province((41.02,28.97),ix),(None,'outside_pilots'))
        self.assertEqual(assign_province(None,ix),(None,'missing_geometry'))
    def test_candidate_only_output(self):
        out=self.root/'candidate';discover(self.xml,self.state,'a'*32,out,select_region('marmara',['41','54']))
        a=json.loads((out/'41.json').read_text());b=json.loads((out/'54.json').read_text())
        self.assertEqual(len(a['records']),1);self.assertEqual(len(b['records']),2)
        self.assertEqual(a['records'][0]['hotel_stars'],4);self.assertNotIn('rating',a['records'][0])
        self.assertEqual(a['extraction_source']['pbf_md5'],'a'*32)
        self.assertNotIn('TEST Outside',(out/'extraction-summary.json').read_text())
        self.assertEqual({p.name for p in out.iterdir()},{'41.json','54.json','extraction-summary.json'})
    def test_region_gate(self):
        self.assertEqual(select_region('marmara',['41','54'])['province_codes'],['41','54'])
        for region,codes in [('unknown',['41']),('marmara',['99']),('marmara',['41','41']),('marmara',[])]:
            with self.assertRaises(ValueError):select_region(region,codes)
    def test_single_province_matches_batch(self):
        both=self.root/'both';discover(self.xml,self.state,'a'*32,both,select_region('marmara',['41','54']))
        for code in ('41','54'):
            one=self.root/code;discover(self.xml,self.state,'a'*32,one,select_region('marmara',[code]))
            self.assertEqual((both/f'{code}.json').read_text(),(one/f'{code}.json').read_text())
            self.assertEqual({p.name for p in one.iterdir()},{f'{code}.json','extraction-summary.json'})
            with self.assertRaises(ValueError):discover(self.xml,self.state,'a'*32,both,select_region('marmara',[code]))
    def test_production_protected(self):
        with self.assertRaises(ValueError):discover(self.xml,self.state,'a'*32,ROOT/'data/osm')

if __name__=='__main__':unittest.main()
