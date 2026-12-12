"""Rejoue les Write/Bash de l'agent principal d'un trace.jsonl pour reconstruire out/ (le cwd de l'eval n'est pas conservé)."""
import json
import os
import re
import subprocess
import sys

trace, dest = sys.argv[1], os.path.abspath(sys.argv[2])
os.makedirs(os.path.join(dest, "tmp"), exist_ok=True)
rows = [json.loads(line) for line in open(trace)]
cwd0 = next(r["cwd"] for r in rows if r.get("type") == "system" and r.get("subtype") == "init")
work = os.path.join(dest, "cwd")
os.makedirs(work, exist_ok=True)
state = os.path.join(dest, "cwd.txt")
script = [f"cd {work!r}", "REPLAY_ROOT=$(pwd -P)", "REPLAY_CWD=$REPLAY_ROOT", f"export TMPDIR={os.path.join(dest, 'tmp')!r}"]
started = False
for r in rows:
    if r.get("type") != "assistant" or r.get("parent_tool_use_id"):
        continue
    for b in r["message"].get("content") or []:
        if b.get("type") != "tool_use":
            continue
        if b["name"] == "Skill":
            started = True
        if not started:
            continue
        inp = json.loads(json.dumps(b["input"]).replace(cwd0, work))
        if b["name"] == "Write":
            script.append(f"mkdir -p {os.path.dirname(inp['file_path'])!r}; python3 -c 'import sys;open(sys.argv[1],\"w\").write(sys.stdin.read())' {inp['file_path']!r} <<'__REPLAY_EOF__'\n{inp['content']}\n__REPLAY_EOF__")
        elif b["name"] == "Bash":
            # Comme Claude Code : un cd réussi vaut pour la commande suivante, sauf s'il sort du dossier de travail.
            script.append(f"cd \"$REPLAY_CWD\"; rm -f {state!r}; (\n{inp['command']}\n[ $? -eq 0 ] && pwd -P > {state!r}\n)")
            script.append(f"[ -f {state!r} ] && REPLAY_CWD=$(cat {state!r}); case \"$REPLAY_CWD/\" in \"$REPLAY_ROOT\"/*) ;; *) REPLAY_CWD=$REPLAY_ROOT ;; esac")
        elif b["name"] == "Edit":
            script.append("python3 - <<'__REPLAY_EOF__'\nimport json\ne = json.loads(" + repr(json.dumps(inp)) + ")\np = e['file_path']\ns = open(p).read()\nopen(p, 'w').write(s.replace(e['old_string'], e['new_string'], -1 if e.get('replace_all') else 1))\n__REPLAY_EOF__")
open(os.path.join(dest, "replay.sh"), "w").write("\n".join(script) + "\n")
res = subprocess.run(["bash", os.path.join(dest, "replay.sh")], capture_output=True, text=True)
open(os.path.join(dest, "replay.log"), "w").write(res.stdout + "\n--- stderr\n" + res.stderr)
print("exit", res.returncode, "->", work)
