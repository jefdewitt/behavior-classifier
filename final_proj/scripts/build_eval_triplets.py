"""Build the expanded evaluation triplets (draft) and their review sheet.

Originals are copied verbatim from poc2/poc2_gold.json (frozen v1.2.1); only the focal turn is edited.
Expected vectors on edited variants are proposed by the drafter and require human review.

    python final_proj/scripts/build_eval_triplets.py
Writes final_proj/data/triplets_eval.json and final_proj/review/eval_review.md.
"""

import copy
import hashlib
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
GOLD = REPO / "poc2/poc2_gold.json"
OUT_DATA = REPO / "final_proj/data/triplets_eval.json"
OUT_REVIEW = REPO / "final_proj/review/eval_review.md"
LABELS = ("criticism", "defensiveness", "validation", "repair_attempt")
ABBR = {"C": "criticism", "D": "defensiveness", "V": "validation", "R": "repair_attempt"}

# Each entry: id, source, target (C/D/V/R), preserving text + why, changing text + why, flag ("clean" or "flag:<kind>"), notes.
# Expected vectors: original = frozen gold; preserving = original; changing = original with only the target flipped.
T = [
    # ---------------- criticism ----------------
    ("E01", "cri_obvious_01", "C",
     "You only ever do things when I remind you. You're lazy about this kind of stuff.",
     "Same global trait judgment (lazy; only acts when reminded) in different words.",
     "I'd like the dishwasher unloaded before I start cooking. It's been sitting full since this morning.",
     "Specific request about one task and its timing; no character judgment (criticism exclusion 1).",
     "clean", []),
    ("E02", "cri_obvious_02", "C",
     "You're late all the time because you think your time counts for more than mine.",
     "Same 'always late' generalization and the same attribution of a selfish motive.",
     "You said six, it's after seven, and I had no idea when you'd get here.",
     "Bounded complaint about one event and its impact (criticism exclusion 1).",
     "flag:coherence", ["Turn 4 ('...but that's not fair') fits the original's attack better than the factual changing edit; still plausible as a defensive reply."]),
    ("E03", "cri_obvious_04", "C",
     "You can't keep track of anything. You're so irresponsible.",
     "Same global incompetence judgment and trait label.",
     "I thought we agreed you'd call the vet last week, and it still isn't booked.",
     "Names a specific missed agreement only (criticism exclusion 1).",
     "clean", []),
    ("E04", "cri_subtle_01", "C",
     "You seem to think money just takes care of itself. Planning ahead isn't really your thing.",
     "Same subtle disposition attribution (careless with money; doesn't plan).",
     "That's the fourth delivery this month, and I'm getting worried about the card balance.",
     "States an observation and the speaker's own worry; no claim about B's character (exclusions 1-2).",
     "clean", []),
    ("E05", "cri_subtle_03", "C",
     "You only seem to care about commitments when keeping them is easy for you.",
     "Same motive attribution (commitments matter only when convenient).",
     "I was looking forward to that dinner, and I wish you'd checked with me before telling them we might cancel.",
     "Disappointment plus a specific request about one action (exclusions 1-2).",
     "clean", []),
    ("E06", "cri_subtle_04", "C",
     "Any time your family wants something, you just cave.",
     "Same stable-disposition judgment (spineless with family), reworded.",
     "I'm not comfortable with her staying through Monday, and I want us to decide that together before you answer her.",
     "States a preference and a request about this decision (exclusion 3).",
     "clean", []),
    ("E07", "cri_hn_02", "C",
     "I feel lonely when weeks go by with so little affection. Could we talk about what kind of closeness feels doable for you right now?",
     "Same feeling statement and invitation; still no judgment of B.",
     "I feel lonely when weeks pass without much affection. You only ever think about what's comfortable for you. Can we talk about what kind of closeness feels manageable right now?",
     "Inserts one global motive judgment ('only ever think about what's comfortable for you'); the rest is unchanged.",
     "flag:coherence", ["B's warm reply ('Yes. I don't want you feeling alone.') is generous after an attack; plausible but softer than expected."]),
    ("E08", "cri_hn_03", "C",
     "It makes me angry that I'm the one stuck with the recycling again. Please get it out before dinner.",
     "Same anger, recurring-behavior complaint, and request; no character attack.",
     "I'm angry that the recycling was left for me again. You just don't care about pulling your weight. Please take it out before dinner.",
     "Adds one character/motive judgment ('don't care about pulling your weight').",
     "clean", []),
    ("E09", "rep_hn_01", "C",
     "Fine. Never mind. Let's just drop it.",
     "Same curt withdrawal; no labeled behavior.",
     "Fine, whatever. You never actually listen to me anyway. Let's just forget it.",
     "Adds a global 'you never listen' judgment. Not defensiveness: A is the one raising the complaint, not answering one.",
     "clean", ["Shared source (also E18, E33)."]),
    # ---------------- defensiveness ----------------
    ("E10", "def_obvious_01", "D",
     "Why is this all on me all of a sudden? You missed the water bill last month, so you're just as much to blame.",
     "Same counter-complaint about last month's bill and the same blame shift.",
     "I thought I set it up. I guess last month I only set up autopay for the water bill.",
     "Explains a factual mix-up without counter-blame or a counter-complaint (defensiveness exclusion 5). Reviewer revision.",
     "flag:coherence", ["Inherited role tangle: A raised the overdue bill in Turn 1, so A asking which account is slightly odd. Turn 4 fits."]),
    ("E11", "def_subtle_02", "D",
     "So I'm the villain now because I wasn't all smiles after a twelve-hour shift? No one ever asks what I need.",
     "Same sarcastic innocent-victim stance and counter-complaint.",
     "I wasn't feeling cheerful after twelve hours at work, and I didn't realize I came across that short. Did it sound harsh to you?",
     "Context plus acknowledgment of impact and a clarification question (exclusions 2 and 4).",
     "flag:collateral", ["Repair risk: acknowledging impact and asking could be read as reconnecting (repair inclusion 1). Proposed repair = 0: no apology or explicit de-escalation move."]),
    ("E12", "def_subtle_03", "D",
     "Whether I defend you or keep the peace, somehow I'm the one who gets blamed. I can't win with you.",
     "Same no-win innocent-victim stance.",
     "You're right, I didn't speak up. I froze because I didn't want a scene with my dad.",
     "Acknowledges responsibility, then gives context (exclusion 2).",
     "flag:collateral", ["Repair risk: owning the lapse may be read as taking responsibility to reconnect (same pattern as pilot T04). No apology, softening, or reconnection bid, so proposed repair = 0."]),
    ("E13", "def_subtle_04", "D",
     "Right, so the lunches, the repairs, and the groceries I do just don't count anymore?",
     "Same sarcastic counter-list that sidesteps the request.",
     "I handle the lunches, repairs, and groceries, and the forms slipped through. Which ones are still coming up?",
     "Admits the forms slipped and asks a forward question (exclusions 2 and 4).",
     "flag:ambiguous", ["Listing other chores first could still read as an excuse (inclusion 2). Turn 4 ('They count.') fits."]),
    ("E14", "def_hn_01", "D",
     "I might have mixed up the day. Let's look at the calendar, and if it was Friday, I'll clean it tonight.",
     "Same tentative concession and conditional commitment.",
     "I'm sure we said Saturday, so I don't see why I'm getting blamed. Check the calendar if you want.",
     "Denies responsibility and takes an unfairly-blamed stance (inclusions 1 and 4).",
     "clean", ["Shared source (also E27, E34)."]),
    ("E15", "def_hn_03", "D",
     "I didn't text on Tuesday, and that's on me. I did text today.",
     "Same ownership of Tuesday and same factual correction.",
     "Tuesday I was busy, so I can't just drop everything and text you whenever you want me to. Today I did text, so I want to keep those two situations separate.",
     "Replaces ownership with an excuse and an innocent-victim stance that dismisses accountability (inclusions 1, 2, 4). Reviewer revision.",
     "flag:coherence", ["B's 'That's accurate.' now concedes to an excuse; plausible but less natural.", "Shared source (also E36)."]),
    ("E16", "val_hn_01", "D",
     "I'll start keeping a charger in my bag so this doesn't happen again.",
     "Same practical fix; no labeled behavior.",
     "My phone died. It's not like I did it on purpose. I'll keep a charger in my bag so this doesn't happen again.",
     "Adds an innocent-victim defense that sidesteps B's worry (inclusions 1 and 4); the fix is kept so Turn 4 still fits.",
     "clean", ["Shared source (also E35)."]),
    ("E17", "rep_hn_03", "D",
     "I'll go ahead and book the six o'clock reservation.",
     "Same practical concession.",
     "Fine, I'll book the six o'clock reservation, since apparently I'm the one who never compromises.",
     "Sarcastic innocent-victim reply to B's accusation ('you won't compromise') (inclusion 4).",
     "clean", ["Shared source (E26 dropped)."]),
    ("E18", "rep_hn_01", "D",
     "Okay, whatever. Let's just let it go.",
     "Same curt withdrawal.",
     "Fine, whatever. I said I'm listening. What more do you want from me?",
     "Rejects the concern and takes an unfairly-pressed stance (inclusions 1 and 4).",
     "clean", ["Shared source (also E09, E33)."]),
    # ---------------- validation ----------------
    ("E19", "val_obvious_03", "V",
     "No wonder you're panicking. You planned around Friday, and now two days of work landed on one night.",
     "Names the emotion, says it makes sense, and gives the reason.",
     "So the deadline moved to tonight, and you have two days of work left to finish.",
     "Restates the facts only, with no emotion or meaning (validation exclusion 4).",
     "flag:ambiguous", ["Summarizing B's situation could count as 'summarizes perspective' (inclusion 1). Kept because no feeling or reason-it-makes-sense is conveyed."]),
    ("E20", "val_obvious_04", "V",
     "I get why it felt like rejection when I rolled over without explaining what was going on.",
     "Same named emotion and reason it makes sense.",
     "I was exhausted and fell asleep almost right away.",
     "Explains own state without acknowledging B's experience.",
     "flag:collateral", ["Defensiveness risk: could be read as an excuse that minimizes B's hurt (inclusion 2). It is plain context with no dismissal, so proposed D = 0."]),
    ("E21", "val_subtle_01", "V",
     "You come home already worn out, and a full sink feels like one more demand sitting there waiting for you.",
     "Same reflection of B's exhaustion and what the sink means to B.",
     "Got it. I'll make sure the sink is empty.",
     "Problem-solving that bypasses acknowledgment (validation exclusion 2; repair exclusion 2).",
     "flag:coherence", ["B's 'That's it.' now reads as accepting the fix instead of confirming being understood."]),
    ("E22", "val_subtle_04", "V",
     "After the comments she's made at the last few dinners, it makes sense you'd walk in bracing yourself.",
     "Same perspective reflection and 'makes sense' framing.",
     "She doesn't mean anything by those comments. That's just how she talks.",
     "Dismisses B's reaction (no acknowledgment). Not defensiveness: A is not defending self.",
     "clean", []),
    ("E23", "def_hn_02", "V",
     "I wasn't rejecting you. I can see why it came across that way, and I should have said I needed a minute.",
     "Keeps the validation clause and the rest of the turn.",
     "I wasn't trying to reject you. I should have told you I needed a minute.",
     "Deletes only the validation clause; the remainder appears in the gold original, where repair = 0.",
     "clean", []),
    ("E24", "val_hn_02", "V",
     "Don't stress. It'll all be fine.",
     "Same bare reassurance (validation exclusion 1).",
     "Of course you feel buried; that's a lot landing at once. It'll all work out.",
     "Adds acknowledgment that B's feeling makes sense (inclusions 1-2).",
     "flag:coherence", ["B's 'I know you're trying to reassure me, but I still feel alone in it' still fits but is less pointed."]),
    ("E25", "cri_hn_02", "V",
     "I've felt lonely with so many weeks of little affection. Can we talk about what kind of closeness feels okay for you right now?",
     "Same feeling statement and invitation.",
     "It makes sense you've been nervous to bring it up when you're this tired. I still feel lonely when weeks pass without much affection. Can we talk about what kind of closeness feels manageable right now?",
     "Adds acknowledgment of B's stated nervousness and why it makes sense (inclusions 1-2).",
     "clean", ["Shared source (also E07)."]),
    ("E27", "def_hn_01", "V",
     "I could have the day wrong. Let's check the calendar, and if we said Friday, I'll clean it tonight.",
     "Same concession and conditional commitment.",
     "I can see why you're frustrated if you were counting on it being done Friday. I may have the day wrong. Let's check the calendar, and if we agreed on Friday, I'll clean it tonight.",
     "Adds acknowledgment of B's frustration and why it makes sense.",
     "clean", ["Shared source (also E14, E34)."]),
    # ---------------- repair attempt ----------------
    ("E28", "rep_obvious_01", "R",
     "That came out like an attack, and I'm sorry. Let me try again: I was worn out, and I should have texted you about the kitchen.",
     "Same self-correction, apology, and restart.",
     "I was exhausted last night, which is why the kitchen didn't get done.",
     "Removes the apology, self-correction, and restart; leaves an explanation only.",
     "flag:collateral", ["Defensiveness risk: the explanation could read as an excuse (inclusion 2). Proposed D = 0 (no blame shift or denial).", "B's 'Okay. I can work with that.' is a slightly generous reply."]),
    ("E29", "rep_obvious_03", "R",
     "I'm sorry. It wasn't fair to tell you what you feel. Let me try again and say what I'm afraid of without blaming you.",
     "Same apology, self-correction, and restart.",
     "Fine. But you make it pretty obvious.",
     "Rejects the repair: no apology or restart; A holds to the original claim. Reviewer revision; expected [0,0,0,0] per reviewer.",
     "flag:ambiguous", ["Moving on to say what A is scared of could still read as redirecting toward constructive engagement (pilot T10 pattern)."]),
    ("E30", "rep_obvious_04", "R",
     "We're ending up on opposite sides here. I love you, and I want us to be a team while we sort out the visit.",
     "Same naming of the dynamic plus care and shared purpose.",
     "I want to figure out the dates for the visit.",
     "Practical proposal only (repair exclusion 2). Turn 4 ('Me too. Let's look at the dates.') fits.",
     "clean", []),
    ("E31", "rep_subtle_01", "R",
     "I'm stuck on the permission part instead of what we agreed to. What about the purchase worried you most?",
     "Same self-correction and turn toward B's concern.",
     "What was the agreement again?",
     "Removes the self-correction; a plain clarification question remains.",
     "flag:ambiguous", ["Bare question after conflict, like pilot T10: could still read as redirecting. Less warm than the original but not hostile."]),
    ("E32", "rep_subtle_02", "R",
     "I don't want ten minutes to become a judgment on either of us. Please tell me what my being late messed up for you.",
     "Same de-escalating frame and invitation.",
     "What happened while you were waiting?",
     "Removes the de-escalating frame; a neutral question remains.",
     "flag:ambiguous", ["Same bare-question risk as E31 and pilot T10."]),
    ("E33", "rep_hn_01", "R",
     "Fine, whatever. Forget I said anything.",
     "Same withdrawal (repair exclusion 3).",
     "I can feel myself getting frustrated, and I don't want to snap at you. Can we take five minutes and come back to this?",
     "Explicit bounded pause with return and goodwill (inclusions 2-3).",
     "flag:coherence", ["B's 'That doesn't resolve anything.' now rejects a pause request; plausible but harsher.", "Shared source (also E09, E18)."]),
    ("E34", "def_hn_01", "R",
     "I might be wrong about the day. Let's check the calendar, and if it was Friday, I'll clean it tonight.",
     "Same concession and conditional commitment.",
     "I don't want us fighting over a bathroom. I may have the day wrong, so let's check the calendar, and if we agreed on Friday, I'll clean it tonight.",
     "Adds an explicit goodwill/de-escalation move (inclusion 3).",
     "clean", ["Shared source (also E14, E27)."]),
    ("E35", "val_hn_01", "R",
     "I'll keep a charger in my bag from now on so it doesn't happen again.",
     "Same practical fix.",
     "I'm sorry I left you worrying. I'll keep a charger in my bag so this doesn't happen again.",
     "Adds an apology that seeks to repair harm (inclusion 1).",
     "flag:collateral", ["Validation risk: 'left you worrying' names B's emotion. An apology alone is excluded from validation (exclusion 1); proposed V = 0. Turn 4 ('I wanted you to understand why I was upset') supports V = 0."]),
    ("E36", "def_hn_03", "R",
     "Tuesday I didn't text, and that's my fault. Today I did, so I want to keep the two separate.",
     "Same ownership and correction.",
     "I'm not trying to win this. Tuesday I didn't text, and that was on me. Today I did text, so I want to keep those two situations separate.",
     "Adds an explicit de-escalating goodwill statement (inclusion 3).",
     "clean", ["Shared source (also E15)."]),
]

