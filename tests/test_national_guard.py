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

    def test_externally_approved_chain_prevents_intermediate_loss(self):
        """Exercise actual approval plans and Git comparisons, not a mocked gate."""
        from adapters.osm import annotate_duplicates
        from refresh_approval import plan,canonical,EMPTY
        from regions import select_region
        from published_baseline import approval_chain
        # All 81 real province/source metadata objects, reduced to three records
        # apiece in the fixture. No source acquisition or production writes.
        docs={}
        for p in (ROOT/'data/osm').glob('*.json'):
            d=json.loads(p.read_bytes());d['records']=d['records'][:3];annotate_duplicates(d['records'])
            docs[p.stem]=canonical(d)
        def removed(docs,code):
            out=dict(docs);d=json.loads(out[code]);row=d['records'].pop();annotate_duplicates(d['records'])
            out[code]=canonical(d);return out,row['id']
        def refresh(docs,region,day):
            out=dict(docs);date=f'2027-01-{day:02d}T00:00:00Z'
            for c in select_region(region)['province_codes']:
                d=json.loads(out[c]);d['retrieved_at']=date;d['contact_source']['snapshot']=date;d['extraction_source']['snapshot']=date
                out[c]=canonical(d)
            return out
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/'data/osm').mkdir(parents=True)
            def git(*args):return subprocess.check_output(['git','-C',td,*args],stderr=subprocess.DEVNULL,text=True).strip()
            def commit(msg):
                git('add','.');git('commit','-m',msg);return git('rev-parse','HEAD')
            def write_docs(rows):
                for c,b in rows.items():(root/'data/osm'/f'{c}.json').write_bytes(b)
            def release(region,base,old,new,retirements,decisions):
                manifest,retired,_=plan(region,base,old,new,retirements,decisions)
                write_docs(new)
                (root/'data/refresh-release.json').write_bytes(canonical(manifest))
                (root/'data/favorite-retirements.json').write_bytes(canonical(retired))
                return commit('release'),retired
            git('init');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid')
            write_docs(docs);baseline=commit('initial approval')
            check(root,baseline,approved='',history='')
            bad,_=removed(docs,'01');write_docs(bad);bad_base=commit('unapproved intermediate deletion')
            with self.assertRaises(ValueError):check(root,baseline,approved='',history='')
            rogue=refresh(bad,'aegean',1)
            rogue_sha,_=release('aegean',bad_base,bad,rogue,EMPTY,{})
            with self.assertRaisesRegex(ValueError,'preceding externally approved snapshot'):
                check(root,baseline,approved=rogue_sha,history='')
            # A hash listed by the admin is still not a valid prior release
            # if it lacks the exact required manifest and retirement chain.
            with self.assertRaises(subprocess.CalledProcessError):
                check(root,baseline,approved=rogue_sha,history=bad_base)
            git('checkout','--detach',baseline)
            first=refresh(docs,'aegean',1)
            first,first_id=removed(first,'03')
            decisions={first_id:{'kind':'removed','reason':'synthetic approved retirement','replacement_id':None}}
            first_sha,retired=release('aegean',baseline,docs,first,EMPTY,decisions)
            self.assertIn(first_id,retired['records'])
            check(root,baseline,approved=first_sha,history='')
            second=refresh(first,'mediterranean',2)
            second_sha,retired2=release('mediterranean',first_sha,first,second,retired,{})
            self.assertEqual(retired2,retired)
            with self.assertRaisesRegex(ValueError,'preceding externally approved snapshot'):
                check(root,baseline,approved=second_sha,history='')
            check(root,baseline,approved=second_sha,history=first_sha)
            # External history cannot be silently duplicated, or used with
            # an unset current approved data revision.
            with self.assertRaises(ValueError):approval_chain(baseline,second_sha,f'{first_sha},{first_sha}')
            with self.assertRaises(ValueError):approval_chain(baseline,'',first_sha)
            with self.assertRaises(ValueError):approval_chain(baseline,second_sha,f'{first_sha},')
            # Recompute each prior release, including exact cumulative retirements.
            # An altered historical tombstone must fail even if the later one matches.
            git('checkout','--detach',first_sha)
            (root/'data/favorite-retirements.json').write_bytes(canonical(EMPTY))
            invalid_first=commit('tampered historical tombstone')
            invalid_second,_=release('mediterranean',invalid_first,first,second,retired,{})
            with self.assertRaisesRegex(ValueError,'approval manifest mismatch'):
                check(root,baseline,approved=invalid_second,history=invalid_first)

    def test_historical_data_acquisition_is_disabled(self):
        from unittest.mock import patch
        from import_osm import main
        with patch('import_osm._historical_import') as obsolete:
            with self.assertRaisesRegex(SystemExit,'retired'):main()
            obsolete.assert_not_called()
        workflows=ROOT/'.github/workflows'
        for name in ('national-rollout','aegean-group-01','marmara-group-01','marmara-group-02'):
            text=(workflows/f'{name}.yml').read_text()
            self.assertNotIn('  push:',text)
            self.assertNotIn('if: github.event.head_commit.message',text)
            self.assertIn('if: ${{ false }}',text)
        pilot=(workflows/'pilot.yml').read_text()
        self.assertIn('options: [qa, discovery]',pilot)
        self.assertIn('osm-candidates:\n    if: ${{ false }}',pilot)
