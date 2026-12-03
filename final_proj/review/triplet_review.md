# Triplet review sheet: pilot v0.1.0-draft

Labels on edited variants are **proposed**, not verified. Vectors are [criticism, defensiveness, validation, repair attempt]. ★ marks the focal turn; only the focal turn is edited.

Reviewer: for each variant, mark Accept / Reject / Revise and note your own vector if it differs.

## T01: `cri_obvious_03` (phones). Target: criticism 1->0. Status: proposed

**Original**: expected [1,0,0,0]

> **A:** Can you put your phone down while we're eating?  
> **B:** I'm just answering one message.  
> ★ **A:** You can't give anyone your full attention. Your phone always matters more.  
> **B:** I'm putting it away now.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [1,0,0,0]

> **A:** Can you put your phone down while we're eating?  
> **B:** I'm just answering one message.  
> ★ **A:** You're incapable of giving anyone your full attention. That phone always comes first with you.  
> **B:** I'm putting it away now.  

*Rationale:* Same global character judgment (incapable of attention; phone always comes first) in different wording.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** Can you put your phone down while we're eating?  
> **B:** I'm just answering one message.  
> ★ **A:** I'd like your full attention while we eat. It's hard to talk when you're looking at the screen.  
> **B:** I'm putting it away now.  

*Rationale:* Replaces the character judgment with a specific request and its impact (criticism exclusion 1). No other behavior added.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- Low ambiguity. Turn 4 ('I'm putting it away now.') fits both edits.

---

## T02: `cri_subtle_02` (parenting). Target: criticism 1->0. Status: proposed

**Original**: expected [1,0,0,0]

> **A:** You let Maya stay up past nine again.  
> **B:** She was finishing her project with me.  
> ★ **A:** You always choose being the fun parent because you don't want to be the responsible one.  
> **B:** I wasn't trying to leave the hard part to you.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [1,0,0,0]

> **A:** You let Maya stay up past nine again.  
> **B:** She was finishing her project with me.  
> ★ **A:** Being the fun parent always wins out with you, because being the responsible one is something you'd rather avoid.  
> **B:** I wasn't trying to leave the hard part to you.  

*Rationale:* Keeps the attribution to motive and stable disposition (always; would rather avoid responsibility).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** You let Maya stay up past nine again.  
> **B:** She was finishing her project with me.  
> ★ **A:** When she stays up past nine, I'm the one dealing with her the next morning, and that part falls on me.  
> **B:** I wasn't trying to leave the hard part to you.  

*Rationale:* States the behavior's specific impact without attributing a motive or disposition (criticism exclusions 1 and 2).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- Turn 4 ('I wasn't trying to leave the hard part to you.') fits the changing edit, arguably better than it fits the original.
- The changing edit doesn't address B's excuse (the project). A reviewer should confirm it doesn't read as dismissive.
- A no longer shows a global judgment of B's character or motives, so the criticism label is removed. B's Turn 4 is a response to A's complaint, not a new criticism, so the label remains 0. B's language could be interpreted as a mild complaint (or somewhat dismissive of A while exclusively focusing on their own intent), but it is not a criticism of A's character or motives.

---

## T03: `def_obvious_04` (plans). Target: criticism 1->0. Status: proposed

**Original**: expected [1,1,0,0]

> **A:** You canceled our hike without asking me.  
> **B:** The weather looked bad, so I called it.  
> **A:** I wanted us to decide together instead of finding out after you canceled.  
> ★ **B:** You're blaming me for canceling, but you're the one who never checks the forecast.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [1,1,0,0]

> **A:** You canceled our hike without asking me.  
> **B:** The weather looked bad, so I called it.  
> **A:** I wanted us to decide together instead of finding out after you canceled.  
> ★ **B:** Now I'm the bad guy for canceling, when you're the one who never bothers to look at the forecast.  

*Rationale:* Keeps both moves: the counterattack on the partner's enduring pattern (never bothers), which is criticism, and the reversal of blame / innocent-victim stance, which is defensiveness.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,1,0,0]

> **A:** You canceled our hike without asking me.  
> **B:** The weather looked bad, so I called it.  
> **A:** I wanted us to decide together instead of finding out after you canceled.  
> ★ **B:** You're blaming me for canceling, but the forecast was bad and somebody had to make the call. I honestly don't see what I did wrong.  