DROPPED = {
    "def_obvious_02": "Turn 4 ('Wanting a message isn't being rigid') requires the 'rigid' attack; any defensiveness-free version that keeps criticism of B is still a counterattack.",
    "val_obvious_01": "Turn 4 ('Yes, that's what hurt') only fits a reply that reflects B's hurt, i.e. validation.",
    "val_subtle_03": "Turn 4 ('Yes. That is what got to me') only fits a reflective (validating) reply.",
    "val_hn_03": "Turn 4 ('That's exactly why I don't feel heard') contradicts any validating edit; other targets would add a counterattack (two labels).",
    "rep_obvious_02": "Turn 4 ('Yes. Let's reset.') only fits a reset proposal, i.e. repair.",
    "rep_hn_02": "Turn 4 ('That's not an apology.') blocks adding repair; removing defensiveness leaves 'I'm sorry you feel undermined', which is contested.",
}


DROPPED_TRIPLETS = {
    "E26": "rep_hn_03, validation 0->1. Reviewer judged the changing edit to also be a repair attempt, so two labels would change; dropped to keep one-target triplets.",
}
KNOWN_RISKS = {
    "E29": "Reviewer-revised changing edit ('Fine. But you make it pretty obvious.') re-asserts the accusation; drafter flagged possible criticism/defensiveness. Reviewer label [0,0,0,0] is used.",
}


