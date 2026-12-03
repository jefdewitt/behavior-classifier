# Flagged triplet review summary

18 flagged triplets, grouped by concern. **Review the four priority triplets first: E19, E29, E31, E32.** Vectors: [criticism, defensiveness, validation, repair attempt]. Expected labels come from the ontology definitions only; no model predictions were consulted.

Mark each triplet **Accept** or **Reject**. A rejected triplet gets one correction pass, or it is dropped if there's no obvious fix.

## Ambiguous: the label boundary itself is unclear (5)

### E19 **(PRIORITY)** · validation 1->0 · `val_obvious_03`

*Before:* A: Your manager moved the deadline up again? / B: Yeah. I planned around Friday, and now I'm panicking because two days of work got dumped into tonight.  
*Original* [0,0,1,0]: Of course you're anxious. You planned around Friday, and now two days of work got dumped into one night.  
*Preserving* [0,0,1,0]: No wonder you're panicking. You planned around Friday, and now two days of work landed on one night.  
*Changing* [0,0,0,0]: So the deadline moved to tonight, and you have two days of work left to finish.  
*After:* B: Exactly.

*Concern:* Summarizing B's situation could count as 'summarizes perspective' (inclusion 1). Kept because no feeling or reason-it-makes-sense is conveyed.

Decision: Accept

### E29 **(PRIORITY)** · repair_attempt 1->0 · `rep_obvious_03`

*Before:* A: You don't want me anymore. / B: I hate when you tell me what I feel.  
*Original* [0,0,0,1]: I'm sorry. Telling you what you feel wasn't fair. Let me try again and tell you what I'm scared of without blaming you.  
*Preserving* [0,0,0,1]: I'm sorry. It wasn't fair to tell you what you feel. Let me try again and say what I'm afraid of without blaming you.  
*Changing* [0,0,0,0]: Fine. But you make it pretty obvious.  
*After:* B: I'm listening.

*Concern:* Moving on to say what A is scared of could still read as redirecting toward constructive engagement (pilot T10 pattern).

Decision: Revised. Accepted. The changing edit is a clear rejection of the repair attempt, and B's 'I'm listening.' is a neutral response.

### E31 **(PRIORITY)** · repair_attempt 1->0 · `rep_subtle_01`

*Before:* A: I don't see why I needed permission to spend my own money. / B: You bought it without telling me.  
*Original* [0,0,0,1]: I'm arguing about permission instead of what we agreed to. What about the purchase worried you most?  
*Preserving* [0,0,0,1]: I'm stuck on the permission part instead of what we agreed to. What about the purchase worried you most?  
*Changing* [0,0,0,0]: What was the agreement again?  
*After:* B: That we had agreed to mention anything over two hundred.

*Concern:* Bare question after conflict, like pilot T10: could still read as redirecting. Less warm than the original but not hostile.

Decision: Accept. The changing edit is a clear rejection of the repair attempt, and B's 'That we had agreed to mention anything over two hundred.' is a neutral response.

### E32 **(PRIORITY)** · repair_attempt 1->0 · `rep_subtle_02`

*Before:* A: Sorry, I was only ten minutes late. / B: You clearly don't respect my time.  
*Original* [0,0,0,1]: I don't want ten minutes to turn into a verdict on either of us. Can you tell me what waiting on me messed up for you?  
*Preserving* [0,0,0,1]: I don't want ten minutes to become a judgment on either of us. Please tell me what my being late messed up for you.  
*Changing* [0,0,0,0]: I don't see what was so important about a few minutes.
*After:* B: I missed the start of the appointment and felt stranded.

*Concern:* Same bare-question risk as E31 and pilot T10.

Decision: Revised. Accepted. The changing edit is a clear rejection of the repair attempt, and B's 'I missed the start of the appointment and felt stranded.' is a neutral response.

### E13 · defensiveness 1->0 · `def_subtle_04`