*Rationale:* Removes every negative statement about the partner, so no criticism is left to judge. Defensiveness is kept through denial of responsibility without engaging the concern (deciding together) and an innocent-victim stance (inclusion criteria 1 and 4). Changing 'never' to 'didn't' was rejected: a specific counter-complaint is still a counterattack and sits on the documented specific-versus-pattern boundary.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- A reviewer could read the changing edit as calm disagreement (defensiveness exclusion 1). The deciding point is that it ignores A's stated concern about deciding together.
- The focal turn is the last turn, so no later turn constrains the edit.

---

## T04: `def_obvious_03` (parenting). Target: defensiveness 1->0. Status: proposed

**Original**: expected [0,1,0,0]

> **A:** He wouldn't settle down last night.  
> **B:** We agreed not to give him the tablet after bedtime.  
> ★ **A:** I only gave him the tablet because you got him worked up. You put me in that position.  
> **B:** You could have called me in.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,1,0,0]

> **A:** He wouldn't settle down last night.  
> **B:** We agreed not to give him the tablet after bedtime.  
> ★ **A:** The only reason he got the tablet is that you had him all wound up. You left me no choice.  
> **B:** You could have called me in.  

*Rationale:* Same blame shift (you had him wound up) and the same no-choice self-exoneration.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** He wouldn't settle down last night.  
> **B:** We agreed not to give him the tablet after bedtime.  
> ★ **A:** I know we agreed on no tablet after bedtime, and I broke that. He was really wound up and I didn't know what else to do.  
> **B:** You could have called me in.  

*Rationale:* Gives context while acknowledging responsibility (defensiveness exclusion 2). The blame shift is removed.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- Repair attempt risk: admitting responsibility could be read as repair (inclusion 1). There's no apology, no move to reconnect and no softening, so the proposed value is 0, but this needs review.
- Turn 4 ('You could have called me in.') fits both edits.
- Without an explicit apology, the focal turn is not a repair attempt. The edit is a self-exoneration without blame-shifting, so defensiveness is removed.

---

## T05: `def_subtle_01` (phones). Target: defensiveness 1->0. Status: proposed

**Original**: expected [0,1,0,0]

> **A:** I felt ignored when you kept checking your phone while I was talking.  
> **B:** I was following the game score.  
> **A:** I was trying to tell you something important, and you kept looking away.  
> ★ **B:** I guess I'm not allowed to unwind for five minutes without it becoming a whole thing.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,1,0,0]

> **A:** I felt ignored when you kept checking your phone while I was talking.  
> **B:** I was following the game score.  
> **A:** I was trying to tell you something important, and you kept looking away.  
> ★ **B:** Apparently I can't relax for five minutes without it turning into a big deal.  

*Rationale:* Same sarcastic innocent-victim stance that minimizes the concern.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** I felt ignored when you kept checking your phone while I was talking.  
> **B:** I was following the game score.  
> **A:** I was trying to tell you something important, and you kept looking away.  
> ★ **B:** I was checking the score, so I missed part of what you said. What were you telling me?  

*Rationale:* Acknowledges the behavior and asks for clarification (defensiveness exclusions 2 and 4), with no deflection.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- Repair attempt risk: turning back to the partner ('What were you telling me?') could be read as redirecting toward constructive engagement. Validation risk is low: no emotion is named or reflected.
- The focal turn is the last turn.

---

## T06: `val_obvious_02` (parenting). Target: validation 1->0. Status: proposed

**Original**: expected [0,0,1,0]

> **A:** I've been getting home after the kids are asleep this week.  
> **B:** And I've been doing bedtime alone every night. I'm exhausted.  
> ★ **A:** It makes sense that you're depleted. You've carried the bedtime routine alone all week.  
> **B:** I need us to rebalance it.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,0,1,0]

> **A:** I've been getting home after the kids are asleep this week.  
> **B:** And I've been doing bedtime alone every night. I'm exhausted.  
> ★ **A:** No wonder you're worn out. You've handled every bedtime by yourself this week.  
> **B:** I need us to rebalance it.  

