import json, glob, os
from collections import defaultdict

focus_map = {
    1: "spec-driven",
    2: "spec-driven",
    3: "tdd",
    4: "autonomous",
    5: "multi-agent",
    6: "ai-agents",
    7: "self-learning",
    8: "agent-framework",
}

repos = {}  # full_name -> {fields, focus:set}
for i in range(1, 9):
    with open(f"raw/q{i}.json") as f:
        data = json.load(f)
    items = data.get("items", [])
    for it in items:
        fn = it["full_name"]
        if fn not in repos:
            repos[fn] = {
                "full_name": fn,
                "html_url": it["html_url"],
                "stars": it["stargazers_count"],
                "description": it.get("description") or "",
                "topics": it.get("topics") or [],
                "language": it.get("language") or "",
                "pushed_at": it.get("pushed_at") or "",
                "focus": set(),
            }
        repos[fn]["focus"].add(focus_map[i])

print("Total unique repos before filtering:", len(repos))
for fn in sorted(repos, key=lambda x: -repos[x]["stars"]):
    r = repos[fn]
    print(f"{r['stars']:>6}  {fn:<48} [{','.join(sorted(r['focus']))}]")
