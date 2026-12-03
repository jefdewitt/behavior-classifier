#!/usr/bin/env bash
# Run all six conditions on the frozen evaluation set: local models first, then Opus under a cost cap (see results/eval/COST_NOTE.md).
# Verifies the dataset SHA-256 before and after each model. Stops on the first failure.
set -euo pipefail
cd "$(dirname "$0")/../.."

DATA=final_proj/data/triplets_eval.json
OUT=final_proj/results/eval
EXPECTED=a6d02317df8ecea804d53633f7cb6885dac58b7fc3bbc7d81a4653b478571519
mkdir -p "$OUT"
LOG="$OUT/run_log.txt"

check_hash() {
  local h; h=$(shasum -a 256 "$DATA" | cut -d' ' -f1)
  echo "$(date '+%F %T') sha256 $1: $h" | tee -a "$LOG"
  [ "$h" = "$EXPECTED" ] || { echo "HASH MISMATCH ($1); stopping." | tee -a "$LOG"; exit 2; }
}

check_hash "before llama3.2"
echo "$(date '+%F %T') start llama3.2 A B" | tee -a "$LOG"
python final_proj/scripts/run_local.py --model llama3.2 --input "$DATA" --out-dir "$OUT" --experiments A B
check_hash "after llama3.2"

echo "$(date '+%F %T') start qwen3:8b A B (no-think)" | tee -a "$LOG"
python final_proj/scripts/run_local.py --model qwen3:8b --no-think --input "$DATA" --out-dir "$OUT" --experiments A B
check_hash "after qwen3:8b"

echo "$(date '+%F %T') start claude-opus-5-5 A B (cap \$40)" | tee -a "$LOG"
python final_proj/scripts/run_with_cost_cap.py --cap 40 --input "$DATA" --out-dir "$OUT" --experiments A B
check_hash "after claude-opus-5-5"
echo "$(date '+%F %T') all six conditions complete" | tee -a "$LOG"
