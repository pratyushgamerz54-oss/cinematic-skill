#!/usr/bin/env python3
"""Check a voice-over before polishing it (user, 2 Dec 2026: if it sounds like a loudspeaker or shouting,
fix it so it is pleasant to hear).

usage: python3 tools/voice_check.py in.(mp3|wav|m4a) [--json out.json]

Reports, per file and per 30 s window where something is off:
  clipping   share of samples at full scale (distortion from a mic driven too hard)
  harsh      energy 2-5 kHz vs body 150-500 Hz (shouty / tinny / "loudspeaker" when high)
  honk       energy 0.8-1.6 kHz vs body (boxy, megaphone-like nasal tone when high)
  boom       energy 60-150 Hz vs body (too close to the mic, muddy)
  noise      level of the quietest 10 % of 50 ms frames (background noise floor, dBFS)
  crest      peak-to-RMS (very low = squashed / shouted throughout)
and a suggestion: which tools/storyteller_voice.sh flags to use (--tame, --deep, --bright).
Thresholds are rough starting points; always listen (earshot) before and after.
"""
import json, subprocess, sys
import numpy as np

SR = 16000


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def bands(x):
    n = 2048
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[:: n // 2]
    spec = (np.abs(np.fft.rfft(frames * np.hanning(n), axis=1)) ** 2).mean(axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)
    e = lambda a, b: spec[(f >= a) & (f < b)].sum() + 1e-12
    body = e(150, 500)
    return {"harsh": 10 * np.log10(e(2000, 5000) / body), "honk": 10 * np.log10(e(800, 1600) / body),
            "boom": 10 * np.log10(e(60, 150) / body)}


def stats(x):
    peak = float(np.max(np.abs(x)) + 1e-12)
    rms = float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    fl = int(0.05 * SR)
    fr = x[: len(x) // fl * fl].reshape(-1, fl) if len(x) >= fl else x.reshape(1, -1)
    lev = np.sqrt((fr ** 2).mean(axis=1)) + 1e-12
    noise = 20 * np.log10(np.percentile(lev, 10))
    d = {"clipping_pct": round(100 * float(np.mean(np.abs(x) > 0.985)), 3),
         "crest_db": round(20 * np.log10(peak / rms), 1), "noise_dbfs": round(float(noise), 1)}
    d.update({k: round(float(v), 1) for k, v in bands(x).items()})
    return d


def verdict(d):
    issues, flags = [], []
    if d["clipping_pct"] > 0.05:
        issues.append("clipping (distorted peaks)"); flags.append("--tame")
    if d["harsh"] > -6:
        issues.append("harsh / shouty 2-5 kHz"); flags.append("--tame")
    if d["honk"] > -2:
        issues.append("boxy / megaphone 1 kHz"); flags.append("--tame")
    if d["crest_db"] < 11:
        issues.append("squashed / shouted throughout"); flags.append("--tame")
    if d["boom"] > 3:
        issues.append("boomy / too close"); flags.append("--bright")
    if d["harsh"] < -18:
        issues.append("dull / dark"); flags.append("--bright")
    if d["noise_dbfs"] > -50:
        issues.append("background noise (isolation + denoise)")
    return issues, sorted(set(flags))


def main():
    path = sys.argv[1]
    x = load(path)
    total = stats(x)
    issues, flags = verdict(total)
    win = 30 * SR
    windows = []
    for i in range(0, len(x), win):
        w = x[i: i + win]
        if len(w) < SR * 3:
            continue
        s = stats(w)
        wi, wf = verdict(s)
        if wi:
            windows.append({"from_s": i // SR, "to_s": (i + len(w)) // SR, "issues": wi, **s})
    out = {"file": path, "seconds": round(len(x) / SR, 1), **total, "issues": issues,
           "suggested_flags": flags, "windows": windows}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if "--json" in sys.argv:
        json.dump(out, open(sys.argv[sys.argv.index("--json") + 1], "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
