import argparse, json, re, shutil
from pathlib import Path
from datetime import datetime
p = argparse.ArgumentParser()
for key in ('platform','problem_id','submission_id','title','accepted_at','language','source'):
    p.add_argument('--'+key.replace('_','-'), required=True)
p.add_argument('--difficulty', default='Unknown')
p.add_argument('--topics', nargs='*', default=[])
a = vars(p.parse_args())
for key in ('platform','problem_id','submission_id'):
    if not re.fullmatch(r'[A-Za-z0-9_-]+', a[key]):
        p.error('Unsafe identifier: '+key)
if datetime.fromisoformat(a['accepted_at'].replace('Z','+00:00')).tzinfo is None:
    p.error('Timestamp must include timezone')
src = Path(a.pop('source'))
if not src.is_file() or not src.read_text(encoding='utf-8').strip():
    p.error('Missing or empty source')
base = Path('solutions') / a['platform'] / a['problem_id']
base.mkdir(parents=True, exist_ok=True)
dst = base / (a['submission_id'] + src.suffix)
if src.resolve() != dst.resolve():
    shutil.copyfile(src, dst)
a['code_path'] = dst.as_posix()
record = Path('records') / a['platform'] / a['problem_id'] / (a['submission_id']+'.json')
record.parent.mkdir(parents=True, exist_ok=True)
record.write_text(json.dumps(a, indent=2)+'\n', encoding='utf-8')
