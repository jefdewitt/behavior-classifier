# Evaluation set scores (35 triplets, 105 variants; triplets_eval.json v1.0.0)

Paired metrics are k/n triplets unless noted. Borderline triplets: reviewer-flagged (see triplets.json).

Borderline exclusion: not computed. No triplet in this dataset carries a reviewer_borderline flag (the evaluation set records review flags as review_flag), so an excluding-borderline table would equal the all-triplets table; it is omitted rather than reported as a sensitivity analysis.

Definitions:
- *Consistency*: the model's predicted vector for the preserving edit equals its own prediction for the original (model-relative; says nothing about correctness).
- *Correctness*: the predicted vector equals the expected (human-reviewed) vector.
- *Target change detected*: the model predicts the original's expected target value on the original AND the changing edit's expected target value on the changing edit.
- *Contrastive change detection*: target label correct on the original (1), the same correct target value kept on the preserving edit (2), and the expected opposite value on the changing edit (3). Ordinary target change detection checks only (1) and (3).
- *Unintended non-target label changes*: for each triplet, each of the 3 non-target labels counts 1 if the model's prediction for it differs between original and changing edit (model-relative). Denominator = 3 x triplets.
- *Non-target errors on changing edit vs expected*: each non-target label on the changing edit counts 1 if it differs from the expected value (gold-relative).

## Per-label (all 105 examples vs expected labels)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| criticism P / R / F1 | 0.33 / 0.80 / 0.47 | 0.28 / 1.00 / 0.43 | 0.36 / 1.00 / 0.53 | 0.67 / 0.93 / 0.78 | 0.79 / 1.00 / 0.88 | 0.83 / 1.00 / 0.91 |
| defensiveness P / R / F1 | 0.28 / 0.77 / 0.41 | 0.23 / 0.85 / 0.37 | 0.36 / 1.00 / 0.53 | 1.00 / 0.38 / 0.56 | 0.68 / 1.00 / 0.81 | 0.72 / 1.00 / 0.84 |
| validation P / R / F1 | 0.25 / 0.69 / 0.37 | 0.16 / 0.85 / 0.28 | 0.26 / 0.92 / 0.40 | 0.60 / 0.92 / 0.73 | 0.52 / 1.00 / 0.68 | 0.93 / 1.00 / 0.96 |
| repair_attempt P / R / F1 | 0.18 / 1.00 / 0.30 | 0.21 / 0.93 / 0.34 | 0.24 / 0.93 / 0.38 | 0.35 / 0.86 / 0.50 | 0.32 / 1.00 / 0.48 | 0.50 / 1.00 / 0.67 |
| Macro-F1 | 0.39 | 0.35 | 0.46 | 0.64 | 0.72 | 0.84 |
| Predicted yes rate (label decisions) | 186/420 (44%) | 230/420 (55%) | 180/420 (43%) | 80/420 (19%) | 107/420 (25%) | 78/420 (19%) |

## Exact four-label vector accuracy

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| original | 1/35 (3%) | 0/35 (0%) | 7/35 (20%) | 21/35 (60%) | 21/35 (60%) | 28/35 (80%) |
| preserving | 5/35 (14%) | 0/35 (0%) | 5/35 (14%) | 23/35 (66%) | 23/35 (66%) | 27/35 (77%) |
| changing | 5/35 (14%) | 1/35 (3%) | 5/35 (14%) | 23/35 (66%) | 20/35 (57%) | 28/35 (80%) |
| all | 11/105 (10%) | 1/105 (1%) | 17/105 (16%) | 67/105 (64%) | 64/105 (61%) | 83/105 (79%) |

## Preservation (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Original vs preserving: same prediction (consistency) | 17/35 (49%) | 24/35 (69%) | 24/35 (69%) | 32/35 (91%) | 29/35 (83%) | 34/35 (97%) |
| Preserving: gold vector correct | 5/35 (14%) | 0/35 (0%) | 5/35 (14%) | 23/35 (66%) | 23/35 (66%) | 27/35 (77%) |
| Consistent but wrong | 16/35 (46%) | 24/35 (69%) | 21/35 (60%) | 11/35 (31%) | 8/35 (23%) | 7/35 (20%) |
| Label flips orig→preserving (label decisions) | 36/140 (26%) | 16/140 (11%) | 15/140 (11%) | 3/140 (2%) | 6/140 (4%) | 1/140 (1%) |

