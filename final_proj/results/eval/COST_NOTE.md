# Opus cost record: evaluation set

- **Approved budget at launch:** $20 (`run_eval.sh` started with `--cap 20`).
- **Cap change:** before Opus started, the cap was raised to $40 at the user's request, as headroom. The edit was made in place, and `run_log.txt` records "start claude-opus-5-5 A B (cap $40)". `usage_claude-opus-5-5.json` therefore shows `cap_usd: 40.0`.
- **Actual spend:** **$15.60**, within the original $20 budget.
  - Prompt A: $6.69. Prompt B: $8.92.
  - 630 calls (105 variants × 3 agents × 2 prompts).
  - 1,266,976 input tokens and 526,790 output tokens.
  - Prices: $4 per million input tokens, $20 per million output tokens. Effort high, max_tokens 16000.
- **Stopping and retries:** the runner never approached a cap stop, and there were no failed or retried Opus runs on the evaluation set.
- **Pilot, for reference:** $4.26 for the completed run (`final_proj/results/usage_claude-opus-5-5.json`), plus $1.20 for an earlier failed attempt (`usage_claude-opus-5-5_failed_run1.json`; its per-experiment record is empty).
- **Project total for Opus:** $15.60 + $4.26 + $1.20 = $21.06.
