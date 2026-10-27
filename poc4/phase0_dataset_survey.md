# POC #4 Phase 0 — Dataset survey (first pass)

Date: 2026-10-23. Desk research only: nothing has been downloaded or inspected yet. Licence and access details marked *unverified* need checking at the source before use.

## Headline

**No public dataset labels our four behaviors.** Not criticism, defensiveness, validation and repair attempt as ontology v1.0.0 defines them, and not Gottman's "Four Horsemen" as text labels. Every candidate below would need relabeling against the frozen ontology (the Phase 3 audit). Existing datasets can supply **conversations**, and sometimes neighbouring labels that help pre-select items, but not our gold.

The gap is real for a known reason: real conflict between close partners is private, so researchers either restrict access (Couples Therapy Corpus) or simulate it (PersonaConflicts).

## Candidates

Fit to ontology: **High** = romantic/close-relationship conflict with turn-level labels near ours; **Medium** = right kind of turns, wrong setting or labels; **Low** = useful only as hard negatives or background.

| Dataset | What it is | Size | Labels | Natural? | Access | Fit |
| --- | --- | --- | --- | --- | --- | --- |
| **PersonaConflicts Corpus** (Shen et al., EMNLP 2025) | Conflicts between friends, family and romantic partners, with backstories | 5,772 dialogues | Communication-breakdown types on a human-annotated subset (violent / nonviolent communication) | No (GPT-4 simulated) | GitHub: `mitmedialab/persona-conflicts-corpus-emnlp-2025`; licence *unverified* | **High** for criticism and defensiveness; some repair |
| **RESCUE-Bench** (2026) | Real couple and family interview conversations, relation-aware emotional support | 191 samples, 7,079 annotated turns | Relation patterns, viewpoints, support strategies; label set reportedly Gottman/EFT-grounded | Yes | Release *unverified* (arXiv 2609.09657) | **High** if released; check label mapping |
| **Couples Therapy Corpus** (UCLA/UW) | Real couples discussing a relationship problem, about 10 min each | 134 couples, 574 sessions | 33 behavior codes (CIRS/SSIRS), rated **per speaker per session**, not per turn | Yes | Restricted research access *(unverified)* | High content, but session-level labels and access make it impractical |
| **ESConv** | Emotional-support chats (seeker ↔ supporter) | 1,300 dialogues | Support strategies, e.g. reflection of feelings, affirmation | Crowd role-play | Public | **Medium** for validation; low for conflict |
| **EmpatheticDialogues** | Conversations grounded in emotional situations | 25k dialogues | Emotion of the situation | Crowd role-play | Public (CC BY-NC *unverified*) | **Medium** for validation; hard negatives |
| **M-EDESConv / EmoValidBench** (SIGDIAL 2026) | ED + ESConv responses with emotional-validation labels, plus an English–Japanese version | ~98.6k EN responses; 5,805 hand-labeled, rest classifier-labeled | Validation yes/no | Crowd role-play | GitHub `zihaurpang/Multilingual-Emotional-Validation`; data release *unverified* | **Medium–High for validation only**; use the hand-labeled 5.8k, not the auto-labeled rest |
| **EPITOME** (Sharma et al., 2020) | Reddit / TalkLife mental-health post–response pairs | 10,143 pairs | Empathy: emotional reactions, interpretations, explorations | Yes | Reddit portion public; TalkLife restricted | Medium for validation; no conflict |
| **Conversations Gone Awry** (ConvoKit: Wiki, CMV, CMV-Large) | Online discussions that do or don't derail into personal attacks | 4k–20k conversations | Conversation-level "derailed" flag | Yes | ConvoKit download; data licence *unverified* (platform terms apply) | **Medium** for criticism-like attacks and defensiveness; strangers, not partners |
| **KODIS** (2025) | Buyer–seller dispute role-plays, including apology demands | Thousands of dialogues, 75+ countries | Emotion and strategy annotations | Role-play | Authors say it is available; terms *unverified* | Low–Medium: apology and defensiveness in conflict, but not intimate |
| **PsyDefConv** (2025) | ESConv seekers labeled for psychological defense mechanisms (DMRS) | 200 dialogues, 2,336 utterances | 9 defense levels, κ = 0.64 | Crowd role-play | Shared-task data (BioNLP 2026) | **Low**: "defense mechanism" ≠ our defensiveness (DEF is interactional deflection) |
| **AnnoMI** | Motivational-interviewing demo sessions, expert annotated | 133 conversations | Therapist reflections, questions, etc. | Yes (demonstration videos) | Freely available | Low: reflections are near validation, but a therapy setting |
| **CANDOR** | Natural video conversations between strangers | ~1,650 conversations | None relevant | Yes | By request | Low: mostly no-label hard negatives |

Not found: any public text dataset or classifier for Gottman's Four Horsemen. Popular sources discuss the framework heavily, but there is no NLP release. ("DefMoN", cited in the POC #4 README as a precedent for XLM-R, appears in a Substack post describing a synthetic generation framework, not a published dataset.)

### Confirmed after download (2026-10-23)

PersonaConflicts, ESConv and CGA-CMV are in `data/raw/`; details are in `data/README.md`.

- **Licences:** PersonaConflicts MIT; ESConv CC BY-NC 4.0 (academic, non-commercial); CGA-CMV none stated (Reddit terms apply).
- **PersonaConflicts is better than expected.** 1,878 of its 5,772 dialogues are between couples, and 100 dialogues carry turn-level human tags from nonviolent-communication theory. Three of these tags plausibly map to ours: Moralistic Judgment ≈ criticism (1,001 tags), Denial of Responsibility ≈ defensiveness (659), Empathic/Understanding ≈ validation (997). Nothing maps to repair attempt. These mappings are hypotheses for the relabel pilot to test.
- **ESConv** supporter turns tagged Reflection of feelings (1,436) and Restatement or Paraphrasing (1,089) are the validation candidate pool.

