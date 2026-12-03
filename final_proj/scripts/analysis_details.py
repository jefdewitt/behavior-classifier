"""Counts quoted in the paper text that score_triplets.py and extra_metrics.py do not print.

Reads only the saved score tables (no inference, no dialogue text):
  report/data/eval/per_label.csv, report/data/eval/per_triplet.csv  (from export_report_data.py)

- Table 3, last row: repair attempt's share of each condition's false positives.
- Section 8.1: how often the original was labeled repair on the four triplets whose changing edit
  adds a repair attempt, versus how often the original's target label was wrong on the other 31.
- Section 8.1: triplets that fail contrastive detection in all six conditions; Opus B's failures.
- Section 8.2: contrastive detection on the criticism-removal triplets, per condition.

Written after the analysis to make these counts reproducible; it re-derives them, it does not
change any reported result. Usage (from final_proj/):  python scripts/analysis_details.py
"""
import csv
import json
from collections import defaultdict

LABELS = ["criticism", "defensiveness", "validation", "repair_attempt"]
per_label = list(csv.DictReader(open("report/data/eval/per_label.csv")))
rows = list(csv.DictReader(open("report/data/eval/per_triplet.csv")))
conditions = list(dict.fromkeys(r["condition"] for r in rows))
vec = lambda s: json.loads(s)  # "[1,0,0,1]" -> [1, 0, 0, 1]

print("Table 3: repair attempt share of false positives")
fp = defaultdict(dict)
for r in per_label:
    fp[r["condition"]][r["label"]] = int(r["fp"])
for c in conditions:
    print(f"  {c:24s} {fp[c]['repair_attempt']}/{sum(fp[c].values())}")

print("\nSection 8.1: target label on the original")
added = {r["triplet_id"] for r in rows if r["target"] == "repair_attempt" and r["direction"] == "0->1"}
on_added = [r for r in rows if r["triplet_id"] in added]
labeled_repair = sum(vec(r["pred_original"])[LABELS.index("repair_attempt")] for r in on_added)
print(f"  triplets whose changing edit adds a repair attempt: {len(added)} ({', '.join(sorted(added))})")
print(f"  originals labeled repair attempt: {labeled_repair}/{len(on_added)}")
others = [r for r in rows if r["triplet_id"] not in added]
wrong = sum(vec(r["pred_original"])[LABELS.index(r["target"])] != vec(r["expected_original"])[LABELS.index(r["target"])]
            for r in others)
print(f"  other triplets, original target label wrong: {wrong}/{len(others)}")

print("\nSection 8.1: contrastive failures")
failed = defaultdict(list)
for r in rows:
    if not int(r["contrastive_detected"]):
        failed[r["triplet_id"]].append(r["condition"])
print("  failing in all six conditions:", [t for t, cs in failed.items() if len(cs) == len(conditions)])
for r in rows:
    if r["condition"] == "Claude Opus 5.5 / B" and not int(r["contrastive_detected"]):
        print(f"  Opus B failure: {r['triplet_id']} target={r['target']} direction={r['direction']} "
              f"wrong on={r['contrastive_failed']} unintended={r['unintended_nontarget_changes'] or '-'}")

print("\nSection 8.2: criticism-removal triplets detected contrastively")
removal = [r for r in rows if r["target"] == "criticism" and r["direction"] == "1->0"]
for c in conditions:
    sub = [r for r in removal if r["condition"] == c]
    print(f"  {c:24s} {sum(int(r['contrastive_detected']) for r in sub)}/{len(sub)}")