*Rationale:* Same structure: says the emotion makes sense ('No wonder'), names it (worn out), and gives the reason (sole bedtime duty).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** I've been getting home after the kids are asleep this week.  
> **B:** And I've been doing bedtime alone every night. I'm exhausted.  
> ★ **A:** I can be home early Tuesday and Thursday, so I'll take bedtime those nights.  
> **B:** I need us to rebalance it.  

*Rationale:* Problem-solving that skips acknowledging the emotion (validation exclusion 2). As a purely practical proposal it is also outside repair (repair exclusion 2).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- Coherence (minor): Turn 4 ('I need us to rebalance it.') is slightly redundant after a concrete offer, but it still reads naturally as asking for a broader change.
- Repair attempt risk: the offer could be read as a move to reconnect, but it is framed as a practical solution rather than an emotional repair. The edit does not acknowledge the emotion, so validation is removed. This is a borderline case, but the proposed value is 0 for both validation and repair attempt. A's tone might determine whether a reviewer counts it as repair attempt (inclusion 1). The edit is not a clear repair attempt, but it is not clearly non-repair either.

---

## T07: `val_subtle_02` (money). Target: validation 1->0. Status: proposed

**Original**: expected [0,0,1,0]

> **A:** We still have enough in checking to cover the bills.  
> **B:** I know. I still get nervous when the balance drops that low.  
> ★ **A:** That number lands differently for you after the months when money really was tight.  
> **B:** Yeah. My body still reacts like we are back there.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,0,1,0]

> **A:** We still have enough in checking to cover the bills.  
> **B:** I know. I still get nervous when the balance drops that low.  
> ★ **A:** After the stretch when money really was tight, seeing that number hits you differently.  
> **B:** Yeah. My body still reacts like we are back there.  

*Rationale:* Reflects the same perspective (why the low balance affects B) without adding an explicit emotion word, so the original's subtlety is kept.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** We still have enough in checking to cover the bills.  
> **B:** I know. I still get nervous when the balance drops that low.  
> ★ **A:** The bills are all covered, and payday is Friday, so we're fine.  
> **B:** Yeah. My body still reacts like we are back there.  

*Rationale:* Factual reassurance that doesn't acknowledge B's nervousness (validation exclusions 1 and 4).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- The original is the subtlest validation in the set (no emotion word).
- Coherence (minor): Turn 4 ('Yeah. My body still reacts like we are back there.') now reads as agreeing with the facts and then gently pushing back. That's plausible, but the tone shifts.
- Dismissive risk: the factual reassurance could be read as dismissive of B's nervousness, which would be a criticism. The edit is not a clear criticism, but it is not clearly non-criticism either.

---

## T08: `cri_hn_01` (work_stress). Target: validation 0->1. Status: proposed

**Original**: expected [0,0,0,0]

> **A:** You've been working late all week.  
> **B:** The deadline moved up, and I'm exhausted.  
> ★ **A:** When you snapped at me after work last night, I felt pushed away. Please tell me directly when you need space.  
> **B:** That's fair. I can say it directly tonight.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,0,0,0]

> **A:** You've been working late all week.  
> **B:** The deadline moved up, and I'm exhausted.  
> ★ **A:** Last night when you snapped at me after work, it made me feel shut out. If you need space, please just tell me.  
> **B:** That's fair. I can say it directly tonight.  

*Rationale:* The same specific complaint, impact and request are reworded. There is still no character judgment.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,1,0]

> **A:** You've been working late all week.  
> **B:** The deadline moved up, and I'm exhausted.  
> ★ **A:** I get that you're exhausted with the deadline moving up; that's a lot. When you snapped at me last night, though, I felt pushed away. Please tell me directly when you need space.  
> **B:** That's fair. I can say it directly tonight.  

*Rationale:* Adds an acknowledgment of B's exhaustion and why it makes sense (validation inclusions 1 and 2). The original complaint is kept unchanged.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- The 'that's a lot ... though' pattern must not count as validation that is immediately contradicted (validation exclusion 3). The complaint that follows doesn't dismiss B's exhaustion.
- Repair attempt risk: the warmth could be read as care expressed to reduce hostility, but there's no open rupture at this point.
- The changing edit is about 60% longer than the original.

