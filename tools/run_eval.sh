#!/bin/bash
# Usage: tools/run_eval.sh <variante> [modèle] [runs]
#        tools/run_eval.sh post <dossier-résultat>
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

post() {
  local out="$1"
  python3 - "$out" <<'EOF'
import json, os, shutil, sys
out = sys.argv[1]
d = json.load(open(os.path.join(out, "result.json")))
runs = [r for c in d["cases"] for rs in c["arms"].values() for r in rs]
for i, r in enumerate(runs, 1):
    src = r.get("tracePath")
    if src and os.path.exists(src):
        shutil.copy(src, os.path.join(out, f"trace-{i}.jsonl"))
    print(f"run {i}: score={r['score']} costUsd={r['costUsd']:.2f} durationSeconds={r['durationSeconds']} error={r['error']}")
EOF
  for t in "$out"/trace-*.jsonl; do
    [ -f "$t" ] || continue
    n=$(basename "$t" .jsonl)
    python3 "$ROOT/tools/trace_tokens.py" "$t" > "$out/$n.tokens.txt"
    python3 "$ROOT/tools/replay_outputs.py" "$t" "$out/$n.replay" > /dev/null
    echo "$n: $out/$n.tokens.txt, page: $out/$n.replay/cwd/out/page.html"
  done
}

if [ "${1:-}" = post ]; then post "$2"; exit 0; fi

variant="${1:?variante attendue, par exemple depart}"
model="${2:-}"
runs="${3:-1}"
dir="$ROOT/variants/$variant"
[ -d "$dir/.claude-plugin" ] || { echo "pas de plugin dans $dir" >&2; exit 1; }

# claude plugin eval refuse un dossier evals en lien symbolique hors du plugin : on recopie.
rsync -a --delete --exclude results "$ROOT/evals/" "$dir/evals/"

out="$ROOT/results/$variant${model:+-$model}-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$out"
claude plugin eval "$dir" ${model:+--model "$model"} \
  --ablation none --runs "$runs" -j "$(( runs < 4 ? runs : 4 ))" \
  --allow-tools Bash Write Edit --trust-plugin \
  --no-publish --max-cost-usd 15 --threshold 0 \
  --keep-temp --output-dir "$out" --json "$out/result.json" \
  > "$out/stdout.log" 2> "$out/stderr.log"
echo "eval exit $? -> $out"
post "$out"
python3 "$ROOT/tools/resume.py" "$out"
