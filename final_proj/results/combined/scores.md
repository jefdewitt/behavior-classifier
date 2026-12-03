# Combined pilot + evaluation scores (45 triplets, 135 variants; supplementary, descriptive)

Paired metrics are k/n triplets unless noted. Borderline triplets: reviewer-flagged (see triplets.json).

Borderline exclusion here removes only the 3 pilot triplets flagged reviewer_borderline; evaluation-set triplets carry no such flag. It is not a sensitivity analysis over the full set.

Definitions:
- *Consistency*: the model's predicted vector for the preserving edit equals its own prediction for the original (model-relative; says nothing about correctness).
- *Correctness*: the predicted vector equals the expected (human-reviewed) vector.
- *Target change detected*: the model predicts the original's expected target value on the original AND the changing edit's expected target value on the changing edit.
- *Contrastive change detection*: target label correct on the original (1), the same correct target value kept on the preserving edit (2), and the expected opposite value on the changing edit (3). Ordinary target change detection checks only (1) and (3).
- *Unintended non-target label changes*: for each triplet, each of the 3 non-target labels counts 1 if the model's prediction for it differs between original and changing edit (model-relative). Denominator = 3 x triplets.
- *Non-target errors on changing edit vs expected*: each non-target label on the changing edit counts 1 if it differs from the expected value (gold-relative).

## Per-label (all 135 examples vs expected labels)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| criticism P / R / F1 | 0.33 / 0.76 / 0.46 | 0.30 / 1.00 / 0.47 | 0.35 / 1.00 / 0.52 | 0.69 / 0.95 / 0.80 | 0.81 / 1.00 / 0.89 | 0.88 / 1.00 / 0.93 |
| defensiveness P / R / F1 | 0.33 / 0.80 / 0.47 | 0.28 / 0.90 / 0.43 | 0.43 / 1.00 / 0.61 | 0.92 / 0.60 / 0.73 | 0.77 / 1.00 / 0.87 | 0.80 / 1.00 / 0.89 |
| validation P / R / F1 | 0.31 / 0.78 / 0.44 | 0.19 / 0.83 / 0.30 | 0.28 / 0.89 / 0.42 | 0.58 / 0.83 / 0.68 | 0.58 / 1.00 / 0.73 | 0.95 / 1.00 / 0.97 |
| repair_attempt P / R / F1 | 0.17 / 0.89 / 0.29 | 0.20 / 0.89 / 0.33 | 0.25 / 0.89 / 0.39 | 0.37 / 0.89 / 0.52 | 0.34 / 1.00 / 0.51 | 0.50 / 1.00 / 0.67 |
| Macro-F1 | 0.42 | 0.38 | 0.48 | 0.68 | 0.75 | 0.87 |
| Predicted yes rate (label decisions) | 235/540 (44%) | 293/540 (54%) | 228/540 (42%) | 111/540 (21%) | 136/540 (25%) | 104/540 (19%) |

## Exact four-label vector accuracy

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| original | 3/45 (7%) | 2/45 (4%) | 12/45 (27%) | 30/45 (67%) | 31/45 (69%) | 38/45 (84%) |
| preserving | 8/45 (18%) | 1/45 (2%) | 6/45 (13%) | 26/45 (58%) | 32/45 (71%) | 37/45 (82%) |
| changing | 7/45 (16%) | 2/45 (4%) | 7/45 (16%) | 30/45 (67%) | 25/45 (56%) | 34/45 (76%) |
| all | 18/135 (13%) | 5/135 (4%) | 25/135 (19%) | 86/135 (64%) | 88/135 (65%) | 109/135 (81%) |

## Preservation (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Original vs preserving: same prediction (consistency) | 20/45 (44%) | 30/45 (67%) | 28/45 (62%) | 36/45 (80%) | 38/45 (84%) | 44/45 (98%) |
| Preserving: gold vector correct | 8/45 (18%) | 1/45 (2%) | 6/45 (13%) | 26/45 (58%) | 32/45 (71%) | 37/45 (82%) |
| Consistent but wrong | 18/45 (40%) | 29/45 (64%) | 24/45 (53%) | 12/45 (27%) | 8/45 (18%) | 7/45 (16%) |
| Label flips orig→preserving (label decisions) | 45/180 (25%) | 24/180 (13%) | 22/180 (12%) | 9/180 (5%) | 7/180 (4%) | 1/180 (1%) |

