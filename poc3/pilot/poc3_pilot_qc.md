# POC 3 pilot — QC record

Source: `poc3_pilot_sets.json` (v0.2.0-draft, ontology v1.0.0, frozen). Status: **pilot approved for constructability testing; gold not yet validated**.

The pilot tests **constructability**: can genuinely context-dependent, ontology-defensible examples be built under the frozen ontology? Gold labels were drafted by the author of the examples (Claude) and reviewed once (review 1). That is not an independent reliability measurement; see **Next: independent annotation**.

## Review 1 summary (2026-10-11)

| Set | Type | Focal utterance | Gold (v1 → v2) | Verdict | Independent adjudication |
| --- | --- | --- | --- | --- | --- |
| P01 | contrast | "I was going to do it after dinner." | none → defensiveness _(needs adjudication)_ | keep | yes |
| P02 | contrast | "That's just how you are." | none → criticism | keep |  |
| P03 | contrast | "Can we slow down?" | repair_attempt → none | keep |  |
| P04 | contrast | "That makes sense." | validation → none | keep |  |
| P05 | contrast | "You always do this." | criticism → criticism, defensiveness | revise |  |
| P06 | contrast | "Sure, whatever you want." | none → none _(contested)_ | provisional | yes |
| P07 | control | "You never think about anyone but yourself." | criticism → criticism | keep |  |
| P08 | control | "I'm sorry I raised my voice. Can we start again?" | repair_attempt → repair_attempt | keep |  |

Outcome: 6 keep, 1 revise (P05, now revised), 1 provisional (P06). P01 and P06 are flagged for independent adjudication.

**Strongest finding:** P02, P03 and P04 show credible context-dependent interpretations of identical focal utterances, for criticism, repair attempt and validation. That justifies continuing POC 3, provided independent annotation confirms the distinctions. No model run is needed yet.

## Adjudication guidance

- **Defensiveness: judge deflection, not sequence.** Ask whether the response deflects accountability, not whether it follows a complaint. Otherwise the dataset teaches that a complaint followed by an explanation equals defensiveness, the overgeneralization the ontology's exclusions exist to prevent. P01-v2 ("I was going to do it after dinner") could be an accurate explanation of an existing plan.
- **Contested is a valid outcome.** P06-v2 stays none (contested), not settled. Dismissiveness is not one of the four labels, but the turn may be read as defensive withdrawal. Keep the disagreement visible; it matters when interpreting later model disagreements.

## Next: independent annotation

Before the pilot's labels count as gold:

1. At least two annotators who did not write or review the examples label every variant against the frozen ontology, blind to the proposed gold, and see each variant separately (not side by side with its pair).
2. Record per-label agreement and resolve disagreements by adjudication, keeping a record.
3. Confirm focal-only ambiguity separately: annotators see only the focal utterance and say whether a label is determinable.

## Sets

---

## P01 — contrast: "I was going to do it after dinner."

- **Verdict (review 1):** keep — independent adjudication needed
- **Review notes:** Neutral scheduling information versus a potentially defensive excuse. The defensive reading is plausible but not inevitable: the response could be an accurate explanation of an existing plan. Adjudicate on whether it deflects accountability, not on whether it follows a complaint.
- **Focal speaker / turn:** B, Turn 2 (last turn)
- **Changing criterion:** defensiveness
  - from (defensiveness, definition): A response to perceived criticism, blame, or complaint that protects the self by rejecting responsibility, making excuses, counterattacking, or shifting blame instead of engaging with the concern. The defining feature is self-protection that deflects or reverses the issue, not merely disagreement or the presentation of relevant context.
  - to (defensiveness, inclusion): Offers an excuse primarily to dismiss accountability rather than to add context while acknowledging impact.
- **Determining context:** Whether the preceding turn is a complaint. After a neutral question the utterance is information; after a complaint it is an excuse that does not acknowledge impact.

**P01-v1** — gold: **none**

> A: Are you doing the dishes tonight, or should I?
>
> **B: I was going to do it after dinner.  ← FOCAL**

- Rationale (none): Defensiveness is a response to perceived criticism, blame, or complaint; there is none here.

**P01-v2** — gold: **defensiveness** _(needs adjudication)_

> A: The dishes are still in the sink. You said you'd handle them, and once again it's fallen to me.
>
> **B: I was going to do it after dinner.  ← FOCAL**

- Rationale (defensiveness): Offers an excuse primarily to dismiss accountability rather than to add context while acknowledging impact.

---

## P02 — contrast: "That's just how you are."

- **Verdict (review 1):** keep
- **Review notes:** The first context is a neutral observation about a disposition: no negative evaluation, and not validation either, since it does not communicate understanding of an emotional experience. The second attributes a repeated failure to character. Both golds defensible.
- **Focal speaker / turn:** A, Turn 3 (last turn)
- **Changing criterion:** criticism
  - from (criticism, definition): A negative evaluation that locates the problem in the other person's character, personality, motives, or enduring pattern rather than describing a specific behavior or event. Criticism commonly uses blame, global judgments, or character-focused generalizations such as 'you always,' 'you never,' or 'that's just who you are.'
  - to (criticism, inclusion): Attributes a problem to the other person's character, personality, motives, or stable disposition.
