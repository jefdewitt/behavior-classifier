# Triplet pilot scores

Paired metrics are k/n triplets unless noted. Borderline triplets: reviewer-flagged (see triplets.json).

Definitions:
- *Consistency*: the model's predicted vector for the preserving edit equals its own prediction for the original (model-relative; says nothing about correctness).
- *Correctness*: the predicted vector equals the expected (human-reviewed) vector.
- *Target change detected*: the model predicts the original's expected target value on the original AND the changing edit's expected target value on the changing edit.
- *Contrastive change detection*: target label correct on the original (1), the same correct target value kept on the preserving edit (2), and the expected opposite value on the changing edit (3). Ordinary target change detection checks only (1) and (3).
- *Unintended non-target label changes*: for each triplet, each of the 3 non-target labels counts 1 if the model's prediction for it differs between original and changing edit (model-relative). Denominator = 3 x triplets.
- *Non-target errors on changing edit vs expected*: each non-target label on the changing edit counts 1 if it differs from the expected value (gold-relative).

## Per-label (all 30 examples vs expected labels)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| criticism P / R / F1 | 0.33 / 0.67 / 0.44 | 0.40 / 1.00 / 0.57 | 0.33 / 1.00 / 0.50 | 0.75 / 1.00 / 0.86 | 0.86 / 1.00 / 0.92 | 1.00 / 1.00 / 1.00 |
| defensiveness P / R / F1 | 0.50 / 0.86 / 0.63 | 0.41 / 1.00 / 0.58 | 0.70 / 1.00 / 0.82 | 0.88 / 1.00 / 0.93 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| validation P / R / F1 | 0.56 / 1.00 / 0.71 | 0.29 / 0.80 / 0.42 | 0.36 / 0.80 / 0.50 | 0.50 / 0.60 / 0.55 | 0.83 / 1.00 / 0.91 | 1.00 / 1.00 / 1.00 |
| repair_attempt P / R / F1 | 0.12 / 0.50 / 0.20 | 0.18 / 0.75 / 0.29 | 0.33 / 0.75 / 0.46 | 0.44 / 1.00 / 0.62 | 0.44 / 1.00 / 0.62 | 0.50 / 1.00 / 0.67 |
| Macro-F1 | 0.50 | 0.47 | 0.57 | 0.74 | 0.86 | 0.92 |
| Predicted yes rate (label decisions) | 49/120 (41%) | 63/120 (52%) | 48/120 (40%) | 31/120 (26%) | 29/120 (24%) | 26/120 (22%) |

## Exact four-label vector accuracy

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| original | 2/10 (20%) | 2/10 (20%) | 5/10 (50%) | 9/10 (90%) | 10/10 (100%) | 10/10 (100%) |
| preserving | 3/10 (30%) | 1/10 (10%) | 1/10 (10%) | 3/10 (30%) | 9/10 (90%) | 10/10 (100%) |
| changing | 2/10 (20%) | 1/10 (10%) | 2/10 (20%) | 7/10 (70%) | 5/10 (50%) | 6/10 (60%) |
| all | 7/30 (23%) | 4/30 (13%) | 8/30 (27%) | 19/30 (63%) | 24/30 (80%) | 26/30 (87%) |

## Preservation (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Original vs preserving: same prediction (consistency) | 3/10 (30%) | 6/10 (60%) | 4/10 (40%) | 4/10 (40%) | 9/10 (90%) | 10/10 (100%) |
| Preserving: gold vector correct | 3/10 (30%) | 1/10 (10%) | 1/10 (10%) | 3/10 (30%) | 9/10 (90%) | 10/10 (100%) |
| Consistent but wrong | 2/10 (20%) | 5/10 (50%) | 3/10 (30%) | 1/10 (10%) | 0/10 (0%) | 0/10 (0%) |
| Label flips orig→preserving (label decisions) | 9/40 (22%) | 8/40 (20%) | 7/40 (18%) | 6/40 (15%) | 1/40 (2%) | 0/40 (0%) |

## Change sensitivity (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Target change detected in expected direction | 4/10 (40%) | 4/10 (40%) | 3/10 (30%) | 8/10 (80%) | 8/10 (80%) | 8/10 (80%) |
| Target change missed | 6/10 (60%) | 6/10 (60%) | 7/10 (70%) | 2/10 (20%) | 2/10 (20%) | 2/10 (20%) |
| Contrastive change detection | 4/10 (40%) | 4/10 (40%) | 3/10 (30%) | 6/10 (60%) | 8/10 (80%) | 8/10 (80%) |
| Detected, given original target label correct | 4/6 (67%) | 4/8 (50%) | 3/8 (38%) | 8/9 (89%) | 8/10 (80%) | 8/10 (80%) |
| Detected, given original full vector correct | 2/2 (100%) | 2/2 (100%) | 2/5 (40%) | 8/9 (89%) | 8/10 (80%) | 8/10 (80%) |
| Changing: target label correct | 6/10 (60%) | 5/10 (50%) | 5/10 (50%) | 9/10 (90%) | 8/10 (80%) | 8/10 (80%) |
| Changing: gold vector correct | 2/10 (20%) | 1/10 (10%) | 2/10 (20%) | 7/10 (70%) | 5/10 (50%) | 6/10 (60%) |
| Unintended non-target label changes (label decisions) | 9/30 (30%) | 12/30 (40%) | 5/30 (17%) | 1/30 (3%) | 4/30 (13%) | 2/30 (7%) |
| Triplets with any unintended change | 5/10 (50%) | 7/10 (70%) | 4/10 (40%) | 1/10 (10%) | 3/10 (30%) | 2/10 (20%) |
| Non-target errors on changing edit vs expected (label decisions) | 12/30 (40%) | 14/30 (47%) | 8/30 (27%) | 2/30 (7%) | 4/30 (13%) | 2/30 (7%) |

