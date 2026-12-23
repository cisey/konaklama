import sys,unittest,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from editorial import classify
class EditorialTests(unittest.TestCase):
    def test_name_evidence(self):
        def row(name,kind='hostel',raw='hostel'):
            return dict(name=name,type=kind,osm_tourism=raw)
        for name in ['Özel Erkek Öğrenci Apartman Yurdu','Talebe Yurdu','Kız Yurdu','Öğrenci Pansiyonu']:
            self.assertEqual(classify(row(name))[0],'yurt')
        self.assertEqual(classify(row('Örnek Öğrenci Yurdu','motel','motel'))[0],'yurt')
        self.assertEqual(classify(row('Örnek Kız Yurdu Güvenlik Girişi'))[1],['subpoi_hint'])
        self.assertEqual(classify(row('Örnek Otel (Yıkıldı)','otel','hotel'))[1],['closure_hint'])
        self.assertEqual(classify(row('1 tent','kamp','camp_site'))[1],['camp_point_hint'])
        self.assertEqual(classify(row('Örnek Camping & Otopark','kamp','camp_site'))[1],[])
        self.assertEqual(classify(row('Örnek Otel','otel','hotel')),(None,[]))
    def test_current_index(self):
        d=json.loads((ROOT/'data/quality-index.json').read_text())
        rows=[q for items in d['provinces'].values() for q in items.values()]
        self.assertEqual(sum(bool(q.get('duplicate_reasons')) for q in rows),d['counts']['duplicate_ids'])
        self.assertEqual(sum(bool(q.get('flags')) for q in rows),d['counts']['review_candidates'])
