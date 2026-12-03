# CS388 Final Project: Rewording or Changing the Behavior?

Jef Dewitt. Track: Behavioral Evaluation and Robustness.

The report is `cs388_final_report.pdf`. The unlisted YouTube link to the video is at the top of page 1.

## What is in this archive

```
cs388_final_report.pdf          the report (all results are reported here)
README.md                       this file
requirements.txt                Python packages
final_proj/scripts/             code written for this study
pipeline/                       classification pipeline, prompts and ontology (reused unchanged)
annotation_study/               agreement scoring for the two-annotator study (reused unchanged)
```

**Code** (`final_proj/scripts/`)

| File | Purpose |
|---|---|
| `validate_triplets.py` | Runs the 18 structural rules (1,717 checks) on a triplet set. |
| `run_eval.sh` | Runs all six conditions in order and checks the dataset SHA-256 before the first model and after each model. |
| `run_local.py` | Runs Llama 3.2 3B and Qwen3 8B through Ollama (temperature 0, seed 42, Qwen thinking off). |
| `run_with_cost_cap.py` | Runs Claude Opus 5.5 through the Anthropic API with a spending cap. |
| `score_triplets.py` | Computes every metric in the report (F1, exact-vector accuracy, preservation, target and contrastive change detection, unintended changes). |
| `export_report_data.py`, `make_figures.py` | Write the CSV tables and figures from the scores. |
| `extra_metrics.py` | Always-no and random baselines, bootstrap intervals, B-vs-A wins and losses, and Figure 1. |
| `analysis_details.py` | The remaining counts in the paper: the repair share of false positives (Table 3), the repair-attempt originals (15/24 vs. 29/186), triplets failing in every condition, Opus B's failures, and the criticism-removal results. Written after the analysis so these counts can be rerun; it recomputes them from the saved score tables and its output matches the paper. |

**Pipeline, prompts and configuration** (`pipeline/`)

This folder was `poc2/` in the project repository, from an earlier iteration of the project. It is renamed here for clarity. The only code change is the folder name in four path lines (`run_local.py`, `run_with_cost_cap.py`, `score_triplets.py`, `validate_triplets.py`). The `poc2-...` prompt version strings that the pipeline records are unchanged.

| File | Purpose |
|---|---|
| `multi_agent_cot_baseline.py` | The extractor, skeptic and judge pipeline. All prompts are in this file. Prompt A uses the generic instructions; prompt B adds the ontology's definitions and criteria. |
| `llm_providers.py` | Model connections and sampling settings (Ollama: temperature 0, seed 42; Opus: effort high, max_tokens 16000). |
| `visualize_experiments.py` | Scoring helpers imported by `score_triplets.py`. |
| `ontology.json` | Ontology v1.0.0: definitions and inclusion and exclusion criteria for the four labels. |

**Two-annotator study** (`annotation_study/`)

`score_annotations.py` computes the Cohen's kappa values cited in Section 8.1 (repair attempt 0.35, validation 0.86). It comes from an earlier iteration of the project (`poc3/pilot/` in the repository) and is unchanged. It reads the annotation files from folders next to itself.

## Running the code

Reproducing the experiments requires the datasets listed under "Intentionally excluded" below, which are not in this archive. With those files placed at the paths shown, the steps below rerun the study.

Python 3.13 and `pip install -r requirements.txt`. Ollama with `llama3.2` and `qwen3:8b` pulled. For Opus, put `ANTHROPIC_API_KEY=...` in a `.env` file at the archive root. Run commands from the archive root; the scripts find each other through the `final_proj/` and `pipeline/` folder layout, so keep it as is. The steps write their outputs to `final_proj/results/` and `final_proj/report/`.

1. `python final_proj/scripts/validate_triplets.py final_proj/data/triplets_eval.json`
2. `bash final_proj/scripts/run_eval.sh`
3. `python final_proj/scripts/score_triplets.py --data final_proj/data/triplets_eval.json --out-dir final_proj/results/eval final_proj/results/eval/cond_*.json`
4. `python final_proj/scripts/export_report_data.py --scores-dir final_proj/results/eval --out final_proj/report/data/eval`
5. `cd final_proj && python scripts/extra_metrics.py` (create `report/figures/eval/` and `paper/figures/` first)
6. `cd final_proj && python scripts/analysis_details.py`
7. `python annotation_study/score_annotations.py` (needs the annotation files listed below)

## Intentionally excluded

Following the course rules, this archive contains only the report and the code. Datasets and generated results are left out on purpose.

**Datasets** (needed to rerun any step):

- `pipeline/poc2_gold.json`: the 44 source dialogues.
- `final_proj/data/triplets_eval.json` and `final_proj/data/triplets.json`: the evaluation and pilot triplet sets.
- `final_proj/scripts/build_eval_triplets.py`: the script that built the evaluation set from the source dialogues. It is left out because the edited focal turns are written into it.
- The human review notes, which quote the dialogues.
- `annotation_study/annotations/` and `annotation_study/annotation_key/`: the two annotators' label sheets and the blind-ID key for the 16 study dialogues.

**Generated results** (produced by the steps above; the numbers are reported in the paper):

- `final_proj/results/`: raw model predictions (which contain the dialogue text), scores, run logs and API cost records.
- `final_proj/report/`: score tables and figures.

Also left out: the LaTeX source, video, credentials, and files from earlier project iterations that this study does not use.
