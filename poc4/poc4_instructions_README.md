# POC #4 — Synthetic Data for a Trained Classifier

## Goal: Determine whether synthetic conversation data can be reliably generated, validated, and used to train a classifier that generalizes beyond its training examples

### Why

POC #2 (frozen; see `poc2/poc2_instructions_README.md` → Results) showed that the four behaviors are classifiable when an LLM is prompted with the ontology: Claude Opus 5.5 scored 44/44 with theory grounding. That says the constructs are learnable from text. It does not say whether a small trained classifier, built from synthetic data, learns the behaviors themselves or only the generator's phrasing.

POC #4 tests that directly: generate and audit a labeled synthetic training set, train a small pretrained classifier against a simple baseline, and evaluate on independently authored held-out examples. Then decide whether scaling is justified.

### The POC #3 challenge set

POC #3 (`poc3/poc3_instructions_README.md`) was a minimal-pair study: hold a focal utterance constant and change only the preceding dialogue. It stopped at an eight-set pilot. Blind annotation by two annotators (2026-10-23) confirmed only one of six contrasts (P05); both controls were stable. Manufacturing clean context-dependent distinctions proved less reliable than anticipated, and the remaining ambiguity is itself a finding. POC #4 therefore builds and evaluates a useful classifier rather than refining hand-designed contrasts. The sets remain a small **diagnostic challenge set** for the trained classifier (Phase 6).

- Sets: `poc3/pilot/poc3_pilot_sets.json` (v0.2.0-draft); QC record: `poc3/pilot/poc3_pilot_qc.md`
- Blind annotation packet and scoring: `poc3/pilot/annotation_packet/`, `poc3/pilot/score_annotations.py`

Their gold labels are proposed, not validated; see POC #3 Results for annotator agreement per set.

### Hypotheses

- **H1 (data):** Diverse, label-faithful synthetic conversations can be generated under the frozen ontology, with label agreement on independent audit high enough to train on.
- **H2 (learning):** A small pretrained classifier trained on that data outperforms a lexical baseline on held-out data.
- **H3 (generalization):** Performance holds on independently authored examples, not only on held-out synthetic examples from the same generator. The gap between the two is the main measure of generalization.

### Scope

In scope: synthetic data generation, independent label audit, a lexical baseline, fine-tuning a small pretrained encoder, held-out evaluation, and the challenge set.

Out of scope: ontology changes (v1.0.0 stays frozen), new LLM-pipeline architecture, revisiting POC #2 or POC #3, and expanding the minimal-pair sets. Real-world (natural) conversation data is in scope if Phase 0 finds a suitable dataset.

## Phases

### Phase 0 — Survey available datasets

Before generating anything, investigate existing conversation datasets that could supply training or evaluation data for the four behaviors. For each: source, size, licence, whether it has multi-turn context, existing labels and how they map to ontology v1.0.0, and privacy constraints. Then decide whether to use natural conversations, synthetic conversations, or a mixture. Phases 1–3 apply to whatever portion is synthetic; natural data still needs the Phase 3 label audit against the frozen ontology. Done (2026-10-27): survey, downloads and a PersonaConflicts smoke test in `phase0_dataset_survey.md`; data manifest in `data/README.md`. Human annotation of natural data is deferred; see `future_work.md`.

### Phase 1 — Generation plan

Plan 100–200 conversations (target about 160) before generating any, as POC #2 did with `generation_plan.json`:

- **Labels:** multi-label over the four behaviors. Per label, roughly balanced positives and negatives; include hard negatives drawn from each label's exclusion criteria and items with no label. Record the intended label vector and the criterion each label meets.
- **Diversity:** many scenarios (POC #2 used 10), varied turn length (including multi-sentence turns), varied focal speaker and focal position.
- **Lexical controls:** cap stock phrases that identify a label on their own ("you always/never", "I'm sorry", "that makes sense") so the data cannot be learned from keywords alone. POC #2 showed how quickly lexical cues dominate.
- **Structure rules:** strict A/B alternation; the focal turn is the last turn, so no following turn reveals the label; speaker-role coherence checked for every item.

### Phase 2 — Generate

Generate from the plan, recording the generator model, prompts, settings and seed. Remove near-duplicates.

### Phase 3 — Independent label audit

- An annotator who did not write the data labels every item against the frozen ontology, blind to the intended labels.
- Double-annotate all hard negatives, every item the first annotator marks low-confidence, and a random 20% of the rest. Report per-label agreement.
- Adjudicate disagreements with a record. Drop items that stay unresolved, or keep them out of training as contested.
- Freeze the training set with a version and hash.

### Phase 4 — Held-out evaluation set

Independently authored examples, about 40–60, written by someone (or something) other than the training-data generator, with prompts and phrasing the generator never saw. Labeled and audited the same way. This set is what tests generalization; held-out synthetic data from the same generator does not.

### Phase 5 — Train and compare

Split the synthetic data by scenario (not at random), so test scenarios are unseen in training.

- **Lexical baseline:** TF-IDF + logistic regression, one classifier per label. Run it on focal turn only and on context + focal turn. If it scores close to the trained model, the data is learnable from keywords.
- **Trained classifier:** a small pretrained encoder (for example DeBERTa-v3-small, or XLM-R base given the DefMoN precedent) fine-tuned for multi-label classification, with context and focal turn as a segment pair.
- **Reference (no training):** the POC #2 Experiment B pipeline on llama3.2, zero-shot.
- Train with several seeds and report the mean and spread; with this little data, seed variance is large.

### Phase 6 — Evaluate

Primary metric is all-labels macro-F1 (POC #2 showed that target-only scoring favors over-labeling). Report, for every model:

1. **Held-out synthetic** (same generator, unseen scenarios)
2. **Independently authored held-out set** (Phase 4), the generalization test
3. **POC #2 gold set** (44 items, a different generation run)
4. **POC #3 minimal-pair challenge set** (16 items): set accuracy and control stability, showing whether the model uses context or keywords

### Phase 7 — Decide whether scaling is justified

- **Trained model beats the baseline, and the held-out gap is small:** synthetic data generalizes; scale up generation.
- **Trained model beats the baseline, but drops sharply on independent data:** it learned the generator's style. Improve diversity before scaling.
- **Baseline matches the trained model:** the data is too lexically easy. Revise the generation plan before scaling.
- **Labels can't be audited to adequate agreement:** fix the generation or labeling process first.

## Open decisions

- **Generator model.** llama3.2 is free but weaker, and POC #2's data needed 15 speaker-role fixes after QC. Opus would likely produce more coherent data, but it costs money and Opus runs are paused for now.
- **Who writes the held-out set and who audits labels.** Both must be independent of the generator and of each other's labels.
- **Compute.** `torch` and `scikit-learn` are installed; `transformers` is not. A small encoder fine-tunes on a laptop at this data size.

## Backlog carried forward from POC #2 and POC #3

- **Pipeline reliability (llama3.2).** About half of Experiment A's errors were output failures: empty or bare "Negative"/"Positive" notes, and notes contradicting the predicted value. See `poc2/experiment_a_error_review.md`.
- **Focal-turn attribution.** Llama reasoned about following turns instead of the focal turn. Placing the focal turn last removes following turns.
- **Gold label completeness.** Opus predicted 7 labels not in the POC #2 gold set, most of them defensible. POC #4 labels list every label an item meets.
- **Known ontology boundaries.** Recurring behavior vs enduring-pattern criticism (`poc2/experiment_c_error_review.md`, cri_hn_03); dismissiveness that fits no label (POC #3, P06).
