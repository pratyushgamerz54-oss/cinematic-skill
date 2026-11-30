"""पाँच पल, जिन्होंने दुनिया बदल दी (World-Changing Turning Points). About 4:15, Hindi narration.

A YouTube intro on its own HyperFrames graphic (welcome, curiosity questions, title, go), a cold open in the 1983
Soviet bunker, back to 1914, then five sections forward in time: Sarajevo 1914, penicillin 1928, B-59 1962,
Petrov 1983, Berlin 1989, and the verdict. One wall left to right with a timeline on top; under each section a
row of screens the camera flies into for full-frame 3D cutaways (real-terrain 3D maps of Sarajevo, the
Caribbean and Berlin; the petri dish, B-59 and bunker models; globes; HyperFrames hero graphics).
Palette (user: less red): archive gold, sea blue, radar teal; red only on the one "ना" and the shots of 1914.
Times come from audio/timing.json (estimated until the user's own voice arrives: tools/est_timing.py).
"""
import math

from engine import (HILITE, Atmos, BigText, Card, Clip, Counter, DotField, Film, PaperDoc, PenMark, Print, Stamp,
                    StringLine, Timeline)

SY = 7200
TEAL = (63, 224, 204)
GOLD = (232, 194, 122)
SEA = (111, 182, 216)
CREAM = (240, 236, 228)
DARK = (14, 14, 14)
INK = (30, 30, 30)
PAPER = (232, 228, 216)
RED = (214, 64, 48)

XS = [0, 16000, 50000, 96000, 136000, 182000, 216000, 256000]


