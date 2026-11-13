"""Transcribe a prerecorded two-person audio file into speaker-attributed turns.

Uses AssemblyAI (upload, transcribe with speaker labels, poll, then delete the remote copy).
Independent of classification: it only writes transcript JSON.

    python prototype/transcription/transcribe.py talk.m4a -o prototype/data/talk.json

Needs ASSEMBLYAI_API_KEY in the environment or in the repo's .env file.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

API = "https://api.assemblyai.com/v2"
REPO_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_VERSION = "1.0"


def load_api_key() -> str:
    key = os.environ.get("ASSEMBLYAI_API_KEY")
    env_file = REPO_ROOT / ".env"
    if not key and env_file.exists():
        for line in env_file.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "ASSEMBLYAI_API_KEY":
                key = value.strip().strip("'\"")
    if not key:
        sys.exit("ASSEMBLYAI_API_KEY is not set (environment or .env).")
    return key


def to_transcript(response: dict, source_audio: str) -> dict:
    """Convert an AssemblyAI transcript response into our turn-level JSON.

    Consecutive utterances by the same speaker are merged into one turn.
    """
    turns = []
    for u in response.get("utterances") or []:
        text, start, end = u["text"].strip(), round(u["start"] / 1000, 2), round(u["end"] / 1000, 2)
        if turns and turns[-1]["speaker"] == u["speaker"]:
            turns[-1]["text"] += " " + text
            turns[-1]["end"] = end
        else:
            turns.append({"speaker": u["speaker"], "start": start, "end": end, "text": text})
    return {
        "schema_version": SCHEMA_VERSION,
        "source_audio": source_audio,
        "service": "assemblyai",
        "model": response.get("speech_model"),
        "transcript_id": response.get("id"),
        "audio_duration": response.get("audio_duration"),
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "speakers": sorted({t["speaker"] for t in turns}),
        "turns": turns,
    }


def transcribe(audio_path: Path, key: str, speakers: int = 2, keep_remote: bool = False, poll_seconds: float = 3.0) -> dict:
    """Upload audio, request a diarized transcript, wait for it, and return the raw response."""
    headers = {"authorization": key}
    with httpx.Client(headers=headers, timeout=120) as client:
        upload = client.post(f"{API}/upload", content=audio_path.read_bytes())
        upload.raise_for_status()
        job = client.post(f"{API}/transcript", json={
            "audio_url": upload.json()["upload_url"],
            "speaker_labels": True,
            "speakers_expected": speakers,
        })
        job.raise_for_status()
        transcript_id = job.json()["id"]
        while True:
            response = client.get(f"{API}/transcript/{transcript_id}").json()
            if response["status"] == "completed":
                break
            if response["status"] == "error":
                sys.exit(f"Transcription failed: {response.get('error')}")
            time.sleep(poll_seconds)
        if not keep_remote:
            client.delete(f"{API}/transcript/{transcript_id}")  # removes transcript and uploaded audio
    return response


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("audio", type=Path, help="prerecorded audio file (m4a, mp3, wav, ...)")
    parser.add_argument("-o", "--output", type=Path, help="output JSON (default: next to the audio, .json)")
    parser.add_argument("--speakers", type=int, default=2, help="expected number of speakers (default 2)")
    parser.add_argument("--keep-remote", action="store_true", help="don't delete the transcript from AssemblyAI afterwards")
    args = parser.parse_args()

    if not args.audio.is_file():
        sys.exit(f"No such file: {args.audio}")
    output = args.output or args.audio.with_suffix(".json")
    response = transcribe(args.audio, load_api_key(), args.speakers, args.keep_remote)
    transcript = to_transcript(response, args.audio.name)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(transcript, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(transcript['turns'])} turns, speakers {transcript['speakers']} → {output}")


if __name__ == "__main__":
    main()
