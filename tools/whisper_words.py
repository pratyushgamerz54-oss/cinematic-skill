#!/usr/bin/env python3
"""Local Whisper (faster-whisper): word timestamps for a voice-over.

Usage: python3 tools/whisper_words.py audio.(mp3|wav|m4a) out.json [--model small|medium|large-v3] [--lang hi]
Writes {"duration", "segments":[{start,end,text,words:[{start,end,word,prob}]}]} and prints a short summary.
Audio is decoded with ffmpeg (16 kHz mono float32) to avoid the PyAV `metadata_errors` error.
"""
import argparse, json, subprocess, numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--model", default="medium"); ap.add_argument("--lang", default="hi")
a = ap.parse_args()
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.audio, "-ac", "1", "-ar", "16000",
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
pcm = np.frombuffer(raw, np.float32)
m = WhisperModel(a.model, device="cpu", compute_type="int8")
segs, info = m.transcribe(pcm, language=a.lang, word_timestamps=True, vad_filter=True,
                          condition_on_previous_text=False)
out = {"duration": round(len(pcm) / 16000, 3), "language": info.language, "segments": []}
for s in segs:
    out["segments"].append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
        "words": [{"start": round(w.start, 3), "end": round(w.end, 3), "word": w.word.strip(),
                   "prob": round(w.probability, 3)} for w in (s.words or [])]})
json.dump(out, open(a.out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
n = sum(len(s["words"]) for s in out["segments"])
print(f"{a.out}: {out['duration']} s, {len(out['segments'])} segments, {n} words")
