# POC rundown

A high-level overview of what each proof of concept tested, what it found, and where the project is heading. Details live in each POC's README.

**Project goal:** detect four couple-communication behaviors (**criticism**, **defensiveness**, **validation**, **repair attempt**) in real conversations, and turn that into a prototype that can be tried with an actual couple: audio → transcript → speaker turns → behavior detections → a neutral, practical summary (see the end-to-end steps in `README.md`).

## At a glance

| POC | Question | Status | Headline | Moves toward a prototype? |
| --- | --- | --- | --- | --- |
| 1 | Can a detector be built at all? | Done | A local LLM produces plausible, well-formed detections; a multi-agent pipeline emerged as the working design | Yes: built the pipeline, including an audio demo |
| 2 | How accurate is it, and do theory and context help? | Frozen | Theory grounding helps; a frontier model is near-perfect on this data; llama3.2 is the bottleneck | Yes: measured quality and chose the classifier setup |
| 3 | Does context change the correct label for the same words? | Done | Hand-built context contrasts were less reliable than expected (1 of 6 confirmed); the ambiguity is itself a finding | Little: a scientific side study, kept deliberately small |
| 4 | What data could train or evaluate a classifier? | Phase 0 done; training on hold | No public dataset labels our behaviors; PersonaConflicts is the best source of realistic conflict dialogue | Partly: realistic test conversations; human annotation deferred |

## POC 1 — feasibility

**Question:** can a detector be constructed at all? An engineering question, not a scientific one.

- **Unit of analysis:** a whole conversation. "Criticism detected" meant somewhere in the dialogue, not on a specific turn.
- **Data:** 30 synthetic six-turn conversations (15 obvious, 15 ambiguous scenarios), plus one live transcript recorded as a voice memo. The 30 conversations had **no gold labels**, so nothing was scored; comparisons were qualitative (sensible evidence quotes, valid JSON).
- **Progression** (all llama3.2, local):
  - **Experiment A:** one LLM call with a generic prompt ("expert relationship counselor… Gottman markers").
  - **Experiment B:** the same call plus explicit behavior definitions.
  - **Role-based:** a stricter clinical persona with contrastive boundaries.
  - **Multi-agent, then multi-agent chain-of-thought:** three calls (extractor/prosecutor → skeptic → judge). This became the final pipeline.
- **Caveat:** "multi-agent worked best" rests on the single live transcript, not on the 30-conversation set.
- **Outcome:** a working pipeline and an audio demo (voice memo → transcript → JSON → classifier → report).

## POC 2 — measurement

**Question:** can the four behaviors be classified reliably, and do theory grounding and context improve performance?

- **Unit of analysis:** one marked **focal turn**, classified with the dialogue as context.
- **Ontology** (v1.0.0, frozen): each label has an operational definition, inclusion and exclusion criteria, and examples.
- **Gold set** (v1.2.1, frozen): 44 synthetic samples, 8 positives and 3 **hard negatives** (trick examples) per label. **Gold labels are the answer key and were never shown to the model.** Fixing 15 dialogues with inconsistent speaker roles was part of getting here.
- **Pipeline:** POC 1's three-agent pipeline, so POC 2's "baseline" is already POC 1's best design. Llama3.2 at temperature 0, seed 42.

| Experiment | What the model saw | Target macro-F1 | All-labels macro-F1 |
| --- | --- | --- | --- |
| A — baseline | full dialogue, focal turn marked, generic instructions | 0.81 | 0.47 |
| B — theory grounding | A + ontology definitions and criteria (no examples) | 0.92 | 0.50 |
| B, Opus — capacity check | B with Claude Opus 5.5 instead of llama3.2 | 1.00 | 0.91 |
| C — context ablation | B with only the focal turn (no surrounding turns) | 0.93 | 0.57 |

- **Two scores.** *Target-label* F1 scores only the label each sample was built to test. It favors "yes" (always answering yes scores 0.84 on this data). *All-labels* F1 scores all four labels on every turn and is the stricter measure.
- **B:** the ontology fixed most of A's conceptual confusions, but llama3.2 over-labeled ("yes" on 57% of decisions vs 20% in gold).
- **B, Opus:** with the same prompt and data, a frontier model was near-perfect and well calibrated. The constructs are classifiable; the 3B model is the limit.
- **C:** removing context barely changed llama3.2's scores. Context helped on genuinely context-dependent turns but also distracted the small model, and most focal turns carried lexical cues that gave their label away.
- **Caveats:** 11 samples per label, so one flipped prediction moves F1 by about 0.1; synthetic data only.
- **Status:** frozen, with a hash manifest (`poc2/poc2_freeze_manifest.json`).

