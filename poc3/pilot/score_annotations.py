"""Score blind pilot annotations: inter-annotator agreement and set constructability.

Reads annotator CSVs from poc3/pilot/annotations/ (focal_only_<initials>.csv and
full_context_<initials>.csv) and the blind-ID key in annotation_key/. Prints a report;
writes nothing. Run from the repository root:

    python poc3/pilot/score_annotations.py
"""

import argparse
import csv
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

PILOT_DIR = Path(__file__).resolve().parent
LABELS = ("criticism", "defensiveness", "validation", "repair_attempt")
VALID = {"focal_only": {"yes", "no", "needs_context"}, "full_context": {"yes", "no"}}
VALUE_COLUMN = "answer"


def load_annotations(directory: Path, sheet: str, item_ids: set[str]) -> dict[str, dict[tuple[str, str], str]]:
    """Return {annotator: {(item_id, label): value}}, validating completeness."""
    annotators = {}
    for path in sorted(directory.glob(f"{sheet}_*.csv")):
        answers = {}
        with path.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                value = row[VALUE_COLUMN].strip().lower()
                if value not in VALID[sheet]:
                    raise ValueError(f"{path.name}: {row['item_id']}/{row['label']}: invalid value {value!r}")
                answers[(row["item_id"], row["label"])] = value
        missing = {(i, label) for i in item_ids for label in LABELS} - answers.keys()
        if missing:
            raise ValueError(f"{path.name}: {len(missing)} unanswered rows, e.g. {sorted(missing)[0]}")
        annotators[path.stem.removeprefix(f"{sheet}_")] = answers
    return annotators


def cohen_kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    count_a, count_b = Counter(a), Counter(b)
    expected = sum(count_a[c] * count_b[c] for c in set(a) | set(b)) / (n * n)
    return None if expected == 1 else (observed - expected) / (1 - expected)


def agreement_table(annotators: dict, item_ids: list[str]) -> None:
    pairs = list(combinations(sorted(annotators), 2))
    if not pairs:
        print("  Agreement needs at least two annotators.")
        return
    print("  | Label | Observed agreement | Cohen's kappa (mean over pairs) |")
    print("  | --- | --- | --- |")
    for label in LABELS:
        observed, kappas = [], []
        for x, y in pairs:
            a = [annotators[x][(i, label)] for i in item_ids]
            b = [annotators[y][(i, label)] for i in item_ids]
            observed.append(sum(p == q for p, q in zip(a, b)) / len(a))
            kappa = cohen_kappa(a, b)
            if kappa is not None:
                kappas.append(kappa)
        kappa_text = f"{sum(kappas) / len(kappas):.2f}" if kappas else "n/a (no variation)"
        print(f"  | {label} | {sum(observed) / len(observed):.2f} | {kappa_text} |")


def majority(annotators: dict, item_id: str, label: str) -> str:
    votes = Counter(answers[(item_id, label)] for answers in annotators.values())
    (top, top_count), *rest = votes.most_common()
    return "tie" if rest and rest[0][1] == top_count else top


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--annotations", type=Path, default=PILOT_DIR / "annotations")
    parser.add_argument("--key", type=Path, default=PILOT_DIR / "annotation_key" / "annotation_key.json")
    args = parser.parse_args()

    key = json.loads(args.key.read_text(encoding="utf-8"))
    focal_ids, full_ids = sorted(key["focal_only"]), sorted(key["full_context"])
    focal = load_annotations(args.annotations, "focal_only", set(focal_ids))
    full = load_annotations(args.annotations, "full_context", set(full_ids))
    if not full:
        raise SystemExit(f"No full_context_*.csv files in {args.annotations}")
    print(f"Annotators: focal-only {sorted(focal) or 'none'}; full-context {sorted(full)}\n")

    print("## Full-context agreement\n")
    agreement_table(full, full_ids)

    print("\n## Majority vote vs proposed gold (full context)\n")
    matches = Counter()
    for item_id in full_ids:
        gold = set(key["full_context"][item_id]["proposed_gold"])
        for label in LABELS:
            vote = majority(full, item_id, label)
            matches[label] += vote == ("yes" if label in gold else "no")
    for label in LABELS:
        print(f"  {label}: {matches[label]}/{len(full_ids)} items match")

    print("\n## Constructability by set\n")
    print("  Focal-only: majority judgment on the set's construct label (contrast sets should be needs_context).")
    print("  Full context: majority on the construct label per variant, against proposed gold.\n")
    print("  | Set | Type | Construct | Focal-only | Variants: majority (proposed) | Gold status | Outcome |")
    print("  | --- | --- | --- | --- | --- | --- | --- |")
    focal_by_set = {entry["set_id"]: item_id for item_id, entry in key["focal_only"].items()}
    by_set = {}
    for item_id, entry in key["full_context"].items():
        by_set.setdefault(entry["set_id"], []).append((entry["variant_id"], item_id, entry))
    for set_id in sorted(by_set):
        variants = sorted(by_set[set_id])
        set_type, construct = variants[0][2]["set_type"], variants[0][2]["construct"]
        focal_vote = majority(focal, focal_by_set[set_id], construct) if focal else "—"
        cells, all_match, votes, proposals = [], True, set(), set()
        for variant_id, item_id, entry in variants:
            vote = majority(full, item_id, construct)
            proposed = "yes" if construct in entry["proposed_gold"] else "no"
            all_match &= vote == proposed
            votes.add(vote)
            proposals.add(proposed)
            cells.append(f"{variant_id.split('-')[1]} {vote} ({proposed})")
        statuses = sorted({entry["gold_status"] for _, _, entry in variants} - {"proposed"}) or ["proposed"]
        ambiguous_alone = focal_vote == "needs_context" if focal else True
        if set_type == "control":
            outcome = "stable" if all_match else "unstable"
        elif len(proposals) == 1:  # probe: no difference proposed
            outcome = "probe: no difference confirmed" if all_match else "probe: annotators differ from proposal"
        elif all_match and ambiguous_alone:
            outcome = "context-dependent (confirmed)"
        elif all_match:
            outcome = "contrast confirmed, but not ambiguous alone"
        else:
            outcome = "contrast not confirmed"
        print(f"  | {set_id} | {set_type} | {construct} | {focal_vote} | {'; '.join(cells)} | {', '.join(statuses)} | {outcome} |")

    if focal:
        print("\n## Focal-only agreement\n")
        agreement_table(focal, focal_ids)


if __name__ == "__main__":
    main()
