"""CI publish gate: exact approved Git bytes; external admin variable opts in."""
import os,re,subprocess,json
from pathlib import Path

BASELINE='156991b9b65dd6a7bf81bc38990000ce216f8d11'
FIXED=('data/provinces.json','data/boundaries','data/regions.json','data/reviews')
PROTECTED=('data/osm',*FIXED)
ROOT=Path(__file__).resolve().parents[1]

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],stderr=subprocess.STDOUT)
def unchanged(root,revision,paths):
    p=subprocess.run(['git','diff','--name-only','--exit-code',revision,'HEAD','--',*paths],
                     cwd=root,capture_output=True,text=True)
    if p.returncode:raise ValueError('Published snapshot is missing or changed; explicit reviewed refresh required.\n'+p.stdout+p.stderr)
def check(root=ROOT, baseline=BASELINE, approved=None):
    approved=approved if approved is not None else os.getenv('KONAKLAMA_APPROVED_DATA_REVISION','')
    if not approved or approved==baseline:
        unchanged(root,baseline,PROTECTED)
        # Empty retirement file is the only allowed pre-refresh state.
        f=root/'data/favorite-retirements.json'
        if f.exists() and json.loads(f.read_text())!={'schema_version':1,'records':{}}:raise ValueError('unapproved retirements')
        if (root/'data/refresh-release.json').exists():raise ValueError('unapproved release manifest')
        print('Approved national snapshot protected:',baseline);return
    if not re.fullmatch('[0-9a-f]{40}',approved):raise ValueError('invalid approved commit')
    from refresh_approval import RELEASE,RETIREMENTS,EMPTY,plan,canonical
    from validate import P
    if git(root,'cat-file','-t',approved).strip()!=b'commit':raise ValueError('not a commit')
    git(root,'merge-base','--is-ancestor',approved,'HEAD')
    git(root,'merge-base','--is-ancestor',baseline,approved)
    unchanged(root,baseline,FIXED)
    unchanged(root,approved,('data/osm',RELEASE,RETIREMENTS))
    manifest=json.loads(git(root,'show',f'{approved}:{RELEASE}'))
    base=manifest['base_revision']
    if not re.fullmatch('[0-9a-f]{40}',base) or base==approved:raise ValueError('invalid prior release')
    git(root,'merge-base','--is-ancestor',baseline,base)
    git(root,'merge-base','--is-ancestor',base,approved)
    old={c:git(root,'show',f'{base}:data/osm/{c}.json') for c in P}
    new={c:git(root,'show',f'{approved}:data/osm/{c}.json') for c in P}
    try:retired=json.loads(git(root,'show',f'{base}:{RETIREMENTS}'))
    except subprocess.CalledProcessError:retired=EMPTY
    actual,retirements,_=plan(manifest['region'],base,old,new,retired,manifest['decisions'])
    if manifest!=actual or git(root,'show',f'{approved}:{RETIREMENTS}')!=canonical(retirements):raise ValueError('approval manifest mismatch')
    print('Explicitly approved regional snapshot protected:',approved)

if __name__=='__main__':check()
