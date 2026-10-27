# behavior classifier

A repo for an ML POC to analyze and classify conversational patterns.

## POCs

For a high-level overview of what each POC tested, found, and where the project is heading, see [poc_rundown.md](poc_rundown.md).

- [poc1/](poc1/poc1_instructions_README.md) — define the four labels, build a baseline classifier, add theory grounding, and run it against a live audio-derived transcript.
- [poc2/](poc2/poc2_instructions_README.md) — evaluate the four behaviors against a frozen synthetic test set with baseline, grounding, and context-ablation experiments. Frozen.
- [poc3/](poc3/poc3_instructions_README.md) — a small minimal-pair study of whether preceding context changes the correct label for the same words. Done.
- [poc4/](poc4/poc4_instructions_README.md) — dataset survey for training and evaluating a classifier (Phase 0 done); a deferred human-annotation study is proposed in [poc4/future_work.md](poc4/future_work.md).

## Future Work

The end-to-end product:

1. Text behavior classification: Detect defined communication behaviors at the turn level, using conversational context. This is related to sentiment analysis, but asks what a turn is doing interactionally, not just whether its tone is positive or negative.
2. Speech-to-text: Choose a speech recognition app or service that produces accurate text.
3. Speaker-aware transcription: Add turn boundaries, speaker labels, and timestamps. This may need diarization and manual correction; speaker labels and turn boundaries are themselves error-prone.
4. Behavior classification: Apply the validated classifier to the transcript, preserving enough context to interpret each turn.
5. Sequence analysis: Identify patterns across turns, with uncertainty and supporting transcript evidence rather than treating isolated detections as definitive.
6. Actionable output: Offer a neutral, practical guide to improving connection, grounded in the observed interaction and phrased as suggestions rather than diagnosis or certainty.

### Keep the steps separate during development

- Establish text-classification quality.
- Measure how transcription and speaker-attribution errors affect it.
- For real recordings, plan for: 
  - consent
  - privacy
  - data retention
  - a clear statement that the output is reflective support, not clinical assessment.
