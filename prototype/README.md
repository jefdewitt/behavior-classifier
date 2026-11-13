# End-to-end prototype

Audio → speaker-attributed transcript → turn-level classification → communication suggestions → interface. Each stage is a separate step that reads the previous stage's JSON.

## Working rules (until the integrated prototype exists)

1. **The four labels are frozen:** criticism, defensiveness, validation, repair attempt (ontology v1.0.0). No expansion, retraining, or rewritten definitions.
2. **Keep it simple but extensible:** a versioned ontology JSON file and a list of classification results. No ontology management system.
3. **Only stop for genuine blockers.** Record behaviors the classifier misses (such as dismissiveness) in `KNOWN_GAPS.md`. Fix one only if it stops the prototype from giving useful feedback.

## Stages

| Stage | Status | Code |
| --- | --- | --- |
| 1. Transcription with speaker diarization | Built; needs a live test | `transcription/` |
| 2. Turn-level classification | Not started | |
| 3. Communication suggestions | Not started | |
| 4. Interface | Not started | |

## 1. Transcription

[AssemblyAI](https://www.assemblyai.com/pricing) with speaker labels, about $0.17 per audio hour. No extra packages: it uses `httpx`, already in `.venv`. The script deletes the transcript and uploaded audio from AssemblyAI once it has saved the result (`--keep-remote` keeps them).

Setup: add `ASSEMBLYAI_API_KEY=...` to the repo's `.env`.

```
.venv/bin/python prototype/transcription/transcribe.py prototype/data/talk.m4a -o prototype/data/talk.json
```

Output (times in seconds; consecutive utterances by the same speaker are merged into one turn):

```json
{
  "schema_version": "1.0",
  "source_audio": "talk.m4a",
  "service": "assemblyai",
  "model": "universal",
  "transcript_id": "...",
  "audio_duration": 9,
  "created": "2026-10-28T15:00:00+00:00",
  "speakers": ["A", "B"],
  "turns": [
    {"speaker": "A", "start": 0.52, "end": 4.1, "text": "You said you'd call when you were leaving."},
    {"speaker": "B", "start": 4.35, "end": 8.88, "text": "I was in a meeting. I'm sorry, I should have texted."}
  ]
}
```

Offline test (no key or network needed):

```
cd prototype/transcription && ../../.venv/bin/python -m unittest test_transcribe.py
```

## Data

Put audio and transcripts in `prototype/data/`. It's gitignored, because recordings are private. Use only consented recordings.