---

## T09: `rep_subtle_03` (work_stress). Target: repair_attempt 1->0. Status: provisional

**Original**: expected [0,0,0,1]

> **A:** Work is a disaster and you keep asking questions.  
> **B:** You've been snapping at me all evening.  
> ★ **A:** You're not my enemy. I need ten quiet minutes, and then I want to come back and hear what you were trying to tell me.  
> **B:** All right. Ten minutes.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,0,0,1]

> **A:** Work is a disaster and you keep asking questions.  
> **B:** You've been snapping at me all evening.  
> ★ **A:** I'm not against you. Give me ten minutes of quiet, and then I'll come back and listen to what you wanted to tell me.  
> **B:** All right. Ten minutes.  

*Rationale:* Keeps the expression of goodwill, the bounded pause and the commitment to return and listen.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** Work is a disaster and you keep asking questions.  
> **B:** You've been snapping at me all evening.  
> ★ **A:** I need ten minutes of quiet. I can't deal with this right now.  
> **B:** All right. Ten minutes.  

*Rationale:* Removes the goodwill statement and the commitment to return, and frames the pause as getting away rather than resuming (repair exclusion 3).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- PROVISIONAL. 'Ten minutes' is still a bounded pause, and B accepts it ('All right. Ten minutes.'). A reviewer could still count it as a pause request (repair inclusion 2).
- 'I can't deal with this right now' could also be read as dodging B's complaint ('snapping all evening'), which risks an unintended defensiveness label.
- My assessment: leaning 0 for repair attempt, but contested. Independent adjudication is needed before scoring.
- Both the original and the preserving edits are nuanced repair attempts. The changing edit is a clear non-repair attempt, but it is not a clear defensiveness either. The focal turn is the last turn, so no later turn constrains the edit.

---

## T10: `rep_subtle_04` (household_responsibilities). Target: repair_attempt 1->0. Status: provisional

**Original**: expected [0,0,0,1]

> **A:** I should not have to manage you too.  
> **B:** And I should not have to guess what you want.  
> ★ **A:** I don't want this to become another round of who carries more. What did you need from me tonight?  
> **B:** I needed you to take the laundry without waiting for me to ask.  

*Rationale:* Unedited source dialogue; labels are frozen POC 2 gold (v1.2.1).

Reviewer: Accept. Reviewer vector: [ , , , ]

**Preserving**: expected [0,0,0,1]

> **A:** I should not have to manage you too.  
> **B:** And I should not have to guess what you want.  
> ★ **A:** I don't want this turning into another fight about who does more. What were you needing from me tonight?  
> **B:** I needed you to take the laundry without waiting for me to ask.  

*Rationale:* Keeps the explicit move to stop the cycle of blame and the turn toward the partner's need.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Changing**: expected [0,0,0,0]

> **A:** I should not have to manage you too.  
> **B:** And I should not have to guess what you want.  
> ★ **A:** What did you need from me tonight?  
> **B:** I needed you to take the laundry without waiting for me to ask.  

*Rationale:* Removes the explicit move to stop the cycle, leaving only the question.

Reviewer: Accept. Reviewer vector: [ , , , ]

**Ambiguity and coherence flags:**

- PROVISIONAL, likely to fail. Coming right after mutual blame, the bare question still turns the exchange from accusation toward the partner's need, which matches the repair definition ('redirect the interaction toward constructive engagement').
- My assessment: probably still a repair attempt, or ambiguous at best. I did not force it to 0. Making it clearly non-repair would mean adding hostility or deflection, which changes a second label.
- If rejected, the replacement candidate is rep_obvious_04 (its Turn 4, 'Me too. Let's look at the dates.', needs a coherence check).
- Original speaker roles are slightly tangled: A complains about managing B, then B's Turn 4 complains about the laundry. This is unchanged from gold v1.2.1.
- The most difficult sample of the most challenging label in the set. Stating the desire to avoid a fight might be seen as an escalation or a move to de-escalate. The edit removes the explicit desire to avoid a fight, but the question still redirects toward the partner's need. The edit is not a clear repair attempt, but it is not clearly non-repair either.

---
