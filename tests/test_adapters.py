import sys,unittest,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from adapters.osm import phone_value,website_value,address_value,convert,accommodation_type,hotel_stars,service_tags
from adapters.official import links
from boundaries import DistrictIndex,inside,source
P=json.loads((Path(__file__).resolve().parents[1]/'data/provinces.json').read_text())
class Adapters(unittest.TestCase):
    def test_contacts(self):
        self.assertEqual(phone_value('0262 555 12 34'),'+902625551234')
        for v in ('+90 262 555 12 34; +90 262 777 77 77','123','abc','+14025551234'):
            self.assertIsNone(phone_value(v))
        self.assertEqual(website_value('https://example.com/hotel'),'https://example.com/hotel')
        for v in ('javascript:alert(1)','https://user:pass@example.com','http://127.0.0.1','https://site.local','https://ex ample.com'):
            self.assertIsNone(website_value(v))
    def test_address(self):
        self.assertEqual(address_value({'addr:street':'Test Caddesi','addr:housenumber':'12'}),('Test Caddesi, 12',['addr:street','addr:housenumber']))
        self.assertEqual(address_value({'addr:postcode':'41000'}),(None,[]))
    def test_accommodation_type_and_stars(self):
        self.assertEqual(accommodation_type({'tourism':'hostel','name':'Erkek Öğrenci Yurdu'}),'yurt')
        self.assertEqual(accommodation_type({'tourism':'hostel','name':'KYK Nilüfer Hatun'}),'yurt')
        self.assertEqual(accommodation_type({'tourism':'hostel','name':'Yasin Pansiyon'}),'pansiyon')
        self.assertEqual(accommodation_type({'tourism':'guest_house','name':'Kocaeli Polis Evi'}),'polisevi')
        self.assertEqual(accommodation_type({'tourism':'hotel','name':'Kandıra Öğretmenevi'}),'ogretmenevi')
        self.assertEqual(accommodation_type({'tourism':'hotel','name':'Cevizdibi Butik Otel'}),'butik')
        self.assertEqual(accommodation_type({'tourism':'hotel','name':'Yurt Otel'}),'otel')
        self.assertEqual(hotel_stars({'tourism':'hotel','stars':'4'},'otel'),4)
        for value in ('4.5','6','0','4;5',None):
            self.assertIsNone(hotel_stars({'tourism':'hotel','stars':value},'otel'))
        self.assertIsNone(hotel_stars({'tourism':'hotel','stars':'5'},'yurt'))
    def test_service_tags_are_not_tariffs(self):
        self.assertEqual(service_tags({'breakfast':'yes','internet_access':'wlan','wheelchair':'limited','meal_plan':'full_board','breakfast:included':'yes'}),{'breakfast':'yes','internet_access':'wlan','wheelchair':'limited'})
        self.assertEqual(service_tags({'breakfast':'07:00-09:00','internet_access':'wifi;terminal','wheelchair':'maybe'}),{})
        self.assertEqual(service_tags({'breakfast':'no'}),{'breakfast':'no'})
    def test_geometry(self):
        ring=[(0,0),(10,0),(10,10),(0,10),(0,0)]
        hole=[(2,2),(4,2),(4,4),(2,4),(2,2)]
        self.assertTrue(inside((5,5),[[ring,hole]]))
        self.assertFalse(inside((3,3),[[ring,hole]]))
        self.assertFalse(inside((11,11),[[ring]]))
    def test_real_boundaries(self):
        i=DistrictIndex('41',P['41']['districts']);j=DistrictIndex('54',P['54']['districts'])
        self.assertEqual(i.match(40.765,29.94)[:2],('İzmit','polygon_match'))
        self.assertEqual(j.match(40.78,30.40)[:2],('Adapazarı','polygon_match'))
        self.assertEqual(i.match(0,0)[1],'outside_boundary')
        self.assertEqual(i.match(None,None)[1],'unknown')
    def test_public_source_only(self):
        i=DistrictIndex('41',P['41']['districts'])
        r=convert({'type':'node','id':123,'lat':40.765,'lon':29.94,'tags':{'name':'Test','tourism':'hotel','contact:phone':'0262 555 12 34','website':'https://example.com','addr:street':'Test','rating':'5','contact:mobile':'123'}},P['41'],i)
        self.assertEqual(r['field_sources']['phone'],['contact:phone'])
        self.assertNotIn('rating',r);self.assertNotIn('contact:mobile',r)
        self.assertEqual(r['civilian_access'],'unknown')
        self.assertEqual(r['source']['license'],'ODbL-1.0')
        self.assertTrue(all(x['reuse']=='link-only' for x in links('41')))
if __name__=='__main__':unittest.main()
