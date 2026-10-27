# Ontology v1.0.0 (frozen)

Task: multi label relationship communication behavior classification.

**Unit of analysis:** A single speaker turn interpreted with the immediately preceding conversational context when available.

**Annotation note:** Labels are not mutually exclusive. Assign every label whose criteria are independently satisfied. Judge the communicative behavior expressed in the text, not the speaker's presumed intent, personality, diagnosis, or whether the underlying factual claim is correct.

Cite criteria in your justifications by code, e.g. `DEF-I2` (defensiveness, inclusion criterion 2) or `REP-E5` (repair attempt, exclusion criterion 5).

## Criticism (CRI)

**Definition:** A negative evaluation that locates the problem in the other person's character, personality, motives, or enduring pattern rather than describing a specific behavior or event. Criticism commonly uses blame, global judgments, or character-focused generalizations such as 'you always,' 'you never,' or 'that's just who you are.'

**Include when:**

- `CRI-I1` Attributes a problem to the other person's character, personality, motives, or stable disposition.
- `CRI-I2` Uses a global or generalized negative judgment about the other person rather than a bounded complaint about a specific action.
- `CRI-I3` Frames the other person as fundamentally defective, selfish, careless, lazy, or otherwise 'the problem.'

**Exclude when:**

- `CRI-E1` A specific complaint that identifies an observable behavior, its impact, or a requested change without attacking character.
- `CRI-E2` An expression of hurt, anger, disappointment, or an unmet need that does not negatively define the other person.
- `CRI-E3` A disagreement, correction, or boundary stated without global blame or a character judgment.
- `CRI-E4` A negative evaluation directed at the speaker themself, a third party, or a situation rather than the conversation partner.

**Examples:**

- Positive: "You never think about anyone but yourself. You're unbelievably selfish." — The speaker turns the conflict into a global judgment of the partner's character.
- Positive: "Of course you forgot again. You're just an irresponsible person." — A specific event is used to define the partner as having an enduring personal defect.
- Not criticism: "You said you'd call when you were leaving, but you didn't, and I was worried." — This is a specific complaint about an observable behavior and its impact, not a character attack.
- Not criticism: "I'm angry that the dishes were left for me again. I need us to divide them tonight." — The speaker expresses anger and identifies a recurring behavior, but does not globally condemn the partner's character.

## Defensiveness (DEF)

**Definition:** A response to perceived criticism, blame, or complaint that protects the self by rejecting responsibility, making excuses, counterattacking, or shifting blame instead of engaging with the concern. The defining feature is self-protection that deflects or reverses the issue, not merely disagreement or the presentation of relevant context.

**Include when:**

- `DEF-I1` Denies or minimizes responsibility without substantively engaging with the concern.
- `DEF-I2` Offers an excuse primarily to dismiss accountability rather than to add context while acknowledging impact.
- `DEF-I3` Responds to a complaint with a counter-complaint or redirects blame to the other person.
- `DEF-I4` Adopts an innocent-victim stance implying that the speaker did nothing wrong and is being unfairly attacked.

**Exclude when:**

- `DEF-E1` Calmly disagrees with an accusation while addressing the underlying concern.
- `DEF-E2` Provides relevant context and also acknowledges responsibility or impact.
- `DEF-E3` Sets a boundary against insults, threats, or an unproductive interaction without retaliating or evading a separate concern.
- `DEF-E4` Asks for clarification before responding.
- `DEF-E5` Corrects a factual error without using the correction to dismiss the other person's experience.

**Examples:**

- Positive: "I wouldn't have left if you hadn't been acting so impossible. This is really your fault." — The response avoids the concern by reversing blame onto the partner.
- Positive: "Why are you always on my case? I do plenty around here, and you forget things too." — The speaker counters attacks and shifts attention away from the missed agreement.
- Not defensiveness: "I was in a four-hour meeting and couldn't answer, but I understand why the silence worried you. I should have warned you beforehand." — The speaker supplies context while acknowledging impact and responsibility.
- Not defensiveness: "I'm willing to discuss what I did, but I'm not willing to be called useless." — This is a direct boundary against an insult, not an attempt to evade a specific concern.

