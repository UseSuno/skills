# python3 tests/skill_export_check.py : export.py against a simulated Suno library read the ways SKILL.md describes (made-up songs only)
import base64, datetime as dt, json, os, random, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SCRIPT = os.path.join(HERE, '..', 'agent-skill', 'year-in-sound', 'export.py')
for alt in (('..', 'year-in-sound'), ('..', 'skills', 'year-in-sound')):   # also run from the skill's GitHub repo (tests/)
    if not os.path.exists(SCRIPT): SCRIPT = os.path.join(HERE, *alt, 'export.py')
random.seed(7)
# a library: 2025 tail, nothing in Jan-Mar, a busy November, pairs of clips sharing one created_at (one generation = two songs)
lib = []; t = dt.datetime(2025, 12, 20, tzinfo=dt.timezone.utc)
while t < dt.datetime(2026, 12, 9, tzinfo=dt.timezone.utc):
    busy = 6 if t.month == 11 else (0 if t.year == 2026 and t.month < 4 else 1)
    for _ in range(busy):
        ca = (t + dt.timedelta(seconds=random.randint(0, 86000))).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
        for k in range(2):
            i = len(lib); lib.append({'id': f'00000000-0000-4000-8000-{i:012d}', 'created_at': ca, 'title': f'Song {i}', 'visibility': 'private', 'liked': i % 9 == 0,
                'play_count': i % 5, 'like_count': 0, 'comment_count': 0, 'metadata': {'duration': 120.5, 'model': 'v6', 'type': 'generate', 'style': 'indie pop, ' * 30}})
    t += dt.timedelta(days=1)
key = lambda x: (dt.datetime.fromisoformat(x['created_at'].replace('Z', '+00:00')), x['id'])
lib.sort(key=key, reverse=True)
def cur(c, cid): return base64.b64encode(json.dumps({'created_at': c, 'clip_id': cid}).encode()).decode()
def call(cursor=None, limit=50):                        # keyset paging as the connector does: songs strictly after the bookmark
    rows = lib
    if cursor:
        b = json.loads(base64.b64decode(cursor)); bt = dt.datetime.fromisoformat(b['created_at'].replace('Z', '+00:00'))
        rows = [x for x in lib if key(x) < (bt, b['clip_id'])]
    page = rows[:limit]
    return {'items': page, 'next_cursor': cur(page[-1]['created_at'], page[-1]['id']) if len(rows) > limit else None}
F = ['id', 'created_at', 'title', 'visibility', 'liked', 'play_count', 'like_count', 'comment_count', 'duration', 'model', 'type', 'style', 'cover_image_url']; BYHAND = False
def save(d, n, res):
    if BYHAND and n % 2 == 0:                           # a result that came back inline, saved by the agent as rows
        rows = [[(x['metadata'] if k in ('duration', 'model', 'type', 'style') else x).get(k) for k in F] for x in res['items']]
        for r in rows: r[11] = r[11][:300]
        json.dump({'next_cursor': res['next_cursor'], 'rows': rows}, open(os.path.join(d, f'page-{n:04d}.json'), 'w')); return
    json.dump([{'type': 'text', 'text': json.dumps(res)}], open(os.path.join(d, f'toolu_{n:04d}.json'), 'w'))
STARTS = [f'2026-{m:02d}-{d:02d}T00:00:00+00:00' for m in range(1, 13) for d in (1, 16)]; ENDS = STARTS[1:] + ['2027-01-01T12:00:00+00:00']
def segmented(d, drop=None):
    n, log = 0, []                                      # log: (call number, segment, page number within the segment)
    for k, (s, e) in enumerate(zip(STARTS, ENDS)):
        stop = dt.datetime.fromisoformat('2025-12-31T00:00:00+00:00' if k == 0 else s); c = cur(e, 'ffffffff-ffff-ffff-ffff-ffffffffffff'); j = 0
        while True:
            r = call(c); n += 1; j += 1; log.append((n, k, j))
            if not (drop and n in drop): save(d, n, r)
            if not r['next_cursor'] or any(key(x)[0] < stop for x in r['items']): break
            c = r['next_cursor']
    segmented.log = log
    return n
def plain(d):
    n, c = 0, None
    while True:
        r = call(c); n += 1; save(d, n, r)
        if not r['next_cursor'] or any(key(x)[0] < dt.datetime(2025, 12, 31, tzinfo=dt.timezone.utc) for x in r['items']): break
        c = r['next_cursor']
    return n
want = sum(1 for x in lib if x['created_at'] >= '2025-12-31')
def run(d):
    out = os.path.join(d, 'out.json'); p = subprocess.run([sys.executable, SCRIPT, '--out', out, d], capture_output=True, text=True)
    o = json.load(open(out)) if os.path.exists(out) else {}
    return o, p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip()
cases = ['segmented', 'plain', 'segmented, one segment stopped early', 'segmented, a page in the middle of a segment missing', 'segmented, every other page saved by hand as rows', 'same, and a segment stopped early']
for name in cases:
    d = tempfile.mkdtemp()
    if name == 'segmented':
        calls = segmented(d); rounds = max(j for _, _, j in segmented.log); log = segmented.log
        busiest = max(set(k for _, k, _ in log), key=lambda k: sum(1 for _, kk, _ in log if kk == k))
        early = {n for n, k, j in log if k == busiest and j > 2}; middle = {next(n for n, k, j in log if k == busiest and j == 2)}
    elif name == 'plain': calls = plain(d); rounds = calls
    elif name.startswith('same'): BYHAND = True; calls = segmented(d, drop=early); rounds = None
    elif 'by hand' in name: BYHAND = True; calls = segmented(d); rounds = None
    else: calls = segmented(d, drop=early if 'early' in name else middle); rounds = None
    o, last = run(d)
    print(f'{name}: {calls} calls' + (f' in {rounds} rounds' if rounds else '') + f', rows {len(o.get("rows", []))} of {want}, complete {o.get("complete")} | {last[:170]}')
