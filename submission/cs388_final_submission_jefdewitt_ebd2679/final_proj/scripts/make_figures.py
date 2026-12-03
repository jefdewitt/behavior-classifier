"""Render report figures (PNG) from final_proj/report/data/*.csv. No inference.

    python final_proj/scripts/export_report_data.py && python final_proj/scripts/make_figures.py [--data DIR] [--out DIR] [--label TEXT]

Writes final_proj/report/figures/fig1..fig4 *.png. Encoding is the same in every bar figure:
one panel per model, prompt A = blue, prompt B = orange, k/n printed on each bar.
"""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "final_proj/report/data"
OUT = REPO / "final_proj/report/figures"
MODELS = ["Llama 3.2 3B", "Qwen3 8B", "Claude Opus 5.5"]
PROMPTS = {"A": ("A: generic", "#2a78d6"), "B": ("B: ontology", "#eb6834")}
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.dpi": 300,
})


def read(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def grouped_panels(fname, title, categories, value, ylabel, ymax=1.0, label=None):
    """categories: list of (key, display). value(model, prompt, key) -> rate; label(...) -> bar text."""
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7), sharey=True)
    width = 0.36
    for ax, model in zip(axes, MODELS):
        for j, (prompt, (pname, color)) in enumerate(PROMPTS.items()):
            xs = [i + (j - 0.5) * (width + 0.03) for i in range(len(categories))]
            ys = [value(model, prompt, k) for k, _ in categories]
            ax.bar(xs, ys, width, color=color, label=pname, edgecolor=SURFACE, linewidth=1)
            if label:
                for x, k, y in zip(xs, [k for k, _ in categories], ys):
                    ax.text(x, y + ymax * 0.02, label(model, prompt, k), ha="center", va="bottom", fontsize=6.5, color=INK)
        ax.set_title(model, fontsize=9.5, color=INK)
        ax.set_xticks(range(len(categories)), [d for _, d in categories], fontsize=8)
        ax.set_ylim(0, ymax * 1.12)
        ax.yaxis.grid(True, color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(length=0)
    axes[0].set_ylabel(ylabel)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper left", ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.0, 0.94))
    fig.suptitle(title, x=0.01, ha="left", fontsize=10.5, color=INK, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    fig.savefig(OUT / fname, bbox_inches="tight")
    plt.close(fig)
    print(OUT / fname)


def main():
    global DATA, OUT
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    DATA, OUT = args.data, args.out
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {(r["model"], r["prompt"], r["scope"], r["metric"]): r for r in read("summary_long.csv") if r["group"] != "exact_vector_accuracy"}
    def s(metric):
        return (lambda m, p, k=None: float(summary[(m, p, "all", metric if k is None else k)]["rate"]),
                lambda m, p, k=None: "{k}/{n}".format(**summary[(m, p, "all", metric if k is None else k)]))

    any_key = next(iter(summary))
    n_trip = summary[(any_key[0], any_key[1], "all", "contrastive_change_detected")]["n"]
    first_label = read("per_label.csv")[0]
    n_ex = sum(int(first_label[k]) for k in ("tp", "fp", "fn", "tn"))

    # Fig 1: ordinary vs contrastive change detection.
    cats = [("target_change_detected_in_expected_direction", "Ordinary"), ("contrastive_change_detected", "Contrastive")]
    grouped_panels("fig1_change_detection.png", f"Change detection: ordinary vs. contrastive (triplets, n = {n_trip})",
                   cats, lambda m, p, k: s(k)[0](m, p, k), "Share of triplets",
                   label=lambda m, p, k: s(k)[1](m, p, k))

    # Fig 3: per-label F1.
    per_label = {(r["model"], r["prompt"], r["label"]): r for r in read("per_label.csv")}
    labels = [("criticism", "Crit."), ("defensiveness", "Def."), ("validation", "Valid."), ("repair_attempt", "Repair")]
    grouped_panels("fig3_per_label_f1.png", f"Per-label F1 ({n_ex} examples)", labels,
                   lambda m, p, k: float(per_label[(m, p, k)]["f1"]), "F1",
                   label=lambda m, p, k: f"{float(per_label[(m, p, k)]['f1']):.2f}".lstrip("0").replace("1.00", "1"))

    # Fig 4: preservation consistency vs correctness.
    cats = [("orig_vs_preserving_consistency", "Consistent"), ("preserving_gold_vector_correct", "Correct"),
            ("consistent_but_wrong", "Consistent\nbut wrong")]
    grouped_panels("fig4_preservation.png", f"Preserving edits: consistency vs. correctness (triplets, n = {n_trip})",
                   cats, lambda m, p, k: s(k)[0](m, p, k), "Share of triplets",
                   label=lambda m, p, k: s(k)[1](m, p, k))

    # Fig 2: contrastive pass/fail heatmap, triplets x conditions; failed requirement(s) printed in cell.
    rows = read("per_triplet.csv")
    conds = [(m, p) for m in MODELS for p in PROMPTS]
    trips = sorted({r["triplet_id"] for r in rows})
    cell = {(r["triplet_id"], r["model"], r["prompt"]): r for r in rows}
    abbrev = {"original": "O", "preserving": "P", "changing": "C"}
    grid = [[int(cell[(t, m, p)]["contrastive_detected"]) for m, p in conds] for t in trips]
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    ax.imshow(grid, cmap=ListedColormap(["#f1f0ec", "#2a78d6"]), vmin=0, vmax=1, aspect="auto")
    for i, t in enumerate(trips):
        for j, (m, p) in enumerate(conds):
            r = cell[(t, m, p)]
            text = "pass" if r["contrastive_detected"] == "1" else "×" + ",".join(abbrev[x] for x in r["contrastive_failed"].split(";"))
            ax.text(j, i, text, ha="center", va="center", fontsize=7.5, color=SURFACE if text == "pass" else INK)
    ax.set_xticks(range(len(conds)), [f"{m.replace('Claude ', '')}\n{p}" for m, p in conds], fontsize=7.5)
    first = {t: cell[(t, MODELS[0], "A")] for t in trips}
    ax.set_yticks(range(len(trips)), [f"{t}{'*' if first[t]['borderline'] == '1' else ''}  {first[t]['target'].replace('_attempt', '')} {first[t]['direction'].replace('->', '→')}" for t in trips], fontsize=7.5)
    ax.set_xticks([x - 0.5 for x in range(1, len(conds))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(trips))], minor=True)
    ax.grid(which="minor", color=SURFACE, linewidth=2)
    ax.tick_params(which="both", length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    ax.xaxis.tick_top()
    ax.set_title("Contrastive change detection by triplet", loc="left", fontsize=10.5, color=INK, fontweight="bold", pad=34)
    fig.text(0.01, 0.01, "×O / ×P / ×C = target label wrong on original / preserving / changing edit.  * = reviewer-flagged borderline.",
             fontsize=7, color=INK2)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / "fig2_contrastive_heatmap.png", bbox_inches="tight")
    plt.close(fig)
    print(OUT / "fig2_contrastive_heatmap.png")


if __name__ == "__main__":
    main()
