# POC #4 data

## Layout

```
data/
  README.md          this manifest
  raw/               downloads exactly as received (gitignored; re-download from the sources below)
    persona_conflicts/
    esconv/
    cga_cmv/         original .zip plus extracted/
```

Planned, as Phase 0 continues:

- `samples/`: the ~50-turn pilot samples drawn from each source for relabeling (committed)
- `labels/`: pilot relabels against ontology v1.0.0 (committed)

Rules: never edit files under `raw/`. Anything derived goes in a sibling folder, with the script that made it. Record any new download in the table below.

## Sources

Downloaded 2026-10-23.

| Folder | Source | Version | Licence | Use restrictions |
| --- | --- | --- | --- | --- |
| `raw/persona_conflicts/` | [mitmedialab/persona-conflicts-corpus-emnlp-2025](https://github.com/mitmedialab/persona-conflicts-corpus-emnlp-2025) | commit `c41ea89aaa143d49688dfcda3110bbeb846cbe7a` | MIT | Cite Shen et al., EMNLP 2025 |
| `raw/esconv/` | [thu-coai/Emotional-Support-Conversation](https://github.com/thu-coai/Emotional-Support-Conversation) (`ESConv.json`, `LICENSE`, `README.md` only) | `main` on 2026-10-23 | CC BY-NC 4.0 | Academic research only; non-commercial |
| `raw/cga_cmv/` | [ConvoKit: Conversations Gone Awry, CMV](https://convokit.cornell.edu/documentation/awry_cmv.html) (`conversations-gone-awry-cmv-corpus.zip`) | as served on 2026-10-23 | None stated | Reddit content; Reddit's terms apply. Cite Chang & Danescu-Niculescu-Mizil 2019 |

SHA-256:

```
580a88a048b496c8e48dfa14afcc75a6f930789494a83bd52fcd01d197c28733  persona_conflicts/dataset_final.csv
c08ec5b913e30902446b29f4deff991069a59a9ecc6dd9664e12fcd1f7ba0c45  persona_conflicts/mturk_aggregate.csv
0f81fd39c0995e0c247b9e78e312fb29fda24bd338b80212ff166aa7baa46591  persona_conflicts/mturk_negative_backstory.csv
3f6d82bcabd95c68ae8d9c88fb44dbb0a015a46f3ca81f9ab5655cdc6a65217c  persona_conflicts/mturk_positive_backstory.csv
483b6ba8f981a04d739c04b90bbfcb114a1abc3589145eb7ebb5f75ca4c730dd  persona_conflicts/sotopia_agent_profiles.csv
5f6d1631606b0f2b3da2d9c24833592fd1a535c905ca22274414d83eecd4dbf5  persona_conflicts/Interpersonal_Conflict_Scenarios.csv
aa0556c5b330562ba009c1cd5137486bfa2a7255f33225a6524cd58f7efdd9af  esconv/ESConv.json
eb5b7dc7a043c9ec9078d8ca0cc43c0abc58f41d30d09a32ff79dad6643d885b  cga_cmv/conversations-gone-awry-cmv-corpus.zip
```

## What's in each

### PersonaConflicts (GPT-4 simulated)

- `dataset_final.csv`: 5,772 dialogues, half `conflict` and half `nonconflict`. Text is in the `conversation` column ("Turn #n\nName: text"); median 15 turns.
- Relationships: friend 1,940, **couple 1,878**, siblings 1,166, parent-child 402, extended family 306, grandparent-grandchild 80.
- Each row also has a scenario, the intended "violent communicator", and positive and negative backstories.
- **Turn-level human labels** exist for 100 dialogues (240 annotation rows, 2 MTurk workers each, 80 rows on couples) in `mturk_*.csv`. `turn_vc_union` / `turn_nvc_union` hold nonviolent-communication tags for each turn. Counts across `mturk_aggregate.csv`:
  - Violent: Moralistic Judgment 1,001, Denial of Responsibility 659, Comparison 469, Demand 433, Deserve Thinking 409
  - Nonviolent: Neutral Observation 1,661, Feeling Statement 1,417, Empathic/Understanding 997, Request 674, Need Statement 477
  - Plus a few free-text tags (about 60 in total).
- `transformed_conversation` (the turn-level JSON) is filled only for 250 rows, and its `nvc_types` are empty in `dataset_final.csv`. Use the `conversation` text, and the mturk files for labels.
- Rough mapping to our ontology, **to be tested, not assumed**: Moralistic Judgment ≈ criticism; Denial of Responsibility ≈ defensiveness; Empathic/Understanding ≈ validation. Nothing maps to repair attempt.

### ESConv (crowd role-play, emotional support)

- `ESConv.json`: 1,300 dialogues, 38,365 turns, seeker ↔ supporter.
- Supporter turns carry a strategy. Counts: Question 3,801; Others 3,341; Providing Suggestions 2,954; Affirmation and Reassurance 2,827; Self-disclosure 1,713; **Reflection of feelings 1,436**; Information 1,215; **Restatement or Paraphrasing 1,089**.
- Reflection of feelings and Restatement are the natural pool for validation candidates. Suggestions and Reassurance are its hard negatives (VAL-E1, VAL-E2).
- Not conflict: expect almost no criticism, defensiveness or repair.

### CGA-CMV (Reddit ChangeMyView)

- `extracted/conversations-gone-awry-cmv-corpus/`: ConvoKit format. 6,842 conversations, 42,964 utterances (`utterances.jsonl`, `conversations.json`).
- Conversations come in pairs: one derails into a personal attack and one doesn't (`pair_id`, `has_removed_comment`, `split`).
- Strangers arguing about ideas, often long multi-paragraph comments. Candidate source for criticism and defensiveness in a non-intimate register.
