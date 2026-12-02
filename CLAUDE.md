# Standing order for every video in this repo

**Moved (2 Dec 2026):** the master repo is now **pratyushgamerz54-oss/Cinematic-skill2** (a full copy of this one).
Work there; this repo is the older copy.

**Start every video task with the master skill `skills/cinematic-master/SKILL.md` (`/cinematic-master`).**
This repo is the user's single home for video work (user, 1 Dec 2026: "agli baar sirf cinematic skill choose
karna pade"): every skill from the user's other repos is copied into `repos/` and linked in `.claude/skills/`,
and the master skill routes to all of them.

**The rulebook is [`MASTER_PROMPT.md`](MASTER_PROMPT.md)**, read in full at the start of every session that
makes a video. Sections 27, 33, 35 and 36 were rewritten at the user's order (30 Nov 2026); 38 holds the
user's standing visual orders, 39 the lessons from the reference channels, 40 our 3D storytelling method. The
editing playbook (what each line gets, how each element is made) is
`skills/cinematic-master/references/editing-playbook.md`. Older standing orders (fixed intro, one approval
stop, 5:18 length, one dark look, fixed reel format, globe shots, asking the video type, scene-plan approval)
do not apply.

## The workflow in short (MASTER_PROMPT.md §33, §36)

1. Topic → decide the video type yourself → research → evidence sheet.
2. **Stop 1: direction note** (type, question, angle, verified facts, story shape and emotional curve,
   signature idea, hero 3D model, genre skin, what differs from the last film per `films/STYLE-LOG.md`).
3. **Stop 2: scene-wise Hindi script** with each scene's emotion, passed through `/hindi-humanizer`.
4. **Wait for the user's recording.** Then clean it to studio level and tone it for the film's kind
   (`tools/storyteller_voice.sh --genre=crime|history|science|horror|reel`, `tools/studio_voice.sh`),
   listen with Whisper (`tools/whisper_words.py`), treat the recording as the source of truth, and make the film
   exactly as long as the recording: no speeding, slowing, cutting or tightening of the audio to hit a length
   (user, 1 Dec 2026: "jitna der ka audio utna hi der ka scene"). Only retakes (a line said twice by mistake) are
   removed ("retake wale doharaav hata dena, baaki sab waisa hi"), and listed in the report. Where the user's
   parts are joined and a join sounds like a cut, hide it (user, 2 Dec 2026): match the room tone and tone of both
   sides, keep the music bed running across, and put a fitting sound on the join (a case-diary page turn, a low hit,
   a whoosh, an ambience swell) so no break is felt. First check every recording with `tools/voice_check.py`; if it
   sounds shouty, harsh, distorted or like a loudspeaker, repair it with `--tame` so it is pleasant to hear (user,
   2 Dec 2026), and say in the report if a part is too damaged to repair fully.
5. **No scene-plan approval**: straight to the finished film, pass the 12 checks of §35, deliver, and add the
   film to `films/STYLE-LOG.md`.
6. Facts apart from allegation and speculation; reconstructions labelled; free tools only; no Composio.
7. **Send each deliverable the moment it is ready** (user, 26 Nov 2026: "jaise hi jiska kaam ho wo de dena"):
   the film first (caption-free share copy, then the captioned film), then the reel, then SRTs and thumbnails.
8. **Hooks vary** (user, 1 Dec 2026): a hook at the end of every chapter, but not all sensational: some raise a
   question, some open new evidence, some let the viewer feel the human loss.
9. **Six clips from every long film** (user, 2 Dec 2026), cut the way Professor Of How and Nitish Rajput post
   theirs: each starts where a piece of information starts, holds some suspense, ends on a payoff or open question,
   so the viewer feels they learned something. Vertical 9:16, the film's visuals rebuilt for the frame, big captions,
   in/out points on sentence boundaries from the Whisper words, each up to 3 minutes long. Plan them with the script, cut them after the film.

## Toolkit (keep using these skills)

