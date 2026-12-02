# HANDOFF — read this first in every new session

> **30 Nov 2026 — RULES CHANGED.** The user replaced every earlier standing order with
> [`MASTER_PROMPT.md`](MASTER_PROMPT.md) ("Purane niyam hatao, naye format pe shift ho jao, lekin apni skill mat
> bhulo"). `CLAUDE.md` now only points to it and lists the toolkit. In this file, the PLAYBOOK and §4 are still the
> technical how-to (commands, tools, environment); the creative rules in §0, §3 and "Pending" (fixed intro, one
> stop, 5:18, 50 lines, fixed reel format, globes, dark thriller look) **no longer apply** and are kept only as
> history. When the user resumes `mod/` or `area51/`, redo them under MASTER_PROMPT.md (ask the video type,
> then the three approvals).

**Hinglish summary for the user:** Is repo mein ek poora documentary system bana hai. Aap sirf ek topic
bhejenge, to Claude script, awaaz, photos, 3D, map, motion graphics, film, reel, captions aur thumbnails
sab banayega. Aapke saare order neeche aur `CLAUDE.md` mein likhe hain. Pehli film "पिछवाड़े के साँप"
(`saanp/`) taiyaar hai. Iska naya look (mood background, map, normal raftaar, naya reel format) code mein
hai aur test ho chuka hai, bas poora render baaki hai (neeche "Pending" dekhiye).

`CLAUDE.md` is the standing order (rules for every film). This file is the state of the work and the full
list of what the user asked for, in order, so nothing is lost between sessions.
Last updated: 26 Nov 2026. All work is on `main` (the user asked for it, so new sessions see everything); session branches start from it.

---

## NOW (1 Dec 2026): 26/11 film + reel at Stop 2

`films/2611/`: direction approved (with the user's corrections, §3 item 28). Script v1 sent for approval:
`voice-over/script_v1.md` (film, ~16,700 chars, ~25 min estimate, 10 recording files P00-P08 with P05a/P05b),
`voice-over/reel_script_v1.md` (~780 chars, ~60-68 s, one file REEL), `voice-over/humanizer_changes.md`,
`research/evidence.md` (38 claims). Next: on approval, wait for the user's recordings; no production before them.
Update: the user sent their own script (`voice-over/user_script_v1.pdf`, ~28-31 min est.); review with 7 fact fixes in
`voice-over/user_script_review.md`. Next: the user records it; the recording decides.
Then the user asked me to make exactly those 7 fact fixes and nothing else: `voice-over/2611_case_diary_P00-P08_v2.pdf`
(text: `user_script_v2.txt`, ~26,500 chars, ~35-39 min est.). This is the script the user records.

## Earlier (30 Nov 2026): where the work stood

**All recent work is on branch `ccr-961c9e25-hkgvpl`** (not yet on main). A new session first runs
`git fetch origin ccr-961c9e25-hkgvpl && git merge --no-edit FETCH_HEAD`.

**Current topic: पाँच पल, जिन्होंने दुनिया बदल दी (`mod/`, World-Changing Turning Points, ~4 min).** Scripts approved
(film 38 lines ~4:15, reel 10 lines ~64 s; `mod/tools/gen_script.py`). The user waits for the film to be rebuilt
under the new **"Visual orders"** in `CLAUDE.md` (18e below): a new 3D model per line, animated 2D maps instead of
globes, detailed high-poly 3D, Whisper word timing for sync, a fresh look, almost no text-only frames.
The user stopped all work on 30 Nov (18f). The user may record the voice themselves, or ask for a silent render
(`mod/tools/est_timing.py` + `timing_sheet.md`). The resume block to paste is in `NEW_SESSION.md`.

**Silent MP4 render in progress (30 Nov 2026, user: "tu sirf hamko mp4 file de"; the user adds the audio):**
done: ALL 3D clips (berlin too) and hf_graphics.mp4 (59 s), 22 photos, `mod/scene.py` + `mod/reel/scene.py` (probed,
fixed), estimated timing (`tools/est_timing.py` -> `audio/timing.json`, `timing_sheet.md`). To finish, run in order:
  cd mod   # (berlin and HyperFrames are already done)
  (filter clips.json to existing files as done before, or just make sure every file exists) python3 ../skills/cinematic-film/scripts/prep_clips.py --project .
  python3 ../skills/cinematic-film/scripts/render.py --project . --size 1920x1080 --out out/film_silent.mp4 ; true
  python3 ../skills/cinematic-film/scripts/render.py --project reel --size 1080x1920 --out out/reel_silent.mp4 ; true
then send mod/out/film_silent.mp4, mod/reel/out/reel_silent.mp4, timing_sheet.md (film) and reel/timing_sheet.md.
Footage (1989 border, Wikimedia 429) is optional: the scene falls back to the Berlin 3D map and the 9 Nov 1989 photo.

**Area 51 (`area51/`), delivered 26 Nov 2026:** caption-free film share copy (8:39), reel with highlighter
captions + reel SRT, both thumbnails. The user stopped there ("itna me hi"): the captioned film and the film SRT
were NOT made. `film_raw.mp4` (2.1 GB) is not in git, so a fresh container re-renders it first:
`bash area51/tools/finish.sh`. Captions only: `python3 skills/cinematic-film/scripts/burn_captions.py --project
area51 --video out/film_raw.mp4 --audio audio/mix.m4a --style clean --out out/area51_final.mp4` (~25 min) and
`--srt-only --out out/captions.srt`.

## PLAYBOOK: the exact order that worked for Area 51 (copy it for every topic)

1. **Research** with WebSearch (sources into `fact_notes`; say आरोप / के मुताबिक़ / दावा; give both sides).
2. **Film script** `script.json` (T00_intro + takes; length as the user asks; ≈ 11.4 Hindi characters/s at Viraj's pace,
   gaps included: 5:18 ≈ 3,800, 8 min ≈ 5,500). Open with curiosity questions, hooks before/at/after the middle and at
   the end. Generate it with a small Python script (spoken text with `...`, display text derived; see the area51
   history). **Reel script** `reel/script.json` (10 lines, ~720-760 chars, headline/tag/source/mood per line).
   `make_beats.py --project <p>` and `--project <p>/reel` until 0 warnings (split lines over ~22 words; never type and
   speak the same phrase).
3. **The one stop:** send both beats.md + `voiceover_script_emotions.md`, give one copyable v3 block per take
   (no line numbers inside the blocks), AskUserQuestion to approve. The user records Viraj on the website; one
   generation takes ~2,000-2,300 characters, so per-take files are best (they sent T00..T11 + REEL for Area 51).
4. **While waiting for the voice** (all of it, in this order; run heavy jobs one at a time):
   - photos.json (25+ Commons; per-photo `"grade": "natural"` for colour photos, `"crop"` to remove private people),
     `fetch_commons.py get --project <p> --pause 8` in the background (Commons 429s: it retries; a PDF page:
     `.../thumb/<a>/<ab>/<name>.pdf/page1-960px-<name>.pdf.jpg`).
   - globe.json (look dark, borders false, `"atmosphere"` and `"grid_rgb"` overrides for the topic palette), `--still`
     checks, then `make_globe.py` in the background.
   - 3D pages in `assets/3d/` (copy area51's `common.js`, `terrain.html`, `aircraft.html`, `s4.html`): check with
     `node tools/stills.js <url> <prefix> t1 t2 ...` (served by `python3 -m http.server 8765 --directory assets/3d`),
     then record all with `tools/record_all.sh` (frame-capture record.py, then the HyperFrames render).
   - **Real terrain**: `tools/make_terrain.py` (AWS Terrain Tiles, open data; s3.amazonaws.com works) gives height +
     coloured relief; the three.js terrain page drapes pins, routes, zones and labels on it.
   - HyperFrames hero graphics from `hf/gen.py` (one Python generator writes all compositions + index + segments):
     `plugin-cli.mjs lint`, `snapshot --at ...`, `render --output ../assets/clips/hf_graphics.mp4`.
   - Footage: Wikimedia refuses video originals (429); download the transcode
     `https://upload.wikimedia.org/wikipedia/commons/transcoded/<a>/<ab>/<name>/<name>.480p.vp9.webm` (or 1080p),
     trim with ffmpeg; label stand-ins plainly (e.g. "SR-71 · A-12 परिवार (NASA फ़ुटेज)").
   - clips.json (every clip, trims for the shots), credits.md (`fetch_commons.py credits` + clips, data, fonts),
     thumbs.py (copy area51's).
5. **Voice:** put takes in `audio/takes/<take>.wav` (reel: `reel/audio/takes/REEL.wav`), `split_takes.py`, set
   `gap_after` 0.45 (0.6 at take ends) in segments.json, `build_narration.py` (natural 1.0x). Too long: drop whole
   lines by deleting them from segments.json and record it in `film_cut` / `reel_cut`.
6. **Scene:** copy `area51/scene.py` (helpers photo/card/bar/tag/screen/into/cut(until=)/look, mood list, chips,
   tidy_keys). `prep_assets.py` and `prep_clips.py` first. Probe one still per line (times = segment middles from
   audio/timing.json), build contact sheets, fix, re-probe; `--strip t0:t1:8` to debug a line.
   **Lessons:** give each section enough room (sections were colliding; area51 XS spacing ~26-40k); a cutaway's
   last camera key must come before the next line's first key (into ends `nxt(i) - 0.5`); use `cut(..., until=t)` when
   a line goes on to another visual; GeoMap K is per radian (K≈24000 for a 20° map); flat 2D maps of an inland spot
   read as blank: use a motion graphic or the 3D terrain instead.
7. **Test** three 20 s spans (`render.py --t0 --t1 --size 1280x720 --out out/test_<t>.mp4 --audio audio/mix.m4a`,
   about 45 s each) and look at a frame every 2 s.
8. **Sound:** `render.py --cues` -> `saanp/thin_cues.py <p>/sfx_cues.json` -> `build_sfx.py` -> score (area51 built it
   from saanp's drone1/drone2 alternated with 4 s cross-fades, see the history) -> `mix_soundtrack.py --music
   audio/music/score.wav --music-db -4 --sfx-db -3 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
   --music-eq-dip 4 --lufs -15`. Same for the reel with `--music ../audio/music/score.wav`.
9. **Render and finish:** `tools/finish.sh` (film 1080p took about 30-40 min for 8:39; the reel a few minutes).
10. Keep HANDOFF.md, CLAUDE.md and `NEW_SESSION.md` up to date; commit and push after every stage.

---

## 0. How a new session starts (the whole workflow in one place)

1. Read this file and `CLAUDE.md`. The user sends only a topic (or pastes the block in `NEW_SESSION.md` with a
   topic). That means the full package, made the way `tut/` was made (the newest reference; `saanp/` the first).
2. Research → `script.json` (T00_intro + 50 story lines in T01..T09, ~3,800 characters) and the separate
   `reel/script.json` (9-11 lines, ~720 characters) → `make_beats.py` for both until 0 warnings.
3. The one stop: send both `beats.md`, ask (one AskUserQuestion) to approve. The user records the voice
   themselves on the ElevenLabs website with Viraj: give **one copyable block per file** (T00_intro, T01..T09,
   REEL) with Eleven v3 emotion tags, plus `voiceover_script.md` and `voiceover_script_emotions.md`.
4. While waiting for the voice, build everything that does not need it: photos, globes, map, 3D pages,
   HyperFrames (intro welcome/topic/go, qopen, quote card, qend, reel question), thumbnails, and real
   scene-matched video footage where it explains a line.
5. The user may send the voice as three files (tut did): Greeting (= T00_intro), the whole story in one
   file, and Reel. Split the story as one take: make `audio/_split/` with a script.json of two takes
   (T00_intro, STORY), run `split_takes.py --project audio/_split`, copy `lines/` and fix `segments.json`
   (scene names, gaps 0.45, 0.6 at take ends). Never speed up; drop whole lines (`film_cut`, `reel_cut`).
6. `scene.py` from `tut/scene.py`, reel from `tut/reel/scene.py` (symlink `reel/assets -> ../assets`), probe
   every line, test spans, sound (cues → `saanp/thin_cues.py` → `build_sfx.py` → score from
   `saanp/audio/music/drone1.mp3` + `drone2.mp3` cross-faded to the length → `mix_soundtrack.py`), render,
   captions, SRT, share copies, look at a frame every 10 s, send, commit and push.
7. A fresh container may lack libEGL (skia) and Python Playwright: the "animation-studio" environment has a
   setup script for them; if they are still missing, `apt-get install -y libegl1 libgl1 libgles2` and
   `pip install playwright -r requirements.txt`.

## 1. What exists (built and committed)

### Skills installed in this repo (`.claude/skills/`, they work together with `cinematic-film`)
- `cinematic-film` (`skills/cinematic-film`): the main engine. It handles the board, the camera, voice timing,
  sound effects, captions and the render.
- HyperFrames: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`,
  `remotion-to-hyperframes`, `reverse-any-video`, `slideshow`, `style-sampling`, `figma`. These are HTML to video
  motion graphics. CLI: `node .claude/skills/hyperframes/scripts/plugin-cli.mjs <cmd>`.
- 3D / web: `threejs-scene`, `exploded-view`, `frame-capture` (records a page to MP4), `site-check`.
- AI assets: `motion-assets`, `alpha-cutout`. Charts: `dataviz`.
- Remotion skills: the environment's setup script installs them. Maps need a Mapbox, MapTiler or Cesium key,
  which the user has not given, so we use the 3D globe and the 2D GeoMap instead.

### Engine features added in `skills/cinematic-film/scripts/engine.py`
- **Devanagari shaping:** Hindi renders correctly. Vowel signs below the line are not clipped, and word
  timing counts Hindi letters.
- **New items:** `Clip` (a video inside the world), `Timeline`, `BarChart`, and `Hud`.
  - `Hud` is a screen-fixed overlay. The reel format uses it.
- **Moods:** `film.mood(t, name, fade)` with `MOODS`. The background board and the film finish cross-fade by
  scene and emotion:
  - `evidence`: cork evidence wall.
  - `archive`: sepia card plus an old-film effect (sepia, flicker, gate weave, scratches, dust).
  - `intel`: navy with a grid.
  - `tension`: red-black.
  - `grief`: cold blue-black, desaturated.
  - `verdict`: charcoal.
  - Textures are made by `prep_assets.py`: `archive.png`, `intel.png`, `tension.png`, `grief.png`.
- **Animated 2D map:** `GeoMap(..., look="intel")`.
  - It shows borderless land only (all countries merged with PathOps union), so no disputed border is ever
    drawn.
  - It has a cyan coast glow and a grid. Add `MapPin`, `XMarker` and `Route` on top.
  - The data comes from `make_map.py` with `map.json` (see `saanp/map.json`). The source is world-atlas
    `countries-50m.json`, kept in `saanp/assets/data/`.
- **3D globe:** `make_globe.py` plus `assets/globe/globe.js` (three.js).
  - Looks: `dark`, `night`, `board`. Options: `borders: false`, `grid`, labels.
  - Route vehicles: `"vehicle": "plane" | "boat"` and `vehicle_hold`.
  - Use `--still` for checks.
- Other scripts:
  - `prep_clips.py`: clips, with `trim` support in `clips.json`.
  - `fetch_commons.py`: standard thumbnail widths, and it reports failures.
  - `captions.py`: captions scale for vertical video.

### The reference film `saanp/` — "पिछवाड़े के साँप" (how Pakistan's state is accused of using terror proxies)
- **Script:** `saanp/script.json`.
  - 66 lines in 9 takes, with `fact_notes` (sources), `reel.lines` and `film_cut`.
  - `film_cut` drops lines 15, 24, 29, 37, 38, 46 and 50 to fit the Viraj read at 1.0x.
- **Voice:**
  - The user generated **Viraj** on the ElevenLabs website, saved as `saanp/audio/viraj_full.mp3`.
  - It is split into `audio/lines_viraj` (`audio/lines` is a symlink to it).
  - The George backup is in `audio/lines_george` and `audio/george_backup/`.
  - Timing: `audio/timing.json`, 327.0 s at tempo 1.0, gaps capped at 0.6 s.
- **Images:** 16 Wikimedia Commons photos in `photos.json`, credited in `credits.md`.
  - P01 is the CIA aerial, cropped to remove an inset map.
  - The rest cover the Situation Room, Reagan 1983, the Soviet withdrawal, Kakul, the Kandahar airport, the CST
    bullet marks, APS Peshawar, Baisaran, Mullen, Clinton, Imran Khan and Khawaja Asif.
- **3D:**
  - Globes: `g_abbottabad`, `g_roots`, `g_ic814` (a plane on the route), `g_mumbai` (a boat), `g_pahalgam`,
    `g_verdict`.
  - Compound model: `assets/compound/`.
  - Baisaran valley: `assets/valley/`.
- **HyperFrames:**
  - `hf/`: qopen, title, proxy, mullen, clinton, fatf, mask, asif, qend.
  - `hf2/` (made by `gen_set2.py`): target, letnet, hours, headley, turn, money, forty, many, candles.
  - Line 14 no longer uses `hf2_letnet`; the 2D map replaced it.
- **Scene:** `saanp/scene.py`. Current state:
  - Sections along a wall, with a timeline on top and screens below.
  - Calm camera: `tidy_keys(min_gap=0.6, hold_after=1.8, move=1.0)`, push 1.035, and a fix that drops keys
    which made the camera swing back and forth.
  - **Word chips:** short explaining labels that land on key words, in a screen corner, through the `chip(...)`
    list.
  - **Mood schedule:** the `mood(...)` list before `tidy_keys`.
  - **2D map** at line 14 (LeT headquarters, Muridke).
  - The title card appears once only.
  - Every line has a visual.
- **Sound:**
  - `render.py --cues`, then `thin_cues.py` (fewer whooshes and pops), then `build_sfx.py`.
  - Then `mix_soundtrack.py --music audio/music/score.wav`. The score is an ElevenLabs drone, 385 s.
- **Reel:** `saanp/reel/scene.py` is now the **fixed reel format**.
  - It uses `Hud`: progress bar, series tag, headline, 16:9 window, exhibit tag, source line and mood per beat.
  - 9 beats from lines 5, 3, 4, 19, 41, 32, 35, 57+58 and 66, about 59 s.
- **Thumbnails:** `saanp/thumbs.py` writes `out/thumbnail_youtube.jpg` and `out/thumbnail_reel.jpg`.

### What the user has already received
- Film `out/pichhwade_ke_saanp_final.mp4` (5:27, captions), the caption-free copy (not in git, it is over
  100 MB), `captions.srt`, the reel `pichhwade_ke_saanp_reel.mp4` with `captions_reel.srt`, and both
  thumbnails.
  - **This is the older, fast-paced look, from before the moods, the map, the calm camera and the new reel
    format.**
- The mood test `out/mood_test_share.mp4` with `mood_test_stills.jpg`. The user said: **"Ha badhiya"**.
- The reel format preview `out/reel_format_preview.jpg`.
- **The new reel in the fixed format** (25 Nov): `out/pichhwade_ke_saanp_reel.mp4` (58.8 s, highlighter
  captions) with `captions_reel.srt` and the reel cover. Reel work is done; only the film is pending.

## 2. Pending

### mod/ — पाँच पल, जिन्होंने दुनिया बदल दी (new topic, 26 Nov 2026; series "World-Changing Turning Points")
- The user asked for the theme "World-Changing Turning Points", **about 4 min, timed to their recording**, informative
  mystery thriller, curiosity questions first, hooks at the start, before the middle, the middle, before the end and
  the end; separate reel and film scripts; "pura kaccha chittha"; **3D-style map animation** (colourful internet maps,
  2D fine too); **3D is a must**; real video where it explains. They chose **five turning points in one film**
  (asked 26 Nov). Chosen, all "a small slip or a single decision": Sarajevo 1914 (wrong turn), Fleming 1928 (open
  plate), Arkhipov 1962 (the third "no" on B-59), Petrov 1983 (false alarm, sunlight on clouds), Schabowski 1989
  (the note, "sofort"). Cold open in the 1983 bunker, then back to 1914 and forward.
- Scripts are generated by `mod/tools/gen_script.py` (edit the lists there, rerun, then `make_beats.py`): film 38 lines
  in T00_intro + T01..T07, 2,916 characters (~4:15 at Viraj's pace); reel 10 lines, 726 characters (~64 s). Both
  beats.md 0 warnings. `voiceover_script.md` and `voiceover_script_emotions.md` written. **Approved 26 Nov 2026; the user records Viraj (one file per take T00..T07 + REEL, or Greeting + story + Reel).**
- Built while waiting for the voice (26 Nov 2026):
  - `globe.json`: g_moscow, g_oko, g_london, g_cuba, g_verdict (recorded, `assets/clips/`).
  - Real-terrain 3D maps (`tools/make_terrain.py <name> W E S N Z city|sea|plain`, AWS Terrain Tiles): `assets/3d/sarajevo.html`
    (1914 route, bomb, new/old route, wrong turn, Latin Bridge; 40 s), `carib.html` (sea-floor relief, missile reach,
    quarantine line, B-59 hunted; 24 s), `berlin.html` (night, wall around West Berlin, Bornholmer crowd; 22 s).
  - Symbolic 3D: `dish.html` (mould + clear ring; 16 s), `sub.html` (B-59, depth charges, torpedo cutaway, three lamps
    yes/yes/no; 24 s), `bunker.html` (Serpukhov-15, СТАРТ, five tracks, the phone; 18 s). Shared `terra.js`, `common.js`.
    Stills checked (`node tools/stills.js http://localhost:8766/<page>.html /tmp/x t1 t2`). `tools/record_all.sh`
    records them; `tools/after_rec.sh` then renders HyperFrames to `assets/clips/hf_graphics.mp4`.
  - HyperFrames `hf/gen.py`: welcome, topic (chips ग़लत मोड़?/गंदी प्लेट?/एक ना?, five years on a brass dial, title
    पाँच पल), go (26.09.1983), sofort (quote card), qend, rq: 59 s, snapshot checked.
  - `clips.json` has every shot cut by trim; `thumbs.py` (five photo strips).
  - Photos: `photos.json` 22 entries; Commons answered 429 for hours (10 downloaded); rerun
    `fetch_commons.py get --project mod --pause 25` until all have files. Footage: `tools/get_footage.sh`
    (1989 border opening, Lübeck-Schlutup, CC BY 3.0; NARA "To the Brink"); still to try: 1914 Sarajevo film.
  - Still to do: credits.md (`fetch_commons.py credits` + clips + data + fonts), then after the voice: split,
    scene.py (copy area51), reel/scene.py, probe, tests, sound, finish (copy area51/tools/finish.sh).

### area51/ — एरिया 51 (new topic, 25 Nov 2026)
- Script `area51/script.json`: T00_intro (6 lines: welcome, three curiosity questions, title, go) + 63
  story lines in T01..T11, about 5,630 characters, about 8:15 at Viraj's pace (user: total about 8 min,
  timed to their recording). `fact_notes` hold the sources. Reel `area51/reel/script.json`: 10 lines, 756
  characters. Both `beats.md` have 0 warnings. `voiceover_script.md` and `voiceover_script_emotions.md` written.
- Approved by the user (25 Nov 2026). **Waiting for the voice** (Viraj, recorded by the user in parts, see 18c).
- Done before the voice: 26 Commons photos (`photos.json`, per-photo "grade"; P04 cropped to the signs), 5 globes
  (teal palette), 3D terrain map `assets/3d/terrain.html` (8 shots, 58 s), `aircraft.html` (U-2, A-12, HAVE BLUE,
  40 s), `s4.html` (claim, 10 s), HyperFrames `hf/` (gen.py: welcome, topic, go, qopen, haines, aaro, qend, rq; 73 s),
  NASA footage (SR-71 take-off, ER-2 take-off), `clips.json` (all of them, cut by trim), `credits.md`, `thumbs.py`.
  Wikimedia 429s video originals: use the `transcoded/.../<name>.480p.vp9.webm` (or 1080p) copies instead.
- **Voice arrived (26 Nov 2026)** as one file per take (Greeting = T00_intro, T01..T11) + REEL. Split with 0 flagged;
  natural pace 1.0x: film **8:39** with gaps 0.45/0.6 s, no line dropped (user: length follows the recording);
  reel 69 s -> line 3 dropped (`reel_cut`) -> **63 s**.
- New engine features (skills/cinematic-film): moods **`radar`** (night teal; hooks without red) and **`desert`**
  (dusk amber), textures radar.png/desert.png in prep_assets.py; **`Atmos(film)`**: a moving screen-space background
  layer (dust, stars, snow, light sweep, radar rings) coloured by the current mood; per-photo `"grade"` in photos.json.
- `area51/scene.py` (12 sections, screens below, cut() helper with `until=` for lines that go on to another visual;
  into() ends 0.5 s before the next line so tidy_keys keeps the order), `area51/reel/scene.py` (fixed format, teal
  progress bar). All 69 lines probed; test spans 40-60, 100-120, 380-400 s looked right. Sound: cues -> thin_cues ->
  build_sfx; score = drone1/drone2 alternated with 4 s cross-fades to 525 s; mixes at -15 LUFS.
- Original plan, before the voice: Commons photos (15-20), globe, a 3D-style tilted map and a 3D terrain map of
  Groom Lake (colourful NASA/USGS imagery), 3D models (the base with runway and hangars, U-2, A-12,
  Have Blue, the S-4 hangar in the mountain), real public-domain footage (U-2, A-12/SR-71 take-offs),
  a few HyperFrames graphics only (intro welcome/topic/go, qopen, two quote cards, qend, reel question),
  thumbnails. Palette with less red (desert amber, night blue, radar green).


### tut/ — तूतनख़ामुन (new topic, 25 Nov 2026)
- Script `tut/script.json` (film, **50 lines**: the user asked for 50, about 5:10 at Viraj's pace) and
  `tut/reel/script.json` (reel, separate script, 10 lines, about 64 s). Beats and voiceover scripts
  (`tut/voiceover_script.md`, `tut/voiceover_script_emotions.md`) sent. The user approved and is
  **generating the voice themselves** (film takes T01..T09, reel `REEL`).
- Done before the voice (user: "upar wale kaam suru kar do"):
  - Photos: `tut/photos.json`, 22 Commons entries (Carter, Carnarvon, mask, Akhenaten, Aten relief, Restoration
    Stela, throne panel, Ay, Horemheb, KV62 wall, Abydos list, valley, Burton 1922-24 photos, coffin, dagger,
    KV62 today, mask 2025). `fetch_commons.py get --project . --pause 20` fills the rest when Commons stops
    answering 429 (run it again until every entry has a file).
  - Globes (`tut/globe.json`): g_luxor (descent), g_carnarvon (boat England → Egypt → Luxor), g_verdict (Luxor → Giza).
  - 2D map `tut/map.json` (Egypt: Thebes, Amarna, Abydos, Akhmim, Memphis, Giza).
  - 3D pages `tut/assets/3d/` (shared `common.js`): `tomb.html` (0-6 s sealed door + candle = clip `door`,
    6-15 s KV62 cutaway = clip `tomb`), `coffins.html`, `valley.html` (KV9 debris buries KV62), `ctscan.html`
    (symbolic scan, not the mummy). Recorded to `assets/clips/*.mp4`.
  - HyperFrames `tut/hf/`: welcome, topic, go (the YouTube intro, T00_intro), qopen, wonder (quote card), qend, rq (reel opening question) → `hf_graphics.mp4`, cut by `trim` in `clips.json`. The old `title` card is no longer used (the intro carries the title).
  - Thumbnails: `tut/thumbs.py` → `tut/out/thumbnail_youtube.jpg`, `thumbnail_reel.jpg`.
- Voice arrived (25 Nov 2026): `audio/original/Greeting.mp3` (T00_intro), `whole_yt_video.mp3` (T01..T09 in one
  file, split as one take STORY via `audio/_split/`), `reel/audio/original_Reel.mp3`. All 54 + 10 lines split with
  0 flagged. Natural pace 1.0x: film 5:44 → dropped lines 11, 30, 52 (`film_cut`) → **5:27**; reel 68 s → dropped
  line 9 (`reel_cut`, gaps 0.3 s) → **62.7 s**.
- `tut/scene.py` (film) and `tut/reel/scene.py` (fixed reel format) written, probed line by line, test spans
  rendered (0-20, 60-82, 296-326 s). Sound: cues thinned, sfx built, score = saanp's ElevenLabs drones
  (drone1/drone2) cross-faded to 340 s; mixes at -15 LUFS.
- Final render chain: /tmp script `final.sh` (film 1080p → clean captions → SRT → share copies → reel 1080x1920
  → highlighter captions → SRT → share). Outputs in `tut/out/` and `tut/reel/out/`.
- **Delivered (25 Nov 2026):** `tut/out/tutankhamun_final_share.mp4` (5:27, clean captions),
  `tutankhamun_no_captions_share.mp4`, `captions.srt`, `tutankhamun_reel_share.mp4` (62.6 s, highlighter),
  `captions_reel.srt`, both thumbnails. Full-quality masters (`film_raw.mp4`, `tutankhamun_final.mp4`,
  `reel/out/*`) are not in git (too big).
- Known small issues if the user asks for a fix: 1-2 s near-empty frames while the camera moves at the start of
  lines 47 and 50 and before "क़ीमत?" (line 39), motion blur in moves on lines 18 and 25; photos P08 (Ay) and
  P11 (Abydos list) were never fetched (typeset cards stand in).
- Environment "animation-studio" now has a setup script (libEGL for skia, Python Playwright, requirements):
  a fresh container lacked them.

### saanp/ (do this if the user says go)
1. Probe one still per line of `saanp/scene.py` and fix anything empty or cut off.
   - Known small issues: about 0.5 s of empty sepia wall just before line 11's "प्रॉक्सी वॉर"; the grief mood
     at Peshawar could read more blue.
2. Regenerate the sound for the film: `render.py --cues`, then `thin_cues.py saanp/sfx_cues.json`, then
   `build_sfx.py`, then `mix_soundtrack.py --music audio/music/score.wav`.
3. Render the film: `render.py --project saanp --size 1920x1080 --out out/film_raw.mp4 --audio audio/mix.m4a --workers 3`.
   - It takes about 36 min.
   - Run one heavy job at a time: two ffmpeg/render jobs together were killed for lack of memory.
4. Burn captions with `burn_captions.py --style clean` (about 25 min), then write the SRT.
5. Make the share copies (`-crf 30 -tune grain`): one with captions, one caption-free.
6. (Done 25 Nov; redo only if the reel scene changes.) Render the reel:
   - `render.py --cues` and `build_sfx.py` for `saanp/reel`.
   - `mix_soundtrack.py --project saanp/reel --music ../audio/music/score.wav`.
   - Render at 1080x1920 (about 10 min).
   - Burn captions with `--style highlighter`, write the SRT, make the share copy.
7. Check a frame every 10 s. Send the film, reel, caption-free copy, SRTs and thumbnails. Commit and push
   (keep files over 100 MB out of git).

## 3. Every instruction the user gave, in order (history: items 1-18f were REPLACED by item 19)
1. Install the cinematic-skill repo, its requirements and setup scripts.
2. Install skills for documentary style, investigation style, 3D elements, 2D and 3D motion graphics, map
   animation and all kinds of animation, plus anything else needed for a better documentary. They must work
   together with cinematic-film.
   - **Install only, do not make a video then.**
   - Remotion and HyperFrames were also asked for: "Hyperframe ka use karna motion graphics ke liye bhi".
3. Save everything so a new session uses all of it. **The user will send only a topic; that means the full
   video.**
4. The first film: how Pakistan promotes terrorism.
   - Hindi, 1920x1080, about 5 min, plus a reel of about 1 min.
   - Hooks at the start, the middle and the end.
   - **Start with a question and end with a question.**
   - Suspenseful, dramatic, thriller, engaging, with hooks throughout for view duration.
   - Connect ElevenLabs.
   - Make thumbnails at the end.
5. Voice:
   - Viraj, or the best narrator available.
   - The user generated Viraj on the website themselves (the free plan returns 402 on library voices).
   - They asked for the voiceover lines as a copyable list, with emotion tags between lines, in at most
     50-line batches.
6. **Never speed up the audio.**
   - The user chose 1.0x over 1.17x.
   - A 6:21 version looked bad; they want about **5:18**. Fit it by dropping lines, never by stretching.
7. "visual ki kami hai, bahut jagah ruk jaata hai": more visuals.
   - A visual on every line, many photos, 3D models and motion graphics, not just text.
   - **Do not keep showing the title "पिछवाड़े के साँप"** (once only).
8. "har ek word pe kuch naya aaye elements ya visual... kuch jyada hi fast pace aagaya hai, thoda normal
   karo, documentary hai". It is also an **explainer**:
   - Calm documentary camera.
   - New elements land on the key words inside the frame.
   - Each visual explains its line and stays long enough to read.
9. "agli baar hyperframe ka jyada use mat karna, lekin motion graphics phir bhi bahut badhiya hone chahiye":
   - HyperFrames only for a few hero graphics.
   - Build the rest with engine items, maps and three.js.
10. "background ko scene ya line ya style ke hisaab se... emotion ke hisaab se bhi" (the single background
    looked "ajeeb"):
    - Mood backgrounds.
    - Mix the **Archival Documentary Aesthetic**, the **Investigative Documentary Style** and **Animated Map
      Visualization**.
    - Make or download motion graphics when needed.
    - **Test first** whether it will engage the audience.
    - Follow all the earlier orders.
11. Reel: "ek format do, bhale ek mint ka banao lekin ek consistent reel banao, na ki kuch bhi". Always the
    fixed reel format (`saanp/reel/scene.py`).
12. "ye sab jo maine bola hai wo bhi save karte jaao": keep saving every new instruction to `CLAUDE.md` and
    to this file.
13. (25 Nov 2026) **Two scripts per topic: one for the reel, one for the long video, each voiced separately**
    by the user, so neither has breaks in continuity (a reel cut from the MP4 "beech mein cut lag ke...
    discontinuity" lagta hai). The reel script should feel made only for reels, the film only for YouTube.
14. (25 Nov 2026) Next topic: **Tutankhamun**, a history documentary and explainer (`tut/`).
15. (25 Nov 2026) The film script stays at **50 story lines** ("ab sirf 50 line ki kar do"); the user
    generates the voice themselves and wants **one copyable block per file** ("single single karo").
16. (25 Nov 2026) **Start the film like a YouTube video**: welcome, then the topic, then "चलिए शुरू करते
    हैं", then the story, with **a separate motion graphic made for this intro** (`T00_intro`; HyperFrames
    `welcome`, `topic`, `go`). See `CLAUDE.md`.
17. (25 Nov 2026) **Use real video footage when needed**, for any line or scene, to explain it; it must look
    like it is about that very scene ("lagna chahiye ke usi scene ke bare mein hai"). Save it and use it from
    the next film on. See `CLAUDE.md` ("Real video footage").
18. (25 Nov 2026) The new-session block (`NEW_SESSION.md`) is the standing brief: T00_intro + 50 story lines
    (~3,700-3,900 characters), a separate reel (9-11 lines, ~720 characters), one stop for approval with one
    copyable v3 block per file, 15-20 photos, globe, 2D map, **at least 3-4 3D models**, HyperFrames hero
    graphics only, voice possibly as Greeting + whole story + Reel, 1.0x always, gaps 0.45-0.6 s.

18b. (25 Nov 2026) Topic **Area 51** (`area51/`): total about **8 min**, timed to the user's own recording;
    mystery, suspense, thriller; **first questions to build curiosity, not explaining at once**; hooks at the
    start, before the middle, the middle and the end; separate reel and film scripts; "pura kaccha chittha";
    a **3D-style map animation** and colourful maps from the internet (2D is fine too); **less red**,
    palette by topic; **more engaging backgrounds** for retention; motion graphics may come from the
    internet; **HyperFrames very little**. See `CLAUDE.md` ("Area 51 orders").

18c. (25 Nov 2026) One ElevenLabs generation cannot take 50 lines ("ek baar me 50 line na ayegi"): the Area 51
    story comes as **several MP3s**; join them in order and split as one story take. Suggested parts (with tags):
    A = T01-T03 (lines 7-25, ~2,240 chars), B = T04-T06 (26-44, ~2,160), C = T07-T09 (45-59, ~1,810),
    D = T10-T11 (60-69, ~1,250); Greeting (~635) and Reel separate. If even that is too long, one file per take.

18d. (26 Nov 2026) Topic **World-Changing Turning Points** (`mod/`): about **4 min, length follows the user's
    recording** ("pehle main audio bhejunga, jitna der ka hoga uske hisaab se"); informative mystery suspense thriller;
    questions first, hooks at start / before the middle / middle / end; separate reel and film scripts; pura kaccha
    chittha; **3D-style 2D map animation** (colourful from the internet if possible, plain 2D fine); **3D must be
    used** ("uske bina samajh nahi aayega"); real video where available. User picked **5 turning points in one film**.

18e. (28-30 Nov 2026) **Visual orders** (see `CLAUDE.md` "Visual orders"): a new 3D model per line/subject,
    reuse only for the same place or object; voice, text and visuals in strict sync, timed with Whisper word
    timestamps from the user's recording; an immersive animated 2D map instead of the 3D globe and the plain 2D map
    (internet if needed); 2D map for boundaries, 3D to understand a place; detailed high-poly textured 3D models
    for anything explained (Blender MCP if needed), clearly 3D but not a 3D movie; a new presentation,
    backgrounds and text style in every video; almost no text-only frames, something new on every word.
18f. (30 Nov 2026) Silent MP4 render of the Turning Points film and reel was asked for (the user adds the audio);
    then the user said **"Stop all work"**: all jobs stopped before any render. State: 3D clips recorded for
    sarajevo, carib, dish, sub (bunker, berlin not yet); HyperFrames not rendered; 22 photos in; footage not
    downloaded (Wikimedia 429); draft `mod/scene.py` and `tools/est_timing.py` (estimated timing) written. When
    the user resumes, apply the visual orders above to `mod/` (it still uses globes and reused 3D clips).

19. (30 Nov 2026) **New rulebook: `MASTER_PROMPT.md`.** "Ab mai tere ko ek file bheju ga tu uske hisaab se
    chalega... usi kaa baat manega"; then "Purane niyama hatao be naye format pe shift ho jao lekin apki skill mat
    bhulo". All earlier creative rules are removed; only the skills and tools stay. Workflow: ask the video type →
    approval 1 (direction + signature visual idea) → approval 2 (full Hindi script) → voice → approval 3
    (scene-by-scene plan from the real audio) → autonomous production to the final render.
20. (30 Nov 2026) **Every voice-over the user sends gets cleaned first:** remove surrounding noise and make it sound
    recorded on a studio-level mic, keeping (and not flattening) the emotion. `tools/studio_voice.sh`.
21. (30 Nov 2026) Topic **26/11 Mumbai attacks, 1-minute reel** (`m2611/`), type = all four (investigation,
    timeline, human-centric, explainer). Direction approved (signature idea "एक धागा": one glowing line from Karachi
    to Omble at Girgaum Chowpatty, and back as the evidence). Script v1 in `m2611/SCRIPT.md`, waiting for approval
    and the user's `REEL` voice file.
22. (30 Nov 2026) "Mai script me voiceover wale part me changes kar sakta hu, to jo nayi audio aayegi uske hisab se
    aage ka kaam karna": the recording, not the script, decides the final wording. Transcribe it, follow it,
    list the differences and fact-check new claims.
23. (30 Nov 2026) Sections 27, 33, 35 and 36 of the rulebook are not followed: our own versions replace them
    (now in `MASTER_PROMPT.md`). I decide the video type myself; stops are only the direction note and the
    scene-wise script; then wait for the recording; no scene-plan approval.
24. (30 Nov 2026) Visual orders (MASTER_PROMPT.md §38): 3D for most explaining, high quality, modelling, rigging
    and animation done by us; attacks reconstructed in 3D; real footage with data and the key point underlined;
    maps as animation on a real map; Whisper to listen; advanced transitions; changing backgrounds (sometimes
    real); every film a bit different; play with emotion; storyteller approach.
25. (30 Nov 2026) Study Nitish Rajput, Professor Of How and Dhruv Rathee (§39) and use 3D the way Professor Of
    How tells stories, in our own way (§40), never copying.
26. (1 Dec 2026) Put every skill and everything learned into this repo as one master skill
    (`skills/cinematic-master`), so that next time only this repo is chosen; merge and push. The full editing
    pack is `skills/cinematic-master/references/editing-playbook.md`.
27. (26 Nov 2026) **Send each file as soon as it is ready** ("jaise hi jiska kaam ho wo de dena", "ek baar
    me mat do"): the film first (caption-free share copy, then the captioned film), then the reel, then SRTs
    and thumbnails; never hold everything for one message.

28. (1 Dec 2026) Topic **26/11: a ~30-min film + a separate 1-min reel** (`films/2611/`). Direction approved with
    corrections: keep the case-diary idea, the 60-hour time bar and real people's testimony; central hook in the user's
    words ("दस हमलावर... समंदर के रास्ते... लगभग साठ घंटे... हमलावरों को रोकने में इतना वक़्त क्यों लगा?");
    NSG timing only from official records; Headley's trips: DOJ (5) and the 2016 deposition (7 to Mumbai) kept apart;
    Lakhvi/Mir sentences were for terror financing, not for the 26/11 conspiracy; Rana's latest court stage checked on
    the recording day; Oberoi and Trident counted together.
29. (1 Dec 2026) **Hooks vary** (user): every chapter ends on a hook, but not every hook is sensational: some raise a
    question, some open new evidence, some make the viewer feel the human loss. Label each hook's kind in the script.

30. (1 Dec 2026) **Voice refined to the film's kind** (user: "studio level tak bg noise treble mids base aur clarity
    aur... jispe video bana rhe hai log uske type ka"): every recording is checked, cleaned to studio level (noise,
    bass, mids, treble, clarity) and toned for the film's kind so the emotion lands: `tools/storyteller_voice.sh
    in out.wav --genre=crime|history|science|horror|reel` (26/11 film: crime; its reel: reel). Before/after to the user.

31. (1 Dec 2026) **The audio decides the length, untouched** (user: "jaruri nhi hai ki video ka length utna hi hoga...
    uske chakkar me slow ya kat... aisa nhi karna hai, jitna der ka audio utna hi der ka scene"): the script's length is
    only an estimate; never speed up, slow down, cut or tighten the recording; the scenes fit the audio. This replaces
    the earlier "tighten dead air / slight tempo lift" allowance.

32. (1 Dec 2026) **Retakes go, nothing else** (user: "Retake wale doharaav hata dena, baaki sab waisa hi"): a line said
    twice by mistake keeps one take (the cleaner one); every other pause, breath and word stays. List each removed
    retake (time, words) in the report.

33. (1 Dec 2026) For 26/11 the user may not read script v1: they may record their own words for a human touch, or send
    a new script. Either way the recording decides (§33.3, §36.7): transcribe it, follow it, fact-check every new claim
    against `films/2611/research/evidence.md` (research what is missing), and flag only what cannot be verified.

34. (2 Dec 2026) **Hide the joins between recording parts** (user: "jab tu usko lagayega tab wah aisa lagega ki cut hai
    to... koi sfx waha pe use karle ki waha pe ye na lage ki koi break tha"): same clean-up and room tone on both sides,
    music bed across the join, and a fitting SFX on any join that still shows (26/11: case-diary page turn, low hit,
    ambience swell). Listen to every join with earshot before the mix.

35. (2 Dec 2026) **Repair shouty / loudspeaker-like audio** (user: "agar audio aisa lage ki loud speaker ke tarah hai
    yani chillane jaise... usko shi karo sunane layak kar dena"): `python3 tools/voice_check.py in.mp3` reports clipping,
    harshness (2-5 kHz), boxy/megaphone tone (1 kHz), boom, noise and squashed dynamics, per 30 s window; then
    `tools/storyteller_voice.sh ... --tame` (de-clip, 1 kHz cut, dynamic 3.2 kHz cut, more body, gentler peaks).
    Badly clipped parts cannot be fully restored: tell the user which minutes, and offer a re-record of those lines.

36. (2 Dec 2026) **6 clips from every long film** (user: "jo long video bange usme se hi kuch specific part ka clip
    kata... jaise professor of how... nitish rajput... kul 6 clip... jahan se baat suru hui ho... kuch suspense... kuch
    knowledge"): self-contained, info-first, suspense, payoff; up to 3 min each ("3 minute tak chalega"). 26/11 plan: `films/2611/clips_plan.md`.

37. (2 Dec 2026) **Master repo is now pratyushgamerz54-oss/Cinematic-skill2** (user: "hamko ek master repo bana... kuch
    bhi cinematic-skill me mat chorna atoz sab kuch"): all 7,511 files of cinematic-skill copied and checked byte for
    byte, plus the user's notes in `docs/user-notes/`. New work goes to Cinematic-skill2; cinematic-skill is the older copy.

## 4. Environment notes (cloud environment "cinematic-skill")
- **ElevenLabs:** the key is injected by the proxy, so send `xi-api-key: dummy`.
  - Free plan: 10,000 characters a month. Check `/v1/user/subscription` before recording.
  - Use `mp3_44100_128`.
- **Hosts:** Wikimedia is allowed. Commons often returns 429: download 960px thumbnails 20 s apart and fill the
  credits by hand. `cdn.jsdelivr.net` is blocked: use `npm pack` for gsap, three and world-atlas.
- **Chromium:** `/opt/pw-browsers/chromium`. WebGL runs in software, so it is slow.
- **render.py:** it may print a BrokenPipe after "wrote", but the file is fine. Chain commands with `;`.
- **Memory:** one render or encode at a time. Splicing patches works by encoding pieces separately and then
  joining them with the concat demuxer (`-map 0:v`).
