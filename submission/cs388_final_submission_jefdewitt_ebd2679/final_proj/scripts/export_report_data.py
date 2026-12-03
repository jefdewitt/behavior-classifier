"""Export chart-ready CSVs for the report from final_proj/results/scores.json (no inference).

    python final_proj/scripts/export_report_data.py [--scores-dir DIR] [--usage-dirs DIR ...] [--out DIR]

Defaults are the pilot paths. API cost sums the usage_*.json files found in --usage-dirs (default: scores dir).

Writes final_proj/report/data/:
  conditions.csv      one row per model x prompt condition (settings, input hash, API cost)
  summary_long.csv    every k/n metric in long format (condition, scope, group, metric, k, n, rate)
  per_label.csv       per-label confusion counts and P/R/F1 per condition
  per_triplet.csv     one row per condition x triplet: expected/predicted vectors and pass/fail flags
"""

import argparse
import csv
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RESULTS = REPO / "final_proj/results"
OUT = REPO / "final_proj/report/data"
MODEL_NAME = {"llama3.2": "Llama 3.2 3B", "qwen3:8b": "Qwen3 8B", "claude-opus-5-5": "Claude Opus 5.5"}
MODEL_ORDER = list(MODEL_NAME)


def write(name: str, rows: list[dict]) -> None:
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def main() -> None:
    global OUT
    parser = argparse.ArgumentParser()
    parser.add_argument("--scores-dir", type=Path, default=RESULTS)
    parser.add_argument("--usage-dirs", type=Path, nargs="*")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    OUT = args.out
    OUT.mkdir(parents=True, exist_ok=True)
    scores = sorted(json.loads((args.scores_dir / "scores.json").read_text()),
                    key=lambda s: (MODEL_ORDER.index(s["model"]), s["experiment"]))
    usage = {}
    for usage_dir in (args.usage_dirs if args.usage_dirs is not None else [args.scores_dir]):
        for path in usage_dir.glob("usage_*.json"):
            u = json.loads(path.read_text())
            if "failed" not in path.name:
                for exp, v in u["per_experiment"].items():
                    usage[(u["model"], exp)] = usage.get((u["model"], exp), 0.0) + v["cost_usd"]

    def cond(s):
        return {"model": MODEL_NAME[s["model"]], "prompt": s["experiment"],
                "condition": f"{MODEL_NAME[s['model']]} / {s['experiment']}"}

    write("conditions.csv", [{
        **cond(s), "model_id": s["model"], "model_options": json.dumps(s["model_options"]),
        "input_sha256": s["input_sha256"], "results_file": s["file"],
        "api_cost_usd": round(usage.get((s["model"], s["experiment"]), 0.0), 2),
    } for s in scores])

    summary = []
    for s in scores:
        def add(scope, group, metric, m):
            summary.append({**cond(s), "scope": scope, "group": group, "metric": metric,
                            "k": m["k"], "n": m["n"], "rate": round(m["rate"], 4) if m["rate"] is not None else ""})
        add("all", "overall", "predicted_yes_rate", s["predicted_yes_rate"])
        for variant, m in s["exact_vector_accuracy"].items():
            add("all", "exact_vector_accuracy", variant, m)
        for scope, key in (("all", "paired_all"), ("excluding_borderline", "paired_excluding_borderline")):
            if s[key] is None:  # not computed: dataset has no reviewer_borderline flags
                continue
            for group in ("preservation", "change"):
                for metric, m in s[key][group].items():
                    add(scope, group, metric, m)
    write("summary_long.csv", summary)

    write("per_label.csv", [{
        **cond(s), "label": label, **{k: m[k] for k in ("tp", "fp", "fn", "tn")},
        **{k: round(m[k], 4) for k in ("precision", "recall", "f1")}, "macro_f1": round(s["macro_f1"], 4),
    } for s in scores for label, m in s["per_label"].items()])

    write("per_triplet.csv", [{
        **cond(s), "triplet_id": t["triplet_id"], "target": t["target"], "direction": t["direction"],
        "borderline": int(t["borderline"]),
        "expected_original": t["expected"][0], "expected_preserving": t["expected"][1], "expected_changing": t["expected"][2],
        "pred_original": t["pred_original"], "pred_preserving": t["pred_preserving"], "pred_changing": t["pred_changing"],
        "preserve_consistent": int(t["preserve_consistent"]), "preserve_correct": int(t["preserve_correct"]),
        "change_detected": int(t["change_detected_in_direction"]), "contrastive_detected": int(t["contrastive_detected"]),
        "contrastive_failed": ";".join(t["contrastive_failed_requirements"]),
        "unintended_nontarget_changes": ";".join(t["unintended_nontarget_changes"]),
    } for s in scores for t in s["paired_all"]["per_triplet"]])


if __name__ == "__main__":
    main()
