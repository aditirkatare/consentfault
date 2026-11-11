"""Local design hash lock; never evidence of public registration or approval."""
import hashlib,json,datetime
from pathlib import Path
paths=[Path('docs/CONFIRMATORY_PROTOCOL_V2.md'),Path('experiments/confirmatory_v2_design.json'),*sorted(Path('consentfault').glob('*.py')),*sorted(Path('tests').glob('*.py'))]
out=Path('protocol_freeze/v2.json')
if out.exists(): raise FileExistsError('freeze is immutable; create a new version')
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({'status':'FROZEN_AWAITING_REVIEW_DO_NOT_RUN','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}},indent=2)+'\n')
print(out)
