"""Supplementary metrics computed from saved evaluation predictions (no inference).

- Trivial reference points: an all-"no" predictor and a prevalence-matched random predictor.
- 95% cluster-bootstrap intervals for contrastive detection (resampling source dialogues).
- Exact McNemar tests for prompt B vs. A on contrastive detection (paired by triplet).
- Opus judge confidence on repair-attempt true vs. false positives.

Usage (from final_proj/):  python scripts/extra_metrics.py
Writes results/eval/extra_metrics.json.
"""
import csv
import json
import random
from collections import defaultdict
from math import comb

LABELS = ["criticism", "defensiveness", "validation", "repair_attempt"]
MODELS = {"llama3.2": "Llama 3.2 3B", "qwen3-8b": "Qwen3 8B", "claude-opus-5-5": "Claude Opus 5.5"}

samples = json.load(open("data/triplets_eval.json"))["samples"]
vec = {s["id"]: [s["expected_vector"][l] for l in LABELS] for s in samples}
source = {s["triplet_id"]: s["source_id"] for s in samples}
target = {s["triplet_id"]: s["edit_target_label"] for s in samples if s["edit_target_label"]}
triplets = sorted(source)
out = {}

# All-no predictor.
pres_zero = sum(1 for t in triplets if not any(vec[t + "_preserving"]))
out["all_no"] = {
    "macro_f1": 0.0,
    "exact_vector": sum(1 for v in vec.values() if not any(v)),
    "yes_rate": 0.0,
    "preserving_consistent": len(triplets),
    "preserving_correct": pres_zero,
    "consistent_but_wrong": len(triplets) - pres_zero,
    "target_change_detected": 0,
    "contrastive_detected": 0,
    "unintended_nontarget_changes": 0,
}

# Prevalence-matched random predictor: expected contrastive detections.
p = sum(map(sum, vec.values())) / (len(vec) * len(LABELS))
expected = 0.0
for t in triplets:
    y = vec[t + "_original"][LABELS.index(target[t])]
    p_right_o = p if y else 1 - p  # original and preserving share the reference value
    p_right_c = 1 - p if y else p
    expected += p_right_o * p_right_o * p_right_c
out["random_prevalence"] = {"prevalence": round(p, 3), "expected_contrastive": round(expected, 2)}

# Contrastive detection per condition and triplet.
contrastive = defaultdict(dict)
for r in csv.DictReader(open("report/data/eval/per_triplet.csv")):
    contrastive[r["condition"]][r["triplet_id"]] = int(r["contrastive_detected"])

rng = random.Random(0)
groups = defaultdict(list)
for t in triplets:
    groups[source[t]].append(t)
sources = sorted(groups)
out["contrastive_cluster_bootstrap_95"] = {}
for cond, d in contrastive.items():
    stats = []
    for _ in range(10000):
        draw = [t for s in rng.choices(sources, k=len(sources)) for t in groups[s]]
        stats.append(sum(d[t] for t in draw) / len(draw))
    stats.sort()
    out["contrastive_cluster_bootstrap_95"][cond] = {
        "k": sum(d.values()), "n": len(d), "lo": round(stats[249], 2), "hi": round(stats[9749], 2)}


def mcnemar_exact(wins, losses):
    n, k = wins + losses, min(wins, losses)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


out["mcnemar_B_vs_A"] = {}
for name in MODELS.values():
    a, b = contrastive[name + " / A"], contrastive[name + " / B"]
    wins = sum(1 for t in triplets if b[t] and not a[t])
    losses = sum(1 for t in triplets if a[t] and not b[t])
    out["mcnemar_B_vs_A"][name] = {"B_wins": wins, "B_losses": losses, "p": round(mcnemar_exact(wins, losses), 3)}

# Opus judge confidence on repair-attempt decisions. Opus reports confidence in its verdict
# for both "yes" and "no" decisions; the small models do not use the field consistently.
out["opus_repair_confidence"] = {}
for prompt in "AB":
    preds = json.load(open(f"results/eval/cond_{prompt}_claude-opus-5-5.json"))["predictions"]
    tp, fp = [], []
    for r in preds:
        v = r["predictions"]["repair_attempt"]
        if v["detected"]:
            (tp if vec[r["id"]][3] else fp).append(float(v["confidence"]))
    out["opus_repair_confidence"][prompt] = {
        "tp_n": len(tp), "tp_mean": round(sum(tp) / len(tp), 2),
        "fp_n": len(fp), "fp_mean": round(sum(fp) / len(fp), 2)}

json.dump(out, open("results/eval/extra_metrics.json", "w"), indent=2)
print(json.dumps(out, indent=2))

# Figure: contrastive detection with 95% cluster-bootstrap intervals.
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

colors = {"A": "#2a78d6", "B": "#eb6834"}
names = {"A": "A: generic", "B": "B: ontology"}
order = list(MODELS.values())
fig, ax = plt.subplots(figsize=(5.5, 1.75), dpi=200)
for i, m in enumerate(order):
    for prompt, offset in (("A", 0.15), ("B", -0.15)):
        c = out["contrastive_cluster_bootstrap_95"][f"{m} / {prompt}"]
        y = len(order) - 1 - i + offset
        ax.plot([c["lo"], c["hi"]], [y, y], color=colors[prompt], lw=2, solid_capstyle="round")
        ax.plot(c["k"] / c["n"], y, "o", ms=6, color=colors[prompt], mec="white", mew=1.5,
                label=names[prompt] if i == 0 else None)
        ax.text(c["hi"] + 0.015, y, f'{c["k"]}/{c["n"]}', va="center", fontsize=7, color="#333")
chance = out["random_prevalence"]["expected_contrastive"] / len(triplets)
ax.axvline(chance, color="#999", lw=1, ls="--")
ax.text(chance + 0.01, -0.4, "random guessing", fontsize=7, color="#777", va="center")
ax.set_yticks(range(len(order)))
ax.set_yticklabels(order[::-1], fontsize=8)
ax.set_xlim(0, 1.1)
ax.set_ylim(-0.55, 2.35)
ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
ax.tick_params(axis="x", labelsize=7)
ax.tick_params(axis="y", length=0)
ax.set_xlabel("Contrastive change detection (share of 35 triplets), 95% bootstrap interval", fontsize=7.5)
ax.grid(axis="x", color="#e5e5e5", lw=0.6)
ax.set_axisbelow(True)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.legend(fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=2, handletextpad=0.3)
fig.tight_layout()
for path in ("report/figures/eval/fig5_contrastive_ci.png", "paper/figures/eval_fig5_contrastive_ci.png"):
    fig.savefig(path)