## Change sensitivity (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Target change detected in expected direction | 14/35 (40%) | 15/35 (43%) | 14/35 (40%) | 24/35 (69%) | 27/35 (77%) | 32/35 (91%) |
| Target change missed | 21/35 (60%) | 20/35 (57%) | 21/35 (60%) | 11/35 (31%) | 8/35 (23%) | 3/35 (9%) |
| Contrastive change detection | 10/35 (29%) | 15/35 (43%) | 13/35 (37%) | 24/35 (69%) | 26/35 (74%) | 32/35 (91%) |
| Detected, given original target label correct | 14/22 (64%) | 15/26 (58%) | 14/25 (56%) | 24/28 (86%) | 27/32 (84%) | 32/33 (97%) |
| Detected, given original full vector correct | 0/1 (0%) | 0/0 (n/a) | 2/7 (29%) | 18/21 (86%) | 16/21 (76%) | 27/28 (96%) |
| Changing: target label correct | 26/35 (74%) | 22/35 (63%) | 23/35 (66%) | 31/35 (89%) | 30/35 (86%) | 34/35 (97%) |
| Changing: gold vector correct | 5/35 (14%) | 1/35 (3%) | 5/35 (14%) | 23/35 (66%) | 20/35 (57%) | 28/35 (80%) |
| Unintended non-target label changes (label decisions) | 28/105 (27%) | 42/105 (40%) | 32/105 (30%) | 11/105 (10%) | 20/105 (19%) | 10/105 (10%) |
| Triplets with any unintended change | 17/35 (49%) | 24/35 (69%) | 20/35 (57%) | 8/35 (23%) | 13/35 (37%) | 9/35 (26%) |
| Non-target errors on changing edit vs expected (label decisions) | 34/105 (32%) | 52/105 (50%) | 30/105 (29%) | 12/105 (11%) | 15/105 (14%) | 7/105 (7%) |

## Contrastive change detection per triplet

ok = all three requirements met; otherwise the failed requirement(s): original / preserving / changing (target label only).