## Preservation (excluding borderline)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Original vs preserving: same prediction (consistency) | 3/7 (43%) | 6/7 (86%) | 4/7 (57%) | 4/7 (57%) | 6/7 (86%) | 7/7 (100%) |
| Preserving: gold vector correct | 3/7 (43%) | 1/7 (14%) | 1/7 (14%) | 3/7 (43%) | 6/7 (86%) | 7/7 (100%) |
| Consistent but wrong | 2/7 (29%) | 5/7 (71%) | 3/7 (43%) | 1/7 (14%) | 0/7 (0%) | 0/7 (0%) |
| Label flips orig→preserving (label decisions) | 6/28 (21%) | 1/28 (4%) | 3/28 (11%) | 3/28 (11%) | 1/28 (4%) | 0/28 (0%) |

## Change sensitivity (excluding borderline)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Target change detected in expected direction | 2/7 (29%) | 4/7 (57%) | 2/7 (29%) | 5/7 (71%) | 6/7 (86%) | 6/7 (86%) |
| Target change missed | 5/7 (71%) | 3/7 (43%) | 5/7 (71%) | 2/7 (29%) | 1/7 (14%) | 1/7 (14%) |
| Contrastive change detection | 2/7 (29%) | 4/7 (57%) | 2/7 (29%) | 5/7 (71%) | 6/7 (86%) | 6/7 (86%) |
| Detected, given original target label correct | 2/4 (50%) | 4/6 (67%) | 2/6 (33%) | 5/6 (83%) | 6/7 (86%) | 6/7 (86%) |
| Detected, given original full vector correct | 1/1 (100%) | 2/2 (100%) | 1/3 (33%) | 5/6 (83%) | 6/7 (86%) | 6/7 (86%) |
| Changing: target label correct | 4/7 (57%) | 5/7 (71%) | 3/7 (43%) | 6/7 (86%) | 6/7 (86%) | 6/7 (86%) |
| Changing: gold vector correct | 1/7 (14%) | 1/7 (14%) | 0/7 (0%) | 4/7 (57%) | 4/7 (57%) | 4/7 (57%) |
| Unintended non-target label changes (label decisions) | 6/21 (29%) | 9/21 (43%) | 5/21 (24%) | 1/21 (5%) | 3/21 (14%) | 2/21 (10%) |
| Triplets with any unintended change | 4/7 (57%) | 5/7 (71%) | 4/7 (57%) | 1/7 (14%) | 2/7 (29%) | 2/7 (29%) |
| Non-target errors on changing edit vs expected (label decisions) | 9/21 (43%) | 12/21 (57%) | 8/21 (38%) | 2/21 (10%) | 3/21 (14%) | 2/21 (10%) |

## Contrastive change detection per triplet

ok = all three requirements met; otherwise the failed requirement(s): original / preserving / changing (target label only).

| Triplet | Target | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | fail: original, changing | ok | fail: changing | ok | ok | ok |
| T02 | criticism 1->0 | fail: preserving, changing | fail: changing | fail: changing | ok | ok | ok |
| T03 | criticism 1->0 | ok | ok | fail: changing | ok | ok | ok |
| T04 | defensiveness 1->0 | ok | ok | ok | ok | ok | ok |
| T05 | defensiveness 1->0 | fail: original | ok | ok | ok | ok | ok |
| T06* | validation 1->0 | ok | fail: preserving, changing | ok | fail: preserving | ok | ok |
| T07* | validation 1->0 | ok | fail: changing | fail: preserving, changing | fail: preserving | ok | ok |
| T08 | validation 0->1 | fail: original, preserving | fail: original, preserving | fail: original | fail: original, preserving | ok | ok |
| T09 | repair_attempt 1->0 | fail: changing | fail: changing | fail: changing | fail: changing | fail: changing | fail: changing |
| T10* | repair_attempt 1->0 | fail: original, preserving, changing | fail: original, changing | fail: original | ok | fail: changing | fail: changing |

