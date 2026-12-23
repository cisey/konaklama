"""Scope regression: synthetic names only, no military facility lookup."""
import sys,tempfile,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from adapters.osm import military_excluded,convert
from discover_pbf import read_geometry

class ScopeExclusion(unittest.TestCase):
    def test_explicit_markers_and_civilian_names(self):
        for tags in ({'name':'Örnek Orduevi'},{'name':'Örnek Askerî Misafirhanesi'},
                     {'name':'Örnek Otel','military':'barracks'},
                     {'name':'Örnek Otel','landuse':'military'},{'name':'Örnek Otel','access':'military'},
                     {'name':'Örnek Tesis','operator':'Türk Silahlı Kuvvetleri'}):
            self.assertTrue(military_excluded(tags))
        for tags in ({'name':'Ordu Otel'},{'name':'Öğretmenevi'},{'name':'Örnek Otel','military':'no'},
                     {'name':'Örnek Otel','addr:street':'Garnizon Caddesi'}):
            self.assertFalse(military_excluded(tags))
    def test_excluded_before_conversion(self):
        with self.assertRaisesRegex(ValueError,'outside civilian'):
            convert({'tags':{'name':'Örnek Orduevi','tourism':'hotel'}},None,None)
    def test_extraction_excludes_details(self):
        xml='<osm><node id="1" lat="40" lon="30"><tag k="tourism" v="hotel"/><tag k="name" v="Örnek Orduevi"/></node><node id="2" lat="40" lon="30"><tag k="tourism" v="hotel"/><tag k="name" v="Ordu Otel"/></node></osm>'
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'source.osm';p.write_text(xml)
            counts=Counter();rows=list(read_geometry(p,counts))
            self.assertEqual(counts['scope_excluded'],1)
            self.assertEqual([key for key,_,_ in rows],[('node',2)])
            p.write_text(xml.replace('Ordu Otel','Örnek Polis Evi'))
            counts=Counter();self.assertEqual(list(read_geometry(p,counts,exclude_police=True)),[])
            self.assertEqual(counts['scope_excluded'],2)
