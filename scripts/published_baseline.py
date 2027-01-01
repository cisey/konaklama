"""CI publish gate: external admin approval chain, exact Git bytes at every link."""
import os,re,subprocess,json
from pathlib import Path

BASELINE='156991b9b65dd6a7bf81bc38990000ce216f8d11'
FIXED=('data/provinces.json','data/boundaries','data/regions.json','data/reviews')
PROTECTED=('data/osm',*FIXED)
ROOT=Path(__file__).resolve().parents[1]

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.STDOUT)
def unchanged(root,revision,paths,target='HEAD'):
    p=subprocess.run(['git','diff','--name-only','--exit-code',revision,target,'--',*paths],
                     cwd=root,capture_output=True,text=True)
    if p.returncode:raise ValueError('Published snapshot is missing or changed; explicit reviewed refresh required.\n'+p.stdout+p.stderr)

def approval_chain(baseline,approved,history):
    """History is the administrator's ordered comma-separated previous approvals.

    It excludes the immutable initial baseline and the current approved revision.
    Never infer successive approvals from arbitrary ancestors or release manifests.
    """
    if not approved or approved==baseline:
        if history:raise ValueError('approval history requires a current regional approval')
        return []
    chain=([*history.split(',')] if history else [])+[approved]
    if any(not re.fullmatch('[0-9a-f]{40}',rev) for rev in chain):
        raise ValueError('invalid approved commit or approval history')
    if baseline in chain or len(set(chain))!=len(chain):raise ValueError('duplicate or initial revision in approval history')
    return chain

def check(root=ROOT, baseline=BASELINE, approved=None, history=None):
    approved=approved if approved is not None else os.getenv('KONAKLAMA_APPROVED_DATA_REVISION','')
    history=history if history is not None else os.getenv('KONAKLAMA_APPROVED_DATA_HISTORY','')
    chain=approval_chain(baseline,approved,history)
    if not chain:
        unchanged(root,baseline,PROTECTED)
        # Empty retirement file is the only allowed pre-refresh state.
        f=root/'data/favorite-retirements.json'
        if f.exists() and json.loads(f.read_text())!={'schema_version':1,'records':{}}:raise ValueError('unapproved retirements')
        if (root/'data/refresh-release.json').exists():raise ValueError('unapproved release manifest')
        print('Approved national snapshot protected:',baseline);return
    from refresh_approval import RELEASE,RETIREMENTS,EMPTY,plan,canonical
    from validate import P
    git(root,'merge-base','--is-ancestor',chain[-1],'HEAD')
    unchanged(root,baseline,FIXED)
    unchanged(root,chain[-1],('data/osm',RELEASE,RETIREMENTS))
    previous=baseline
    old={c:git(root,'show',f'{previous}:data/osm/{c}.json') for c in P}
    retired=EMPTY
    for revision in chain:
        if git(root,'cat-file','-t',revision).strip()!=b'commit':raise ValueError('not a commit')
        git(root,'merge-base','--is-ancestor',previous,revision)
        unchanged(root,baseline,FIXED,target=revision)
        manifest=json.loads(git(root,'show',f'{revision}:{RELEASE}'))
        if manifest['base_revision']!=previous:
            raise ValueError('release base is not the preceding externally approved snapshot')
        new={c:git(root,'show',f'{revision}:data/osm/{c}.json') for c in P}
        actual,retirements,_=plan(manifest['region'],previous,old,new,retired,manifest['decisions'])
        if manifest!=actual or git(root,'show',f'{revision}:{RETIREMENTS}')!=canonical(retirements):raise ValueError('approval manifest mismatch')
        previous,old,retired=revision,new,retirements
    print('Explicitly approved regional snapshot chain protected:',chain[-1],f'({len(chain)} approvals)')

if __name__=='__main__':check()
