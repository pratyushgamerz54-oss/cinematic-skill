#!/usr/bin/env python3
"""Estimated voice timing (no recording yet): each line gets a length in proportion to its spoken characters,
at Viraj's natural pace (about 11.4 Hindi characters a second including gaps), gaps 0.45 s (0.6 s at take ends).
  python3 tools/est_timing.py <project> <target seconds>      -> <project>/audio/timing.json + timing_sheet.md
The user lays their own audio on the silent render: timing_sheet.md says where each line starts."""
import json, sys, pathlib
proj, target = pathlib.Path(sys.argv[1]), float(sys.argv[2])
sc = json.loads((proj / "script.json").read_text())
lines = [(t["take"], l, k == len(t["lines"]) - 1) for t in sc["takes"] for k, l in enumerate(t["lines"])]
lead, tail = 0.9, 3.0
gaps = [(0.6 if end else 0.45) for _, _, end in lines]; gaps[-1] = 0
chars = [len(l["spoken"]) for _, l, _ in lines]
k = (target - lead - tail - sum(gaps)) / sum(chars)
t, segs, rows = lead, [], []
for (take, l, _), c, g in zip(lines, chars, gaps):
    d = c * k
    segs.append({"id": l["id"], "scene": take, "caption": l["text"], "vo": l["spoken"], "start": round(t, 3), "end": round(t + d, 3), "duration": round(d, 3)})
    rows.append(f"| {l['id']} | {take} | {int(t // 60)}:{t % 60:05.2f} | {d:.1f}s | {l['text']} |")
    t += d + g
total = round(t + tail, 3)
(proj / "audio").mkdir(exist_ok=True)
(proj / "audio" / "timing.json").write_text(json.dumps({"total_duration": total, "lead_in": lead, "tail_out": tail, "tempo": 1.0,
    "estimated": True, "segments": segs}, ensure_ascii=False, indent=1))
(proj / "timing_sheet.md").write_text(f"# {sc['title']}: टाइमिंग शीट (बिना आवाज़ वाला रेंडर)\n\n"
    f"कुल {int(total // 60)}:{total % 60:04.1f} · हर लाइन यहाँ से शुरू होती है (अनुमान: Viraj की नैचुरल रफ़्तार, {1 / k:.1f} अक्षर/सेकंड)।\n\n"
    "| # | टेक | शुरू | लंबाई | लाइन |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
print(proj, total, f"{1 / k:.2f} chars/s")