## Change sensitivity (all triplets)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Target change detected in expected direction | 18/45 (40%) | 19/45 (42%) | 17/45 (38%) | 32/45 (71%) | 35/45 (78%) | 40/45 (89%) |
| Target change missed | 27/45 (60%) | 26/45 (58%) | 28/45 (62%) | 13/45 (29%) | 10/45 (22%) | 5/45 (11%) |
| Contrastive change detection | 14/45 (31%) | 19/45 (42%) | 16/45 (36%) | 30/45 (67%) | 34/45 (76%) | 40/45 (89%) |
| Detected, given original target label correct | 18/28 (64%) | 19/34 (56%) | 17/33 (52%) | 32/37 (86%) | 35/42 (83%) | 40/43 (93%) |
| Detected, given original full vector correct | 2/3 (67%) | 2/2 (100%) | 4/12 (33%) | 26/30 (87%) | 24/31 (77%) | 35/38 (92%) |
| Changing: target label correct | 32/45 (71%) | 27/45 (60%) | 28/45 (62%) | 40/45 (89%) | 38/45 (84%) | 42/45 (93%) |
| Changing: gold vector correct | 7/45 (16%) | 2/45 (4%) | 7/45 (16%) | 30/45 (67%) | 25/45 (56%) | 34/45 (76%) |
| Unintended non-target label changes (label decisions) | 37/135 (27%) | 54/135 (40%) | 37/135 (27%) | 12/135 (9%) | 24/135 (18%) | 12/135 (9%) |
| Triplets with any unintended change | 22/45 (49%) | 31/45 (69%) | 24/45 (53%) | 9/45 (20%) | 16/45 (36%) | 11/45 (24%) |
| Non-target errors on changing edit vs expected (label decisions) | 46/135 (34%) | 66/135 (49%) | 38/135 (28%) | 14/135 (10%) | 19/135 (14%) | 9/135 (7%) |

## Preservation (excluding borderline)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Original vs preserving: same prediction (consistency) | 20/42 (48%) | 30/42 (71%) | 28/42 (67%) | 36/42 (86%) | 35/42 (83%) | 41/42 (98%) |
| Preserving: gold vector correct | 8/42 (19%) | 1/42 (2%) | 6/42 (14%) | 26/42 (62%) | 29/42 (69%) | 34/42 (81%) |
| Consistent but wrong | 18/42 (43%) | 29/42 (69%) | 24/42 (57%) | 12/42 (29%) | 8/42 (19%) | 7/42 (17%) |
| Label flips orig→preserving (label decisions) | 42/168 (25%) | 17/168 (10%) | 18/168 (11%) | 6/168 (4%) | 7/168 (4%) | 1/168 (1%) |

## Change sensitivity (excluding borderline)

| Metric | A · llama3.2 | B · llama3.2 | A · qwen3:8b | B · qwen3:8b | A · claude-opus-5-5 | B · claude-opus-5-5 |
|---|---|---|---|---|---|---|
| Target change detected in expected direction | 16/42 (38%) | 19/42 (45%) | 16/42 (38%) | 29/42 (69%) | 33/42 (79%) | 38/42 (90%) |
| Target change missed | 26/42 (62%) | 23/42 (55%) | 26/42 (62%) | 13/42 (31%) | 9/42 (21%) | 4/42 (10%) |
| Contrastive change detection | 12/42 (29%) | 19/42 (45%) | 15/42 (36%) | 29/42 (69%) | 32/42 (76%) | 38/42 (90%) |
| Detected, given original target label correct | 16/26 (62%) | 19/32 (59%) | 16/31 (52%) | 29/34 (85%) | 33/39 (85%) | 38/40 (95%) |
| Detected, given original full vector correct | 1/2 (50%) | 2/2 (100%) | 3/10 (30%) | 23/27 (85%) | 22/28 (79%) | 33/35 (94%) |
| Changing: target label correct | 30/42 (71%) | 27/42 (64%) | 26/42 (62%) | 37/42 (88%) | 36/42 (86%) | 40/42 (95%) |
| Changing: gold vector correct | 6/42 (14%) | 2/42 (5%) | 5/42 (12%) | 27/42 (64%) | 24/42 (57%) | 32/42 (76%) |
| Unintended non-target label changes (label decisions) | 34/126 (27%) | 51/126 (40%) | 37/126 (29%) | 12/126 (10%) | 23/126 (18%) | 12/126 (10%) |
| Triplets with any unintended change | 21/42 (50%) | 29/42 (69%) | 24/42 (57%) | 9/42 (21%) | 15/42 (36%) | 11/42 (26%) |
| Non-target errors on changing edit vs expected (label decisions) | 43/126 (34%) | 64/126 (51%) | 38/126 (30%) | 14/126 (11%) | 18/126 (14%) | 9/126 (7%) |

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
