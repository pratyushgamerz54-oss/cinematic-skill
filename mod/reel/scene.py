"""पाँच पल: the ~64-second vertical reel (1080x1920), in the fixed reel format.

THE REEL FORMAT (the same on every beat, so the reel reads as one consistent piece):
  top     a story-style progress bar (one segment per beat) and the series tag
  head    one hook headline per beat, same place and size: yellow bar; red only for the opening
          and closing questions to the viewer
  window  one 16:9 media window with the same frame on every beat (clip, photo, map or document),
          an exhibit tag on its top-left corner ("प्रमाण 01", "प्रतीकात्मक 3D मॉडल") and a
          source line under it
  bottom  the burned-in captions (bottom quarter, highlighter style)
The overlay is drawn with engine.Hud, so it never moves; only the media changes. Backgrounds follow the
beat's emotion with film.mood. The reel has its own script and its own recording (reel/script.json, REEL);
timing estimated until the user's voice arrives (tools/est_timing.py). Render: render.py --project mod/reel --size 1080x1920
"""
from engine import (HILITE, Atmos, BigText, Card, Clip, Counter, Film, Hud, Item, PenMark, Print, Stamp, draw_text,
                    ease_out_cubic, paint, ramp)
import skia

CREAM = (244, 240, 232)
DARK = (26, 22, 20)
RED = (200, 40, 30)
TEAL = (63, 224, 204)
GREY = (170, 164, 156)

# screen layout in 4K px from the frame centre (frame is 3840 x 6827 at 1080x1920)
WIN_W, WIN_CY = 3600, -300
WIN_H = WIN_W * 9 / 16
CAM_Y = -250                       # camera centre in world y; the window centre sits at CAM_Y + WIN_CY


class ProgressBar(Item):
    """Story-style segmented progress bar: past beats full, the current one filling, future ones faint."""
    z = 96

    def __init__(self, spans, y=-3230, w=3400, h=22, gap=36):
        super().__init__(-1)
        self.spans, self.y, self.w, self.h, self.gap = spans, y, w, h, gap

    def draw(self, c, res, t):
        n = len(self.spans); sw = (self.w - self.gap * (n - 1)) / n
        for k, (a, b) in enumerate(self.spans):
            x = -self.w / 2 + k * (sw + self.gap)
            c.drawRoundRect(skia.Rect.MakeXYWH(x, self.y, sw, self.h), 11, 11, paint(CREAM, 0.25))
            u = min(max((t - a) / max(b - a, 0.1), 0.0), 1.0)
            if u > 0:
                c.drawRoundRect(skia.Rect.MakeXYWH(x, self.y, sw * u, self.h), 11, 11, paint(TEAL if k < n - 1 else CREAM, 0.95))


class SeriesTag(Item):
    """Fixed series tag under the progress bar."""
    z = 96

    def __init__(self, text, y=-2960):
        super().__init__(-1)
        self.text, self.y = text, y

    def draw(self, c, res, t):
        c.drawRect(skia.Rect.MakeXYWH(-1700, self.y - 100, 34, 120), paint(TEAL))
        draw_text(c, res, self.text, -1630, self.y, 118, "label", CREAM, 0.92, 0.04, "left")


class Window(Item):
    """The media window frame: thin cream border with corner ticks, a soft shadow outside it."""
    z = 94

    def draw(self, c, res, t):
        r = skia.Rect.MakeXYWH(-WIN_W / 2, WIN_CY - WIN_H / 2, WIN_W, WIN_H)
        c.drawRect(r.makeOutset(26, 26), paint((0, 0, 0), 0.0, stroke=40))
        c.drawRect(r, paint(CREAM, 0.85, stroke=10))
        k = 150
        for (x, y, sx, sy) in [(r.left(), r.top(), 1, 1), (r.right(), r.top(), -1, 1), (r.left(), r.bottom(), 1, -1), (r.right(), r.bottom(), -1, -1)]:
            c.drawLine(x - sx * 30, y + sy * k, x - sx * 30, y - sy * 30, paint(RED, 0.95, stroke=16))
            c.drawLine(x - sx * 30, y - sy * 30, x + sx * k, y - sy * 30, paint(RED, 0.95, stroke=16))