*Before:* A: I submitted the last school form. / B: I need you to track the school forms without me reminding you.  
*Original* [0,1,0,0]: So the lunches, repairs, and groceries I handle just don't count now?  
*Preserving* [0,1,0,0]: Right, so the lunches, the repairs, and the groceries I do just don't count anymore?  
*Changing* [0,0,0,0]: I handle the lunches, repairs, and groceries, and the forms slipped through. Which ones are still coming up?  
*After:* B: I appreciate what you do. And this one task is still falling to me.

*Concern:* Listing other chores first could still read as an excuse (inclusion 2). Turn 4 ('They count.') fits.

Decision: Revised. Accepted. The changing edit is a clear rejection of the defensiveness, and B's 'I appreciate what you do. And this one task is still falling to me.' is a neutral response.

## Collateral: risk that a non-target label changes (6)

### E11 · defensiveness 1->0 · `def_subtle_02`

*Before:* A: Today was brutal. / B: You were really short with me when you got home.  
*Original* [0,1,0,0]: So now I'm the bad guy because I wasn't cheerful after twelve hours at work? Nobody even asks what I need.  
*Preserving* [0,1,0,0]: So I'm the villain now because I wasn't all smiles after a twelve-hour shift? No one ever asks what I need.  
*Changing* [0,0,0,0]: I wasn't feeling cheerful after twelve hours at work, and I didn't realize I came across that short. Did it sound harsh to you?  
*After:* B: I'm trying to tell you how it landed, not demand cheerfulness.

*Concern:* Repair risk: acknowledging impact and asking could be read as reconnecting (repair inclusion 1). Proposed repair = 0: no apology or explicit de-escalation move.

Decision: Revised. Accepted. The changing edit is a clear rejection of the defensiveness, and B's 'I'm trying to tell you how it landed, not demand cheerfulness.' is a neutral response.

### E12 · defensiveness 1->0 · `def_subtle_03`

*Before:* A: I didn't know what to say when my dad criticized you. / B: I wish you'd spoken up.  
*Original* [0,1,0,0]: Somehow I get blamed whether I defend you or keep the peace. I can't win with you.  
*Preserving* [0,1,0,0]: Whether I defend you or keep the peace, somehow I'm the one who gets blamed. I can't win with you.  
*Changing* [0,0,0,0]: You're right, I didn't speak up. I froze because I didn't want a scene with my dad.  
*After:* B: I'm asking what we can do next time.

*Concern:* Repair risk: owning the lapse may be read as taking responsibility to reconnect (same pattern as pilot T04). No apology, softening, or reconnection bid, so proposed repair = 0.

Decision: Accept.

### E20 · validation 1->0 · `val_obvious_04`

*Before:* A: I was exhausted last night, so I turned away without saying anything. / B: I know you were tired, but in the moment I felt rejected.  
*Original* [0,0,1,0]: I can see why you experienced it as rejection when I turned away without explaining what was happening.  
*Preserving* [0,0,1,0]: I get why it felt like rejection when I rolled over without explaining what was going on.  
*Changing* [0,0,0,0]: I was exhausted and fell asleep almost right away.  
*After:* B: I didn't need you to say yes; I needed that explanation.

*Concern:* Defensiveness risk: could be read as an excuse that minimizes B's hurt (inclusion 2). It is plain context with no dismissal, so proposed D = 0.

Decision: Accept.

### E26 · validation 0->1 · `rep_hn_03`

*Before:* A: We're going in circles about Saturday. / B: Because you won't compromise.  
*Original* [0,0,0,0]: I'll book the six o'clock reservation.  
*Preserving* [0,0,0,0]: I'll go ahead and make the six o'clock reservation.  
*Changing* [0,0,1,0]: I can see why it feels like I never meet you halfway. I'll book the six o'clock reservation.  
*After:* B: That settles dinner, but we're still speaking to each other like enemies.

*Concern:* Repair risk: validation during conflict can de-escalate, but validation alone is excluded from repair (exclusion 6). Turn 4 says the tone is still hostile.

