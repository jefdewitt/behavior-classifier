"""Compare smoke-test relabels with PersonaConflicts source tags.

Run from poc4/:  python scripts/score_pc_smoke.py data/labels/pc_smoke_v1_claude.csv
"""
import csv, json, sys
from pathlib import Path

POC4 = Path(__file__).resolve().parent.parent
MAP = {"Moralistic Judgment": "criticism", "Denial of Responsibility": "defensiveness", "Empathic/Understanding": "validation"}
items = {json.loads(l)["item_id"]: json.loads(l) for l in (POC4 / "data/samples/pc_smoke_v1.jsonl").open()}
labels = {r["item_id"]: r for r in csv.DictReader(open(sys.argv[1], newline=""))}

print("| Stratum (source tag) | Mapped label | Items | Relabel = yes | Other labels given |")
print("| --- | --- | --- | --- | --- |")
for stratum in [*MAP, "untagged"]:
    ids = [i for i, it in items.items() if it["stratum"] == stratum]
    target = MAP.get(stratum)
    hits = sum(labels[i][target] == "yes" for i in ids) if target else None
    other = sorted({l for i in ids for l in ("criticism", "defensiveness", "validation", "repair_attempt") if labels[i][l] == "yes" and l != target})
    print(f"| {stratum} | {target or '-'} | {len(ids)} | {hits if target else '-'} | {', '.join(other) or '-'} |")

print("\nPer item (relabel vs source tags):")
for i in sorted(items):
    got = [l for l in ("criticism", "defensiveness", "validation", "repair_attempt") if labels[i][l] == "yes"]
    print(f"  {i} [{items[i]['stratum']}] relabel={got or ['none']} tags={items[i]['source_tags']}")
