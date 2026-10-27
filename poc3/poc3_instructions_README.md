# POC #3 — Context-Dependent Minimal Pairs

## Goal: Determine whether preceding context changes the correct interpretation of an utterance under the frozen ontology, and for which behaviors

> **Scope: deliberately small.** Eight minimal-pair sets (16 items), QC'd and independently annotated. No full dataset and no model runs. The sets then serve as a diagnostic challenge set for POC #4 (`poc4/poc4_instructions_README.md`).

### Why

POC #2's context ablation (Experiment C) could not show what context contributes: most focal turns carried lexical cues that identified their label on their own ("You never…", "I'm sorry…", "Of course you're anxious…"). A minimal pair removes that confound by holding the focal utterance constant and changing only the preceding dialogue. If the correct label changes, the words alone cannot have decided it.

### Design

- A **set** is one focal utterance placed after two different preceding dialogues: same words, same speaker, same turn position. The focal turn is the last turn, so no following turn reveals the label.
- **Contrast sets** are expected to change interpretation (a behavior vs none, or a label added). **Control sets** use a lexically marked utterance whose label should not change.
- Differences are not forced. Each variant's gold must be defensible under ontology v1.0.0 (frozen), and each set records the specific criterion that changes between contexts, quoted word for word (`criterion_contrast`).
- A focal utterance qualifies only if it is ambiguous alone and each reading meets a named criterion. Short concessions often fail the second test: "Okay, I'll do it" is likely excluded from repair as appeasement in any context.
- Defensiveness is judged by whether the response deflects accountability, not by whether it follows a complaint.

### The sets

`pilot/poc3_pilot_sets.json` (v0.2.0-draft):

| Set | Type | Focal utterance | Gold (context 1 → 2) | Status |
| --- | --- | --- | --- | --- |
| P01 | contrast | "I was going to do it after dinner." | none → defensiveness | needs adjudication |
| P02 | contrast | "That's just how you are." | none → criticism | proposed |
| P03 | contrast | "Can we slow down?" | repair attempt → none | proposed |
| P04 | contrast | "That makes sense." | validation → none | proposed |
| P05 | contrast | "You always do this." | criticism → criticism + defensiveness | proposed (revised) |
| P06 | contrast probe | "Sure, whatever you want." | none → none | contested |
| P07 | control | "You never think about anyone but yourself." | criticism → criticism | proposed |
| P08 | control | "I'm sorry I raised my voice. Can we start again?" | repair attempt → repair attempt | proposed |

### Steps

1. **Draft and QC** — done. Review 1 (2026-10-11): 6 keep, 1 revise (P05, revised), 1 provisional (P06); P01 and P06 need independent adjudication. Record: `pilot/poc3_pilot_qc.md`.
2. **Independent annotation** — done (2026-10-23), two annotators (AA, JD). Give annotators only `pilot/annotation_packet/`: a focal-only sheet first, then the 16 variants shuffled, all four labels judged (one required `answer` per row, optional `note`). At least two annotators who did not write or review the sets. Returned files go in `pilot/annotations/` as `focal_only_<initials>.csv` and `full_context_<initials>.csv`. Keep `pilot/annotation_key/` private; it maps blind IDs back to sets and proposed gold.
3. **Score** — done. `python poc3/pilot/score_annotations.py` reports per-label agreement, majority vs proposed gold, and per set: context-dependent (confirmed), not ambiguous alone, contrast not confirmed, probe outcome, or control stability.
4. **Record findings** — done (2026-10-23). See Results. POC #3 is closed.

## Results

### Data handling

- The focal-only sheet's instructions didn't make the `needs_context` option clear, so annotators used the `note` column to flag uncertainty instead. Four focal-only answers whose notes expressed uncertainty were recoded to `needs_context` (all JD's: F02 defensiveness "80% certain"; F03 defensiveness and repair_attempt "Either is likely"; F06 validation "75% likely validation"). F08's note explains a confident answer and was left as `yes`. AA left no notes. The full-context sheet allows only yes/no and was scored as answered.
- Unmodified returns are kept in `pilot/annotations/raw/`.

### Agreement (full context, 16 items, 2 annotators)

| Label | Observed agreement | Cohen's kappa |
| --- | --- | --- |
| validation | 0.94 | 0.86 |
| criticism | 0.81 | 0.56 |
| defensiveness | 0.81 | 0.45 |
| repair_attempt | 0.75 | 0.35 |

Majority vs proposed gold: 11–12 of 16 items per label. With two annotators, any disagreement is a tie.

### By set

| Set | Type | Construct | Focal only | Variants: majority (proposed) | Outcome |
| --- | --- | --- | --- | --- | --- |
| P01 | contrast | defensiveness | tie | v1 no (no); v2 tie (yes) | contrast not confirmed |
| P02 | contrast | criticism | yes | v1 tie (no); v2 tie (yes) | contrast not confirmed |
| P03 | contrast | repair_attempt | yes | v1 tie (yes); v2 tie (no) | contrast not confirmed |
| P04 | contrast | validation | tie | v1 yes (yes); v2 yes (no) | contrast not confirmed |
| P05 | contrast | defensiveness | no | v1 no (no); v2 yes (yes) | contrast confirmed, but not ambiguous alone |
| P06 | probe | defensiveness | tie | v1 no (no); v2 yes (no) | annotators differ from proposal |
| P07 | control | criticism | yes | v1 yes (yes); v2 yes (yes) | stable |
| P08 | control | repair_attempt | yes | v1 yes (yes); v2 yes (yes) | stable |

### Findings

- **Our attempt to manufacture clean context-dependent distinctions was less reliable than we anticipated.** Only one of six contrasts (P05) was confirmed, and its focal utterance was not ambiguous on its own.
- **This does not show that context is unimportant.** Annotators split on most contrast variants and flagged uncertainty on single turns. The ambiguity itself is a finding, not a defect to engineer away.
- **Some behaviors stay identifiable despite changes in context.** Both controls (P07 criticism, P08 repair attempt) held their labels across contexts, and validation had the highest agreement.
- **Repair attempt and defensiveness are the least stable labels in context** (kappa 0.35 and 0.45).
- **Some intuitive context effects fall outside the four constructs.** P06's dismissive reading meets no label under the frozen ontology, yet annotators labeled its second variant defensiveness.
- **Defensiveness is easy to overgeneralize.** P01's defensive reading split the annotators.

### Limitations

- Only two annotators, so ties could not be broken.
- The focal-only instructions were unclear, so `needs_context` was inferred from notes.
- A stronger model (e.g. Opus) might generate better context variants or proposed labels than this hand-built pilot.

### Disposition

The purpose was never a validated dataset, and the sets are not being refined further. The next step is to build and evaluate a useful classifier rather than prove that hand-designed contrasts behave as expected (see POC #4). The pilot sets remain usable as a small diagnostic, with gold labels proposed rather than validated.

Frozen at close (SHA-256):

- `pilot/poc3_pilot_sets.json` (v0.2.0-draft): `9cc266fc64bd3ce0e609bbd5c990c2e6c7614c61203cc192a232ea3e6476126f`
- `pilot/annotation_key/annotation_key.json`: `0fe8ce8ec636c92c8ec867fffeaf55cf2ae88ebb5ec87db8dde744462f0eacb5`