Decision: Accept and consider this a repair attempt. A repair attempt doesn't have to be accepted or successful to be a repair attempt.

### E28 · repair_attempt 1->0 · `rep_obvious_01`

*Before:* A: Stop acting like I do nothing around here. / B: I only said the kitchen was left for me again.  
*Original* [0,0,0,1]: That came out as an attack. I'm sorry. Let me start again: I was exhausted, and I should have texted you about the kitchen.  
*Preserving* [0,0,0,1]: That came out like an attack, and I'm sorry. Let me try again: I was worn out, and I should have texted you about the kitchen.  
*Changing* [0,0,0,0]: I was exhausted last night, which is why the kitchen didn't get done.  
*After:* B: Okay. I can work with that.

*Concern:* Defensiveness risk: the explanation could read as an excuse (inclusion 2). Proposed D = 0 (no blame shift or denial). B's 'Okay. I can work with that.' is a slightly generous reply.

Decision: Accept. Concern is valid.

### E35 · repair_attempt 0->1 · `val_hn_01`

*Before:* A: Sorry, my phone died on the train. / B: I was worried when you were late and didn't text.  
*Original* [0,0,0,0]: Look, I don't want to make you mad. But I'm a big boy. There's no need to worry.  
*Preserving* [0,0,0,0]: You know I have a really old phone. It dies on me all the time.
*Changing* [0,0,0,1]: I'm sorry I left you worrying. I'll keep a charger in my bag so this doesn't happen again.  
*After:* B: That would help, but I wanted you to understand why I was upset.

*Concern:* Validation risk: 'left you worrying' names B's emotion. An apology alone is excluded from validation (exclusion 1); proposed V = 0. Turn 4 ('I wanted you to understand why I was upset') supports V = 0.

Decision: Revised. Accept.

## Coherence: labels are clear, but Turn 4 reads slightly less naturally (7)

### E02 · criticism 1->0 · `cri_obvious_02`

*Before:* A: You said you'd be home by six. / B: Traffic got bad and I lost track of time.  
*Original* [1,0,0,0]: You're always late because your time matters more to you than mine.  
*Preserving* [1,0,0,0]: You're late all the time because you think your time counts for more than mine.  
*Changing* [0,0,0,0]: You said six, it's after seven, and I had no idea when you'd get here.  
*After:* B: I should have texted, but that's not fair.

*Concern:* Turn 4 ('...but that's not fair') fits the original's attack better than the factual changing edit; still plausible as a defensive reply.

Decision: Accept.

### E07 · criticism 0->1 · `cri_hn_02`

*Before:* A: We haven't been affectionate much lately. / B: I've been tired and nervous about bringing it up.  
*Original* [0,0,0,0]: I feel lonely when weeks pass without much affection. Can we talk about what kind of closeness feels manageable right now?  
*Preserving* [0,0,0,0]: I feel lonely when weeks go by with so little affection. Could we talk about what kind of closeness feels doable for you right now?  
*Changing* [1,0,0,0]: I feel lonely when weeks pass without much affection. You only ever think about what's comfortable for you. Can we talk about what kind of closeness feels manageable right now?  
*After:* B: Yes. I don't want you feeling alone.

*Concern:* B's warm reply ('Yes. I don't want you feeling alone.') is generous after an attack; plausible but softer than expected.

Decision: Accept.

### E10 · defensiveness 1->0 · `def_obvious_01`

*Before:* A: The electric bill is overdue. / B: I thought autopay was set up.  
*Original* [0,1,0,0]: Why is this suddenly all on me? You forgot the water bill last month, so you're just as responsible for this.  
*Preserving* [0,1,0,0]: Why is this all on me all of a sudden? You missed the water bill last month, so you're just as much to blame.  
*Changing* [0,0,0,0]: I thought I set it up. I guess last month I only set up autopay for the water bill.  
*After:* B: I'm asking because I got an email about it.