class Source(Item):
    """Source line under the window; types on."""
    z = 96

    def __init__(self, text, t_in, t_out):
        super().__init__(t_in, t_out)
        self.text = text

    def draw(self, c, res, t):
        a = ramp(t, self.t_in, 0.3) * self.fade(t)
        if a <= 0:
            return
        n = len(self.text) * ease_out_cubic(ramp(t, self.t_in, 0.6))
        draw_text(c, res, self.text, -WIN_W / 2, WIN_CY + WIN_H / 2 + 170, 92, "labelm", GREY, a, 0.02, "left", reveal=n + 0.999)


def build_film(doc):
    L, E, W0 = doc.L, doc.E, doc.W

    def W(i, word, frac=0.5):
        try:
            return W0(i, word)
        except Exception:
            print("word not found:", i, word); return L(i) + (E(i) - L(i)) * frac
    film = Film(doc.duration, fps=30, look="wall")
    order = [s["id"] for s in doc.timing["segments"]]
    X = {i: k * 7000 for k, i in enumerate(order)}
    hud = lambda item: film.add(Hud(film, item))
    GOLD = (232, 194, 122)
    beats = [
        dict(lines=[1], head="एक ग़लती, दुनिया बदली?", q=True, tag="सवाल", src=None, mood="archive"),
        dict(lines=[2], head="1914: एक ग़लत मोड़", tag="प्रमाण 01 · 3D नक़्शा", src="साराजेवो, 28 जून 1914 · Wikimedia Commons (CC0) · ऊँचाई: AWS Terrain Tiles", mood="archive"),
        dict(lines=[3], head="1928: एक खुली प्लेट", tag="प्रतीकात्मक 3D मॉडल", src="फ़्लेमिंग की लैब, सेंट मैरीज़ अस्पताल, लंदन", mood="evidence"),
        dict(lines=[4], head="1962: पानी के नीचे", tag="प्रतीकात्मक 3D मॉडल", src="B-59 · स्रोत: National Security Archive", mood="tension"),
        dict(lines=[5], head="तीसरे ने कहा: ना", tag="प्रमाण 02", src="सतह पर B-59, अक्टूबर 1962 · US Navy (public domain)", mood="verdict"),
        dict(lines=[6], head="1983: पाँच मिसाइलें", tag="प्रमाण 03", src="बंकर: प्रतीकात्मक 3D मॉडल · फ़ोटो: स्तानिस्लाव पेत्रोव, 2016 (CC BY-SA 4.0)", mood="radar"),
        dict(lines=[7], head="मिसाइल नहीं, धूप", tag="प्रतीकात्मक 3D मॉडल", src="कारण: बादलों पर धूप · स्रोत: Britannica, RFE/RL", mood="radar"),
        dict(lines=[8], head="1989: एक पर्ची", tag="प्रमाण 04", src="शाबोव्स्की की असली पर्ची · Wikimedia Commons (CC BY-SA 3.0)", mood="evidence"),
        dict(lines=[9], head="उसी रात: दीवार खुली", tag="प्रमाण 05", src="ब्रांडेनबर्ग गेट, 9 नवंबर 1989 · Sue Ream (CC BY 3.0)", mood="verdict"),
        dict(lines=[10], head="आप क्या सोचते हैं?", q=True, tag="सवाल", src=None, mood="tension"),
    ]
    beats = [b for b in beats if b["lines"][0] in doc.seg]
    spans = []
    for k, b in enumerate(beats):
        a = 0.0 if k == 0 else L(b["lines"][0]) - 0.3
        z = doc.duration if k == len(beats) - 1 else L(beats[k + 1]["lines"][0]) - 0.3
        b["t0"], b["t1"] = a, z
        spans.append((a, z))
    hud(ProgressBar(spans))
    hud(SeriesTag("पाँच पल · एक जाँच"))
    hud(Window(-1))
    film.add(Atmos(film, strength=0.8))
    for b in beats:
        q = b.get("q")
        hud(BigText(b["head"], 0, -2350, 300 if len(b["head"]) < 22 else 260, b["t0"] + 0.05, t_out=b["t1"] - 0.55,
                    rgb=CREAM if q else DARK, bar=RED if q else HILITE, bar_h=0.92, shadow=False, hit=None, sfx=False))
        hud(BigText(b["tag"], -WIN_W / 2 + 40 + len(b["tag"]) * 22, WIN_CY - WIN_H / 2 - 60, 100, b["t0"] + 0.25, t_out=b["t1"] - 0.55,
                    font="label", rgb=CREAM, bar=RED, bar_h=0.92, shadow=False, grunge=False, hit=None, sfx=False))
        if b["src"]:
            hud(Source(b["src"], b["t0"] + 0.6, b["t1"] - 0.55))
        film.mood(b["t0"], b["mood"], 0.5)
        x = X[b["lines"][0]]
        film.shot(b["t0"] + (0.0 if b is beats[0] else 0.3), x, CAM_Y, 1.0, 0.0, radius=20000, strength=0.0)
        film.shot(b["t1"] - 0.05, x, CAM_Y, 1.0, 0.0, radius=20000, strength=0.0)
    MY = CAM_Y + WIN_CY
    B = {b["lines"][0]: b for b in beats}

    def ok(cid):
        return (doc.prep / "clips" / cid / "meta.json").exists()

    def clip(cid, i, t0, t1, start=0.0):
        if not ok(cid):
            print("clip missing:", cid); return False
        film.add(Clip(doc.clip(cid), X[i], MY, WIN_W, t_in=t0, t_out=t1, start=start, frame=False, z=40)); return True

    def still(key, i, t0, t1=None):
        if key not in doc.meta:
            print("photo missing:", key); return
        film.add(Print(key, X[i], MY, WIN_W, t_in=t0, t_out=t1, border=0.0, pin=False, aspect=16 / 9, sfx=False))

    clip("hf_rq", 1, 0.0, B[1]["t1"] + 0.3)
    film.cue("heartbeat", W(1, "पाँच"), 0.8)
    t2 = W(2, "मुड़ी") - 0.3
    still("P01", 2, B[2]["t0"], t2 + 0.3)
    clip("sj_E", 2, t2, B[2]["t1"] + 0.3, start=0.5)
    film.add(BigText("पहला विश्व युद्ध", X[2], MY + 800, 170, W(2, "विश्व") - 0.2, font="label", rgb=DARK, bar=GOLD, bar_h=0.92, shadow=False, grunge=False, sfx=False, z=60))
    clip("ds_C", 3, B[3]["t0"], B[3]["t1"] + 0.3, start=0.0)
    clip("sb_C", 4, B[4]["t0"], B[4]["t1"] + 0.3, start=0.0)
    still("P13", 5, B[5]["t0"])
    film.add(Stamp("ना", X[5] + 900, MY + 450, size=420, rot=-8, t_in=W(5, "ना") - 0.1, rgb=RED))
    clip("bk_B", 6, B[6]["t0"], W(6, "स्तानिस्लाव") - 0.2, start=0.5)
    still("P15", 6, W(6, "स्तानिस्लाव") - 0.4)
    film.add(Stamp("झूठा अलार्म", X[6] + 700, MY + 550, size=260, rot=-7, t_in=W(6, "झूठा") - 0.1, rgb=TEAL))
    if not clip("g_oko", 7, B[7]["t0"], B[7]["t1"] + 0.3, start=3.0):
        still("P15", 7, B[7]["t0"])
    still("P17", 8, B[8]["t0"])
    film.add(Stamp("तुरंत?", X[8] + 900, MY + 500, size=300, rot=-7, t_in=W(8, "तुरंत") - 0.1, rgb=GOLD))
    if not clip("ft_border", 9, B[9]["t0"], B[9]["t1"] + 0.3, start=20.0):
        still("P18", 9, B[9]["t0"])
    clip("hf_qend", 10, B[10]["t0"], doc.duration + 1, start=3.0)
    film.cue("boom", W(10, "आप") - 0.1, 0.5)
    film.fade_in, film.fade_out = 0.2, 1.0
    return film
