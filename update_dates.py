"""Keep honest published/updated dates for stories in editorial/dates.json.

A story's "updated" date moves only when its article text really changes (tracked by hash).
Run by build.py on every build. Dates are Knoxville local dates.
"""
import csv, datetime, hashlib, json, pathlib, subprocess
from zoneinfo import ZoneInfo
ROOT = pathlib.Path(__file__).parent; F = ROOT/'editorial'/'dates.json'

def _git_dates():
    """slug -> (first commit date, last commit date) for article files."""
    out = subprocess.run(['git', 'log', '--format=@%aI', '--name-only', '--', 'editorial/articles'],
                         cwd=ROOT, capture_output=True, text=True).stdout
    d, when = {}, None
    for line in out.splitlines():
        if line.startswith('@'):
            when = datetime.datetime.fromisoformat(line[1:]).astimezone(ZoneInfo('America/New_York')).date().isoformat()
        elif line.endswith('.txt'):
            s = pathlib.Path(line).stem; d[s] = (when, d[s][1] if s in d else when)
    return d

def refresh():
    old = json.loads(F.read_text()) if F.exists() else {}
    seed = {} if old else _git_dates()
    changed = '' if old else subprocess.run(['git', 'diff', 'HEAD', '--name-only', '--', 'editorial/articles'], cwd=ROOT, capture_output=True, text=True).stdout
    today = datetime.datetime.now(ZoneInfo('America/New_York')).date().isoformat()
    new = {}
    for t in csv.DictReader((ROOT/'editorial'/'topics.tsv').open(), delimiter='|'):
        k = t['slug']; a = ROOT/'editorial'/'articles'/f'{k}.txt'
        h = hashlib.sha1(a.read_bytes()).hexdigest()[:12] if a.exists() else ''
        r = old.get(k)
        if r and r['hash'] == h: new[k] = r
        elif r: new[k] = {'published': r['published'], 'updated': today, 'hash': h}
        else:
            p, u = seed.get(k, (today, today)); u = today if f'/{k}.txt' in changed else u; new[k] = {'published': p, 'updated': u, 'hash': h}
    if new != old: F.write_text(json.dumps(new, indent=1, sort_keys=True) + '\n')
    return new
if __name__ == '__main__': print(len(refresh()), 'stories dated')