## Validation (VAL)

**Definition:** A response that explicitly communicates that the other person's emotion, perspective, or reaction is understandable, recognizable, or meaningful in context. Validation acknowledges the internal experience without necessarily agreeing with the person's interpretation, factual claims, or requested solution.

**Include when:**

- `VAL-I1` Accurately names, reflects, or summarizes the other person's emotion or perspective.
- `VAL-I2` Communicates that the reaction makes sense given the person's experience or the available context.
- `VAL-I3` Shows understanding of the impact an event had on the other person.
- `VAL-I4` Acknowledges the other person's experience even while maintaining a different viewpoint.

**Exclude when:**

- `VAL-E1` Mere agreement, compliance, praise, reassurance, apology, or affection without recognizing the other person's experience.
- `VAL-E2` Problem-solving or advice that bypasses acknowledgment of the emotion or perspective.
- `VAL-E3` Formulaic listening language that is immediately contradicted or dismissed, such as 'I hear you, but you're overreacting.'
- `VAL-E4` Endorsing the factual accuracy of a claim without acknowledging its emotional or subjective meaning.
- `VAL-E5` Naming an emotion sarcastically, contemptuously, or as a way to discredit it.

**Examples:**

- Positive: "I can understand why that felt humiliating. You expected me to protect you, not make you the joke." — The response identifies both the emotion and why it makes sense from the partner's perspective.
- Positive: "That makes sense. Even though it wasn't intentional, you were left out and it hurt." — The response recognizes the impact without claiming harmful intent.
- Not validation: "Just make a list and start with the easiest task." — This offers advice but does not acknowledge or reflect the partner's emotional experience.
- Not validation: "I hear you, but you're making a big deal out of nothing." — The listening phrase is immediately canceled by dismissal, so the response is not validating.

## Repair Attempt (REP)

**Definition:** A verbal move intended and functionally shaped to interrupt negativity, reduce escalation, restore safety or goodwill, or redirect the interaction toward constructive engagement. A repair attempt can include taking responsibility, apologizing, softening, requesting a pause, using affiliative humor, expressing care, or proposing a calmer restart, provided the move addresses the interactional rupture rather than merely changing the subject.

**Include when:**

- `REP-I1` Takes responsibility or apologizes in a way that seeks to repair harm or reconnect.
- `REP-I2` Explicitly asks to pause, restart, slow down, or change tone so the conversation can continue more constructively.
- `REP-I3` Expresses care, shared purpose, or goodwill during conflict to reduce hostility and preserve connection.
- `REP-I4` Uses non-hostile humor or warmth to de-escalate, when it does not mock, minimize, or evade the issue.
- `REP-I5` Corrects the speaker's own escalating statement and replaces it with a softer or more accurate one.

**Exclude when:**

- `REP-E1` Generic positivity, affection, or humor outside a rupture or conflict-regulation function.
- `REP-E2` A solution proposal that addresses only the practical problem without attempting to repair the interaction.
- `REP-E3` Withdrawal, stonewalling, topic-changing, or ending the conversation solely to escape discomfort.
- `REP-E4` A conditional, sarcastic, blame-shifting, or coerced apology.
- `REP-E5` Appeasement that concedes the issue only to silence the other person, without a discernible move toward constructive engagement.
- `REP-E6` Validation alone, unless it also functions to interrupt conflict or restore connection.

**Examples:**

- Positive: "That came out as an attack. I'm sorry. Let me start again: I miss spending time with you, and I want us to figure this out together." — The speaker recognizes an escalating move, softens it, and explicitly restarts with connection and shared purpose.
- Positive: "We're both getting louder. Can we take twenty minutes, calm down, and come back at eight? I don't want this to turn into us hurting each other." — The speaker proposes a bounded pause with a return time in order to prevent escalation and resume constructively.
- Not repair attempt: "Fine, I'm sorry you're so sensitive. Can we drop it now?" — The conditional apology contains blame and is used to shut down the issue rather than repair it.
- Not repair attempt: "I'll make a spreadsheet tomorrow." — This may address the practical problem, but it does not repair or regulate the strained interaction.
