---
name: cinematic-master
description: MASTER SKILL - load FIRST for any video work for the user's Hindi channel - a documentary, a film on a topic, a reel, an explainer, an investigation, history, science mystery, what-if or biography video, an animation, a 3D or map scene, sound design, or studying another creator's video. A bare topic ("26/11 pe video", "is topic pe documentary", "ek video banate hain") is such a request. Holds the user's whole production system (MASTER_PROMPT.md), every standing rule, the editing playbook learned from Nitish Rajput, Professor Of How and Dhruv Rathee, the 3D-first method, and the routing to every other skill and tool in this repo (cinematic-film engine, HyperFrames, Blender, three.js, real-map animation, Whisper, earshot, humanizer, video-watching tools).
---

# Cinematic master skill

This is the one skill to start from. Everything the user has taught, every rule, and every tool in this repo is
reached from here. The other skills are tools that this skill calls.

## 0. Before anything

1. Read `MASTER_PROMPT.md` (repo root) in full: the user's production system. Sections 27, 33, 35 and 36 are the
   user's rewritten versions (30 Nov 2026); 38 = the user's standing visual orders; 39 = lessons from the
   reference channels; 40 = our 3D storytelling method.
2. Read `references/editing-playbook.md` (this folder): what every line gets, and how each part is made.
3. Read `references/learnings.md` for tested commands, gotchas and environment limits.
4. Fresh container? Run `bash skills/cinematic-master/tools/setup.sh` (Blender `bpy`, faster-whisper,
   earshot, Playwright/EGL libs). Check what it reports.
5. Read `films/STYLE-LOG.md` (create it if missing) so the new film looks different from the last ones.

## 1. Workflow (MASTER_PROMPT.md §36)

1. **Topic arrives** → decide the video type yourself (do not ask) → research → evidence sheet (Verified /
   Partially Verified / Disputed / Alleged / Unverified / Speculative). Never invent facts, sources or URLs.
2. **Stop 1: direction note**: type and why, central question, angle, 5-8 verified facts with sources, story
   shape with the emotional curve, signature visual idea, the hero 3D model and main 3D scenes, the genre skin,
   what is different from the last film (STYLE-LOG), estimated length. Wait for approval.
3. **Stop 2: script**, scene by scene: each scene's heading (name + estimated time), its emotion written out,
   its lines with stress and pause marks. Run `/hindi-humanizer` first and show a short old → new list. Save it
   in `films/<slug>/voice-over/`. Wait for approval.
4. **Wait for the user's own recording.** No production work (no TTS, visuals or plan) until it arrives.
5. **Audio arrives** (§33.3): keep the original; `tools/storyteller_voice.sh in.mp3 vo_clean.wav` (tune bass,
   mids, treble and tone yourself; `--deep` / `--bright`; `BASS_DB` etc. to fine-tune) and `tools/studio_voice.sh`;
   let the user hear before/after. **Listen with Whisper**: `python3 tools/whisper_words.py vo_clean.wav
   words.json --model medium`. **The recording is the source of truth**: list wording changes, fact-check new
   claims. **Length = the recording's length** (no target): never speed up, slow down, cut or tighten the audio; the
   scenes fit the audio. Only exception: remove retakes (a line said twice by mistake), listed in the report.
6. **No scene-plan approval.** Go straight to the finished film (§33.4-33.10): `production.json` → assets with
   licences → 3D → maps → graphics → assembly on the Whisper words → sound → grade → captions → render. Send at
   most one 20 s test as an update. Stop mid-way only for what only the user can give.
7. **Quality gate** (§35, 12 pass/fail checks) → deliver: film, caption-free copy + SRT, thumbnails,
   `credits.md`, fact sheet, short honest report. Add the film's row to `films/STYLE-LOG.md`.

## 2. The user's standing rules (all still in force)

- **Only these new rules** (user: "rule new wale hi chalenge"): old rules of other repos or earlier sessions do
  not apply (fixed intro, fixed reel format, 5:18 length, Viraj as fixed narrator, globe shots, one dark look,
  scene-plan approval, asking the video type). Other skills are tools only.
- **Free tools only**, without asking; but free of the same quality as paid (Blender, three.js, local models,
  good denoisers, high-res free archives). If no free option matches, say so in the report.
- **No Composio.** Free replacements: Claude's own web search / fetch, `/watch` + yt-dlp, Wikimedia API, own
  2D/3D instead of AI generation, local Whisper, GitHub for files.
- **Banned look**: the cinematic-film starter explainer ("From Cherry to Cup", `assets/template/scene.py`, the
  `studio` look: white cards with a side stripe, curved arrows, a counter below). The engine itself
  (`film.shot()`, `Route`) stays, used as MASTER_PROMPT.md says.
- **Respect**: no gore, no real victims' images, no glorifying attackers, no disputed borders; reconstructions
  labelled "प्रतीकात्मक 3D पुनर्निर्माण"; facts kept apart from allegation and speculation.
- Reply to the user in Hinglish, short and plain.

## 3. The user's visual orders (MASTER_PROMPT.md §38, §40; playbook)

- **3D first and everywhere it can explain**, at high quality, done fully by us: modelling, texturing, Rigify
  rigs, animation, light, render. Attacks and operations reconstructed in 3D (who, from where, how, in what
  order) on a model of the real place, factual and respectful.
- **Professor Of How's way of telling the story through 3D, in our own look**: hero 3D model as home base (no
  presenter), real photo/map matched into the 3D, forensic replay (dollhouse cutaways, ghost trails with
  timestamps, freeze-and-orbit), coded figures, real photo ID cards for named people.
