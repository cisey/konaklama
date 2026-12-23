"""Freeze approved national source bytes until reviewed refresh authorization exists.

An exact Git-tree comparison is intentionally stronger than just counting IDs.
The pinned snapshot is the audited nationwide release, not a movable branch.
No network access, no mutation, and a missing baseline fails closed.
"""
import subprocess
from pathlib import Path

BASELINE='156991b9b65dd6a7bf81bc38990000ce216f8d11'
PROTECTED=('data/osm','data/provinces.json','data/boundaries','data/regions.json','data/reviews')
ROOT=Path(__file__).resolve().parents[1]

def check(root=ROOT, baseline=BASELINE):
    p=subprocess.run(['git','diff','--name-only','--exit-code',baseline,'HEAD','--',*PROTECTED],
                     cwd=root,capture_output=True,text=True)
    if p.returncode:
        raise ValueError('Published snapshot is missing or changed; explicit reviewed refresh required.\n'+p.stdout+p.stderr)
    print('Approved national snapshot protected:',baseline)

if __name__=='__main__':
    check()
