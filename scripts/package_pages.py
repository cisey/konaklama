"""Package an exact Git revision with an explicit public allowlist; no repo internals."""
import argparse,hashlib,json,subprocess
from pathlib import Path

FILES={'index.html','resmi-konaklama.html','app.js','official.js','release.js','style.css','.nojekyll',
       'data/provinces.json','data/official-links.json','data/quality-index.json','data/favorite-retirements.json',
       'data/osm/LICENSE.txt','data/boundaries/LICENSE.txt','lr-entry.js','lr-atlas.html','lr-runtime.js','lr-unlock.js','lr-private.bin','lr-manifest.webmanifest','lr-atlas-icon.svg'}
PREFIXES=('vendor/leaflet/','lr-vendor/')
def allowed(path):
    import re
    return path in FILES or any(path.startswith(x) for x in PREFIXES) or bool(re.fullmatch(r'data/(osm|demo|reviews)/[0-9]{2}\.json',path))
def package(revision,output):
    import re
    if not re.fullmatch('[0-9a-f]{40}',revision):raise ValueError('immutable revision required')
    output=Path(output)
    if output.exists():raise ValueError('new output directory required')
    paths=subprocess.check_output(['git','ls-tree','-r','--name-only','-z',revision]).decode().strip('\0').split('\0')
    chosen={p for p in paths if allowed(p)}
    if not FILES<=chosen:raise ValueError('missing required public files: '+str(FILES-chosen))
    output.mkdir(parents=True)
    hashes={}
    for p in sorted(chosen):
        content=subprocess.check_output(['git','show',f'{revision}:{p}'])
        target=output/p;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(content)
        hashes[p]=hashlib.sha256(content).hexdigest()
    (output/'release.json').write_text(json.dumps({'git_revision':revision,'sha256':hashes},sort_keys=True,separators=(',',':'))+'\n')
    print('Public files:',len(hashes),'revision:',revision)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('revision');p.add_argument('output',type=Path);a=p.parse_args();package(a.revision,a.output)