## POC 3 — context-dependent minimal pairs (small)

**Question:** does preceding context change the correct interpretation of the same words?

- **Design:** **minimal pairs**, the same focal utterance after two different contexts. For example, "I was going to do it after dinner" is information after a neutral question but a defensive excuse after a complaint. Controls use utterances whose label shouldn't change.
- **Scope:** 8 sets (16 items), human-QC'd, then blind-annotated by two annotators. No models.
- **Results:** only one of six contrasts (P05) was confirmed; both controls held their labels. Full-context kappa: validation 0.86, criticism 0.56, defensiveness 0.45, repair attempt 0.35. Annotators used free-text notes to flag uncertainty because the focal-only instructions were unclear.
- **Findings:** manufacturing clean context-dependent distinctions is less reliable than anticipated. That doesn't show context is unimportant: the ambiguity is itself a finding. Some behaviors stay identifiable across contexts. Dismissiveness fits none of the four labels.
- **Limits:** two annotators (so disagreements tie); `needs_context` inferred from notes.
- **Status:** closed; sets frozen by hash. They remain a small diagnostic with proposed, not validated, gold.

## POC 4 — data for a trained classifier (Phase 0 done)

**Question:** what data could train or evaluate a classifier: natural conversations, synthetic, or a mixture?

- **Phase 0 (done):** surveyed public datasets and downloaded PersonaConflicts, ESConv and Conversations Gone Awry, with provenance (`poc4/data/README.md`). **No public dataset labels our four behaviors.**
- **PersonaConflicts** (GPT-4 simulated; 1,878 couple dialogues; MIT) is the best source of realistic conflict. A 30-turn smoke test showed its tags don't transfer to our labels (criticism 3/8, defensiveness 3/8, validation 0/8).
- **ESConv** is the best pool for validation candidates (non-commercial licence).
- **Deferred:** the original plan (generate synthetic data, train a small encoder such as DeBERTa or XLM-R against a TF-IDF baseline) and human annotation of natural data. The latter is written up as a proposed POC 6 in `poc4/future_work.md`.
- **Why a trained model still matters later:** it runs locally, cheaply and quickly, which suits sensitive couple audio better than calling a hosted model.

## Where we're going

Mapped onto the end-to-end steps in `README.md`:

| Step | Status |
| --- | --- |
| 1. Text behavior classification | Measured (POC 2); good enough to integrate. External validation deferred (POC 6 proposal) |
| 2. Speech-to-text | Demonstrated once (POC 1, voice memo) |
| 3. Speaker-aware transcription | Not yet tested |
| 4. Classification on real transcripts | Not yet tested |
| 5. Sequence analysis | Not started |
| 6. Actionable output | Prototype report in POC 1 only |

The classifier has received most of the rigor so far. The largest unknowns for a real-couple prototype are now in steps 2–4: transcription quality, speaker attribution and turn segmentation, and how their errors affect classification.

### Keeping momentum, with rigor where it counts

- **Rigor is needed** wherever a claim is made: frozen gold labels before scoring, independent annotation before calling labels gold, held-out data for generalization, and stating the limits of small samples.
- **Speed is fine** for plumbing and exploration: wiring audio to transcript to classifier, report formats, and trying the pipeline on new inputs.
- **Next move: build the first integrated prototype.** We have a classifier with promising behavior, a frozen ontology, synthetic tests, and findings about context. That's enough. Wire audio → transcript → speaker turns → turn-level classification → communication suggestions → a usable interface, starting from the POC 2 Experiment B pipeline. PersonaConflicts dialogues can serve as realistic test conversations before real recordings.
- **Deferring rigor, not discarding it.** Once the four prototype milestones in `poc4/future_work.md` are met (transcription, integrated turn-level classification, suggestions, interface), run real conversations through the system. If classification errors turn out to matter, the proposed POC 6 human-annotation study becomes directly actionable.
- **Before involving a real couple:** consent, privacy and data retention (local processing helps), and a clear statement that the output is reflective support, not clinical assessment.