| Triplet | Target | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | fail: changing | fail: changing | ok | ok | ok | ok |
| E02 | criticism 1->0 | fail: preserving | fail: changing | fail: changing | ok | ok | ok |
| E03 | criticism 1->0 | fail: changing | fail: changing | fail: changing | ok | fail: changing | ok |
| E04 | criticism 1->0 | fail: original | ok | fail: changing | ok | ok | ok |
| E05 | criticism 1->0 | fail: preserving, changing | fail: changing | fail: changing | ok | ok | ok |
| E06 | criticism 1->0 | fail: changing | ok | fail: changing | ok | ok | ok |
| E07 | criticism 0->1 | ok | ok | ok | fail: changing | ok | ok |
| E08 | criticism 0->1 | fail: preserving | fail: original, preserving | fail: original, preserving | ok | ok | ok |
| E09 | criticism 0->1 | fail: original | fail: original, preserving | fail: original, preserving | ok | ok | ok |
| E10 | defensiveness 1->0 | fail: original, changing | ok | ok | fail: original, preserving | ok | ok |
| E11 | defensiveness 1->0 | ok | ok | fail: changing | fail: original | fail: changing | ok |
| E12 | defensiveness 1->0 | ok | ok | fail: changing | ok | ok | ok |
| E13 | defensiveness 1->0 | fail: preserving | fail: changing | ok | fail: original, preserving | fail: changing | ok |
| E14 | defensiveness 0->1 | ok | ok | ok | ok | ok | ok |
| E15 | defensiveness 0->1 | fail: changing | fail: changing | fail: original, preserving | fail: changing | ok | ok |
| E16 | defensiveness 0->1 | fail: original | fail: changing | ok | fail: changing | ok | ok |
| E17 | defensiveness 0->1 | fail: original | ok | ok | fail: changing | ok | ok |
| E18 | defensiveness 0->1 | fail: original, preserving | fail: original, preserving | fail: original, preserving | ok | ok | ok |
| E19 | validation 1->0 | fail: preserving | fail: original, preserving, changing | ok | ok | ok | ok |
| E20 | validation 1->0 | ok | ok | ok | ok | ok | ok |
| E21 | validation 1->0 | fail: original | fail: changing | fail: changing | ok | ok | ok |
| E22 | validation 1->0 | fail: original, preserving | fail: changing | fail: original, changing | fail: original | ok | ok |
| E23 | validation 1->0 | fail: changing | fail: changing | fail: changing | ok | ok | ok |
| E24 | validation 0->1 | fail: original, preserving | ok | fail: original, preserving | ok | ok | ok |
| E25 | validation 0->1 | fail: original, preserving | fail: original, preserving | fail: preserving | fail: original, preserving | ok | ok |
| E27 | validation 0->1 | ok | fail: original, preserving | fail: original, preserving | ok | fail: preserving | ok |
| E28 | repair_attempt 1->0 | ok | fail: changing | fail: changing | ok | ok | ok |
| E29 | repair_attempt 1->0 | ok | ok | ok | ok | ok | ok |
| E30 | repair_attempt 1->0 | fail: changing | ok | ok | ok | fail: changing | ok |
| E31 | repair_attempt 1->0 | fail: changing | ok | fail: preserving, changing | fail: original, preserving | ok | ok |
| E32 | repair_attempt 1->0 | ok | ok | ok | ok | fail: changing | fail: changing |
| E33 | repair_attempt 0->1 | ok | ok | ok | ok | ok | ok |
| E34 | repair_attempt 0->1 | fail: original, preserving | fail: original, preserving | fail: original, preserving | fail: original, preserving | fail: original, preserving | fail: original, preserving |
| E35 | repair_attempt 0->1 | fail: original, preserving | fail: original, preserving | fail: original, preserving | ok | fail: original, preserving | ok |
| E36 | repair_attempt 0->1 | fail: original, preserving | fail: original, preserving, changing | fail: original, preserving | ok | fail: original, preserving | fail: original, preserving |

## Per-triplet: A · llama3.2

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,1] | [1,1,0,1] | [1,0,0,1] | yes | no | no | defensiveness |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,1] | [0,1,1,1] | [0,0,0,0] | no | no | yes | defensiveness, repair_attempt |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,0,0,0] | [1,0,0,1] | no | yes | no | defensiveness, repair_attempt |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [0,1,0,1] | [1,1,0,1] | [0,0,1,1] | no | no | no | defensiveness, validation |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [0,0,0,1] | [1,0,1,1] | no | no | no | defensiveness, validation, repair_attempt |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,0,0,1] | yes | no | no | defensiveness, repair_attempt |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,1,1] | [0,0,1,1] | [1,0,1,1] | yes | no | yes | - |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,1] | [1,1,0,1] | [1,0,0,1] | no | no | yes | - |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [1,1,0,0] | [0,0,0,0] | [1,1,0,0] | no | yes | no | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,0,1,1] | [1,1,0,0] | [0,1,0,1] | no | no | no | validation |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,1] | [1,1,0,0] | [0,0,0,1] | no | no | yes | - |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,1] | [1,1,0,0] | [0,0,0,1] | no | no | yes | criticism |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,1] | [0,0,0,1] | [0,0,1,1] | no | no | yes | criticism, validation |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,1] | yes | no | yes | - |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,1,0,1] | [0,0,0,1] | [0,1,0,1] | no | no | no | - |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,1,0,1] | [0,0,0,0] | [0,1,0,0] | no | yes | no | criticism, repair_attempt |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,1,1,1] | [0,1,0,0] | [0,0,0,1] | no | no | yes | criticism, defensiveness |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,0,0] | [1,0,1,1] | [0,0,0,1] | no | no | no | repair_attempt |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | no | no | defensiveness |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,0,1] | [0,0,1,1] | yes | no | yes | - |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,0] | yes | no | yes | validation |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,0,1,1] | [0,0,0,1] | [1,0,0,0] | no | yes | yes | validation |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,1,1,1] | [0,0,1,1] | no | no | no | - |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,0,0,1] | [1,1,1,1] | [1,0,0,0] | no | no | yes | - |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [1,1,0,0] | [1,1,0,0] | [0,0,0,1] | yes | no | yes | criticism, defensiveness |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | no | no | - |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,1,0,1] | [0,0,0,1] | [0,0,1,1] | no | no | no | defensiveness, validation |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |

## Per-triplet: B · llama3.2

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,1,0] | [1,1,1,0] | [1,1,1,1] | yes | no | no | repair_attempt |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,1,1] | yes | no | no | validation, repair_attempt |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,1,1] | [1,1,0,0] | [0,0,1,0] | no | no | yes | defensiveness, repair_attempt |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,1,0] | [1,1,0,0] | [1,0,1,1] | no | no | no | defensiveness, repair_attempt |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,1] | yes | no | yes | repair_attempt |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,1,1] | [0,0,1,1] | [1,1,1,1] | yes | no | yes | defensiveness |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [1,0,1,1] | [1,1,0,0] | [1,1,0,0] | no | no | no | defensiveness, validation, repair_attempt |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,0,1] | yes | no | yes | criticism, repair_attempt |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,1,1] | [1,1,0,0] | [0,0,1,1] | no | no | yes | criticism |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, validation, repair_attempt |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,1,0] | yes | no | no | validation |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,1,1] | [1,1,0,0] | yes | no | yes | criticism, validation, repair_attempt |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,0,1,1] | [0,0,1,1] | [0,0,1,1] | no | no | no | criticism |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,0,1,1] | [0,0,1,1] | [1,1,0,0] | no | no | yes | validation, repair_attempt |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,1,0] | yes | no | no | criticism |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,0,1,1] | [1,0,1,1] | [0,0,1,1] | yes | no | no | criticism |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,1,1,0] | [1,0,1,1] | [1,1,1,0] | no | no | no | - |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,0,1] | [1,0,1,1] | yes | no | yes | criticism |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,1,1,1] | [1,1,1,1] | no | no | no | criticism, defensiveness |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [1,1,0,0] | yes | no | yes | criticism, defensiveness, validation |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,0,1,1] | [0,0,1,1] | [0,0,0,0] | no | no | yes | criticism, validation |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,1,0,0] | yes | no | yes | defensiveness, validation |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,0,1,1] | [0,0,1,1] | [0,0,1,0] | no | no | yes | criticism |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, defensiveness, validation |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [1,0,1,1] | [0,0,1,1] | [0,0,1,1] | no | no | no | criticism |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,1,0] | yes | no | no | - |

## Per-triplet: A · qwen3:8b

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,1,0,0] | [0,0,0,0] | no | no | yes | - |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,0,0,0] | yes | no | no | defensiveness |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,1,0,0] | [1,0,0,0] | no | no | no | - |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,0,0,0] | yes | no | no | defensiveness |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [1,0,0,0] | yes | yes | no | - |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [1,1,0,0] | yes | yes | no | defensiveness |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,1] | [0,0,0,1] | [1,0,0,1] | yes | no | yes | - |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [1,0,0,1] | [1,0,0,1] | [1,0,0,1] | yes | no | no | - |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [1,1,0,0] | [1,0,0,0] | [1,1,0,0] | no | no | no | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, validation, repair_attempt |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,1,1] | yes | no | no | criticism, validation, repair_attempt |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,1,1] | yes | no | no | criticism, validation, repair_attempt |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, validation, repair_attempt |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,1,1] | [0,1,0,1] | yes | no | yes | validation |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,1,1,1] | [0,1,1,1] | [0,1,1,0] | yes | no | no | repair_attempt |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,1,1] | [0,1,0,1] | yes | no | yes | validation |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,0,1] | [0,1,0,0] | no | no | yes | validation, repair_attempt |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [1,0,1,0] | [0,0,1,1] | no | no | no | repair_attempt |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,1,0,0] | [0,0,1,0] | [0,1,1,0] | no | yes | no | criticism |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,0] | [0,0,1,0] | [0,0,1,1] | yes | no | no | repair_attempt |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | no | no | yes | - |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [1,0,1,1] | [0,1,0,1] | no | no | no | defensiveness |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,0,0,1] | [0,0,0,1] | [1,0,0,0] | no | yes | yes | - |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,0] | yes | no | yes | validation |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,1,0,1] | [0,0,0,0] | [0,0,1,1] | no | no | no | defensiveness, validation |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,0] | yes | no | yes | validation |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, defensiveness, validation |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,1,1,1] | [0,0,1,1] | [0,1,0,1] | no | no | no | validation |

