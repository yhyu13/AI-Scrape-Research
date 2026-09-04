import json, urllib.request, urllib.parse, time, sys, os

# AXIS C + combo: how to SCORE an AI's output (benchmarks + quality gates), and
# the autonerous loop fusing spec + test + score optimization.

QUERIES = [
    ('swe bench',       'stars:>2000 swe-bench'),
    ('code eval',       'stars:>1500 code generation benchmark'),
    ('agent bench',     'stars:>800 agent benchmark'),
    ('code review',     'stars:>800 code review score model'),
    ('quality gate',    'stars:>300 quality gate correctness'),
    ('score optimize',  'stars:>300 optimize metric program'),
    ('self evolve code','stars:>300 self-evolving software'),
    ('auto improve',    'stars:>300 automated program improvement'),
]

HEADERS = {'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes-research'}
repos = {}

for category, q in QUERIES:
    url = 'https://api.github.com/search/repositories?' + urllib.parse.urlencode({
        'q': q, 'sort': 'stars', 'order': 'desc', 'per_page': 25,
    })
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
    except Exception as e:
        print(f'ERROR | {category} | {q}: {e}', file=sys.stderr)
        time.sleep(30)
        continue
    items = data.get('items', [])
    for it in items:
        fn = it['full_name']
        entry = repos.setdefault(fn, {
            'full_name': fn,
            'html_url': it['html_url'],
            'stars': it['stargazers_count'],
            'description': (it.get('description') or '').strip(),
            'language': it.get('language') or '',
            'topics': it.get('topics') or [],
            'pushed_at': (it.get('pushed_at') or '')[:10],
            'categories': set(),
        })
        entry['categories'].add(category)
    print(f'{category}: {len(items)} results', file=sys.stderr)
    time.sleep(8)

ordered = sorted(repos.values(), key=lambda r: -r['stars'])
outdir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(outdir, 'results_c.json'), 'w', encoding='utf-8') as f:
    json.dump([{**r, 'categories': sorted(r['categories'])} for r in ordered], f, indent=2, ensure_ascii=False)

print(f'\nTOTAL unique: {len(ordered)}\n', file=sys.stderr)
for r in ordered:
    cats = ' | '.join(sorted(r['categories']))
    desc = r['description'].replace('\n', ' ')[:160]
    print(f"{r['stars']}\t{r['full_name']}\t{r['language']}\t[{cats}]\t{r['html_url']}\t{desc}")
