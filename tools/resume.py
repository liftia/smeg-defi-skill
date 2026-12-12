"""Une ligne par run : score, coût, durée, contexte après le skill, sous-agents, lignes A et B, modèles.
Usage : resume.py <dossier de results/> [...]"""
import json
import os
import sys


def lire(dossier):
    for c in json.load(open(os.path.join(dossier, "result.json")))["cases"]:
        for arm in c["arms"].values():
            yield from arm


def trace(path):
    rows = [json.loads(l) for l in open(path)]
    ctx, apres, vu = {}, None, False
    for r in rows:
        if r.get("type") != "assistant" or r.get("parent_tool_use_id"):
            continue
        m = r["message"]
        u = m.get("usage") or {}
        total = sum(u.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        if vu and apres is None and m["id"] not in ctx:
            apres = total
        ctx[m["id"]] = total
        vu = vu or any(b.get("type") == "tool_use" and b["name"] == "Skill" for b in m.get("content") or [])
    res = ([r for r in rows if r.get("type") == "result"] or [{}])[-1]
    return apres, max(ctx.values(), default=0), (res.get("subagent_stats") or {}).get("spawned"), sorted(res.get("modelUsage") or {})


def lignes(dossier, i):
    p = os.path.join(dossier, f"trace-{i}.replay/cwd/out/items.json")
    try:
        items = json.load(open(p))["items"]
    except (OSError, ValueError, KeyError):
        return "A ?, B ? (items.json non reconstruit)"
    return ", ".join(f"{s} {sum(it.get('section') == s for it in items)}" for s in "AB")


for d in sys.argv[1:]:
    print(f"== {os.path.basename(d.rstrip('/'))}")
    for i, r in enumerate(lire(d), 1):
        t = os.path.join(d, f"trace-{i}.jsonl")
        apres, final, agents, modeles = trace(t) if os.path.exists(t) else (None, None, None, [])
        rates = [g["name"] for g in r.get("graders") or [] if not g["passed"]]
        print(f"run {i}: score {r.get('score')}  {r.get('costUsd') or 0:.2f} $  {r.get('durationSeconds')} s  "
              f"après skill {apres}  final {final}  sous-agents {agents}  {lignes(d, i)}  {modeles}"
              f"  ratés {rates}  erreur {r.get('error')}")
