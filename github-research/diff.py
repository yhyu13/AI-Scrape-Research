import json, re, datetime

# 1. Load fresh results
with open('results.json', encoding='utf-8') as f:
    fresh = json.load(f)  # list of dicts: full_name, html_url, stars, description, language, topics, pushed_at, categories

fresh_map = {r['full_name']: r for r in fresh}

# 2. Parse prior digest -> full_name -> stars
prior = {}
digest_path = 'digests/2026-08-30T07-28-06Z.md'
with open(digest_path, encoding='utf-8') as f:
    txt = f.read()
for m in re.finditer(r'- \[([^\]]+)\]\(https://github\.com/[^\]]+\) - \*\*([0-9,]+)\*\* stars', txt):
    fn = m.group(1)
    stars = int(m.group(2).replace(',', ''))
    prior[fn] = stars

print(f"Prior digest repos: {len(prior)}")
print(f"Fresh fetched repos: {len(fresh_map)}")

# 3. Diff
new_repos = {}       # full_name -> fresh entry
grown_repos = {}     # full_name -> (old_stars, new_stars)

for fn, r in fresh_map.items():
    if fn in prior:
        old = prior[fn]
        new = r['stars']
        if new - old >= 300:
            grown_repos[fn] = (old, new)
    else:
        new_repos[fn] = r

print(f"\nNew repos (not in prior): {len(new_repos)}")
print(f"Grown repos (>=300 stars): {len(grown_repos)}")

# Dump details for review
print("\n===== NEW REPOS (full_name | stars | lang | categories | description) =====")
for fn, r in sorted(new_repos.items(), key=lambda x: -x[1]['stars']):
    cats = ' | '.join(r['categories'])
    desc = (r['description'] or '').replace('\n', ' ')[:150]
    print(f"{r['stars']}\t{fn}\t{r['language']}\t[{cats}]\t{r['html_url']}\t{desc}")

print("\n===== GROWN REPOS (full_name | old -> new) =====")
for fn, (o, n) in sorted(grown_repos.items(), key=lambda x: -(x[1][1]-x[1][0])):
    print(f"{fn}\t{o} -> {n}  (+{n-o})")