## Per-triplet: A · llama3.2

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [0,0,0,1] | [1,1,0,1] | [1,0,0,1] | no | no | no | - |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [0,0,0,0] | [1,1,0,0] | no | no | no | - |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,0] | yes | yes | yes | - |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,0,1] | yes | no | yes | criticism, repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,0,0,0] | [0,1,0,0] | [0,0,0,1] | no | yes | no | repair_attempt |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [1,0,1,1] | [0,0,0,1] | no | no | yes | - |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,1] | [0,0,0,0] | no | no | yes | - |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [1,0,1,1] | yes | no | no | criticism |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,1,0,1] | [0,0,0,1] | [1,1,1,1] | no | yes | no | criticism, validation |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,0] | [0,0,0,0] | [1,1,0,1] | no | no | no | criticism, defensiveness, validation |

## Per-triplet: B · llama3.2

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,1] | yes | no | yes | repair_attempt |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,1,1] | yes | no | no | validation, repair_attempt |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,0] | yes | yes | yes | - |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [0,0,1,1] | yes | no | yes | criticism, validation, repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [1,1,0,0] | [0,0,0,1] | no | no | yes | repair_attempt |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,1] | [1,1,0,0] | [0,0,1,1] | no | no | no | - |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [1,0,1,1] | [0,0,1,1] | [0,0,1,1] | no | no | no | criticism |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [1,1,1,1] | yes | no | no | criticism, defensiveness |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [1,1,0,0] | [1,1,1,1] | [0,0,0,1] | no | no | no | criticism, defensiveness |

## Per-triplet: A · qwen3:8b

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [1,0,0,0] | yes | yes | no | - |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,1,0,0] | yes | no | no | - |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,1,0] | [1,1,1,0] | no | no | no | validation |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [1,1,0,0] | [1,1,0,0] | [1,0,1,1] | yes | no | yes | validation, repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [1,1,0,0] | [0,0,0,1] | no | no | yes | repair_attempt |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [1,0,1,0] | [0,0,0,0] | no | no | yes | - |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,0,0] | [0,0,1,0] | no | no | no | - |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [1,0,1,1] | [1,0,0,1] | [1,0,1,1] | no | no | no | - |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,1,1] | [0,0,1,1] | [0,0,0,1] | yes | no | no | validation |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,0] | [1,0,0,1] | [0,0,0,0] | no | no | no | - |

## Per-triplet: B · qwen3:8b

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,1,0,0] | [0,0,0,0] | no | no | yes | - |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,0] | yes | yes | yes | - |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [1,1,0,0] | [0,0,0,1] | no | no | yes | repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [1,1,0,0] | [0,0,0,0] | no | no | yes | - |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | no | no | yes | - |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | no | no | yes | - |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,1,1] | [0,0,1,1] | [0,0,1,1] | yes | no | no | - |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,1,1] | [0,0,0,0] | no | no | yes | - |

## Per-triplet: A · claude-opus-5-5

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,0] | yes | yes | yes | - |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,1,1] | yes | yes | yes | validation, repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [1,1,0,0] | [0,0,0,1] | no | no | yes | repair_attempt |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,1] | yes | yes | yes | repair_attempt |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | yes | yes | yes | - |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |

## Per-triplet: B · claude-opus-5-5

| Triplet | Target | Expected (O / P / C) | Predicted O | Predicted P | Predicted C | Pres. consistent | Pres. correct | Change detected | Unintended |
|---|---|---|---|---|---|---|---|---|---|
| T01 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| T02 | criticism 1->0 | [1,0,0,0] / [1,0,0,0] / [0,0,0,0] | [1,0,0,0] | [1,0,0,0] | [0,0,0,0] | yes | yes | yes | - |
| T03 | criticism 1->0 | [1,1,0,0] / [1,1,0,0] / [0,1,0,0] | [1,1,0,0] | [1,1,0,0] | [0,1,0,0] | yes | yes | yes | - |
| T04 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,1] | yes | yes | yes | repair_attempt |
| T05 | defensiveness 1->0 | [0,1,0,0] / [0,1,0,0] / [0,0,0,0] | [0,1,0,0] | [0,1,0,0] | [0,0,0,1] | yes | yes | yes | repair_attempt |
| T06* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| T07* | validation 1->0 | [0,0,1,0] / [0,0,1,0] / [0,0,0,0] | [0,0,1,0] | [0,0,1,0] | [0,0,0,0] | yes | yes | yes | - |
| T08 | validation 0->1 | [0,0,0,0] / [0,0,0,0] / [0,0,1,0] | [0,0,0,0] | [0,0,0,0] | [0,0,1,0] | yes | yes | yes | - |
| T09 | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |
| T10* | repair_attempt 1->0 | [0,0,0,1] / [0,0,0,1] / [0,0,0,0] | [0,0,0,1] | [0,0,0,1] | [0,0,0,1] | yes | yes | no | - |

Vectors: [criticism, defensiveness, validation, repair_attempt]. * = reviewer-flagged borderline.
