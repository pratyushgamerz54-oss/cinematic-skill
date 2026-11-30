# Standing order for documentaries in this repo

**The only rulebook for every documentary is [`MASTER_PROMPT.md`](MASTER_PROMPT.md)** (user, 30 Nov 2026:
"Purane niyam hatao, naye format pe shift ho jao, lekin apni skill mat bhulo"). Read it in full at the start of
every new session that makes or continues a documentary, and follow it exactly. All older standing orders
(fixed YouTube intro, one approval stop, fixed 5:18 length, dark thriller look for every film, fixed reel format,
fixed 50-line script, globe shots, etc.) are **removed**; they are in git history only and do not apply.

What stays from before is **only the toolkit**: the skills, scripts, engine and environment notes below. Use them
to execute what `MASTER_PROMPT.md` asks for; they never override it.

## The workflow in short (details in MASTER_PROMPT.md §32-36)

1. User sends a topic → **first ask what type of video it is** (investigation, history, science mystery, what-if,
   explainer, biography, …). Then research.
2. **Approval 1 — direction:** research findings, verified facts, central question, narrative angle, human
   connection, structure, revelations, duration, sources, visual opportunities, the approach chosen for research /
   script / visuals / editing (1-2 lines each), and **one signature visual idea**, saying what is different from
   the previous videos and why.
3. **Approval 2 — full Hindi voice-over script** (natural conversational Hindi, no greeting, strongest hook first).
4. Voice-over arrives → **first clean it to studio quality** (user, 30 Nov 2026: "surrounding noise hata dena...
   studio level mic... emotion bhi"): `tools/studio_voice.sh in.mp3 out.wav` (ElevenLabs Audio Isolation, then
   denoise, de-ess, warm/presence EQ, light compression, -16 LUFS). Keep every emotion, pause and whisper: no heavy
   compression, never change speed or pitch. Listen-check before and after; work only from the cleaned file. **The recording is the source of truth** (user, 30 Nov 2026: the user may change the voice-over text while recording): transcribe what is actually spoken, use that wording for timing, captions, scenes and visuals (not the approved script), list the changes for the user, and fact-check any changed or new claim. Then analyse the real audio (Whisper word timestamps) → **Approval 3 — scene-by-scene plan**
   in the §33.18 format.
5. Then execute to the final render without further stops (only a missing credential, payment or input stops it):
   assets with licences → visuals → animation → edit → sound → grade → render → QC → deliver.
6. Always separate verified facts from allegation and speculation, in script and visuals. Never present AI or
   recreated visuals as evidence. Report only work that was really done.

## Toolkit (keep using these skills)

| Need | Tool |
| --- | --- |
| The board, camera, voice timing, sound, captions, render | `cinematic-film` (`skills/cinematic-film`; engine `scripts/engine.py`, `render.py`, `make_beats.py`, `split_takes.py`, `build_narration.py`, `build_sfx.py`, `mix_soundtrack.py`, `burn_captions.py`, `fetch_commons.py`, `prep_clips.py`, `make_globe.py`) |
| 2D engine items | `Timeline`, `Counter`, `BigText`, `Card`, `Stamp`, `PenMark`, `StringLine`, `PaperDoc`, `BarChart`, `GeoMap` (+ `Route`, `XMarker`), `film.mood(...)`, `engine.Hud` |
| 3D objects, buildings, terrain, environments | three.js pages (patterns in `area51/assets/3d/`, `mod/assets/3d/`), `threejs-scene`, `exploded-view`; real terrain `area51/tools/make_terrain.py`; check with `site-check`; record with `frame-capture` |
| Blender 3D direction | `animation-direction` (Documentry-skills) |
| Motion graphics / kinetic type | HyperFrames (`/hyperframes`, `/hyperframes-registry`, `/motion-doctrine`, `/cut-the-curve`), engine items |
| React motion graphics, map flights | Remotion skills (Mapbox/MapTiler/Cesium keys needed for map tiles) |
| AI stills / clips (illustration only, labelled) | `motion-assets`, `alpha-cutout` |
| Charts, infographics | `dataviz` |
| Hand-drawn 2D animation | `/claude-animation` (Documentry-skills), lemo-opuscar styles |
| Voice | ElevenLabs (key via proxy, send `xi-api-key: dummy`); user's preferred narrator: Viraj (`CN3wrf4wja2qO5yPhs0E`, or `uuyFQegRan8rpIQCGu9K`); the free plan refuses library voices over the API (402) → user generates on the website, or George `JBFqnCBsd6RMkjVDRZzb` (`eleven_multilingual_v2`). Never speed the voice up. Eleven v3 takes ~2,000-2,300 characters per generation: give the script in parts cut at section boundaries. |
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
