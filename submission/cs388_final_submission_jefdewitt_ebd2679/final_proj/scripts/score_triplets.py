"""Score POC 2 runner outputs on the CS388 triplet dataset.

Usage (from the repository root):
    python final_proj/scripts/score_triplets.py final_proj/results/cond_A_llama3.2.json [more result files...]
    python final_proj/scripts/score_triplets.py --data DATA.json [DATA2.json] --out-dir DIR RESULT.json ...

Defaults: pilot dataset, output to final_proj/results/. With several datasets (combined set), result files
for the same experiment and model are merged into one condition. Writes <out-dir>/scores.json and scores.md. Paired metrics report raw counts as k/n.
Consistency (same prediction across variants) and correctness (matches expected labels) are kept separate.
"""

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "pipeline"))
from visualize_experiments import LABELS, score_rows  # noqa: E402  (reused unchanged)

DATA = REPO / "final_proj/data/triplets.json"
OUT_DIR = REPO / "final_proj/results"


def frac(k: int, n: int) -> dict:
    return {"k": k, "n": n, "rate": k / n if n else None}


def vec_str(v: dict) -> str:
    return "[" + ",".join(str(int(v[l])) for l in LABELS) + "]"


def paired_metrics(triplets: dict, pred: dict) -> dict:
    preserve_consistent = preserve_correct = consistent_and_wrong = 0
    preserve_label_flips = 0
    direction_detected = target_correct = changing_exact = contrastive_detected = 0
    orig_target_correct = detected_given_orig_target = 0
    orig_vector_correct = detected_given_orig_vector = 0
    unintended_label_changes = triplets_with_unintended = nontarget_errors_on_changing = 0
    per_triplet = []
    for tid, t in sorted(triplets.items()):
        o, p, c = t["original"], t["preserving"], t["changing"]
        po, pp, pc = pred[o["id"]], pred[p["id"]], pred[c["id"]]
        target = c["edit_target_label"]
        frm, to = o["expected_vector"][target], c["expected_vector"][target]

        consistent = po == pp
        correct = pp == p["expected_vector"]
        preserve_consistent += consistent
        preserve_correct += correct
        consistent_and_wrong += consistent and not correct
        preserve_label_flips += sum(po[l] != pp[l] for l in LABELS)

        detected = po[target] == frm and pc[target] == to
        direction_detected += detected
        contrastive_failed = [name for name, ok in (("original", po[target] == frm), ("preserving", pp[target] == frm),
                                                    ("changing", pc[target] == to)) if not ok]
        contrastive_detected += not contrastive_failed
        orig_target_correct += po[target] == frm
        orig_vector_correct += po == o["expected_vector"]
        detected_given_orig_vector += detected and po == o["expected_vector"]
        nontarget_errors_on_changing += sum(pc[l] != c["expected_vector"][l] for l in LABELS if l != target)
        target_correct += pc[target] == to
        changing_exact += pc == c["expected_vector"]
        unintended = [l for l in LABELS if l != target and pc[l] != po[l]]
        unintended_label_changes += len(unintended)
        triplets_with_unintended += bool(unintended)

        per_triplet.append({
            "triplet_id": tid, "target": target, "direction": f"{frm}->{to}",
            "borderline": bool(c.get("reviewer_borderline")),
            "pred_original": vec_str(po), "pred_preserving": vec_str(pp), "pred_changing": vec_str(pc),
            "expected": [vec_str(o["expected_vector"]), vec_str(p["expected_vector"]), vec_str(c["expected_vector"])],
            "preserve_consistent": consistent, "preserve_correct": correct,
            "change_detected_in_direction": detected, "unintended_nontarget_changes": unintended,
            "contrastive_detected": not contrastive_failed, "contrastive_failed_requirements": contrastive_failed,
        })
    n = len(triplets)
    return {
        "triplets": n,
        "preservation": {
            "orig_vs_preserving_consistency": frac(preserve_consistent, n),
            "preserving_gold_vector_correct": frac(preserve_correct, n),
            "consistent_but_wrong": frac(consistent_and_wrong, n),
            "label_flips_orig_to_preserving": frac(preserve_label_flips, n * len(LABELS)),
        },
        "change": {
            "target_change_detected_in_expected_direction": frac(direction_detected, n),
            "target_change_missed": frac(n - direction_detected, n),
            "contrastive_change_detected": frac(contrastive_detected, n),
            "detected_given_original_target_correct": frac(direction_detected, orig_target_correct),
            "detected_given_original_vector_correct": frac(detected_given_orig_vector, orig_vector_correct),
            "changing_target_label_correct": frac(target_correct, n),
            "changing_gold_vector_correct": frac(changing_exact, n),
            "unintended_nontarget_label_changes": frac(unintended_label_changes, n * (len(LABELS) - 1)),
            "triplets_with_any_unintended_change": frac(triplets_with_unintended, n),
            "nontarget_errors_on_changing_vs_expected": frac(nontarget_errors_on_changing, n * (len(LABELS) - 1)),
        },
        "per_triplet": per_triplet,
    }


