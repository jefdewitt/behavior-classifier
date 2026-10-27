# Future work

## Proposed POC #6 — Human annotation and external validation

Status: **deferred** (proposed 2026-10-27). The number is provisional and depends on what comes next.

### Objective

Determine whether independent human annotators can reliably identify our four conversational behaviors in naturally occurring dialogue, and whether our classifier agrees with their judgments.

### Why deferred, and when to revisit

We already have a classifier with promising behavior (POC #2), a frozen ontology, synthetic tests, and findings about how context matters (POC #3). That is enough to build the first integrated version. This study strengthens the scientific foundation. It isn't a prerequisite for the prototype, so we're deferring rigor rather than discarding it.

Revisit once the prototype has:

1. audio transcription working
2. turn-level classification integrated
3. communication suggestions being generated
4. a usable interface connecting everything

At that point real conversations can run through the system, and we can see whether classification errors are a meaningful limitation. If they are, this study becomes directly actionable rather than exploratory. It doesn't need to wait until the whole prototype is finished.

### Proposed scope

- **Dataset:** PersonaConflicts as the primary source, ESConv as supplemental. Both are downloaded, with provenance, in `data/README.md`.
- **Sample:** start with 40–60 focal turns.
- **Annotators:** two independent human annotators using the frozen ontology (v1.0.0). Neither should have written the ontology, the samples or the classifier prompts.
- **Method:** compare focal-only and full-context labeling, as in POC #3. Every label judged on every turn; adjudicate disagreements with a record.
- **Metrics:** per-label observed agreement and Cohen's kappa; a disagreement analysis; classifier F1 against the adjudicated labels (all-labels macro-F1, per POC #2).
- **Deliverables:** an independently annotated evaluation set (versioned and hashed), and a report on where the classifier succeeds or struggles.

### Dataset candidates

| Source | Role | Why | Watch for |
| --- | --- | --- | --- |
| PersonaConflicts (`data/raw/persona_conflicts/`) | Primary | 1,878 couple dialogues of realistic multi-turn conflict; criticism and defensiveness in natural phrasing; MIT licence | GPT-4 simulated, so not truly natural; few repair attempts; its turn tags don't transfer to our labels (smoke test) |
| ESConv (`data/raw/esconv/`) | Supplemental | About 2,500 supporter turns tagged Reflection of feelings or Restatement, a validation candidate pool, plus hard negatives (suggestions, reassurance) | Not conflict; CC BY-NC 4.0, academic use only |
| CGA-CMV (`data/raw/cga_cmv/`) | Optional | Real (not simulated) arguments that turn into personal attacks | Strangers, not partners; long comments; no licence stated |
| RESCUE-Bench | If released | Real couple and family conversations with Gottman/EFT-grounded labels | Release and access unconfirmed |

Full survey: `phase0_dataset_survey.md`.

### Protocol notes carried from POC #3 and the Phase 0 smoke test

- **Make `needs_context` an explicit, required option** on the focal-only sheet, with an example. In POC #3, annotators wrote their uncertainty into free-text notes instead.
- **Use at least three annotators if possible, or plan adjudication.** With two, every disagreement is a tie.
- **Stratify the sample.** Use PersonaConflicts tags only to pre-select: Moralistic Judgment and Denial of Responsibility matched criticism and defensiveness about 3 times in 8; Empathic/Understanding never matched validation. Take validation candidates from ESConv. Repair attempts are rare in every source and need deliberate oversampling.
- **Expect dismissiveness** (minimizing someone's feelings) that fits no label. Record it in a separate free-text field rather than forcing it into a label, so the evidence for a possible ontology revision accumulates.
- Keep the answer key private, give annotators only the packet, and score with a script, as in POC #3 (`poc3/pilot/score_annotations.py` is a starting point).
