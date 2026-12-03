# Reference links for manual checking

These are the 11 entries in `refs.bib`, all cited in `main.tex`. Every link was checked on 2026-11-27:

- **ACL Anthology, arXiv and PMLR links:** the page loaded and its title matched the reference.
- **APA and Routledge DOIs:** the publisher sites block automated access, so these were checked against the Crossref record instead. Title, authors and year all matched.

The **Cited in** column shows where each reference appears in the paper and what claim it supports.

## Behavioral testing

| # | Reference | Link | Cited in |
|---|---|---|---|
| 1 | Ribeiro, Wu, Guestrin, Singh (2020). *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList.* ACL 2020, pp. 4902–4912. | https://aclanthology.org/2020.acl-main.442/ | §2. Separates tests where predictions should stay the same from tests where they should change; the triplets combine both. |
| 2 | Gardner, Artzi, Basmov, et al. (2020). *Evaluating Models' Local Decision Boundaries via Contrast Sets.* Findings of EMNLP 2020, pp. 1307–1323. | https://aclanthology.org/2020.findings-emnlp.117/ | §2. Small, meaningful edits that change the gold label, like the changing edit. |
| 3 | Kaushik, Hovy, Lipton (2020). *Learning the Difference That Makes a Difference with Counterfactually-Augmented Data.* ICLR 2020. | https://openreview.net/forum?id=Sklgs0NFvr (arXiv: https://arxiv.org/abs/1909.12434) | §2. Minimal counterfactual edits made by humans, the same idea as the triplet edits. |

## Theory behind the four labels

| # | Reference | Link | Cited in |
|---|---|---|---|
| 4 | Gottman (1994). *What Predicts Divorce? The Relationship Between Marital Processes and Marital Outcomes.* Lawrence Erlbaum. | https://doi.org/10.4324/9781315806808 | §1, §2. Source for criticism, defensiveness and repair attempts. The DOI resolves to the 2014 Routledge reissue of the 1994 book. |
| 5 | Gottman & Levenson (1992). *Marital Processes Predictive of Later Dissolution: Behavior, Physiology, and Health.* JPSP 63(2), 221–233. | https://doi.org/10.1037/0022-3514.63.2.221 | §2. Links criticism and defensiveness to later relationship dissolution. |
| 6 | Linehan (1997). *Validation and Psychotherapy.* In Bohart & Greenberg (eds.), *Empathy Reconsidered*, APA, pp. 353–392. | https://doi.org/10.1037/10226-016 | §1, §2. Source for the definition of validation. |
| 7 | Heyman (2001). *Observation of Couple Conflicts: Clinical Assessment Applications, Stubborn Truths, and Shaky Foundations.* Psychological Assessment 13(1), 5–35. | https://doi.org/10.1037/1040-3590.13.1.5 | §2. Coding couple conflict from observation is difficult and its reliability is uneven. |

## Annotation disagreement

| # | Reference | Link | Cited in |
|---|---|---|---|
| 8 | Plank (2022). *The "Problem" of Human Label Variation: On Ground Truth in Data, Modeling and Evaluation.* EMNLP 2022, pp. 10671–10682. | https://aclanthology.org/2022.emnlp-main.731/ | §2, §8.1. Annotators can reasonably disagree, which supports reading the repair results as partly label ambiguity. |

## Pipeline and models

| # | Reference | Link | Cited in |
|---|---|---|---|
| 9 | Du, Li, Torralba, Tenenbaum, Mordatch (2024). *Improving Factuality and Reasoning in Language Models through Multiagent Debate.* ICML 2024, PMLR 235, pp. 11733–11763. | https://proceedings.mlr.press/v235/du24e.html (arXiv: https://arxiv.org/abs/2305.14325) | §5. Inspiration for the extractor, skeptic and judge pipeline. |
| 10 | Grattafiori, Dubey, et al. (2024). *The Llama 3 Herd of Models.* arXiv:2407.21783. | https://arxiv.org/abs/2407.21783 | §5. Model citation for Llama 3.2 3B. |
| 11 | Yang, et al. (2025). *Qwen3 Technical Report.* arXiv:2505.09388. | https://arxiv.org/abs/2505.09388 | §5. Model citation for Qwen3 8B. |

## Notes

- **Llama citation:** the Llama 3 report covers the Llama 3 family. Llama 3.2 has no separate technical report, so citing the herd paper is the usual choice.
- **Claude Opus 5.5:** the paper doesn't cite it, because Anthropic hasn't published a paper for it. A model card or documentation link could be added if you want one.
- **Removed entries:** CheckList, contrast sets and Plank were checked against the ACL Anthology in an earlier pass. Several entries from earlier drafts are no longer in `refs.bib`, including GSM-Symbolic, Pavlick & Kwiatkowski, and Wei et al.
