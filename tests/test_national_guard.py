"""Targeted independent audit regressions, all offline."""
import copy,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate import validate
from published_baseline import check

class NationalGuard(unittest.TestCase):
    def test_unknown_fields_rejected(self):
        original=json.loads((ROOT/'data/osm/41.json').read_text())
        for target in ('document','record','source','district_assignment'):
            with self.subTest(target=target),tempfile.TemporaryDirectory() as td:
                d=copy.deepcopy(original)
                row=d['records'][0]
                obj={'document':d,'record':row,'source':row['source'],'district_assignment':row['district_assignment']}[target]
                obj['third_party_payload']='synthetic'
                path=Path(td)/'41.json';path.write_text(json.dumps(d))
                with self.assertRaises(AssertionError):validate(path,'osm','41',set())

    def test_approved_bytes_guard(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/'data/osm').mkdir(parents=True)
            source=root/'data/osm/41.json';source.write_text('{"records":[1,2]}')
            def git(*args):
                return subprocess.check_output(['git','-C',td,*args],stderr=subprocess.DEVNULL,text=True).strip()
            git('init');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid')
            git('add','.');git('commit','-m','baseline');base=git('rev-parse','HEAD')
            (root/'README.md').write_text('docs');git('add','.');git('commit','-m','docs')
            check(root,base)
            source.write_text('{"records":[1]}');git('add','.');git('commit','-m','accidental loss')
            with self.assertRaises(ValueError):check(root,base)
            with self.assertRaises(ValueError):check(root,'0'*40)
