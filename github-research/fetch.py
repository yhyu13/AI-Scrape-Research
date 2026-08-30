import json, urllib.request, urllib.parse, time, sys, os

QUERIES = [
    ('spec-driven development', 'stars:>1000 spec-driven'),
    ('spec-driven development', 'stars:>1000 "spec driven"'),
    ('test-driven development', 'stars:>1000 topic:test-driven-development'),
    ('autonomous / scheduled agents', 'stars:>1000 autonomous agent'),
    ('multi-agent orchestration', 'stars:>1000 multi-agent'),
    ('agent frameworks', 'stars:>1000 topic:ai-agents'),
    ('self-learning agents', 'stars:>1000 self-learning'),
    ('agent frameworks', 'stars:>1000 agent framework'),
]

HEADERS = {
    'Accept': 'application/vnd.github+json',
    'User-Agent': 'hermes-research',
}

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

for r in ordered:
    cats = ' | '.join(sorted(r['categories']))
    desc = r['description'].replace('\n', ' ')[:160]
    print(f"{r['stars']}\t{r['full_name']}\t{r['language']}\t[{cats}]\t{r['html_url']}\t{desc}")
