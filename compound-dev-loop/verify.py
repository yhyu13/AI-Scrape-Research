import json, urllib.request, time, os

# Verify specific combo-method repos that the search query sweep missed but the
# topic clearly requires, via the /repos/{owner}/{repo} endpoint (primary source).
checks = [
    ('Kitchen Loop',        '0xagentkitchen/kitchenloop'),
    ('DSPy',                'stanfordnlp/dspy'),
    ('SIA self-improving',  'hexo-ai/sia'),
    ('Darwin Godel Machine','SakanaAI/Darwin-Godel-Machine'),
    ('AI-Scientist',        'SakanaAI/AI-Scientist'),
    ('HELM scoring',        'stanford-crfm/helm'),
    ('OpenSpec',            'Fission-AI/OpenSpec'),
    ('spec-kit',            'github/spec-kit'),
    ('superpowers',         'obra/superpowers'),
    ('ralph-loop',          'qte77/ralph-loop'),
    ('coding-agent-eval',   'qte77/coding-agent-eval'),
    ('swe-agent',           'SWE-agent/SWE-agent'),
]
HEADERS = {'Accept': 'application/vnd.github+json', 'User-Agent': 'hermes-research'}
out = []
for label, full in checks:
    url = f'https://api.github.com/repos/{full}'
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            it = json.load(r)
        out.append({
            'label': label, 'full_name': it['full_name'], 'html_url': it['html_url'],
            'stars': it['stargazers_count'], 'language': it.get('language') or '',
            'description': (it.get('description') or '').strip(),
            'pushed_at': (it.get('pushed_at') or '')[:10],
        })
        print(f"OK  {it['stargazers_count']}\t{it['full_name']}\t{label}")
    except Exception as e:
        print(f"ERR {full} {label}: {e}")
    time.sleep(1)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