- **3D at full quality whatever the time** (user, 1 Dec 2026): realistic shots in Cycles at 128+ samples with
  `tools/blender_render.py` (resumable, background); three.js only for maps, terrain and simple diagrams.
  Detailed, but a look of our own, never like the reference channels' figures.
- **News and film clips** only as short, credited, commented excerpts that the user sends, listed in the report
  as copyrighted (MASTER_PROMPT.md §40.6); free-licence footage first.
- **Real footage in every film**; data sits on real footage and its key point is **underlined** on the word.
- **Maps as 2D/2.5D animation on a real map** (satellite, Black Marble, terrain): `templates/3d/terrain.html`
  + `terra.js`, `tools/helpers/make_terrain.py`.
- **Advanced transitions**, chosen by the link between shots (playbook §14).
- **Backgrounds change** with scene and emotion, sometimes real ones.
- **Every film a bit different** from the last: visuals, editing, presentation, graphics, storytelling
  (playbook §16-17, `films/STYLE-LOG.md`).
- **Play with the viewer's emotion**, truthfully; **storyteller approach** throughout.

## 4. Which skill or tool for what

| Need | Use |
|---|---|
| Rules, workflow, sections | `MASTER_PROMPT.md`, this skill |
| What each line gets, how each element is made | `references/editing-playbook.md` |
| Script feels human, natural spoken Hindi | `/hindi-humanizer` (`skills/hindi-humanizer`), uses `/humanizer` (`repos/humanizer`) |
| Board, camera, Hindi text, word-timed items, captions, render | `/cinematic-film` (`skills/cinematic-film`: `engine.py`, `render.py`, `burn_captions.py`, `fetch_commons.py`, `prep_clips.py`…) |
| Listen to audio: word timestamps | `tools/whisper_words.py` (faster-whisper, local, free) |
| Voice clean-up and storyteller tone | `tools/storyteller_voice.sh`, `tools/studio_voice.sh` |
| High-quality 3D: model, rig, animate, render | Blender as Python module (`bpy` 5.3) + `/animation-direction`; full-quality resumable render `tools/blender_render.py` |
| Real-time 3D scenes, buildings, vehicles, terrain; exploded and cutaway explainers | `/threejs-scene`, `/exploded-view`, templates in `templates/3d/`, `area51/assets/3d/`, `mod/assets/3d/` |
| Record a 3D / web page to smooth video; check it | `/frame-capture`, `/site-check` |
| Real-map animation | `templates/3d/terrain.html`, `terra.js`, `tools/helpers/make_terrain.py` |
| Motion graphics, kinetic type, title cards (sparingly) | `/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry`, `/media-use` |
| Transitions and motion law | `/motion-doctrine`, `/cut-the-curve`, `/seam-craft`, `/captions-overlay`, `/oversized-cursor` |
| Sound effects made in code; listening to any audio | `/earshot` (`repos/earshot`) |
| Real recorded soundtrack, mix, master, QA | `/real-sound` (`repos/earshot/skills/real-sound`) |
| Photos and footage with licences | `fetch_commons.py` (Wikimedia), public archives (NASA, US gov, Internet Archive PD) |
| Charts and infographics | `dataviz` |
| AI stills/clips (illustration only, labelled, free only) | `/motion-assets`, `/alpha-cutout` |
| Hand-drawn 2D animation | `/claude-animation` (`repos/claude-animation-skill`), `repos/ClaudeAnimationBase` |
| 99 code-made film styles (ink wash, satellite briefing, 3D map explainer…) | `/lemo-opuscar` (`repos/lemo-opuscar`, read its `AGENTS.md`) |
| Short kinetic launch clip, product demo | `/onetake` (`repos/onetake`) |
| Halftone paper-collage B-roll | `/gbro-collage-broll` (its Gemini step is paid: use our own collage instead) |
| Rebuild a video as a project; proven episode styles; slides; Figma; Remotion port | `/reverse-any-video`, `/style-sampling`, `/slideshow`, `/figma`, `/remotion-to-hyperframes` |
| Changelog video | `/changelog-video` |
| Watch / study a video | `/watch` (frames + transcript), `/watchvideo` (hook / condensed / forensic), `/claude-watch` (hooks, retention), `/claude-real-video` (scene keyframes), `/video-perception`, `/ootto-watch-video`; `/watch-video` only when typed |
| Another agent watching videos | `/claude-real-video-for-agents` |
| Open-source CG/VFX tool ideas | `repos/awesome-cg-vfx-pipeline/README.md` |
| Finding more video skills (589 repos, security-graded, with a 16-skill end-to-end test) | `repos/awesome-claude-video-skills/README.md`, `data/skills.json` |
| Verify a render: contact sheet, MP4 spec check (resolution, fps, codec, duration), frozen HTML frames | `repos/motion-skills/tools/verify/` (`probe-mp4.sh out.mp4 1080x1920 30`, `contact-sheet.sh`, `seek-shot.sh`); the 19 iart-ai packs it lists live in their own repos |

Not copied into this repo (too large or not a skill): the Blender source (`pratyushgamerz54-oss/blender`; we use
the `bpy` wheel instead) and 3DGenStudio (`pratyushgamerz54-oss/3DGenStudio`; needs ComfyUI and a GPU). Clone them
only if a task truly needs them.

## 5. Project layout

`films/<slug>/` with `research/`, `voice-over/`, `assets/` (photos, footage, docs, maps), `3d/`, `graphics/`,
`sound/`, `renders/`, `final/`, plus `credits.md` and `production.json`. Files over 100 MB stay out of git.
Commit and push after every stage.

## 6. Keep learning

When you learn a new technique, fix or limit, add it to `references/learnings.md` with the date. When a new
skill or repo appears, ask the user whether to add it here; on yes, copy it into `repos/` or `skills/`, link it
in `.claude/skills/`, and add it to the table above.
