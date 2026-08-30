import json

focus_map = {
    1: "spec-driven", 2: "spec-driven", 3: "tdd", 4: "autonomous",
    5: "multi-agent", 6: "ai-agents", 7: "self-learning", 8: "agent-framework",
}
repos = {}
for i in range(1, 9):
    with open(f"raw/q{i}.json") as f:
        data = json.load(f)
    for it in data.get("items", []):
        fn = it["full_name"]
        if fn not in repos:
            repos[fn] = {
                "full_name": fn, "html_url": it["html_url"],
                "stars": it["stargazers_count"],
                "description": (it.get("description") or "").replace("\n", " "),
                "topics": it.get("topics") or [],
                "language": it.get("language") or "",
                "pushed_at": it.get("pushed_at") or "",
                "focus": set(),
            }
        repos[fn]["focus"].add(focus_map[i])

with open("all_repos.txt", "w", encoding="utf-8") as out:
    for fn in sorted(repos, key=lambda x: -repos[x]["stars"]):
        r = repos[fn]
        out.write(f"{r['stars']:>7} | {fn}\n")
        out.write(f"        lang={r['language']} pushed={r['pushed_at']} focus={','.join(sorted(r['focus']))}\n")
        out.write(f"        desc={r['description']}\n")
        out.write(f"        topics={r['topics']}\n\n")
print("wrote", len(repos), "repos")