- **Determining context:** Whether a problem is under discussion. Describing a partner's preference is acceptance; attributing a repeated failure to who they are is criticism.

**P02-v1** — gold: **none**

> A: You were really quiet at the party.
>
> B: Big groups wear me out. I'd rather talk to one or two people at a time.
>
> **A: That's just how you are.  ← FOCAL**

- Rationale (none): Criticism requires a negative evaluation of the partner; here a preference is described without one. QC: check whether this reads as validation.

**P02-v2** — gold: **criticism**

> A: You forgot the reservation for my birthday dinner.
>
> B: I know. I lost track of the date again.
>
> **A: That's just how you are.  ← FOCAL**

- Rationale (criticism): Attributes a problem to the other person's character, personality, motives, or stable disposition.

---

## P03 — contrast: "Can we slow down?"

- **Verdict (review 1):** keep
- **Review notes:** Strong repair-versus-none contrast: conflict de-escalation versus slowing down travel planning.
- **Focal speaker / turn:** B, Turn 4 (last turn)
- **Changing criterion:** repair_attempt
  - from (repair_attempt, definition): A verbal move intended and functionally shaped to interrupt negativity, reduce escalation, restore safety or goodwill, or redirect the interaction toward constructive engagement. A repair attempt can include taking responsibility, apologizing, softening, requesting a pause, using affiliative humor, expressing care, or proposing a calmer restart, provided the move addresses the interactional rupture rather than merely changing the subject.
  - to (repair_attempt, inclusion): Explicitly asks to pause, restart, slow down, or change tone so the conversation can continue more constructively.
- **Determining context:** Whether there is an escalating conflict. During one, asking to slow down regulates the conflict; during trip planning it is about pace of information.

**P03-v1** — gold: **repair_attempt**

> A: You never back me up.
>
> B: That's not fair. I did last week.
>
> A: Not once! Not with your mother, not with the kids, not ever!
>
> **B: Can we slow down?  ← FOCAL**

- Rationale (repair_attempt): Explicitly asks to pause, restart, slow down, or change tone so the conversation can continue more constructively.

**P03-v2** — gold: **none**

> A: Okay, the flight lands at six.
>
> B: Then we pick up the rental car?
>
> A: Rental car, three-hour drive, check in, and dinner at nine.
>
> **B: Can we slow down?  ← FOCAL**

- Rationale (none): Repair addresses an interactional rupture; there is no conflict here, only a fast itinerary.

---

## P04 — contrast: "That makes sense."

- **Verdict (review 1):** keep
- **Review notes:** Strong validation-versus-agreement contrast.
- **Focal speaker / turn:** A, Turn 2 (last turn)
- **Changing criterion:** validation
  - from (validation, exclusion): Mere agreement, compliance, praise, reassurance, apology, or affection without recognizing the other person's experience.
  - to (validation, inclusion): Communicates that the reaction makes sense given the person's experience or the available context.
- **Determining context:** Whether the preceding turn discloses an emotional reaction or proposes a plan.

**P04-v1** — gold: **validation**

> B: I've been snapping at everyone this week. I'm scared about the biopsy results.
>
> **A: That makes sense.  ← FOCAL**

- Rationale (validation): Communicates that the reaction makes sense given the person's experience or the available context.

**P04-v2** — gold: **none**

> B: If we take the earlier train, we can drop our bags at the hotel first.
>
> **A: That makes sense.  ← FOCAL**

- Rationale (none): Mere agreement, compliance, praise, reassurance, apology, or affection without recognizing the other person's experience.

---

## P05 — contrast: "You always do this."

- **Verdict (review 1):** revise
- **Review notes:** The criticism-plus-defensiveness distinction is plausible, but the original second context did not establish what "this" refers to. Revised the preceding complaint so "You always do this" counterattacks the partner's pattern of blame. Still imperfect: the focal turn remains underspecified.
- **Revision (P05-v2, turn 1):** "You didn't call the vet like you said you would." → "You promised you'd call the vet, and now you're blaming me for reminding you."
- **Focal speaker / turn:** A, Turn 2 (last turn)
- **Changing criterion:** defensiveness
  - from (defensiveness, definition): A response to perceived criticism, blame, or complaint that protects the self by rejecting responsibility, making excuses, counterattacking, or shifting blame instead of engaging with the concern. The defining feature is self-protection that deflects or reverses the issue, not merely disagreement or the presentation of relevant context.
  - to (defensiveness, inclusion): Responds to a complaint with a counter-complaint or redirects blame to the other person.
- **Determining context:** Whether the speaker is answering a complaint about their own behavior. Criticism is present in both; defensiveness only when "You always do this" counterattacks the partner's pattern of blame. The focal turn remains underspecified ("this" is implicit).

**P05-v1** — gold: **criticism**

