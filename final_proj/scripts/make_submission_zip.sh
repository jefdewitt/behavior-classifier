#!/usr/bin/env bash
# Build the CS388 submission ZIP (course spec Section 4): report PDF + code + README.
# No datasets, generated results, dialogue text, video, credentials, LaTeX source or figures.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
OUT="$REPO/submission/cs388_final_submission.zip"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
cd "$REPO"

files=(
  final_proj/scripts/validate_triplets.py
  final_proj/scripts/run_eval.sh final_proj/scripts/run_local.py final_proj/scripts/run_with_cost_cap.py
  final_proj/scripts/score_triplets.py final_proj/scripts/export_report_data.py
  final_proj/scripts/make_figures.py final_proj/scripts/extra_metrics.py
  final_proj/scripts/analysis_details.py
  poc2/multi_agent_cot_baseline.py poc2/llm_providers.py poc2/visualize_experiments.py poc2/ontology.json
)
for f in "${files[@]}"; do mkdir -p "$STAGE/$(dirname "$f")"; cp -p "$f" "$STAGE/$f"; done
# Rename poc2/ to pipeline/ in the archive only (the repository is unchanged) and update the
# four path lines that name the folder.
mv "$STAGE/poc2" "$STAGE/pipeline"
# The kappa script from the two-annotator study (poc3/pilot/ in the repository), unchanged.
mkdir -p "$STAGE/annotation_study"
cp -p poc3/pilot/score_annotations.py "$STAGE/annotation_study/"
for f in run_local.py run_with_cost_cap.py score_triplets.py; do
  sed -i '' 's|REPO / "poc2"|REPO / "pipeline"|' "$STAGE/final_proj/scripts/$f"
done
sed -i '' 's|REPO / "poc2/poc2_gold.json"|REPO / "pipeline/poc2_gold.json"|' "$STAGE/final_proj/scripts/validate_triplets.py"
if grep -rn 'REPO / "poc2' "$STAGE/final_proj/scripts"; then echo "poc2 path left in staged scripts"; exit 1; fi
cp final_proj/submission_package/README.md final_proj/submission_package/requirements.txt "$STAGE/"
cp final_proj/paper/main.pdf "$STAGE/cs388_final_report.pdf"

mkdir -p "$REPO/submission"
rm -f "$OUT"
(cd "$STAGE" && zip -q -X -r "$OUT" .)
echo "$OUT"
unzip -l "$OUT" | tail -1
