# CS388 Final Project: Controlled Robustness Experiment

Question: how reliably do language models tell apart wording changes that keep the meaning of a turn from changes that alter its behavior labels in interpersonal dialogue?

Track: Behavioral Evaluation and Robustness. The paper is in `paper/`.

All CS388-specific files live in this directory. The rest of the repository is read-only reference material:

- Ontology v1.0.0 is in `poc2/ontology.json` (frozen).
- The source dialogues come from `poc2/poc2_gold.json` v1.2.1 (frozen).
- The runner is `poc2/multi_agent_cot_baseline.py`, used without changes:
  - Condition A (`--experiment A`): generic instructions, three-agent pipeline.
  - Condition B (`--experiment B`): ontology-informed instructions, same three-agent pipeline.
- Models:
  - Llama 3.2 3B and Qwen3 8B (non-thinking mode) run through Ollama at temperature 0 with seed 42.
  - Claude Opus 5.5 runs through `poc2/llm_providers.py`, with effort high.

## Status: complete

The pilot and the evaluation runs are both finished and frozen. No further inference is planned.

**Evaluation set (primary).**
- The set is `data/triplets_eval.json` v1.0.0: 35 triplets, 105 variants, drawn from 28 source dialogues. Its SHA-256 begins `a6d02317`.
- All six conditions completed with no missing predictions.
- Opus cost $15.60 (see `results/eval/COST_NOTE.md`).

**Pilot.**
- The set is `data/triplets.json`: 10 triplets and 30 variants, all from different source dialogues than the evaluation set.
- Results are reported separately from the evaluation set.

**Combined (45 triplets).**
- These results are supplementary and descriptive only.

## Layout

- `data/`: frozen triplet datasets (pilot and evaluation).
- `review/`: the human review of the triplets, completed before any evaluation.
- `scripts/`:
  - validation (`validate_triplets.py`), runners (`run_local.py`, `run_with_cost_cap.py`, `run_eval.sh`) and scoring (`score_triplets.py`);
  - report export (`export_report_data.py`) and figures (`make_figures.py`).
- `results/`:
  - pilot predictions and scores at the top level;
  - the evaluation set in `results/eval/`;
  - pooled scores in `results/combined/`.
- `report/`: chart-ready CSVs (`report/data/`) and PNG figures (`report/figures/`).
- `paper/`: the NeurIPS-format paper (`main.tex`, `main.pdf`, `refs.bib`, `figures/`, `neurips_2026.sty`).

## Submission ZIP

`../submission/cs388_final_submission.zip` is built with `scripts/make_submission_zip.sh`. It contains the report PDF, the code, the ontology, the aggregate scores, and the README in `submission_package/`, which lists what the archive includes and what it leaves out. Following the course rules, it contains no datasets, dialogue text, raw predictions, video, LaTeX source, or figures.

## Paper

`paper/main.pdf`: 7 pages, with the main text ending on page 7 and the references starting on page 7.

The paper has no appendix or NeurIPS checklist, since the course does not require them.

## Rebuilding outputs (no inference)

The `score_triplets.py`, `export_report_data.py` and `make_figures.py` scripts regenerate the scores, CSVs and figures from the saved predictions; see each script's docstring for its arguments.

To compile the paper, run `tectonic main.tex` inside `paper/`.
