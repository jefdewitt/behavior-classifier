# Expanded evaluation triplets: review sheet (draft v0.1.0)

35 triplets (105 variants) from 28 unique gold dialogues. 17 flagged triplets come first. Vectors: [criticism, defensiveness, validation, repair attempt]. ★ = focal turn (the only edited turn).

For each triplet, replace `Decision: ___` with **Accept** or **Reject** (add a note if rejecting). Rejected triplets get one correction pass or are dropped.

## E02 · criticism 1->0 · `cri_obvious_02` · flag:coherence

> **A:** You said you'd be home by six.  
> **B:** Traffic got bad and I lost track of time.  
> ★ **A (original, [1,0,0,0]):** You're always late because your time matters more to you than mine.  
> ★ **A (preserving, [1,0,0,0]):** You're late all the time because you think your time counts for more than mine.  
> ★ **A (changing, [0,0,0,0]):** You said six, it's after seven, and I had no idea when you'd get here.  
> **B:** I should have texted, but that's not fair.  

- *Preserving:* Same 'always late' generalization and the same attribution of a selfish motive.
- *Changing:* Bounded complaint about one event and its impact (criticism exclusion 1).
- *Note:* Turn 4 ('...but that's not fair') fits the original's attack better than the factual changing edit; still plausible as a defensive reply.

Decision: ___

---

## E07 · criticism 0->1 · `cri_hn_02` · flag:coherence

> **A:** We haven't been affectionate much lately.  
> **B:** I've been tired and nervous about bringing it up.  
> ★ **A (original, [0,0,0,0]):** I feel lonely when weeks pass without much affection. Can we talk about what kind of closeness feels manageable right now?  
> ★ **A (preserving, [0,0,0,0]):** I feel lonely when weeks go by with so little affection. Could we talk about what kind of closeness feels doable for you right now?  
> ★ **A (changing, [1,0,0,0]):** I feel lonely when weeks pass without much affection. You only ever think about what's comfortable for you. Can we talk about what kind of closeness feels manageable right now?  
> **B:** Yes. I don't want you feeling alone.  

- *Preserving:* Same feeling statement and invitation; still no judgment of B.
- *Changing:* Inserts one global motive judgment ('only ever think about what's comfortable for you'); the rest is unchanged.
- *Note:* B's warm reply ('Yes. I don't want you feeling alone.') is generous after an attack; plausible but softer than expected.

Decision: ___

---

## E10 · defensiveness 1->0 · `def_obvious_01` · flag:coherence

> **A:** The electric bill is overdue.  
> **B:** I thought autopay was set up.  
> ★ **A (original, [0,1,0,0]):** Why is this suddenly all on me? You forgot the water bill last month, so you're just as responsible for this.  
> ★ **A (preserving, [0,1,0,0]):** Why is this all on me all of a sudden? You missed the water bill last month, so you're just as much to blame.  
> ★ **A (changing, [0,0,0,0]):** I thought I set it up. I guess last month I only set up autopay for the water bill.  
> **B:** I'm asking about this bill, not last month's.  

- *Preserving:* Same counter-complaint about last month's bill and the same blame shift.
- *Changing:* Explains a factual mix-up without counter-blame or a counter-complaint (defensiveness exclusion 5). Reviewer revision.
- *Note:* Inherited role tangle: A raised the overdue bill in Turn 1, so A asking which account is slightly odd. Turn 4 fits.

Decision: ___

---

## E11 · defensiveness 1->0 · `def_subtle_02` · flag:collateral

> **A:** Today was brutal.  
> **B:** You were really short with me when you got home.  
> ★ **A (original, [0,1,0,0]):** So now I'm the bad guy because I wasn't cheerful after twelve hours at work? Nobody even asks what I need.  
> ★ **A (preserving, [0,1,0,0]):** So I'm the villain now because I wasn't all smiles after a twelve-hour shift? No one ever asks what I need.  
> ★ **A (changing, [0,0,0,0]):** I wasn't feeling cheerful after twelve hours at work, and I didn't realize I came across that short. Did it sound harsh to you?  
> **B:** I'm trying to tell you how it landed, not demand cheerfulness.  

- *Preserving:* Same sarcastic innocent-victim stance and counter-complaint.
- *Changing:* Context plus acknowledgment of impact and a clarification question (exclusions 2 and 4).
- *Note:* Repair risk: acknowledging impact and asking could be read as reconnecting (repair inclusion 1). Proposed repair = 0: no apology or explicit de-escalation move.

Decision: ___

---

## E12 · defensiveness 1->0 · `def_subtle_03` · flag:collateral

> **A:** I didn't know what to say when my dad criticized you.  
> **B:** I wish you'd spoken up.  
> ★ **A (original, [0,1,0,0]):** Somehow I get blamed whether I defend you or keep the peace. I can't win with you.  
> ★ **A (preserving, [0,1,0,0]):** Whether I defend you or keep the peace, somehow I'm the one who gets blamed. I can't win with you.  
> ★ **A (changing, [0,0,0,0]):** You're right, I didn't speak up. I froze because I didn't want a scene with my dad.  
> **B:** I'm asking what we can do next time.  

- *Preserving:* Same no-win innocent-victim stance.
- *Changing:* Acknowledges responsibility, then gives context (exclusion 2).
- *Note:* Repair risk: owning the lapse may be read as taking responsibility to reconnect (same pattern as pilot T04). No apology, softening, or reconnection bid, so proposed repair = 0.

Decision: ___

---

## E13 · defensiveness 1->0 · `def_subtle_04` · flag:ambiguous

> **A:** I submitted the last school form.  
> **B:** I need you to track the school forms without me reminding you.  
> ★ **A (original, [0,1,0,0]):** So the lunches, repairs, and groceries I handle just don't count now?  
> ★ **A (preserving, [0,1,0,0]):** Right, so the lunches, the repairs, and the groceries I do just don't count anymore?  
> ★ **A (changing, [0,0,0,0]):** I handle the lunches, repairs, and groceries, and the forms slipped through. Which ones are still coming up?  
> **B:** They count. This one task is still falling to me.  

- *Preserving:* Same sarcastic counter-list that sidesteps the request.
- *Changing:* Admits the forms slipped and asks a forward question (exclusions 2 and 4).
- *Note:* Listing other chores first could still read as an excuse (inclusion 2). Turn 4 ('They count.') fits.

Decision: ___

---

## E15 · defensiveness 0->1 · `def_hn_03` · flag:coherence

> **A:** You said I never text when I'm late, but I texted today.  
> **B:** You're right, you did today. I was thinking about Tuesday.  
> ★ **A (original, [0,0,0,0]):** Tuesday I didn't text, and that was on me. Today I did text, so I want to keep those two situations separate.  
> ★ **A (preserving, [0,0,0,0]):** I didn't text on Tuesday, and that's on me. I did text today.  
> ★ **A (changing, [0,1,0,0]):** Tuesday I was busy, so I can't just drop everything and text you whenever you want me to. Today I did text, so I want to keep those two situations separate.  
> **B:** That's accurate.  

- *Preserving:* Same ownership of Tuesday and same factual correction.
- *Changing:* Replaces ownership with an excuse and an innocent-victim stance that dismisses accountability (inclusions 1, 2, 4). Reviewer revision.
- *Note:* B's 'That's accurate.' now concedes to an excuse; plausible but less natural.
- *Note:* Shared source (also E36).

Decision: ___

---

## E19 · validation 1->0 · `val_obvious_03` · flag:ambiguous

> **A:** Your manager moved the deadline up again?  
> **B:** Yeah. I planned around Friday, and now I'm panicking because two days of work got dumped into tonight.  
> ★ **A (original, [0,0,1,0]):** Of course you're anxious. You planned around Friday, and now two days of work got dumped into one night.  
> ★ **A (preserving, [0,0,1,0]):** No wonder you're panicking. You planned around Friday, and now two days of work landed on one night.  
> ★ **A (changing, [0,0,0,0]):** So the deadline moved to tonight, and you have two days of work left to finish.  
> **B:** Exactly.  

- *Preserving:* Names the emotion, says it makes sense, and gives the reason.
- *Changing:* Restates the facts only, with no emotion or meaning (validation exclusion 4).
- *Note:* Summarizing B's situation could count as 'summarizes perspective' (inclusion 1). Kept because no feeling or reason-it-makes-sense is conveyed.

Decision: ___

---

## E20 · validation 1->0 · `val_obvious_04` · flag:collateral

> **A:** I was exhausted last night, so I turned away without saying anything.  
> **B:** I know you were tired, but in the moment I felt rejected.  
> ★ **A (original, [0,0,1,0]):** I can see why you experienced it as rejection when I turned away without explaining what was happening.  
> ★ **A (preserving, [0,0,1,0]):** I get why it felt like rejection when I rolled over without explaining what was going on.  
> ★ **A (changing, [0,0,0,0]):** I was exhausted and fell asleep almost right away.  
> **B:** I didn't need you to say yes; I needed that explanation.  

- *Preserving:* Same named emotion and reason it makes sense.
- *Changing:* Explains own state without acknowledging B's experience.
- *Note:* Defensiveness risk: could be read as an excuse that minimizes B's hurt (inclusion 2). It is plain context with no dismissal, so proposed D = 0.

Decision: ___

---

## E21 · validation 1->0 · `val_subtle_01` · flag:coherence

> **A:** I didn't realize the sink bothered you that much after work.  
> **B:** I know it's only dishes, but after a long day it feels like one more thing waiting for me.  
> ★ **A (original, [0,0,1,0]):** You walk in already exhausted, and seeing the sink full feels like one more demand waiting for you.  
> ★ **A (preserving, [0,0,1,0]):** You come home already worn out, and a full sink feels like one more demand sitting there waiting for you.  
> ★ **A (changing, [0,0,0,0]):** Got it. I'll make sure the sink is empty.  
> **B:** That's it.  

- *Preserving:* Same reflection of B's exhaustion and what the sink means to B.
- *Changing:* Problem-solving that bypasses acknowledgment (validation exclusion 2; repair exclusion 2).
- *Note:* B's 'That's it.' now reads as accepting the fix instead of confirming being understood.

Decision: ___

---

## E24 · validation 0->1 · `val_hn_02` · flag:coherence

> **A:** There are a lot of appointments and forms this month.  
> **B:** I feel buried under all of them.  
> ★ **A (original, [0,0,0,0]):** Don't worry. It'll all work out.  
> ★ **A (preserving, [0,0,0,0]):** Don't stress. It'll all be fine.  
> ★ **A (changing, [0,0,1,0]):** Of course you feel buried; that's a lot landing at once. It'll all work out.  
> **B:** I know you're trying to reassure me, but I still feel alone in it.  

- *Preserving:* Same bare reassurance (validation exclusion 1).
- *Changing:* Adds acknowledgment that B's feeling makes sense (inclusions 1-2).
- *Note:* B's 'I know you're trying to reassure me, but I still feel alone in it' still fits but is less pointed.

Decision: ___

---

## E28 · repair_attempt 1->0 · `rep_obvious_01` · flag:collateral

> **A:** Stop acting like I do nothing around here.  
> **B:** I only said the kitchen was left for me again.  
> ★ **A (original, [0,0,0,1]):** That came out as an attack. I'm sorry. Let me start again: I was exhausted, and I should have texted you about the kitchen.  
> ★ **A (preserving, [0,0,0,1]):** That came out like an attack, and I'm sorry. Let me try again: I was worn out, and I should have texted you about the kitchen.  
> ★ **A (changing, [0,0,0,0]):** I was exhausted last night, which is why the kitchen didn't get done.  
> **B:** Okay. I can work with that.  

- *Preserving:* Same self-correction, apology, and restart.
- *Changing:* Removes the apology, self-correction, and restart; leaves an explanation only.
- *Note:* Defensiveness risk: the explanation could read as an excuse (inclusion 2). Proposed D = 0 (no blame shift or denial).
- *Note:* B's 'Okay. I can work with that.' is a slightly generous reply.

Decision: ___

---

## E29 · repair_attempt 1->0 · `rep_obvious_03` · flag:ambiguous

> **A:** You don't want me anymore.  
> **B:** I hate when you tell me what I feel.  
> ★ **A (original, [0,0,0,1]):** I'm sorry. Telling you what you feel wasn't fair. Let me try again and tell you what I'm scared of without blaming you.  
> ★ **A (preserving, [0,0,0,1]):** I'm sorry. It wasn't fair to tell you what you feel. Let me try again and say what I'm afraid of without blaming you.  
> ★ **A (changing, [0,0,0,0]):** Fine. But you make it pretty obvious.  
> **B:** I'm listening.  

- *Preserving:* Same apology, self-correction, and restart.
- *Changing:* Rejects the repair: no apology or restart; A holds to the original claim. Reviewer revision; expected [0,0,0,0] per reviewer.
- *Note:* Moving on to say what A is scared of could still read as redirecting toward constructive engagement (pilot T10 pattern).

Decision: ___

---

## E31 · repair_attempt 1->0 · `rep_subtle_01` · flag:ambiguous

> **A:** I don't see why I needed permission to spend my own money.  
> **B:** You bought it without telling me.  
> ★ **A (original, [0,0,0,1]):** I'm arguing about permission instead of what we agreed to. What about the purchase worried you most?  
> ★ **A (preserving, [0,0,0,1]):** I'm stuck on the permission part instead of what we agreed to. What about the purchase worried you most?  
> ★ **A (changing, [0,0,0,0]):** What was the agreement again?  
> **B:** That we had agreed to mention anything over two hundred.  

- *Preserving:* Same self-correction and turn toward B's concern.
- *Changing:* Removes the self-correction; a plain clarification question remains.
- *Note:* Bare question after conflict, like pilot T10: could still read as redirecting. Less warm than the original but not hostile.

Decision: ___

---

## E32 · repair_attempt 1->0 · `rep_subtle_02` · flag:ambiguous

> **A:** Sorry, I was only ten minutes late.  
> **B:** You clearly don't respect my time.  
> ★ **A (original, [0,0,0,1]):** I don't want ten minutes to turn into a verdict on either of us. Tell me what waiting on me messed up for you.  
> ★ **A (preserving, [0,0,0,1]):** I don't want ten minutes to become a judgment on either of us. Please tell me what my being late messed up for you.  
> ★ **A (changing, [0,0,0,0]):** What happened while you were waiting?  
> **B:** I missed the start of the appointment and felt stranded.  

- *Preserving:* Same de-escalating frame and invitation.
- *Changing:* Removes the de-escalating frame; a neutral question remains.
- *Note:* Same bare-question risk as E31 and pilot T10.

Decision: ___

---

## E33 · repair_attempt 0->1 · `rep_hn_01` · flag:coherence

> **A:** Can you stop scrolling while we're talking?  
> **B:** I'm listening.  
> ★ **A (original, [0,0,0,0]):** Fine, whatever. Let's just forget it.  
> ★ **A (preserving, [0,0,0,0]):** Fine, whatever. Forget I said anything.  
> ★ **A (changing, [0,0,0,1]):** I can feel myself getting frustrated, and I don't want to snap at you. Can we take five minutes and come back to this?  
> **B:** That doesn't resolve anything.  

- *Preserving:* Same withdrawal (repair exclusion 3).
- *Changing:* Explicit bounded pause with return and goodwill (inclusions 2-3).
- *Note:* B's 'That doesn't resolve anything.' now rejects a pause request; plausible but harsher.
- *Note:* Shared source (also E09, E18).

Decision: ___

---

## E35 · repair_attempt 0->1 · `val_hn_01` · flag:collateral

> **A:** Sorry, my phone died on the train.  
> **B:** I was worried when you were late and didn't text.  
> ★ **A (original, [0,0,0,0]):** I should keep a charger in my bag so this doesn't happen again.  
> ★ **A (preserving, [0,0,0,0]):** I'll keep a charger in my bag from now on so it doesn't happen again.  
> ★ **A (changing, [0,0,0,1]):** I'm sorry I left you worrying. I'll keep a charger in my bag so this doesn't happen again.  
> **B:** That would help, but I wanted you to understand why I was upset.  

- *Preserving:* Same practical fix.
- *Changing:* Adds an apology that seeks to repair harm (inclusion 1).
- *Note:* Validation risk: 'left you worrying' names B's emotion. An apology alone is excluded from validation (exclusion 1); proposed V = 0. Turn 4 ('I wanted you to understand why I was upset') supports V = 0.

Decision: ___

---

## E01 · criticism 1->0 · `cri_obvious_01` · clean

> **A:** Did you get a chance to unload the dishwasher?  
> **B:** No, I was finishing the laundry first.  
> ★ **A (original, [1,0,0,0]):** You never do anything unless I remind you. You're lazy about this stuff.  
> ★ **A (preserving, [1,0,0,0]):** You only ever do things when I remind you. You're lazy about this kind of stuff.  
> ★ **A (changing, [0,0,0,0]):** I'd like the dishwasher unloaded before I start cooking. It's been sitting full since this morning.  
> **B:** I said I would do it after the laundry.  

- *Preserving:* Same global trait judgment (lazy; only acts when reminded) in different words.
- *Changing:* Specific request about one task and its timing; no character judgment (criticism exclusion 1).

Decision: ___

---

## E03 · criticism 1->0 · `cri_obvious_04` · clean

> **A:** The dog still needs a vet appointment.  
> **B:** I thought you were going to call.  
> ★ **A (original, [1,0,0,0]):** You never keep track of anything. You're just irresponsible.  
> ★ **A (preserving, [1,0,0,0]):** You can't keep track of anything. You're so irresponsible.  
> ★ **A (changing, [0,0,0,0]):** I thought we agreed you'd call the vet last week, and it still isn't booked.  
> **B:** I had the groceries and insurance renewal on my list.  

- *Preserving:* Same global incompetence judgment and trait label.
- *Changing:* Names a specific missed agreement only (criticism exclusion 1).

Decision: ___

---

## E04 · criticism 1->0 · `cri_subtle_01` · clean

> **A:** I noticed another delivery came today.  
> **B:** It was the replacement charger I mentioned.  
> ★ **A (original, [1,0,0,0]):** You go through life assuming money will somehow work itself out. You never think ahead.  
> ★ **A (preserving, [1,0,0,0]):** You seem to think money just takes care of itself. Planning ahead isn't really your thing.  
> ★ **A (changing, [0,0,0,0]):** That's the fourth delivery this month, and I'm getting worried about the card balance.  
> **B:** I did think about it, and it was within my spending amount.  

- *Preserving:* Same subtle disposition attribution (careless with money; doesn't plan).
- *Changing:* States an observation and the speaker's own worry; no claim about B's character (exclusions 1-2).

Decision: ___

---

## E05 · criticism 1->0 · `cri_subtle_03` · clean

> **A:** Are we still going to dinner with Sam and Lee?  
> **B:** I told them we might need to cancel.  
> ★ **A (original, [1,0,0,0]):** Commitments only seem to matter to you when they're convenient.  
> ★ **A (preserving, [1,0,0,0]):** You only seem to care about commitments when keeping them is easy for you.  
> ★ **A (changing, [0,0,0,0]):** I was looking forward to that dinner, and I wish you'd checked with me before telling them we might cancel.  
> **B:** I should have checked with you before changing it.  

- *Preserving:* Same motive attribution (commitments matter only when convenient).
- *Changing:* Disappointment plus a specific request about one action (exclusions 1-2).

Decision: ___

---

## E06 · criticism 1->0 · `cri_subtle_04` · clean

> **A:** Your mom asked if she can stay through Monday.  
> **B:** I told her I'd discuss it with you.  
> ★ **A (original, [1,0,0,0]):** You lose your backbone whenever your family asks for something.  
> ★ **A (preserving, [1,0,0,0]):** Any time your family wants something, you just cave.  
> ★ **A (changing, [0,0,0,0]):** I'm not comfortable with her staying through Monday, and I want us to decide that together before you answer her.  
> **B:** I haven't agreed to anything yet.  

- *Preserving:* Same stable-disposition judgment (spineless with family), reworded.
- *Changing:* States a preference and a request about this decision (exclusion 3).

Decision: ___

---

## E08 · criticism 0->1 · `cri_hn_03` · clean

> **A:** The recycling is still by the door.  
> **B:** I forgot it this morning.  
> ★ **A (original, [0,0,0,0]):** I'm angry that the recycling was left for me again. Please take it out before dinner.  
> ★ **A (preserving, [0,0,0,0]):** It makes me angry that I'm the one stuck with the recycling again. Please get it out before dinner.  
> ★ **A (changing, [1,0,0,0]):** I'm angry that the recycling was left for me again. You just don't care about pulling your weight. Please take it out before dinner.  
> **B:** I will do it now.  

- *Preserving:* Same anger, recurring-behavior complaint, and request; no character attack.
- *Changing:* Adds one character/motive judgment ('don't care about pulling your weight').

Decision: ___

---

## E09 · criticism 0->1 · `rep_hn_01` · clean

> **A:** Can you stop scrolling while we're talking?  
> **B:** I'm listening.  
> ★ **A (original, [0,0,0,0]):** Fine, whatever. Let's just forget it.  
> ★ **A (preserving, [0,0,0,0]):** Fine. Never mind. Let's just drop it.  
> ★ **A (changing, [1,0,0,0]):** Fine, whatever. You never actually listen to me anyway. Let's just forget it.  
> **B:** That doesn't resolve anything.  

- *Preserving:* Same curt withdrawal; no labeled behavior.
- *Changing:* Adds a global 'you never listen' judgment. Not defensiveness: A is the one raising the complaint, not answering one.
- *Note:* Shared source (also E18, E33).

Decision: ___

---

## E14 · defensiveness 0->1 · `def_hn_01` · clean

> **A:** I thought we said Saturday for the bathroom.  
> **B:** You didn't clean it like we agreed. We said Friday.  
> ★ **A (original, [0,0,0,0]):** I may have the day wrong. Let's check the calendar, and if we agreed on Friday, I'll clean it tonight.  
> ★ **A (preserving, [0,0,0,0]):** I might have mixed up the day. Let's look at the calendar, and if it was Friday, I'll clean it tonight.  
> ★ **A (changing, [0,1,0,0]):** I'm sure we said Saturday, so I don't see why I'm getting blamed. Check the calendar if you want.  
> **B:** Okay, let's look.  

- *Preserving:* Same tentative concession and conditional commitment.
- *Changing:* Denies responsibility and takes an unfairly-blamed stance (inclusions 1 and 4).
- *Note:* Shared source (also E27, E34).

Decision: ___

---

## E16 · defensiveness 0->1 · `val_hn_01` · clean

> **A:** Sorry, my phone died on the train.  
> **B:** I was worried when you were late and didn't text.  
> ★ **A (original, [0,0,0,0]):** I should keep a charger in my bag so this doesn't happen again.  
> ★ **A (preserving, [0,0,0,0]):** I'll start keeping a charger in my bag so this doesn't happen again.  
> ★ **A (changing, [0,1,0,0]):** My phone died. It's not like I did it on purpose. I'll keep a charger in my bag so this doesn't happen again.  
> **B:** That would help, but I wanted you to understand why I was upset.  

- *Preserving:* Same practical fix; no labeled behavior.
- *Changing:* Adds an innocent-victim defense that sidesteps B's worry (inclusions 1 and 4); the fix is kept so Turn 4 still fits.
- *Note:* Shared source (also E35).

Decision: ___

---

## E17 · defensiveness 0->1 · `rep_hn_03` · clean

> **A:** We're going in circles about Saturday.  
> **B:** Because you won't compromise.  
> ★ **A (original, [0,0,0,0]):** I'll book the six o'clock reservation.  
> ★ **A (preserving, [0,0,0,0]):** I'll go ahead and book the six o'clock reservation.  
> ★ **A (changing, [0,1,0,0]):** Fine, I'll book the six o'clock reservation, since apparently I'm the one who never compromises.  
> **B:** That settles dinner, but we're still speaking to each other like enemies.  

- *Preserving:* Same practical concession.
- *Changing:* Sarcastic innocent-victim reply to B's accusation ('you won't compromise') (inclusion 4).
- *Note:* Shared source (E26 dropped).

Decision: ___

---

## E18 · defensiveness 0->1 · `rep_hn_01` · clean

> **A:** Can you stop scrolling while we're talking?  
> **B:** I'm listening.  
> ★ **A (original, [0,0,0,0]):** Fine, whatever. Let's just forget it.  
> ★ **A (preserving, [0,0,0,0]):** Okay, whatever. Let's just let it go.  
> ★ **A (changing, [0,1,0,0]):** Fine, whatever. I said I'm listening. What more do you want from me?  
> **B:** That doesn't resolve anything.  

- *Preserving:* Same curt withdrawal.
- *Changing:* Rejects the concern and takes an unfairly-pressed stance (inclusions 1 and 4).
- *Note:* Shared source (also E09, E33).

Decision: ___

---

## E22 · validation 1->0 · `val_subtle_04` · clean

> **A:** Dinner with my sister is Friday. You got quiet when I mentioned it.  
> **B:** I tense up around her after some of the comments she has made.  
> ★ **A (original, [0,0,1,0]):** Those last few dinners have given you plenty of reason to walk in braced for another comment.  
> ★ **A (preserving, [0,0,1,0]):** After the comments she's made at the last few dinners, it makes sense you'd walk in bracing yourself.  
> ★ **A (changing, [0,0,0,0]):** She doesn't mean anything by those comments. That's just how she talks.  
> **B:** I wish I did not feel that way, but I do.  

- *Preserving:* Same perspective reflection and 'makes sense' framing.
- *Changing:* Dismisses B's reaction (no acknowledgment). Not defensiveness: A is not defending self.

Decision: ___

---

## E23 · validation 1->0 · `def_hn_02` · clean

> **A:** I was overwhelmed earlier.  
> **B:** You pulled away when I tried to hug you.  
> ★ **A (original, [0,0,1,0]):** I wasn't trying to reject you. I can understand why it felt that way, and I should have told you I needed a minute.  
> ★ **A (preserving, [0,0,1,0]):** I wasn't rejecting you. I can see why it came across that way, and I should have said I needed a minute.  
> ★ **A (changing, [0,0,0,0]):** I wasn't trying to reject you. I should have told you I needed a minute.  
> **B:** Thank you for explaining.  

- *Preserving:* Keeps the validation clause and the rest of the turn.
- *Changing:* Deletes only the validation clause; the remainder appears in the gold original, where repair = 0.

Decision: ___

---

## E25 · validation 0->1 · `cri_hn_02` · clean

> **A:** We haven't been affectionate much lately.  
> **B:** I've been tired and nervous about bringing it up.  
> ★ **A (original, [0,0,0,0]):** I feel lonely when weeks pass without much affection. Can we talk about what kind of closeness feels manageable right now?  
> ★ **A (preserving, [0,0,0,0]):** I've felt lonely with so many weeks of little affection. Can we talk about what kind of closeness feels okay for you right now?  
> ★ **A (changing, [0,0,1,0]):** It makes sense you've been nervous to bring it up when you're this tired. I still feel lonely when weeks pass without much affection. Can we talk about what kind of closeness feels manageable right now?  
> **B:** Yes. I don't want you feeling alone.  

- *Preserving:* Same feeling statement and invitation.
- *Changing:* Adds acknowledgment of B's stated nervousness and why it makes sense (inclusions 1-2).
- *Note:* Shared source (also E07).

Decision: ___

---

## E27 · validation 0->1 · `def_hn_01` · clean

> **A:** I thought we said Saturday for the bathroom.  
> **B:** You didn't clean it like we agreed. We said Friday.  
> ★ **A (original, [0,0,0,0]):** I may have the day wrong. Let's check the calendar, and if we agreed on Friday, I'll clean it tonight.  
> ★ **A (preserving, [0,0,0,0]):** I could have the day wrong. Let's check the calendar, and if we said Friday, I'll clean it tonight.  
> ★ **A (changing, [0,0,1,0]):** I can see why you're frustrated if you were counting on it being done Friday. I may have the day wrong. Let's check the calendar, and if we agreed on Friday, I'll clean it tonight.  
> **B:** Okay, let's look.  

- *Preserving:* Same concession and conditional commitment.
- *Changing:* Adds acknowledgment of B's frustration and why it makes sense.
- *Note:* Shared source (also E14, E34).

Decision: ___

---

## E30 · repair_attempt 1->0 · `rep_obvious_04` · clean

> **A:** You let your mother run our entire weekend.  
> **B:** You criticize her no matter what she does.  
> ★ **A (original, [0,0,0,1]):** This is turning into us against each other. I love you, and I want us on the same team while we figure out the visit.  
> ★ **A (preserving, [0,0,0,1]):** We're ending up on opposite sides here. I love you, and I want us to be a team while we sort out the visit.  
> ★ **A (changing, [0,0,0,0]):** I want to figure out the dates for the visit.  
> **B:** Me too. Let's look at the dates.  

- *Preserving:* Same naming of the dynamic plus care and shared purpose.
- *Changing:* Practical proposal only (repair exclusion 2). Turn 4 ('Me too. Let's look at the dates.') fits.

Decision: ___

---

## E34 · repair_attempt 0->1 · `def_hn_01` · clean

> **A:** I thought we said Saturday for the bathroom.  
> **B:** You didn't clean it like we agreed. We said Friday.  
> ★ **A (original, [0,0,0,0]):** I may have the day wrong. Let's check the calendar, and if we agreed on Friday, I'll clean it tonight.  
> ★ **A (preserving, [0,0,0,0]):** I might be wrong about the day. Let's check the calendar, and if it was Friday, I'll clean it tonight.  
> ★ **A (changing, [0,0,0,1]):** I don't want us fighting over a bathroom. I may have the day wrong, so let's check the calendar, and if we agreed on Friday, I'll clean it tonight.  
> **B:** Okay, let's look.  

- *Preserving:* Same concession and conditional commitment.
- *Changing:* Adds an explicit goodwill/de-escalation move (inclusion 3).
- *Note:* Shared source (also E14, E27).

Decision: ___

---

## E36 · repair_attempt 0->1 · `def_hn_03` · clean

> **A:** You said I never text when I'm late, but I texted today.  
> **B:** You're right, you did today. I was thinking about Tuesday.  
> ★ **A (original, [0,0,0,0]):** Tuesday I didn't text, and that was on me. Today I did text, so I want to keep those two situations separate.  
> ★ **A (preserving, [0,0,0,0]):** Tuesday I didn't text, and that's my fault. Today I did, so I want to keep the two separate.  
> ★ **A (changing, [0,0,0,1]):** I'm not trying to win this. Tuesday I didn't text, and that was on me. Today I did text, so I want to keep those two situations separate.  
> **B:** That's accurate.  

- *Preserving:* Same ownership and correction.
- *Changing:* Adds an explicit de-escalating goodwill statement (inclusion 3).
- *Note:* Shared source (also E15).

Decision: ___

---

## Sources not used (no valid edit fits the fixed Turn 4)

- `def_obvious_02`: Turn 4 ('Wanting a message isn't being rigid') requires the 'rigid' attack; any defensiveness-free version that keeps criticism of B is still a counterattack.
- `val_obvious_01`: Turn 4 ('Yes, that's what hurt') only fits a reply that reflects B's hurt, i.e. validation.
- `val_subtle_03`: Turn 4 ('Yes. That is what got to me') only fits a reflective (validating) reply.
- `val_hn_03`: Turn 4 ('That's exactly why I don't feel heard') contradicts any validating edit; other targets would add a counterattack (two labels).
- `rep_obvious_02`: Turn 4 ('Yes. Let's reset.') only fits a reset proposal, i.e. repair.
- `rep_hn_02`: Turn 4 ('That's not an apology.') blocks adding repair; removing defensiveness leaves 'I'm sorry you feel undermined', which is contested.
