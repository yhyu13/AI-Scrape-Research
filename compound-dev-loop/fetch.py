import json, urllib.request, urllib.parse, time, sys, os

# Triangular queries around the THREE axes of the compound loop:
#   A. Test-Driven Development (TDD) as an agent discipline
#   B. Spec-Driven Development (SDD) pipeline (/specify -> /plan -> /tasks -> /implement)
#   C. Score / benchmark optimization (how you score an AI's code: swe-bench, quality gates)
# and the INTERSECTION: an autonomous 7x24 agent loop that fuses all three.

QUERIES = [
    ('agent tdd',           'stars:>500 test-driven agent'),
    ('agent tdd 2',         'stars:>500 tdd agent coding'),
    ('sdd pipeline',        'stars:>500 "spec-driven" agent'),
    ('sdd+tdd combo',       'stars:>500 spec tdd workflow'),
    ('bench optimization',  'stars:>500 swe-bench agent'),
    ('code eval benchmark', 'stars:>500 benchmark code generation'),
    ('code quality score',  'stars:>500 code quality score'),
    ('self-improving code', 'stars:>500 self-improving coding agent'),
    ('score loop',          'stars:>100 optimize benchmark agent loop'),
    ('program synth opt',   'stars:>500 genetic programming optimization'),
]

HEADERS = {'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes-research'}
repos = {}

for category, q in QUERIES:
    url = 'https://api.github.com/search/repositories?' + urllib.parse.urlencode({
        'q': q, 'sort': 'stars', 'order': 'desc', 'per_page': 30,
    })
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
    except Exception as e:
        print(f'ERROR | {category} | {q}: {e}', file=sys.stderr)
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
    time.sleep(1.5)

ordered = sorted(repos.values(), key=lambda r: -r['stars'])
outdir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(outdir, 'results.json'), 'w', encoding='utf-8') as f:
    json.dump([{**r, 'categories': sorted(r['categories'])} for r in ordered], f, indent=2, ensure_ascii=False)

print(f'\nTOTAL unique: {len(ordered)}\n', file=sys.stderr)
for r in ordered:
    cats = ' | '.join(sorted(r['categories']))
    desc = r['description'].replace('\n', ' ')[:160]
    print(f"{r['stars']}\t{r['full_name']}\t{r['language']}\t[{cats}]\t{r['html_url']}\t{desc}")