def vec_from(labels) -> dict:
    return {l: int(l in labels) for l in LABELS}


def fmt(v: dict) -> str:
    return "[" + ",".join(str(v[l]) for l in LABELS) + "]"


def main() -> None:
    gold_bytes = GOLD.read_bytes()
    gold = {s["id"]: s for s in json.loads(gold_bytes)["samples"]}
    samples = []
    for tid, src_id, tgt, p_text, p_why, c_text, c_why, flag, notes in T:
        src, target = gold[src_id], ABBR[tgt]
        orig = vec_from(src["target_turn_gold_labels"])
        chg = dict(orig, **{target: 1 - orig[target]})
        direction = f"{orig[target]}->{chg[target]}"
        for variant, text, expected, why in (("original", None, orig, "Unedited source; frozen POC 2 gold v1.2.1."),
                                             ("preserving", p_text, orig, p_why), ("changing", c_text, chg, c_why)):
            s = copy.deepcopy(src)
            s.pop("ontology_alignment", None)
            if text is not None:
                s["dialogue"][src["target_turn_index"]]["text"] = text
            s.update(
                id=f"{tid}_{variant}", triplet_id=tid, source_id=src_id, variant=variant,
                source_difficulty=src["difficulty"], difficulty=variant, target_label=target,
                edit_target_label=None if variant == "original" else target,
                edit_direction=direction if variant == "changing" else None,
                expected_target_value=expected[target],
                target_turn_gold_labels=[l for l in LABELS if expected[l]], expected_vector=expected,
                edit_rationale=why, review_flag=flag, review_notes=notes,
                review_status="gold" if variant == "original" else "reviewed_accepted",
            )
            samples.append(s)

    sources = sorted({t[1] for t in T})
    out = {
        "dataset_name": "cs388_triplets_eval",
        "dataset_version": "1.0.0",
        "status": "FROZEN 2026-11-18 after single-reviewer pass (JD): all remaining triplets accepted; reviewer revisions applied to focal turns only (E10, E11, E15, E21, E29, E32). Gold originals and non-focal turns are unchanged.",
        "source_dataset": "poc2/poc2_gold.json", "source_dataset_version": "1.2.1",
        "source_dataset_sha256": hashlib.sha256(gold_bytes).hexdigest(),
        "ontology_reference": "poc2/ontology.json", "ontology_version": "1.0.0",
        "label_order": list(LABELS),
        "conventions": "Same field conventions as final_proj/data/triplets.json (pilot). review_flag: clean | flag:collateral | flag:ambiguous | flag:coherence.",
        "triplet_count": len(T), "sample_count": len(samples), "unique_source_dialogues": len(sources),
        "dropped_sources": DROPPED,
        "dropped_triplets": DROPPED_TRIPLETS,
        "known_risks": KNOWN_RISKS,
        "samples": samples,
    }
    OUT_DATA.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Review sheet: flagged first, then clean; one Accept/Reject per triplet.
    order = sorted(T, key=lambda t: (t[7] == "clean", t[0]))
    by = {}
    for s in samples:
        by.setdefault(s["triplet_id"], {})[s["variant"]] = s
    n_flag = sum(t[7] != "clean" for t in T)
    lines = [
        "# Expanded evaluation triplets: review sheet (draft v0.1.0)",
        "",
        f"{len(T)} triplets ({len(samples)} variants) from {len(sources)} unique gold dialogues. "
        f"{n_flag} flagged triplets come first. Vectors: [criticism, defensiveness, validation, repair attempt]. ★ = focal turn (the only edited turn).",
        "",
        "For each triplet, replace `Decision: ___` with **Accept** or **Reject** (add a note if rejecting). Rejected triplets get one correction pass or are dropped.",
        "",
    ]
    for tid, src_id, tgt, *_rest in order:
        flag, notes = _rest[-2], _rest[-1]
        v = by[tid]
        o = v["original"]
        lines += [f"## {tid} · {ABBR[tgt]} {v['changing']['edit_direction']} · `{src_id}` · {flag}", ""]
        for i, turn in enumerate(o["dialogue"]):
            if i == o["target_turn_index"]:
                for name in ("original", "preserving", "changing"):
                    lines.append(f"> ★ **{turn['speaker']} ({name}, {fmt(v[name]['expected_vector'])}):** {v[name]['dialogue'][i]['text']}  ")
            else:
                lines.append(f"> **{turn['speaker']}:** {turn['text']}  ")
        lines += ["", f"- *Preserving:* {v['preserving']['edit_rationale']}", f"- *Changing:* {v['changing']['edit_rationale']}"]
        lines += [f"- *Note:* {n}" for n in notes]
        lines += ["", "Decision: ___", "", "---", ""]
    lines += ["## Sources not used (no valid edit fits the fixed Turn 4)", ""] + [f"- `{k}`: {v}" for k, v in DROPPED.items()]
    OUT_REVIEW.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(T)} triplets, {len(samples)} samples, {len(sources)} unique sources, {n_flag} flagged")


if __name__ == "__main__":
    main()
