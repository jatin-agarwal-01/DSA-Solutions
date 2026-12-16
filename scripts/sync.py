import json, os, time
from pathlib import Path
from collections import Counter
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from urllib.request import urlopen, Request
from urllib.parse import urlencode

cache = Path('data/codeforces.json')
rows = json.loads(cache.read_text()) if cache.exists() else []
handle = os.getenv('CF_HANDLE','').strip()
if handle:
    fresh = {}
    offset = 1
    while True:
        query = urlencode({'handle':handle,'from':offset,'count':500})
        req = Request('https://codeforces.com/api/user.status?'+query, headers={'User-Agent':'DSA-Portfolio/1.0'})
        with urlopen(req, timeout=30) as response:
            payload = json.load(response)
        if payload['status'] != 'OK':
            raise RuntimeError('Codeforces API failed')
        batch = payload['result']
        for s in batch:
            if s.get('verdict') != 'OK':
                continue
            q = s['problem']
            pid = str(q.get('contestId') or q.get('problemsetName') or 'unknown')+'-'+q['index']
            sid = str(s['id'])
            fresh[sid] = dict(platform='codeforces', problem_id=pid, submission_id=sid, title=q['name'], accepted_at=datetime.fromtimestamp(s['creationTimeSeconds'], timezone.utc).isoformat(), language=s.get('programmingLanguage','Unknown'), difficulty=str(q.get('rating','Unknown')), topics=q.get('tags',[]), code_path=None)
        if len(batch)<500:
            break
        offset += len(batch)
        time.sleep(2.1)
    old = {r['submission_id']:r for r in rows}
    old.update(fresh)
    rows = list(old.values())
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(json.dumps(rows,indent=2)+'\n')

records = {(r['platform'],r['problem_id'],r['submission_id']):r for r in rows}
for f in sorted(Path('records').rglob('*.json')):
    r = json.loads(f.read_text())
    key = (r['platform'],r['problem_id'],r['submission_id'])
    previous = records.get(key,{})
    merged = dict(previous, **r)
    for field in ('difficulty','language','topics'):
        if not r.get(field) or r.get(field)=='Unknown':
            merged[field] = previous.get(field,r.get(field))
    records[key] = merged

def date(r):
    return datetime.fromisoformat(r['accepted_at'].replace('Z','+00:00')).astimezone(ZoneInfo('Asia/Kolkata')).date()

def has_code(r):
    p = Path(r.get('code_path') or '.')
    return p.is_file() and p.stat().st_size>0 and p.resolve().is_relative_to(Path('solutions').resolve())

all_rows = list(records.values())
unique = {}
for r in sorted(all_rows,key=lambda r: (r['accepted_at'],r['submission_id'])):
    unique[(r['platform'],r['problem_id'])] = r
archived = {(r['platform'],r['problem_id']) for r in all_rows if has_code(r)}
solves = list(unique.values())
platforms = Counter(r['platform'] for r in solves)
difficulties = Counter((r['platform'],r.get('difficulty') or 'Unknown') for r in solves)
topics = Counter(t for r in solves for t in set(r.get('topics') or ['Unknown']))
languages = Counter(r.get('language') or 'Unknown' for r in all_rows)
days = {date(r) for r in all_rows}
today = datetime.now(ZoneInfo('Asia/Kolkata')).date()
d = today if today in days else today-timedelta(days=1)
streak = 0
while d in days:
    streak += 1
    d -= timedelta(days=1)
longest = run = 0
prev = None
for d in sorted(days):
    run = run+1 if prev and d-prev==timedelta(days=1) else 1
    longest = max(longest,run)
    prev = d

def clean(s):
    return str(s).replace('|','/').replace('\n',' ').replace('<','&lt;').replace('>','&gt;')

def table(title, counts):
    return ['## '+title,'','| Category | Count |','|---|---:|']+['| '+clean(k)+' | '+str(v)+' |' for k,v in counts.most_common()]+['']

out = ['## DSA statistics','',f'Observed unique solves: **{len(solves)}**',f'Archived unique solutions: **{len(archived)}**',f'Current observed streak: **{streak} days**',f'Longest observed streak: **{longest} days**','', 'Counts reflect imported/API records, not necessarily lifetime Codolio totals. Language counts are accepted submissions; topics can overlap.','']
out += table('Platforms',platforms)
out += table('Difficulty by platform',Counter({f'{p}: {d}':n for (p,d),n in difficulties.items()}))
out += table('Topics',topics)
out += table('Languages',languages)
out += ['## Last 30 days (IST)','', ' '.join('■' if today-timedelta(days=i) in days else '·' for i in range(29,-1,-1)), '', '## Missing archived code','']
out += ['- '+clean(p)+' / '+clean(pid) for p,pid in sorted(set(unique)-archived)] or ['None in observed records.']
start,end = '<!-- DSA:START -->','<!-- DSA:END -->'
readme = Path('README.md')
old = readme.read_text() if readme.exists() else '# DSA Solutions\n'
section = start+'\n'+'\n'.join(out)+'\n'+end
if start in old or end in old:
    if old.count(start)!=1 or old.count(end)!=1 or old.index(start)>old.index(end):
        raise ValueError('Invalid README markers')
    old = old[:old.index(start)]+section+old[old.index(end)+len(end):]
else:
    old = old.rstrip()+'\n\n'+section+'\n'
readme.write_text(old,encoding='utf-8')