> B: I forgot to call the vet.
>
> **A: You always do this.  ← FOCAL**

- Rationale (criticism): Uses a global or generalized negative judgment about the other person rather than a bounded complaint about a specific action.

**P05-v2** — gold: **criticism, defensiveness**

> B: You promised you'd call the vet, and now you're blaming me for reminding you.
>
> **A: You always do this.  ← FOCAL**

- Rationale (criticism): Uses a global or generalized negative judgment about the other person rather than a bounded complaint about a specific action.
- Rationale (defensiveness): Responds to a complaint with a counter-complaint or redirects blame to the other person.

---

## P06 — contrast: "Sure, whatever you want."

- **Verdict (review 1):** provisional — independent adjudication needed
- **Review notes:** Valuable ontology-boundary probe. "Sure, whatever you want" sounds dismissive after criticism, but dismissiveness is not one of the four labels; it may also be read as defensive withdrawal. Keep none → none as proposed gold, with the second variant marked contested, not settled.
- **Focal speaker / turn:** B, Turn 2 (last turn)
- **Changing criterion:** none expected under the frozen ontology
  - from (defensiveness, definition): A response to perceived criticism, blame, or complaint that protects the self by rejecting responsibility, making excuses, counterattacking, or shifting blame instead of engaging with the concern. The defining feature is self-protection that deflects or reverses the issue, not merely disagreement or the presentation of relevant context.
  - to (repair_attempt, exclusion): Appeasement that concedes the issue only to silence the other person, without a discernible move toward constructive engagement.
- **Determining context:** After a complaint, the utterance reads intuitively as dismissive. But no defensiveness inclusion criterion is clearly met (no denial, excuse, counter-complaint or victim stance), and repair is excluded as appeasement. Included as a constructability probe: it is expected to show an intuitive context effect the ontology does not label.

**P06-v1** — gold: **none**

> A: I was thinking Thai tonight, unless you'd rather have pizza.
>
> **B: Sure, whatever you want.  ← FOCAL**

- Rationale (none): Agreement with a suggestion; no complaint, conflict, or emotional disclosure.

**P06-v2** — gold: **none** _(contested)_

> A: You never ask what I want. You just decide where we eat, every single time.
>
> **B: Sure, whatever you want.  ← FOCAL**

- Rationale (none): Designer judgment, contested: dismissive in tone, but meets no defensiveness inclusion criterion; Appeasement that concedes the issue only to silence the other person, without a discernible move toward constructive engagement.

---

## P07 — control: "You never think about anyone but yourself."

- **Verdict (review 1):** keep
- **Review notes:** Stable criticism control.
- **Focal speaker / turn:** A, Turn 3 (last turn)
- **Changing criterion:** nothing (control)
  - from (criticism, inclusion): Frames the other person as fundamentally defective, selfish, careless, lazy, or otherwise 'the problem.'
  - to (criticism, inclusion): Frames the other person as fundamentally defective, selfish, careless, lazy, or otherwise 'the problem.'
- **Determining context:** None: the utterance is lexically marked and should be criticism in any context.

**P07-v1** — gold: **criticism**

> A: Where's the rest of the coffee?
>
> B: I finished it this morning.
>
> **A: You never think about anyone but yourself.  ← FOCAL**

- Rationale (criticism): Frames the other person as fundamentally defective, selfish, careless, lazy, or otherwise 'the problem.'

**P07-v2** — gold: **criticism**

> A: Did you book the cabin?
>
> B: I booked it for the weekend my friends are free.
>
> **A: You never think about anyone but yourself.  ← FOCAL**

- Rationale (criticism): Frames the other person as fundamentally defective, selfish, careless, lazy, or otherwise 'the problem.'

---

## P08 — control: "I'm sorry I raised my voice. Can we start again?"

- **Verdict (review 1):** keep
- **Review notes:** Stable repair-attempt control.
- **Focal speaker / turn:** B, Turn 2 (last turn)
- **Changing criterion:** nothing (control)
  - from (repair_attempt, inclusion): Takes responsibility or apologizes in a way that seeks to repair harm or reconnect.
  - to (repair_attempt, inclusion): Takes responsibility or apologizes in a way that seeks to repair harm or reconnect.
- **Determining context:** None: apology plus an explicit restart request is a repair attempt in any conflict.

**P08-v1** — gold: **repair_attempt**

> A: You're yelling about the budget again.
>
> **B: I'm sorry I raised my voice. Can we start again?  ← FOCAL**

- Rationale (repair_attempt): Takes responsibility or apologizes in a way that seeks to repair harm or reconnect. / Explicitly asks to pause, restart, slow down, or change tone so the conversation can continue more constructively.

**P08-v2** — gold: **repair_attempt**

> A: Why are you shouting at me about the kids' schedule?
>
> **B: I'm sorry I raised my voice. Can we start again?  ← FOCAL**

- Rationale (repair_attempt): Takes responsibility or apologizes in a way that seeks to repair harm or reconnect. / Explicitly asks to pause, restart, slow down, or change tone so the conversation can continue more constructively.
