"""Offline test: a saved AssemblyAI response converts to our transcript JSON. No network or key.

    .venv/bin/python -m unittest prototype/transcription/test_transcribe.py
"""

import json
import unittest
from pathlib import Path

from transcribe import to_transcript

FIXTURE = Path(__file__).parent / "fixtures" / "assemblyai_response.json"


class ToTranscriptTest(unittest.TestCase):
    def setUp(self):
        self.transcript = to_transcript(json.loads(FIXTURE.read_text()), "fixture.m4a")

    def test_turns_have_speaker_start_end_text_in_seconds(self):
        self.assertEqual(self.transcript["turns"][0], {
            "speaker": "A", "start": 0.52, "end": 4.1, "text": "You said you'd call when you were leaving.",
        })
        for turn in self.transcript["turns"]:
            self.assertEqual(set(turn), {"speaker", "start", "end", "text"})
            self.assertLess(turn["start"], turn["end"])

    def test_metadata(self):
        self.assertEqual(self.transcript["speakers"], ["A", "B"])
        self.assertEqual(self.transcript["service"], "assemblyai")
        self.assertEqual(self.transcript["source_audio"], "fixture.m4a")
        self.assertEqual(len(self.transcript["turns"]), 2)

    def test_consecutive_same_speaker_utterances_merge(self):
        self.assertEqual(self.transcript["turns"][1], {
            "speaker": "B", "start": 4.35, "end": 8.88, "text": "I was in a meeting. I'm sorry, I should have texted.",
        })

    def test_no_utterances_gives_empty_turns(self):
        self.assertEqual(to_transcript({"id": "x"}, "empty.m4a")["turns"], [])


if __name__ == "__main__":
    unittest.main()
