"""Ventile le coût d'une exécution `claude plugin eval` à partir de son trace.jsonl."""
import collections
import json
import sys


def label(block):
    name = block["name"]
    inp = block.get("input") or {}
    if name == "Bash":
        cmd = inp.get("command", "")
        return "Bash:" + ("build.py" if "build.py" in cmd else cmd.split()[0] if cmd.split() else "")
    if name in ("Write", "Edit", "Read"):
        return f"{name}:{(inp.get('file_path') or '').rsplit('/', 1)[-1]}"
    if name == "Skill":
        return "Skill:" + inp.get("skill", "")
    return name


def main(path):
    rows = [json.loads(line) for line in open(path)]
    calls = collections.OrderedDict()
    names = {}
    tool_in = collections.Counter()
    tool_out = collections.Counter()
    tool_n = collections.Counter()
    for r in rows:
        if r.get("type") == "assistant":
            m = r["message"]
            calls[m["id"]] = (m.get("usage") or {}, r.get("parent_tool_use_id"))
            for b in m.get("content") or []:
                if b.get("type") == "tool_use":
                    k = label(b)
                    names[b["id"]] = k
                    tool_n[k] += 1
                    tool_in[k] += len(json.dumps(b.get("input"), ensure_ascii=False))
        elif r.get("type") == "user":
            content = r["message"].get("content")
            for b in content if isinstance(content, list) else []:
                if b.get("type") == "tool_result":
                    tool_out[names.get(b.get("tool_use_id"), "?")] += len(json.dumps(b.get("content"), ensure_ascii=False))

    # Un sous-agent en arrière-plan produit plusieurs événements result ; le dernier porte les totaux.
    result = [r for r in rows if r.get("type") == "result"][-1]
    print("== Total (modelUsage, sous-agents compris)")
    for model, mu in result["modelUsage"].items():
        print(f"-- {model}")
        for k in ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens", "outputTokens", "thinkingTokens", "costUSD"):
            print(f"{k}: {mu.get(k)}")
    print(f"duration_ms: {sum(r['duration_ms'] for r in rows if r.get('type') == 'result')}  num_turns: {result['num_turns']}  sous-agents: {result['subagent_stats']['spawned']}")

    main_calls = [u for u, parent in calls.values() if not parent]
    print(f"\n== Appels API de l'agent principal: {len(main_calls)}")
    print("n  contexte  sortie")
    for i, u in enumerate(main_calls, 1):
        ctx = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
        print(f"{i:<2} {ctx:>8}  {u.get('output_tokens', 0):>6}")

    print("\n== Outils (caractères ; tokens ≈ caractères / 4)")
    print(f"{'outil':<34} {'n':>3} {'écrit par le modèle':>20} {'renvoyé au modèle':>18}")
    for k in sorted(tool_n, key=lambda k: -(tool_in[k] + tool_out[k])):
        print(f"{k:<34} {tool_n[k]:>3} {tool_in[k]:>20} {tool_out[k]:>18}")


if __name__ == "__main__":
    main(sys.argv[1])