| Need | Tool |
| --- | --- |
| The board, camera, voice timing, sound, captions, render | `cinematic-film` (`skills/cinematic-film`; engine `scripts/engine.py`, `render.py`, `make_beats.py`, `split_takes.py`, `build_narration.py`, `build_sfx.py`, `mix_soundtrack.py`, `burn_captions.py`, `fetch_commons.py`, `prep_clips.py`, `make_globe.py`) |
| 2D engine items | `Timeline`, `Counter`, `BigText`, `Card`, `Stamp`, `PenMark`, `StringLine`, `PaperDoc`, `BarChart`, `GeoMap` (+ `Route`, `XMarker`), `film.mood(...)`, `engine.Hud` |
| 3D objects, buildings, terrain, environments | three.js pages (patterns in `area51/assets/3d/`, `mod/assets/3d/`), `threejs-scene`, `exploded-view`; real terrain `area51/tools/make_terrain.py`; check with `site-check`; record with `frame-capture` |
| Blender 3D (model, Rigify rig, animate, Cycles) | `bpy` 5.3 (`skills/cinematic-master/tools/setup.sh`), `/animation-direction` |
| Real-map animation | `templates/3d/terrain.html` + `terra.js`, `tools/helpers/make_terrain.py` |
| Sound effects in code, listening to audio | `/earshot`, `/real-sound` (`repos/earshot`) |
| Motion graphics / kinetic type | HyperFrames (`/hyperframes`, `/hyperframes-registry`, `/motion-doctrine`, `/cut-the-curve`), engine items |
| React motion graphics, map flights | Remotion skills (Mapbox/MapTiler/Cesium keys needed for map tiles) |
| AI stills / clips (illustration only, labelled) | `motion-assets`, `alpha-cutout` |
| Charts, infographics | `dataviz` |
| Hand-drawn 2D animation | `/claude-animation` (`repos/claude-animation-skill`), `/lemo-opuscar` styles |
| Watching / studying videos | `/watch`, `/watchvideo`, `/claude-watch`, `/claude-real-video`, `/video-perception`, `/ootto-watch-video` |
| All other skills and when to use them | the table in `skills/cinematic-master/SKILL.md` |
| Voice | **The user records the voice-over themselves** (MASTER_PROMPT.md §33.2); TTS only when the user asks for it (ElevenLabs via proxy, `xi-api-key: dummy`; free plan refuses library voices). Never change the voice's speed or cut it (user, 1 Dec 2026). |
| Word timing | Whisper / faster-whisper locally on the real recording |
| Reference projects (techniques only, not rules) | `saanp/`, `tut/`, `area51/` (finish.sh, 3D terrain, aircraft), `mod/` |

The step-by-step commands that worked (research → script.json → beats → voice split → photos/footage → 3D → scene
→ test spans → sound → render → captions/SRT → thumbnails) are in `HANDOFF.md` ("PLAYBOOK"). Use them as the
technical how-to, adapting every creative choice to `MASTER_PROMPT.md`.

## Practical notes

- Hindi (Devanagari) is shaped by the engine. Fonts in `saanp/fonts/` (Teko, Hind, Tiro Devanagari Hindi, Noto Sans
  Devanagari; licences in `saanp/fonts/LICENSES.txt`).
- ElevenLabs: check credits with `/v1/user/subscription` before recording.
- Network on `cinematic-skill`: Wikimedia allowed (Commons often 429: 960px thumbnails 20 s apart; video via
  `/transcoded/.../<name>.480p.vp9.webm`); cdn.jsdelivr.net blocked (use `npm pack` for world-atlas, gsap, three).
- Chromium: `/opt/pw-browsers/chromium` (`CHROME_PATH`, `HYPERFRAMES_BROWSER_PATH`). WebGL runs in software: do
  `--still` checks first.
- HyperFrames CLI: `node .claude/skills/hyperframes/scripts/plugin-cli.mjs <command>` from the project folder.
- `render.py` may print a BrokenPipe after "wrote ... .mp4": the file is fine; chain with `;`, not `&&`.
- One render or encode at a time (memory). Files over 100 MB stay out of git (`.gitignore`).
- A fresh container may lack libEGL / Python Playwright: `apt-get install -y libegl1 libgl1 libgles2`,
  `pip install playwright -r requirements.txt`.
- Keep `HANDOFF.md` (state + pending) up to date and commit + push after every stage. Every new user instruction
  goes into `HANDOFF.md` §3 and, if it changes the rules, into this file.