def build_film(doc):
    L, E, W0 = doc.L, doc.E, doc.W

    def has(i):
        return i in doc.seg

    def W(i, word, nth=0, frac=0.5):
        try:
            return W0(i, word, nth)
        except Exception:
            print("word not found:", i, word)
            return L(i) + (E(i) - L(i)) * frac

    def nxt(i):
        later = [j for j in doc.seg if j > i]
        return L(min(later)) if later else doc.duration

    film = Film(doc.duration, fps=30, look="wall")
    shot, cue = film.shot, film.cue
    film.add(Atmos(film))

    def ok_clip(cid):
        return (doc.prep / "clips" / cid / "meta.json").exists()

    def photo(key, x, y, w, rot=0.0, t_in=0.0, label=None, label_t=None, **kw):
        if key in doc.meta:
            return film.add(Print(key, x, y, w, rot=rot, t_in=t_in, label=label, label_t=label_t, label_rgb=(70, 54, 30), **kw))
        print("photo missing:", key)
        return None

    def card(x, y, w, h, t, title, lines=(), dark=True, accent=GOLD, ts=230, bs=150, **kw):
        return film.add(Card(x, y, w, h, t, title=title, lines=list(lines), rgb=(26, 24, 22) if dark else PAPER,
                             text_rgb=CREAM if dark else INK, accent=accent, title_size=ts, body_size=bs, **kw))

    def bar(text, x, y, size, t, t_out=None, z=60):
        return film.add(BigText(text, x, y, size, t, t_out=t_out, bar=HILITE, bar_h=0.92, rgb=DARK, shadow=False, z=z))

    def tag(text, x, y, size, t, t_out=None, rgb=TEAL, z=62):
        return film.add(BigText(text, x, y, size, t, t_out=t_out, font="label", rgb=DARK, bar=rgb, bar_h=0.92,
                                shadow=False, grunge=False, z=z))

    def screen(cid, x, t0, t1, start=0.0, rate=1.0):
        if not ok_clip(cid):
            print("clip missing:", cid); return None
        return film.add(Clip(doc.clip(cid), x, SY, 3840, t_in=t0, t_out=t1, start=start, rate=rate, frame=False, z=40))

    def into(x, t0, t1, z0=1.0, z1=1.035):
        shot(t0, x, SY, z0, 0.0, radius=9000, strength=0.0)
        shot(t1, x, SY, z1, 0.0, radius=9000, strength=0.0)

    def fit(cid, span):
        """start so that a clip of its own length ends with the span (or 0 when the span is longer)."""
        return max(0.0, doc.clip(cid)["seconds"] - span) if ok_clip(cid) else 0.0

    def cut(cid, x, i0, i1=None, start=None, z1=1.04, label=None, t0=None, t1=None, lab_rgb=GOLD):
        """A full-frame cutaway on screen x from line i0 (or t0) to the next line after i1 (or t1)."""
        i1 = i1 or i0
        a = (L(i0) - 0.15) if t0 is None else t0
        b = (nxt(i1) + 0.05) if t1 is None else t1
        st = fit(cid, b - a) if start is None else start
        if screen(cid, x, a, b + 0.6, start=st) is None:
            return False
        into(x, a + 0.1, b - 0.5, 1.0, z1)
        if label:
            tag(label, x - 1920 + 140 + len(label) * 40, SY + 1080 - 170, 120, a + 0.3, t_out=b, rgb=lab_rgb)
        return True

    def look(t, x, y, z, rot=0.0, **kw):
        shot(t, x, y, z, rot, **kw)

    X = XS

    # ---------------------------------------------------------------- the timeline along the top
    years = [("1914", "साराजेवो", X[2], L(10) + 0.3), ("1928", "पेनिसिलिन", X[3], L(17) + 0.3),
             ("1962", "B-59", X[4], L(22) + 0.3), ("1983", "झूठा अलार्म", X[5], L(29) + 0.3),
             ("1989", "दीवार", X[6], L(33) + 0.3)]
    TX0, TX1 = X[2] - 9000, X[7] + 6000
    film.add(Timeline((TX0 + TX1) / 2, -6200, TX1 - TX0, [(d, c, t) for d, c, _, t in years], t_in=L(10) - 0.2,
                      pos=[(x - TX0) / (TX1 - TX0) for *_, x, _ in years], size=300, dur=1.2, rgb=CREAM, accent=GOLD))

    # ============================================================ YOUTUBE INTRO (1-5)
    x = X[0]
    screen("hf_welcome", x, 0.0, L(2) + 0.1)
    into(x, 0.0, L(2) - 0.05, 1.0, 1.03)
    for i, st in [(2, 0.0), (3, 9.0), (4, 15.0)]:
        screen("hf_topic", x, L(i) - 0.1, nxt(i) + 0.05, start=st)
        into(x, L(i) - 0.05, nxt(i) - 0.5, 1.0, 1.03)
    cue("heartbeat", W(2, "गंदी"), 0.6); cue("heartbeat", W(3, "ना"), 0.7); cue("boom", W(4, "पाँच") - 0.1, 0.6)
    t_go = nxt(5) + 0.3
    screen("hf_go", x, L(5) - 0.1, t_go + 0.2, start=max(0.0, 4.0 - (t_go - L(5))))
    into(x, L(5), t_go, 1.0, 1.05)
    cue("whoosh", t_go - 1.0, 0.5)

    # ============================================================ COLD OPEN: THE BUNKER, 1983 (6-9)
    x = X[1]
    cut("g_moscow", x, 6, t0=t_go - 0.1)
    bar("26.09.1983 · आधी रात", x, SY - 760, 230, L(6) + 0.2, t_out=nxt(6))
    cut("bk_A", x + 3900, 7, start=0.0)
    cue("alarm", W(7, "स्टार्ट"), 0.6) if hasattr(film, "cue") else None
    cut("g_oko", x + 7800, 8, start=0.0, label="सैटेलाइट की चेतावनी (प्रतीकात्मक)")
    tag("फ़ैसले के लिए: कुछ मिनट", x + 7800, SY - 800, 200, W(8, "बस") - 0.2, t_out=nxt(8), rgb=TEAL)
    cue("heartbeat", W(8, "मिनट"), 0.7)
    film.add(Counter(X[2] - 7000, 0, 1500, 1914, L(9) + 0.2, dur=2.0, caption="69 साल पीछे", rgb=GOLD, start=1983))
    film.add(BigText("दुनिया पहले भी, ऐसे मोड़ पर...", X[2] - 7000, 1500, 260, W(9, "दुनिया") - 0.1, font="label", rgb=CREAM, shadow=False, grunge=False))
    look(L(9) + 0.05, X[2] - 7000, 300, 0.45, 0.0)
    cue("riser", W(9, "पहले"), 0.5, dur=1.8)

    # ============================================================ 1914: A WRONG TURN (10-16)
    x = X[2]
    photo("P01", x - 300, -500, 3600, rot=-1.0, t_in=L(10) - 0.3, label="साराजेवो · 28 जून 1914", label_t=W(10, "साराजेवो"))
    photo("P02", x + 4200, -200, 2500, rot=1.6, t_in=W(10, "फ़्रांज़") - 0.4, label="आर्चड्यूक फ़्रांज़ फ़र्डिनेंड", label_t=W(10, "फ़्रांज़"))
    bar("28.06.1914", x - 300, -2700, 260, L(10) + 0.3)
    look(L(10) + 0.05, x - 300, -400, 0.5, -0.2)
    look(W(10, "राजकुमार") - 0.2, x + 2000, -300, 0.42, 0.0)
    cut("sj_B", x, 11, label="पहला हमला: नाकाम")
    cue("boom", W(11, "बम") + 0.4, 0.5)
    cut("sj_D", x + 3900, 12)
    tag("ड्राइवर को ख़बर नहीं", x + 3900, SY - 800, 220, W(12, "ड्राइवर") - 0.1, t_out=nxt(12), rgb=GOLD)
    t13 = W(13, "गैवरिलो") - 0.3
    cut("sj_E", x + 7800, 13, t1=t13 + 0.4, start=0.0)
    photo("P04", x + 10000, -400, 2300, rot=1.2, t_in=t13 - 0.4, label="गैवरिलो प्रिंसिप · 19 साल", label_t=W(13, "प्रिंसिप"))
    photo("P06", x + 13400, -200, 2400, rot=-1.5, t_in=t13 + 0.6, label="वो कोना · लैटिन ब्रिज", label_t=t13 + 1.0)
    look(t13 + 0.2, x + 11600, -300, 0.42, 0.0)
    cue("heartbeat", W(13, "सामने"), 0.8)
    photo("P05", x + 18200, -300, 3400, rot=0.8, t_in=L(14) - 0.3, label="वही कार · आज वियना के संग्रहालय में", label_t=W(14, "राजकुमार"))
    for k, (dx, w_) in enumerate([(-500, "दो"), (500, "गोलियाँ")]):
        film.add(Stamp("●", x + 18900 + dx, -900 + k * 300, size=260, rot=0, t_in=W(14, w_) - 0.05, rgb=RED))
    film.add(Stamp("28.06.1914", x + 18200, 1600, size=360, rot=-6, t_in=W(14, "मौत") - 0.1, rgb=GOLD))
    look(L(14) + 0.05, x + 18200, 0, 0.46, 0.0)
    cue("boom", W(14, "दो") + 0.1, 0.6); cue("boom", W(14, "गोलियाँ") + 0.2, 0.6)
    film.add(BigText("पहला विश्व युद्ध", x + 24600, -1500, 480, L(15) + 0.1, rgb=CREAM, z=60))
    film.add(BigText("28 जुलाई 1914 → 1918", x + 24600, -700, 220, W(15, "महीने") - 0.1, font="label", rgb=GOLD, shadow=False, grunge=False))
    pts = [(x + 22400 + (k % 30) * 150, 200 + (k // 30) * 150) for k in range(300)]
    film.add(DotField(pts, W(15, "जिसमें"), W(15, "गए") + 0.3, rgb=(180, 170, 150), r=28))
    film.add(BigText("≈ 2 करोड़ मौतें", x + 24600, 2500, 360, W(15, "करोड़") - 0.2, rgb=GOLD, z=62))
    tag("अनुमान अलग-अलग", x + 24600, 3050, 130, W(15, "करोड़") + 0.4, rgb=(150, 140, 120))
    look(L(15) + 0.05, x + 24600, 400, 0.38, 0.0)
    cut("ds_A", x + 32000, 16, label="अगला मोड़ · एक प्लेट?")
    cue("riser", W(16, "अगला"), 0.5, dur=1.6); cue("heartbeat", W(16, "प्लेट"), 0.7)

    # ============================================================ 1928: AN OPEN PLATE (17-21)
    x = X[3]
    t17 = W(17, "वैज्ञानिक") - 0.2
    cut("g_london", x, 17, t1=t17 + 0.4, start=0.0)
    bar("सितंबर 1928 · लंदन", x, SY - 760, 230, L(17) + 0.2, t_out=t17)
    photo("P07", x + 4000, -400, 3000, rot=-1.0, t_in=t17 - 0.4, label="अलेक्ज़ेंडर फ़्लेमिंग · सेंट मैरीज़ अस्पताल", label_t=W(17, "फ़्लेमिंग"))
    look(t17 + 0.2, x + 4000, -300, 0.5, -0.2)
    cut("ds_B", x + 8000, 18, label="प्रतीकात्मक 3D मॉडल", lab_rgb=TEAL)
    cut("ds_C", x + 11900, 19)
    film.add(BigText("PENICILLIN", x + 11900, SY - 650, 340, W(19, "पेनिसिलिन") - 0.2, t_out=nxt(19), rgb=TEAL, z=70))
    photo("P08", x + 17400, -600, 2800, rot=-1.2, t_in=L(20) - 0.3, label="पेनिसिलिन का उत्पादन · 1943", label_t=W(20, "अनुमान"))
    photo("P09", x + 21200, -200, 2400, rot=1.5, t_in=W(20, "अनुमान") - 0.3)
    card(x + 17000, 2300, 3600, 1200, W(20, "खरोंच") - 0.3, "तब: एक खरोंच भी जानलेवा", [], ts=200, accent=(150, 140, 120))
    film.add(BigText("करोड़ों जानें", x + 21400, 2500, 380, W(20, "करोड़ों") - 0.2, rgb=GOLD, z=62))
    tag("अनुमान", x + 21400, 3050, 130, W(20, "करोड़ों") + 0.3, rgb=(150, 140, 120))
    look(L(20) + 0.05, x + 17400, 0, 0.45, -0.1)
    look(W(20, "अनुमान") - 0.2, x + 19400, 600, 0.4, 0.0)
    film.add(BigText("नया ख़तरा", x + 27400, -600, 600, L(21) + 0.1, font="label", rgb=CREAM, shadow=False, grunge=False))
    film.add(BigText("परमाणु बम", x + 27400, 700, 900, W(21, "परमाणु") - 0.1, rgb=GOLD, z=60))
    look(L(21) + 0.05, x + 27400, 100, 0.42, 0.0, radius=3000, strength=0.75)
    cue("riser", W(21, "नया"), 0.5, dur=1.6); cue("boom", W(21, "परमाणु") + 0.1, 0.5)

    # ============================================================ 1962: THE THIRD KEY (22-28)
    x = X[4]
    photo("P10", x - 400, -500, 3200, rot=-1.0, t_in=L(22) - 0.3, label="U-2 की तस्वीर · सैन क्रिस्टोबल, क्यूबा", label_t=W(22, "क्यूबा"))
    film.add(Stamp("MRBM", x - 400, 900, size=380, rot=-7, t_in=W(22, "मिसाइलें") - 0.1, rgb=GOLD))
    look(L(22) + 0.05, x - 400, -300, 0.5, -0.2)
    cut("cb_B", x + 4000, 22, t0=W(22, "अमेरिका") - 0.4, start=0.0, label="घेरा · 500 नॉटिकल मील")
    cut("sb_A", x + 7900, 23)
    bar("27.10.1962 · B-59", x + 7900, SY - 760, 230, L(23) + 0.2, t_out=nxt(23))
    cut("sb_B", x + 11800, 24)
    tag("सिग्नल बम (अभ्यास वाले)", x + 11800, SY - 800, 200, W(24, "सिग्नल") - 0.1, t_out=nxt(24), rgb=SEA)
    cue("boom", W(24, "बम") + 0.5, 0.5); cue("boom", W(24, "जंग"), 0.5)
    cut("sb_C", x + 15700, 25)
    tag("गवाह: वादिम ओर्लोव (B-59, बाद का बयान)", x + 15700, SY - 800, 170, W(25, "गवाहों") - 0.2, t_out=nxt(25), rgb=GOLD)
    cut("sb_D", x + 19600, 26)
    cue("heartbeat", W(26, "हाँ", 1), 0.7); cue("boom", W(26, "ना"), 0.7)
    photo("P13", x + 24600, -500, 3400, rot=-0.8, t_in=L(27) - 0.3, label="सतह पर B-59 · अक्टूबर 1962 (US Navy)", label_t=W(27, "सतह"))
    photo("P14", x + 29000, -300, 2000, rot=1.6, t_in=L(27) - 0.1, label="वसीली आर्खिपोव", label_t=W(27, "आर्खिपोव"))
    look(L(27) + 0.05, x + 29000, -200, 0.55, 0.3)
    look(W(27, "पनडुब्बी") - 0.2, x + 25800, -300, 0.42, 0.0)
    film.add(Counter(x + 35000, 0, 1500, 1983, L(28) + 0.2, dur=1.6, caption="इक्कीस साल बाद", rgb=TEAL, start=1962))
    film.add(BigText("एक अकेला आदमी", x + 35000, 1600, 300, W(28, "अकेले") - 0.1, font="label", rgb=CREAM, shadow=False, grunge=False))
    look(L(28) + 0.05, x + 35000, 400, 0.45, 0.0)
    cue("riser", W(28, "फ़ैसला"), 0.5, dur=1.6); cue("heartbeat", W(28, "अकेले"), 0.7)

    # ============================================================ 1983: SUNLIGHT ON CLOUDS (29-32)
    x = X[5]
    t29 = W(29, "ड्यूटी") - 0.3
    cut("bk_B", x, 29, t1=t29 + 0.4, start=0.0)
    photo("P15", x + 4200, -400, 2400, rot=-1.4, t_in=t29 - 0.4, label="स्तानिस्लाव पेत्रोव (2016)", label_t=W(29, "पेत्रोव"))
    bar("लेफ़्टिनेंट कर्नल", x + 4200, 1700, 200, W(29, "पेत्रोव") + 0.2)
    look(t29 + 0.2, x + 4200, -200, 0.55, -0.2)
    pts5 = [(x + 9200 + k * 500, -300) for k in range(5)]
    film.add(DotField(pts5, W(30, "पाँच") - 0.3, W(30, "क्यों") + 0.2, rgb=(255, 140, 80), r=110))
    many = [(x + 12400 + (k % 30) * 140, -1800 + (k // 30) * 140) for k in range(420)]
    film.add(DotField(many, W(30, "सैकड़ों") - 0.6, W(30, "होता") + 0.4, rgb=(180, 190, 200), r=26))
    film.add(BigText("5?", x + 10200, 1100, 700, W(30, "क्यों") - 0.2, rgb=GOLD, z=60))
    film.add(BigText("सैकड़ों", x + 14400, 1100, 520, W(30, "सैकड़ों") - 0.1, rgb=CREAM, z=60))
    look(L(30) + 0.05, x + 10200, 0, 0.45, 0.0)
    look(W(30, "असली") - 0.2, x + 12400, 0, 0.36, 0.0)
    cut("bk_C", x + 20000, 31)
    film.add(Stamp("झूठा अलार्म", x + 20000, SY - 700, size=360, rot=-6, t_in=W(31, "ग़लती") - 0.1, rgb=TEAL))
    t32 = W(32, "आख़िरी") - 0.3
    cut("g_oko", x + 23900, 32, t1=t32 + 0.4, start=3.0, label="बादलों पर धूप · सैटेलाइट की ग़लती", lab_rgb=TEAL)
    film.add(PaperDoc(x + 29400, 0, 2600, 1900, rot=-3, t_in=t32 - 0.2, rows=6, sentence_row=2, sentence_size=110,
                      header=(("— 9. 11. 1989 —", 110, "mono"),), sentence="एक पर्ची..."))
    look(t32 + 0.2, x + 29400, 0, 0.5, 0.0, radius=3000, strength=0.7)
    cue("riser", W(32, "आख़िरी"), 0.5, dur=1.6); cue("heartbeat", W(32, "अजीब"), 0.7)

    # ============================================================ 1989: A NOTE (33-36)
    x = X[6]
    cut("bl_A", x, 33)
    bar("09.11.1989 · बर्लिन", x, SY - 760, 230, L(33) + 0.2, t_out=nxt(33))
    photo("P16", x + 4400, -500, 3200, rot=-1.0, t_in=L(34) - 0.3, label="गुंटर शाबोव्स्की · प्रेस कॉन्फ़्रेंस", label_t=W(34, "शाबोव्स्की"))
    photo("P17", x + 8600, -200, 2200, rot=2.0, t_in=W(34, "पर्ची") - 0.4, label="असली पर्ची (हाथ से लिखे नोट)", label_t=W(34, "पर्ची"))
    look(L(34) + 0.05, x + 4400, -300, 0.5, -0.2)
    look(W(34, "पर्ची") - 0.2, x + 6800, -200, 0.42, 0.0)
    screen("hf_sofort", x + 12600, L(35) - 0.1, nxt(35) + 0.05, start=max(0.0, 0.9 - (W(35, "तुरंत") - L(35))))
    shot(L(35) - 0.3, x + 12600, 3800, 0.45, 0.0, strength=0.2)
    into(x + 12600, L(35) + 0.05, nxt(35) - 0.5, 1.0, 1.04)
    film.add(BigText("असल योजना: अगला दिन", x + 12600, SY - 650, 260, W(35, "जबकि") - 0.1, t_out=nxt(35), font="label", rgb=DARK, bar=GOLD, bar_h=0.92, shadow=False, grunge=False, z=70))
    cue("heartbeat", W(35, "तुरंत"), 0.8)
    tA, tB = W(36, "उसी") - 0.2, W(36, "जर्मनी") - 0.4
    cut("bl_B", x + 16500, 36, t1=tA + 0.4, start=0.0)
    if not cut("ft_border", x + 20400, 36, t0=tA, t1=tB + 0.4, start=20.0, label="सीमा खुली · नवंबर 1989 (असली फ़ुटेज)"):
        cut("bl_C", x + 20400, 36, t0=tA, t1=tB + 0.4, start=0.0)
    photo("P18", x + 25000, -400, 2800, rot=-1.2, t_in=tB - 0.3, label="ब्रांडेनबर्ग गेट पर दीवार · 9 नवंबर 1989", label_t=tB + 0.2)
    bar("3 अक्टूबर 1990 · जर्मनी एक", x + 25000, 2000, 220, W(36, "एक") - 0.1)
    look(tB + 0.1, x + 25000, 0, 0.45, 0.0)

    # ============================================================ VERDICT (37-38)
    x = X[7]
    words = ["मोड़", "प्लेट", "ना", "भरोसा", "पर्ची"]
    keys = [("P06", "1914"), ("P07", "1928"), ("P13", "1962"), ("P15", "1983"), ("P17", "1989")]
    for k, ((pk, yr), wd) in enumerate(zip(keys, words)):
        cx = x - 8000 + k * 4000
        t = W(37, wd) - 0.2
        if pk in doc.meta:
            photo(pk, cx, -700, 3000, rot=(-1) ** k * 1.2, t_in=t, label=yr, label_t=t + 0.2)
        else:
            card(cx, -700, 3000, 2200, t, yr, [], ts=420)
        film.add(BigText(["एक मोड़", "एक प्लेट", "एक 'ना'", "एक भरोसा", "एक पर्ची"][k], cx, 1400, 260, t + 0.1, font="label", rgb=GOLD, shadow=False, grunge=False))
    look(L(37) + 0.05, x, 0, 0.27, 0.0)
    t37 = W(37, "कभी") - 0.2
    cut("g_verdict", x + 12000, 37, t0=t37, start=0.0)
    film.add(BigText("एक छोटा सा पल", x + 12000, SY - 650, 320, W(37, "छोटा") - 0.2, t_out=nxt(37), rgb=GOLD, z=70))
    screen("hf_qend", x + 16000, L(38) - 0.1, doc.duration + 1, start=0.0)
    into(x + 16000, L(38) + 0.05, doc.duration, 1.0, 1.05)
    cue("heartbeat", W(38, "पल"), 0.7); cue("heartbeat", W(38, "इंतज़ार"), 0.8); cue("boom", W(38, "आप") - 0.1, 0.5)

    # ------------------------------------------------ moods
    def mood(i, name, d=0.0, fade=1.2):
        if has(i):
            film.mood(L(i) + d, name, fade)
    film.mood(0.0, "archive", 0.1)
    for args in [(5, "radar", 0.0, 0.6), (7, "tension", -0.2), (8, "radar", -0.2), (9, "archive", -0.2),
                 (11, "tension", -0.2), (12, "evidence", -0.2), (13, "tension", -0.2), (14, "grief", -0.2),
                 (15, "grief", -0.2), (16, "archive", -0.2), (17, "archive", -0.2), (18, "evidence", -0.2),
                 (20, "verdict", -0.2), (21, "tension", -0.2), (22, "intel", -0.3), (23, "tension", -0.2),
                 (26, "tension", -0.2), (27, "verdict", -0.2), (28, "radar", -0.2), (29, "radar", -0.2),
                 (30, "evidence", -0.2), (31, "tension", -0.2), (32, "radar", -0.2), (33, "intel", -0.3),
                 (34, "evidence", -0.2), (36, "verdict", -0.2), (37, "verdict", -0.2), (38, "radar", -0.2)]:
        mood(*args)

    tidy_keys(film.cam_keys)
    tidy_keys(film.focus_keys)

    # ------------------------------------------------ word chips
    SLOT = {"tl": (-0.25, -0.31), "tr": (0.25, -0.31)}

    def chip(i, word, text, slot="tl", hot=False):
        if not has(i):
            return
        t = W(i, word) - 0.1
        x_, y_, z, _ = film.camera(t + 0.5)
        fx, fy = SLOT[slot]
        film.add(BigText(text, x_ + fx * 3840 / z, y_ + fy * 2160 / z, 150 / z, t, t_out=min(E(i) + 0.5, nxt(i) + 0.2),
                         font="label", rgb=DARK, bar=GOLD if hot else HILITE, bar_h=0.92, shadow=False, grunge=False, z=78, sfx=False))

    for args in [
        (6, "बंकर", "सेरपुख़ोव-15 · चेतावनी केंद्र"),
        (7, "स्टार्ट", "СТАРТ = लॉन्च"),
        (10, "ऑस्ट्रिया", "ऑस्ट्रिया-हंगरी के युवराज"),
        (11, "बम", "बम पीछे वाली गाड़ी के नीचे फटा"),
        (12, "रास्ता", "घायलों से मिलने अस्पताल"),
        (17, "फ़्लेमिंग", "बैक्टीरिया पर रिसर्च"),
        (19, "पेनिसिलिन", "फफूँद: पेनिसिलियम"),
        (20, "दवा", "1940 के दशक में बड़े पैमाने पर"),
        (23, "संपर्क", "बैटरी कम · अंदर भीषण गर्मी"),
        (26, "तीन", "कप्तान · राजनीतिक अफ़सर · आर्खिपोव"),
        (31, "ग़लती", "नियम: ऊपर ख़बर दो"),
        (34, "पर्ची", "नए यात्रा नियम"),
        (36, "दौड़", "बोर्नहोल्मर स्ट्रासे पर पहले"),
    ]:
        chip(*args)
    film.fade_in, film.fade_out = 0.4, 1.5
    return film


def tidy_keys(keys, min_gap=0.6, hold_after=1.8, move=1.0):
    """Separate keys that land on the same moment, and hold each key until shortly before the next
    one so the camera rests on its hero instead of drifting through the whole line."""
    keys.sort(key=lambda k: k[0])
    for i in range(len(keys) - 2, -1, -1):
        if keys[i + 1][0] - keys[i][0] < min_gap:
            keys[i] = (keys[i + 1][0] - min_gap,) + tuple(keys[i][1:])
    keys.sort(key=lambda k: k[0])
    i = 1
    while i < len(keys) - 1:
        p, a, b = keys[i - 1], keys[i], keys[i + 1]
        if b[0] - a[0] < 1.0 and math.hypot(b[1] - p[1], b[2] - p[2]) < 400 and math.hypot(a[1] - p[1], a[2] - p[2]) > 1500:
            del keys[i + 1]
            continue
        i += 1
    extra = []
    for a, b in zip(keys, keys[1:]):
        if b[0] - a[0] > hold_after:
            k = list(a); k[0] = b[0] - move
            if len(k) == 5 and k[3] < 0.95:
                k[3] *= 1.035; k[1] += 60 / k[3]; k[2] -= 25 / k[3]; k[4] += 0.15
            extra.append(tuple(k))
    keys.extend(extra); keys.sort(key=lambda k: k[0])
