"""Affiche le taux de déclenchement par demande à partir du result.json de run_declenchement.sh."""
import json
import sys

cout = conformes = total = 0
for c in json.load(open(sys.argv[1]))["cases"]:
    runs = [r for a in c["arms"].values() for r in a]
    neg = c["name"].startswith("neg")
    notes = [r["graders"][0]["passed"] for r in runs if r.get("graders")]
    declenche = sum((not n) if neg else n for n in notes)
    conformes += sum(notes)
    total += len(notes)
    cout += sum(r.get("costUsd") or 0 for r in runs)
    sans_note = f"  ({len(runs) - len(notes)} run sans note)" if len(notes) < len(runs) else ""
    print(f"{c['name']:<18} déclenché {declenche}/{len(notes)}  attendu {'jamais' if neg else 'toujours'}{sans_note}")
print(f"runs conformes : {conformes}/{total}, coût {cout:.2f} $")
