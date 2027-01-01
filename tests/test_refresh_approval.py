import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
from refresh_approval import plan,EMPTY
from regions import select_region
from package_pages import allowed
from adapters.osm import annotate_duplicates

class RefreshApproval(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old={p.stem:p.read_bytes() for p in (ROOT/'data/osm').glob('*.json')}
        cls.codes=select_region('aegean')['province_codes']
        cls.new=dict(cls.old)
        for c in cls.codes:
            d=json.loads(cls.new[c])
            future='2027-01-01T00:00:00Z'
            d['retrieved_at']=future
            d['contact_source']['snapshot']=future
            d['extraction_source']['snapshot']=future
            cls.new[c]=json.dumps(d).encode()
    def test_non_destructive_and_scope(self):
        m,r,a=plan('aegean','a'*40,self.old,self.new,EMPTY,{})
        self.assertEqual(r,EMPTY);self.assertEqual(a['summary']['removed_ids'],0)
        with self.assertRaises(ValueError):plan('aegean','a'*40,self.old,self.old,EMPTY,{})
        partial=dict(self.new);partial[self.codes[0]]=self.old[self.codes[0]]
        with self.assertRaises(ValueError):plan('aegean','a'*40,self.old,partial,EMPTY,{})
        wrong=dict(self.new);wrong['41']+=b' '
        with self.assertRaises(ValueError):plan('aegean','a'*40,self.old,wrong,EMPTY,{})
    def test_reviewed_retirement(self):
        new=dict(self.new);c=self.codes[0];d=json.loads(new[c]);row=d['records'].pop(0)
        annotate_duplicates(d['records']);new[c]=json.dumps(d).encode()
        i=row['id']
        with self.assertRaises(ValueError):plan('aegean','a'*40,self.old,new,EMPTY,{})
        decision={i:{'kind':'removed','reason':'synthetic review fixture','replacement_id':None}}
        m,r,a=plan('aegean','a'*40,self.old,new,EMPTY,decision)
        self.assertEqual(r['records'][i],{'province_code':c,'replacement_id':None})
        decision[i]['replacement_id']='osm:node:999999999999999'
        with self.assertRaises(ValueError):plan('aegean','a'*40,self.old,new,EMPTY,decision)
    def test_pages_allowlist(self):
        for x in ['index.html','vendor/leaflet/leaflet.js','data/osm/41.json','data/favorite-retirements.json']:self.assertTrue(allowed(x))
        for x in ['.git/config','docs/STATUS.md','scripts/audit.py','candidates/private.json','data/refresh-release.json','tests/ui.cjs','data/boundaries/41.topo.json']:self.assertFalse(allowed(x))
    def test_package_exact_commit(self):
        import subprocess,tempfile,os,hashlib
        from package_pages import package,FILES
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/'repo';root.mkdir()
            def git(*args):return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.DEVNULL,text=True).strip()
            git('init');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid')
            for path in [*FILES,'scripts/private.py']:
                target=root/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(path)
            git('add','.');git('commit','-m','fixture');rev=git('rev-parse','HEAD')
            (root/'index.html').write_text('uncommitted!')
            cwd=Path.cwd()
            try:
                os.chdir(root);out=Path(td)/'site';package(rev,out)
            finally:os.chdir(cwd)
            self.assertEqual((out/'index.html').read_text(),'index.html')
            self.assertFalse((out/'scripts/private.py').exists())
            meta=json.loads((out/'release.json').read_text())
            self.assertEqual(meta['git_revision'],rev)
            self.assertEqual(meta['sha256']['index.html'],hashlib.sha256(b'index.html').hexdigest())
