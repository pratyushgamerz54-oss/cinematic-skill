#!/usr/bin/env python3
"""Download 960px Commons thumbnails straight from upload.wikimedia.org (when the API answers 429), 25 s apart.
Fills file/source in photos.json; credit/licence come from the search results (CREDITS below)."""
import hashlib, json, pathlib, re, subprocess, sys, time, urllib.parse
P = pathlib.Path(__file__).resolve().parent.parent
CREDITS = {
 "P11": ("United States Department of Defense (JFK Library)", "Public domain"), "P12": ("Robert LeRoy Knudsen, White House (NARA 194218)", "Public domain"),
 "P13": ("U.S. Navy photographer (NARA)", "Public domain"), "P14": ("Image courtesy Olga Arkhipova", "CC BY-SA 4.0"),
 "P15": ("Queery-54", "CC BY-SA 4.0"), "P16": ("Thomas Lehmann, Bundesarchiv Bild 183-1989-1109-030", "CC BY-SA 3.0 de"),
 "P17": ("Günter Schabowski (scan: Haus der Geschichte)", "CC BY-SA 3.0"), "P18": ("Sue Ream", "CC BY 3.0"),
 "P19": ("National Archives", "Public domain"), "P20": ("Yann Forget (derivative)", "CC BY-SA 3.0"),
 "P21": ("Cecil Stoughton, White House (JFK Library)", "Public domain"), "P22": ("Horst Siegmann (IWM HU99516)", "Public domain"),
}
d = json.loads((P / "photos.json").read_text())
for ph in d["photos"]:
    if ph.get("file") and (P / "assets/photos" / ph["file"]).exists():
        continue
    name = ph["commons"][5:].replace(" ", "_"); h = hashlib.md5(name.encode()).hexdigest(); q = urllib.parse.quote(name)
    ext = ".png" if name.lower().endswith((".tif", ".tiff", ".gif")) else ""
    url = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}{ext}"
    out = f"{ph['id']}_{re.sub(r'[^A-Za-z0-9]+', '_', name.rsplit('.', 1)[0])[:48]}{'.png' if ext else '.jpg'}"
    for attempt in range(6):
        r = subprocess.run(["curl", "-s", "-w", "%{http_code}", "-A", "cinematic-film/1.0 (documentary research)", "-o", str(P / "assets/photos" / out), url], capture_output=True, text=True)
        if r.stdout == "200":
            break
        print(ph["id"], "HTTP", r.stdout, "retry", flush=True); time.sleep(60 * (attempt + 1))
    if r.stdout != "200":
        (P / "assets/photos" / out).unlink(missing_ok=True); continue
    cr, lic = CREDITS.get(ph["id"], ("", ""))
    ph.update(file=out, source="https://commons.wikimedia.org/wiki/" + q, credit=cr, license=lic, license_ok=True)
    (P / "photos.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print(ph["id"], "ok", out, flush=True); time.sleep(25)