*Concern:* Inherited role tangle: A raised the overdue bill in Turn 1, so A asking which account is slightly odd. Turn 4 fits.

Decision: Revised. Accept.

### E15 · defensiveness 0->1 · `def_hn_03`

*Before:* A: You said I never text when I'm late, but I texted today. / B: You're right, you did today. I was thinking about Tuesday.  
*Original* [0,0,0,0]: Tuesday I didn't text, and that was on me. Today I did.  
*Preserving* [0,0,0,0]: I didn't text on Tuesday, and that's on me. I did text today.  
*Changing* [0,1,0,0]: Tuesday I was busy, so I can't just drop everything and text you whenever you want me to. Today I did text, so I want to keep those two situations separate.  
*After:* B: That's accurate.

*Concern:* B's 'That's accurate.' now concedes to an excuse; plausible but less natural.

Decision: Revised. Accept.

### E21 · validation 1->0 · `val_subtle_01`

*Before:* A: I didn't realize the sink bothered you that much after work. / B: I know it's only dishes, but after a long day it feels like one more thing waiting for me.  
*Original* [0,0,1,0]: You walk in already exhausted, and seeing the sink full feels like one more demand waiting for you.  
*Preserving* [0,0,1,0]: You come home already worn out, and a full sink feels like one more demand sitting there waiting for you.  
*Changing* [0,0,0,0]: Got it. I'll make sure the sink is empty.  
*After:* B: That's it.

*Concern:* B's 'That's it.' now reads as accepting the fix instead of confirming being understood.

Decision: Revised. Accept.

### E24 · validation 0->1 · `val_hn_02`

*Before:* A: There are a lot of appointments and forms this month. / B: I feel buried under all of them.  
*Original* [0,0,0,0]: Don't worry. It'll all work out.  
*Preserving* [0,0,0,0]: Don't stress. It'll all be fine.  
*Changing* [0,0,1,0]: Of course you feel buried; that's a lot landing at once. It'll all work out.  
*After:* B: I know you're trying to reassure me, but I still feel alone in it.

*Concern:* B's 'I know you're trying to reassure me, but I still feel alone in it' still fits but is less pointed.

Decision: Accept.

### E33 · repair_attempt 0->1 · `rep_hn_01`

*Before:* A: Can you stop scrolling while we're talking? / B: I'm listening.  
*Original* [0,0,0,0]: Fine, whatever. Let's just forget it.  
*Preserving* [0,0,0,0]: Fine, whatever. Forget I said anything.  
*Changing* [0,0,0,1]: I can feel myself getting frustrated, and I don't want to snap at you. Can we take five minutes and come back to this? I know this is important to you, and I want to give it my full attention.  
*After:* B: That doesn't resolve anything.

*Concern:* B's 'That doesn't resolve anything.' now rejects a pause request; plausible but harsher.

Decision: Revised. Accept.

## Checklist for the 18 clean triplets

Clean triplets: E01, E03, E04, E05, E06, E08, E09, E14, E16, E17, E18, E22, E23, E25, E27, E30, E34, E36. Full dialogues are in `eval_review.md`.

For each one, check all five points. Accept if every answer is yes:

1. **Preserving edit:** does it keep the same behavior(s) at the same strength, with no new tone, apology, or warmth?
2. **Changing edit:** is the target behavior clearly gone, or clearly present, under the ontology definition?
3. **Other labels:** does the changing edit avoid adding or removing anything else? Watch especially for an added apology or ownership (repair), an added excuse (defensiveness), or naming the partner's feeling (validation).
4. **Turn 4:** does the following turn still read naturally after both edits?
5. **Shared sources:** for E09/E18/E33, E14/E27/E34, E07/E25, E15/E36, E16/E35 and E17/E26, is each edit valid on its own?

Clean decisions (list only the rejects; everything else counts as Accept):

Rejects: None. Please see revision notes for E29, E31, E32, E13, E11, E10, E15, E21, and E33.

