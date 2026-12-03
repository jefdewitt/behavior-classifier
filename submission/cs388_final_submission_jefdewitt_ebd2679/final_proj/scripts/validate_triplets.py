"""Structural checks for a triplet dataset against the frozen gold source.

    python final_proj/scripts/validate_triplets.py final_proj/data/triplets_eval.json

Checks: unique triplet/sample IDs (also across the pilot), exactly one original/preserving/changing per
triplet, complete binary vectors, originals identical to gold (text and labels), non-focal turns
unchanged, focal turn actually edited, preserving vector == original, changing flips only the target,
runner-required fields present. Semantic validity still needs human review.
"""

import json
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LABELS = ("criticism", "defensiveness", "validation", "repair_attempt")
RUNNER_FIELDS = ("id", "plan_case_id", "target_label", "difficulty", "target_turn_index",
                 "expected_target_value", "target_turn_gold_labels", "dialogue")


def main() -> None:
    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    gold = {s["id"]: s for s in json.loads((REPO / "pipeline/poc2_gold.json").read_text())["samples"]}
    pilot = json.loads((REPO / "final_proj/data/triplets.json").read_text())["samples"]
    samples = data["samples"]
    errors, checks = [], Counter()

    def check(ok, name, msg):
        checks[name] += 1
        if not ok:
            errors.append(f"[{name}] {msg}")

    ids = [s["id"] for s in samples]
    check(len(ids) == len(set(ids)), "unique sample ids", "duplicate sample ids")
    pilot_ids = {s["id"] for s in pilot} | {s["triplet_id"] for s in pilot}
    check(not (set(ids) | {s["triplet_id"] for s in samples}) & pilot_ids, "no overlap with pilot ids", "id collides with pilot")

    trip = {}
    for s in samples:
        trip.setdefault(s["triplet_id"], {}).setdefault(s["variant"], []).append(s)
        for f in RUNNER_FIELDS:
            check(f in s, "runner fields present", f"{s['id']} missing {f}")
        v = s["expected_vector"]
        check(set(v) == set(LABELS) and all(x in (0, 1) for x in v.values()), "complete binary vectors", f"{s['id']} vector {v}")
        check(s["target_turn_gold_labels"] == [l for l in LABELS if v[l]], "gold labels match vector", s["id"])
        check(s["expected_target_value"] == v[s["target_label"]], "expected_target_value matches", s["id"])

    for tid, var in trip.items():
        check(sorted(var) == ["changing", "original", "preserving"] and all(len(x) == 1 for x in var.values()),
              "one of each variant", f"{tid}: {sorted(var)}")
        o, p, c = var["original"][0], var["preserving"][0], var["changing"][0]
        g = gold[o["source_id"]]
        k, t = g["target_turn_index"], c["target_label"]
        check(o["dialogue"] == g["dialogue"], "original text == gold", tid)
        check(o["expected_vector"] == {l: int(l in g["target_turn_gold_labels"]) for l in LABELS}, "original labels == gold", tid)
        for name, s in (("preserving", p), ("changing", c)):
            check(len(s["dialogue"]) == len(g["dialogue"]), "same turn count", f"{tid} {name}")
            check(all(s["dialogue"][i] == g["dialogue"][i] for i in range(len(g["dialogue"])) if i != k),
                  "non-focal turns unchanged", f"{tid} {name}")
            check(s["dialogue"][k]["speaker"] == g["dialogue"][k]["speaker"], "focal speaker unchanged", f"{tid} {name}")
            check(s["dialogue"][k]["text"] != g["dialogue"][k]["text"], "focal turn edited", f"{tid} {name}")
        check(p["dialogue"][k]["text"] != c["dialogue"][k]["text"], "preserving != changing text", tid)
        check(p["expected_vector"] == o["expected_vector"], "preserving vector == original", tid)
        check(c["expected_vector"][t] == 1 - o["expected_vector"][t], "target label flips", tid)
        check(all(c["expected_vector"][l] == o["expected_vector"][l] for l in LABELS if l != t),
              "non-target labels unchanged", tid)
        check(len({o["target_label"], p["target_label"], t}) == 1, "target label consistent", tid)

    n_trip = len(trip)
    srcs = Counter(v["original"][0]["source_id"] for v in trip.values())
    per_label = Counter((v["changing"][0]["target_label"], v["changing"][0]["edit_direction"]) for v in trip.values())
    flags = Counter(v["changing"][0].get("review_flag", "n/a") for v in trip.values())
    print(f"{path.name}: {n_trip} triplets, {len(samples)} variants, {len(srcs)} unique source dialogues")
    print("shared sources:", {k: v for k, v in srcs.items() if v > 1})
    print("target x direction:", dict(sorted(per_label.items())))
    print("review flags:", dict(flags))
    print(f"{sum(checks.values())} checks across {len(checks)} rules; {len(errors)} failures")
    for e in errors:
        print("  FAIL", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