def score_file(paths: list[Path], samples: list[dict]) -> dict:
    results = [json.loads(p.read_text(encoding="utf-8")) for p in paths]
    result = results[0]
    if len({(r["experiment"], r["model"]) for r in results}) != 1:
        raise ValueError(f"cannot merge different conditions: {[p.name for p in paths]}")
    pred = {}
    for r in results:
        for row in r["predictions"]:
            if row["id"] in pred:
                raise ValueError(f"duplicate prediction id {row['id']}")
            pred[row["id"]] = {l: int(bool(row["predictions"][l]["detected"])) for l in LABELS}
    missing = [s["id"] for s in samples if s["id"] not in pred]
    if missing:
        raise ValueError(f"{[p.name for p in paths]}: missing predictions for {missing}")

    per_label = {
        l: score_rows([{"gold": s["expected_vector"][l], "prediction": pred[s["id"]][l]} for s in samples])
        for l in LABELS
    }
    macro_f1 = sum(m["f1"] for m in per_label.values()) / len(LABELS)
    exact = {
        v: frac(sum(pred[s["id"]] == s["expected_vector"] for s in samples if s["variant"] == v),
                sum(s["variant"] == v for s in samples))
        for v in ("original", "preserving", "changing")
    }
    exact["all"] = frac(sum(pred[s["id"]] == s["expected_vector"] for s in samples), len(samples))
    yes_rate = frac(sum(sum(v.values()) for v in pred.values() if v), len(samples) * len(LABELS))

    triplets = {}
    for s in samples:
        triplets.setdefault(s["triplet_id"], {})[s["variant"]] = s
    clean = {t: v for t, v in triplets.items() if not v["changing"].get("reviewer_borderline")}
    return {
        "file": " + ".join(p.name for p in paths),
        "experiment": result["experiment"],
        "model": result["model"],
        "model_options": result["model_options"],
        "input_sha256": " + ".join(r["input_sha256"] for r in results),
        "per_label": per_label,
        "macro_f1": macro_f1,
        "exact_vector_accuracy": exact,
        "predicted_yes_rate": yes_rate,
        "paired_all": paired_metrics(triplets, pred),
        # No reviewer_borderline flags (e.g. the evaluation set, which records review_flag instead): the
        # exclusion would equal paired_all, so it is not computed rather than presented as a sensitivity analysis.
        "paired_excluding_borderline": paired_metrics(clean, pred) if len(clean) < len(triplets) else None,
    }


def kn(m: dict) -> str:
    pct = f" ({100 * m['rate']:.0f}%)" if m["rate"] is not None else " (n/a)"
    return f"{m['k']}/{m['n']}{pct}"