## What this means for natural vs synthetic vs mixture

- **Natural intimate-partner conflict with turn-level labels doesn't exist publicly.** A purely natural training set would mean relabeling conversations from neighbouring settings (support chats, online arguments, disputes) where the four behaviors are rarer and look different.
- **Validation is the best-served label.** ESConv, ED, EPITOME and M-EDESConv all carry it or something close, so natural data could cover it well.
- **Criticism and defensiveness** appear naturally in online arguments (CGA), but between strangers. The closest intimate data, PersonaConflicts, is itself synthetic (GPT-4), so it's a second generator to test against, not a natural source.
- **Repair attempt is the worst-served label**, and it was also the least reliable in POC #3 (κ 0.35). Any source will need targeted collection or generation.

**Provisional recommendation: a mixture.**

1. Use **natural data for evaluation**, not just training. A relabeled natural sample (e.g. CGA + ESConv turns, plus RESCUE-Bench if released) is the strongest version of the Phase 4 independent held-out set. It answers H3 better than independently written synthetic examples.
2. Use **synthetic data for training coverage**, especially defensiveness hard negatives and repair attempts, with the Phase 1 lexical controls.
3. Treat **PersonaConflicts as an out-of-generator test set**: different generator (GPT-4), different prompts, relationship setting.

## Next steps

1. Download and inspect the top three: PersonaConflicts, ESConv (and the M-EDESConv hand-labeled subset if released), and CGA-CMV. For each, confirm the licence, format, whether there's multi-turn context before each turn, and roughly what share of turns could carry one of our labels.
2. Check RESCUE-Bench for a data release and its label set.
3. Pilot-relabel about 50 turns from each against ontology v1.0.0 to estimate the label yield per source before committing.
4. Then settle the mixture and update POC #4's title, goal and hypotheses (currently synthetic-only).

## Sources

- PersonaConflicts / "Words Like Knives": <https://arxiv.org/abs/2505.21451>
- RESCUE-Bench: <https://arxiv.org/pdf/2609.09657>
- Couples Therapy Corpus: <https://www.paperswithcode.com/dataset/couples-therapy>
- Emotional validation (M-EDESConv, EmoValidBench): <https://arxiv.org/pdf/2606.11875>, <https://aclanthology.org/2026.sigdial-1.16/>
- EPITOME: <https://arxiv.org/pdf/2009.08441>
- ESConv: <https://service.tib.eu/ldmservice/dataset/esconv>
- Conversations Gone Awry: <https://convokit.cornell.edu/documentation/awry.html>, <https://convokit.cornell.edu/documentation/awry_cmv.html>
- KODIS: <https://arxiv.org/abs/2504.12723>
- PsyDefConv: <https://arxiv.org/pdf/2512.15601>
- DefMoN post: <https://profryankim.substack.com/p/defmon-reading-the-hidden-defenses>
- AnnoMI: <https://astro.paperswithcode.com/paper/anno-mi-a-dataset-of-expert-annotated>
- CANDOR: <https://convokit.cornell.edu/documentation/candor.html>

## PersonaConflicts smoke test (2026-10-27)

Question: can PersonaConflicts' existing turn tags stand in for our labels?

- **Sample:** 30 turns from the 172 annotation rows whose tags align with dialogue turns: 8 each tagged Moralistic Judgment, Denial of Responsibility and Empathic/Understanding, and 6 with none of those tags (seed 42, up to 4 turns of context). Script: `scripts/sample_persona_conflicts_smoke.py`; items: `data/samples/pc_smoke_v1.jsonl`.
- **Labeling:** Claude (Opus 5.5) labeled the shuffled items blind to their tags against ontology v1.0.0 (`data/labels/pc_smoke_v1_claude.csv`). One model labeler: a smoke test, not gold.
- **Scoring:** `scripts/score_pc_smoke.py`.

| Source tag | Mapped label | Items | Relabeled as mapped label |
| --- | --- | --- | --- |
| Moralistic Judgment | criticism | 8 | 3 |
| Denial of Responsibility | defensiveness | 8 | 3 |
| Empathic/Understanding | validation | 8 | **0** |
| (none of the above) | – | 6 | 0 labels of any kind |

**Results:**

- **The tags can't serve as our labels.** Moralistic Judgment and Denial of Responsibility pick out criticism and defensiveness about 3 times in 8: useful for pre-selecting candidates, not as gold. Empathic/Understanding never matched validation; it tags general warmth, agreement and encouragement ("That sounds nice", "we are in this together"), which our ontology excludes (VAL-E1, REP-E1).
- The tags are a union over two MTurk workers, so a single annotator's tag is enough to mark a turn. That makes them noisy: one clearly validating turn ("I can see that. It's always hard when people around you are in conflict.") carries Moralistic Judgment.
- **Dismissiveness appears again** as the main uncovered behavior (S13, S14: minimizing someone's grief), echoing POC #3's P06.
- **The conversations themselves are useful:** realistic multi-turn couple and family conflict, with criticism and defensiveness in natural phrasing and few stock phrases. Repair attempts are rare.

## Phase 0 conclusion

- No external dataset supplies labels for our ontology, and PersonaConflicts' tags don't transfer. Any external evaluation set has to be relabeled by people.
- **PersonaConflicts** (primary) and **ESConv** (supplemental, for validation) are the sources to use for that, deferred to the proposed human-annotation study in `future_work.md`.
- Meanwhile, PersonaConflicts dialogues can serve as realistic, unlabeled test conversations for the integrated prototype.
