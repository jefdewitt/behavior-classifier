"""Draw a small smoke-test sample of PersonaConflicts turns to test tag-to-ontology mapping.

Takes turns whose MTurk tags plausibly map to our labels (8 each) plus untagged turns (6),
from annotation rows whose turn tags align with the dialogue turns. Writes:
  data/samples/pc_smoke_v1.jsonl       items with context, focal turn and source tags
  data/samples/pc_smoke_v1_blind.md    the same items, shuffled, without tags (for labeling)

Run from poc4/:  python scripts/sample_persona_conflicts_smoke.py
"""
import ast, csv, json, random
from pathlib import Path

csv.field_size_limit(10**9)
POC4 = Path(__file__).resolve().parent.parent
SRC = POC4 / "data/raw/persona_conflicts/mturk_aggregate.csv"
OUT = POC4 / "data/samples"
SEED, PER_TAG, UNTAGGED, CONTEXT_TURNS = 42, 8, 6, 4
TAGS = {  # source tag -> hypothesised ontology label
    "Moralistic Judgment": "criticism",
    "Denial of Responsibility": "defensiveness",
    "Empathic/Understanding": "validation",
}

pool = []
for row in csv.DictReader(SRC.open(newline="")):
    conv = json.loads(row["transformed_conversation"])
    vc, nvc = ast.literal_eval(row["turn_vc_union"]), ast.literal_eval(row["turn_nvc_union"])
    if not len(conv) == len(vc) == len(nvc):
        continue
    for i in range(1, len(conv)):  # skip first turn: no context
        pool.append({
            "conv_id": row["id"], "condition": row["condition"],
            "relationship": row["relationship_subtype"], "turn": i + 1,
            "context": [f'{t["speaker"].strip("()")}: {t["text"]}' for t in conv[max(0, i - CONTEXT_TURNS):i]],
            "focal": f'{conv[i]["speaker"].strip("()")}: {conv[i]["text"]}',
            "source_tags": sorted(set(vc[i]) | set(nvc[i])),
        })

rng = random.Random(SEED)
seen, items = set(), []
def take(cands, n, stratum):
    rng.shuffle(cands)
    for c in cands:
        key = (c["conv_id"], c["turn"])
        if key in seen: continue
        seen.add(key); items.append({**c, "stratum": stratum}); n -= 1
        if n == 0: return

for tag in TAGS:
    take([c for c in pool if tag in c["source_tags"]], PER_TAG, tag)
take([c for c in pool if not set(c["source_tags"]) & set(TAGS)], UNTAGGED, "untagged")

rng.shuffle(items)
for n, it in enumerate(items, 1):
    it["item_id"] = f"S{n:02d}"
with (OUT / "pc_smoke_v1.jsonl").open("w") as f:
    for it in items: f.write(json.dumps(it, ensure_ascii=False) + "\n")
with (OUT / "pc_smoke_v1_blind.md").open("w") as f:
    f.write("# PersonaConflicts smoke test — blind items\n\nJudge only the focal turn (→) against ontology v1.0.0.\n")
    for it in items:
        f.write(f'\n## {it["item_id"]}\n\n' + "".join(f"    {t}\n" for t in it["context"]) + f'→ {it["focal"]}\n')
print(len(items), "items written")