def to_markdown(scores: list[dict], title: str = "Triplet pilot scores", note: str | None = None) -> str:
    cols = [f"{s['experiment']} · {s['model']}" for s in scores]
    n_ex = sum(scores[0]["per_label"][LABELS[0]][k] for k in ("tp", "fp", "fn", "tn"))
    out = [f"# {title}", "",
           "Paired metrics are k/n triplets unless noted. Borderline triplets: reviewer-flagged (see triplets.json).", "",
           *([note, ""] if note else []),
           "Definitions:",
           "- *Consistency*: the model's predicted vector for the preserving edit equals its own prediction for the original (model-relative; says nothing about correctness).",
           "- *Correctness*: the predicted vector equals the expected (human-reviewed) vector.",
           "- *Target change detected*: the model predicts the original's expected target value on the original AND the changing edit's expected target value on the changing edit.",
           "- *Contrastive change detection*: target label correct on the original (1), the same correct target value kept on the preserving edit (2), and the expected opposite value on the changing edit (3). Ordinary target change detection checks only (1) and (3).",
           "- *Unintended non-target label changes*: for each triplet, each of the 3 non-target labels counts 1 if the model's prediction for it differs between original and changing edit (model-relative). Denominator = 3 x triplets.",
           "- *Non-target errors on changing edit vs expected*: each non-target label on the changing edit counts 1 if it differs from the expected value (gold-relative).", ""]

    def table(title, rows):
        out.extend([f"## {title}", "", "| Metric | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)])
        out.extend(f"| {name} | " + " | ".join(fn(s) for s in scores) + " |" for name, fn in rows)
        out.append("")

    table(f"Per-label (all {n_ex} examples vs expected labels)", [
        *[(f"{l} P / R / F1", lambda s, l=l: "{precision:.2f} / {recall:.2f} / {f1:.2f}".format(**s["per_label"][l])) for l in LABELS],
        ("Macro-F1", lambda s: f"{s['macro_f1']:.2f}"),
        ("Predicted yes rate (label decisions)", lambda s: kn(s["predicted_yes_rate"])),
    ])
    table("Exact four-label vector accuracy", [
        (v, lambda s, v=v: kn(s["exact_vector_accuracy"][v])) for v in ("original", "preserving", "changing", "all")
    ])
    sections = [("paired_all", "all triplets")]
    if scores[0]["paired_excluding_borderline"] is not None:
        sections.append(("paired_excluding_borderline", "excluding borderline"))
    for key, scope in sections:
        table(f"Preservation ({scope})", [
            ("Original vs preserving: same prediction (consistency)", lambda s, k=key: kn(s[k]["preservation"]["orig_vs_preserving_consistency"])),
            ("Preserving: gold vector correct", lambda s, k=key: kn(s[k]["preservation"]["preserving_gold_vector_correct"])),
            ("Consistent but wrong", lambda s, k=key: kn(s[k]["preservation"]["consistent_but_wrong"])),
            ("Label flips orig→preserving (label decisions)", lambda s, k=key: kn(s[k]["preservation"]["label_flips_orig_to_preserving"])),
        ])
        table(f"Change sensitivity ({scope})", [
            ("Target change detected in expected direction", lambda s, k=key: kn(s[k]["change"]["target_change_detected_in_expected_direction"])),
            ("Target change missed", lambda s, k=key: kn(s[k]["change"]["target_change_missed"])),
            ("Contrastive change detection", lambda s, k=key: kn(s[k]["change"]["contrastive_change_detected"])),
            ("Detected, given original target label correct", lambda s, k=key: kn(s[k]["change"]["detected_given_original_target_correct"])),
            ("Detected, given original full vector correct", lambda s, k=key: kn(s[k]["change"]["detected_given_original_vector_correct"])),
            ("Changing: target label correct", lambda s, k=key: kn(s[k]["change"]["changing_target_label_correct"])),
            ("Changing: gold vector correct", lambda s, k=key: kn(s[k]["change"]["changing_gold_vector_correct"])),
            ("Unintended non-target label changes (label decisions)", lambda s, k=key: kn(s[k]["change"]["unintended_nontarget_label_changes"])),
            ("Triplets with any unintended change", lambda s, k=key: kn(s[k]["change"]["triplets_with_any_unintended_change"])),
            ("Non-target errors on changing edit vs expected (label decisions)", lambda s, k=key: kn(s[k]["change"]["nontarget_errors_on_changing_vs_expected"])),
        ])
    out.extend(["## Contrastive change detection per triplet", "",
                "ok = all three requirements met; otherwise the failed requirement(s): original / preserving / changing (target label only).", "",
                "| Triplet | Target | " + " | ".join(cols) + " |", "|---|---|" + "---|" * len(cols)])
    for i, t in enumerate(scores[0]["paired_all"]["per_triplet"]):
        cells = [s["paired_all"]["per_triplet"][i] for s in scores]
        mark = "*" if t["borderline"] else ""
        out.append(f"| {t['triplet_id']}{mark} | {t['target']} {t['direction']} | "
                   + " | ".join("ok" if c["contrastive_detected"] else "fail: " + ", ".join(c["contrastive_failed_requirements"]) for c in cells) + " |")
    out.append("")
    for s in scores:
        out.extend([f"## Per-triplet: {s['experiment']} · {s['model']}", "",
                    "| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |",
                    "|---|---|---|---|---|---|---|---|---|---|"])
        for t in s["paired_all"]["per_triplet"]:
            mark = "*" if t["borderline"] else ""
            out.append(f"| {t['triplet_id']}{mark} | {t['target']} {t['direction']} | {' / '.join(t['expected'])} | {t['pred_original']} | {t['pred_preserving']} | {t['pred_changing']} | "
                       f"{'yes' if t['preserve_consistent'] else 'no'} | {'yes' if t['preserve_correct'] else 'no'} | {'yes' if t['change_detected_in_direction'] else 'no'} | {', '.join(t['unintended_nontarget_changes']) or '-'} |")
        out.append("")
    out.append("Vectors: [criticism, defensiveness, validation, repair_attempt]. * = reviewer-flagged borderline.")
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(usage=__doc__)
    parser.add_argument("--data", type=Path, nargs="+", default=[DATA])
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    parser.add_argument("--title", default="Triplet pilot scores")
    parser.add_argument("--note", help="extra paragraph printed under the title")
    parser.add_argument("results", type=Path, nargs="+")
    args = parser.parse_args()
    samples = [s for d in args.data for s in json.loads(d.read_text(encoding="utf-8"))["samples"]]
    groups = {}
    for p in args.results:
        r = json.loads(p.read_text(encoding="utf-8"))
        groups.setdefault((r["experiment"], r["model"]), []).append(p)
    scores = [score_file(paths, samples) for paths in groups.values()]
    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "scores.json").write_text(json.dumps(scores, indent=2) + "\n", encoding="utf-8")
    if scores[0]["paired_excluding_borderline"] is None:
        args.note = ((args.note + " ") if args.note else "") + (
            "Borderline exclusion: not computed. No triplet in this dataset carries a reviewer_borderline flag "
            "(the evaluation set records review flags as review_flag), so an excluding-borderline table would equal "
            "the all-triplets table; it is omitted rather than reported as a sensitivity analysis.")
    md = to_markdown(scores, args.title, args.note)
    (out_dir / "scores.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