## Per-triplet: B · qwen3:8b

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | no | no | criticism |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,0,0,0] | [1,1,0,0] | [0,0,1,1] | no | no | no | criticism, validation, repair_attempt |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,0] | yes | no | yes | criticism, validation |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | yes | no | no | - |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,0] | yes | no | yes | repair_attempt |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | yes | yes | no | - |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | yes | yes | no | - |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | no | criticism |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,1] | yes | yes | yes | repair_attempt |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | [0,0,0,1] | no | yes | no | repair_attempt |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,0,1] | [0,0,1,1] | yes | no | yes | - |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,0,1] | [0,0,1,1] | yes | no | yes | - |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | [0,0,0,0] | yes | no | no | - |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,0,1] | [0,0,0,0] | no | yes | yes | validation |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,0,1] | yes | yes | yes | - |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | no | no | - |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,0,1] | yes | yes | yes | - |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,0,1] | yes | yes | yes | - |

## Per-triplet: A · claude-opus-5-5

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [1,1,0,0] | yes | yes | no | defensiveness |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,1] | [0,0,0,0] | [1,0,0,1] | no | yes | yes | - |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,1,0,1] | yes | yes | no | repair_attempt |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, validation, repair_attempt |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,1,0,1] | yes | yes | no | repair_attempt |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,1,1] | [0,0,0,1] | [0,1,0,0] | no | no | yes | validation, repair_attempt |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,1,1] | [0,1,0,0] | no | no | yes | repair_attempt |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,1] | yes | no | yes | - |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,1,0,0] | yes | no | yes | defensiveness, repair_attempt |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,1] | yes | yes | yes | repair_attempt |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | yes | yes | yes | - |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,0,0] | [0,0,1,0] | no | yes | yes | repair_attempt |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | no | no | yes | - |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,1,0,0] | yes | no | yes | defensiveness, validation |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [1,1,0,0] | yes | no | yes | criticism, defensiveness, validation |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,0,1] | yes | yes | yes | - |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | no | validation |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | [0,0,1,1] | yes | no | no | validation |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,1,1] | [0,0,0,1] | no | no | no | - |

## Per-triplet: B · claude-opus-5-5

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| E01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E03 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,0,0] | yes | no | yes | defensiveness |
| E04 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E05 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E06 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E07 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E08 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E09 | criticism 0->1 | [0,0,0,0] / [0,0,0,0] / [1,0,0,0] | [0,0,0,0] | [0,0,0,0] | [1,0,0,0] | yes | yes | yes | - |
| E10 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E11 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E12 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,0,0] | yes | no | yes | criticism |
| E13 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,0] | yes | yes | yes | - |
| E14 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,0] | yes | no | yes | repair_attempt |
| E15 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,0] | yes | no | yes | repair_attempt |
| E16 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E17 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E18 | defensiveness 0->1 | [0,0,0,0] / [0,0,0,0] / [0,1,0,0] | [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | yes | yes | yes | - |
| E19 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E20 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,1,0,0] | yes | yes | yes | defensiveness |
| E21 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E22 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| E23 | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | yes | - |
| E24 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | yes | yes | yes | - |
| E25 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | yes | yes | yes | - |
| E27 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,1] | [0,0,1,1] | no | no | yes | repair_attempt |
| E28 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,1,0,0] | yes | yes | yes | defensiveness |
| E29 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [1,1,0,0] | yes | yes | yes | criticism, defensiveness |
| E30 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E31 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,0] | yes | yes | yes | - |
| E32 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| E33 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,0,1] | yes | yes | yes | - |
| E34 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | no | no | - |
| E35 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,0] | [0,0,0,0] | [0,0,1,1] | yes | yes | yes | validation |
| E36 | repair_attempt 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | no | no | - |

Vectors: [criticism, defensiveness, validation, repair_attempt]. * = reviewer-flagged borderline.
