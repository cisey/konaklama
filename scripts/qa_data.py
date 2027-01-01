"""One full production geometry validation, reused for quality and bridge artifacts."""
import hashlib,json,os,time
from pathlib import Path
from validate import ROOT,validate_production
from audit import audit_documents,review_markdown
from editorial import verify
from atlas_bridge import _bridge_validated,git
from candidate_paths import candidate_directory

def run(revision,output):
    output=candidate_directory(output)
    started=time.perf_counter()
    docs=validate_production()
    validation_seconds=time.perf_counter()-started
    report=audit_documents(docs)
    verify(docs,report)
    report['candidate_sha256']={c:hashlib.sha256((ROOT/'data/osm'/f'{c}.json').read_bytes()).hexdigest() for c in docs}
    output.mkdir(parents=True,exist_ok=True)
    (output/'quality-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    (output/'quality-review.md').write_text(review_markdown(report))
    if report['review_required']:raise SystemExit(2)
    bridge=_bridge_validated(revision,docs)
    # Bridge checks exact Git source bytes; report must be bound to the same inputs.
    if report['candidate_sha256']!={p['province_code']:p['sha256'] for p in bridge['parts']}:
        raise ValueError('quality/bridge source hash mismatch')
    (output/'atlas-integration-candidates.json').write_text(json.dumps(bridge,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'audit':report['summary'],'bridge':bridge['summary'],'validation_seconds':round(validation_seconds,3),
                      'total_seconds':round(time.perf_counter()-started,3),'geometry_validation_passes':1},ensure_ascii=False))

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--output',type=Path,default=ROOT/'candidates/qa')
    a.add_argument('--revision',default=os.environ.get('GITHUB_SHA',''));args=a.parse_args()
    run(args.revision or git('rev-parse','HEAD').decode().strip(),args.output)
