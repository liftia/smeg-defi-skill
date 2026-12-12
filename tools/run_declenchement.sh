#!/bin/bash
# Usage: tools/run_declenchement.sh <variante> [modèle] [runs]
# Taux de déclenchement par demande : seul l'appel à l'outil Skill compte, le run s'arrête après quelques tours.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
variant="${1:?variante attendue, par exemple depart}"
model="${2:-sonnet}"
runs="${3:-3}"
dir="$ROOT/variants/$variant"
[ -d "$dir/.claude-plugin" ] || { echo "pas de plugin dans $dir" >&2; exit 1; }

# claude plugin eval lit ses cas dans un dossier du plugin : on recopie.
rsync -a "$ROOT/evals-declenchement/" "$dir/evals-declenchement/"

out="$ROOT/results/declenchement-$variant-$model-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$out"
claude plugin eval "$dir" --eval-dir evals-declenchement --model "$model" \
  --ablation none --runs "$runs" -j 4 \
  --trust-plugin --no-publish --max-cost-usd 10 --threshold 0 \
  --output-dir "$out" --json "$out/result.json" \
  > "$out/stdout.log" 2> "$out/stderr.log"
echo "eval exit $? -> $out"
python3 "$ROOT/tools/taux.py" "$out/result.json"
