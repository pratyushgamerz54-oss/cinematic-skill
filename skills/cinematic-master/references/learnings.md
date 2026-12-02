# Learnings (tested commands, gotchas, limits)

Newest first. Add every new technique, fix or limit here with the date.

## 2026-12-02
- `repos/awesome-claude-video-skills` is a curated list, not a skill; its test found Claude Code with no skill makes a
  passing film too: a skill earns its place by a look, a workflow or footage handling. Most relevant listed repos for us:
  iart-ai/map-animation-skills (MIT), long-video → 9:16 clip cutters (ghost1412/shorts-generator, kvrancic/cutroom,
  shasshhaank/ClipIt, all MIT), WhiteTowerAI/cut-as-code (MIT). Not yet copied (need the user's OK and add_repo).
- `repos/motion-skills` is iart.ai's hub page (iart.ai itself is paid: not used); its free MIT verify scripts are useful.
- `tools/voice_check.py in.mp3`: clipping %, harsh (2-5 kHz vs 150-500 Hz), honk (0.8-1.6 kHz), boom, noise floor,
  crest, per 30 s window, with suggested flags. `storyteller_voice.sh --tame` repairs shouty/clipped voice. Tested on a
  real narration take made harsh on purpose (clipping 2.2% → 0, harsh -3.6 → -17 dB, honk -1.1 → -6.6 dB); final
  judgement still by ear.

## 2026-12-01
- `tools/storyteller_voice.sh ... --genre=crime|history|science|horror|reel`: tone presets on top of --deep/--bright
  (bass, presence, air, compression, high-pass, loudness; reel = -14 LUFS for phones). Tested on a test tone.
- `tools/blender_render.py scene.blend out/ --samples 128`: resumable Cycles render (one PNG per frame, a
  `.part.png` renamed when done, existing frames skipped; tested: a second run rendered only the missing frames).
  `--every 4` for a quick preview of the whole move.
- User's orders: realistic 3D always at full Cycles quality whatever the render time; news/film clips only as
  short commented excerpts the user sends (MASTER_PROMPT.md §40.5, §40.6).
- Everything is now in this repo (cinematic-skill): the master skill `skills/cinematic-master`, all skills of the
  user's other repos under `repos/` and linked in `.claude/skills/`, the rulebook `MASTER_PROMPT.md`.
- Studying other creators' videos without the video file: `yt-dlp --js-runtimes node -f sb0 URL` saves the
  storyboard (mhtml, 160x90 tiles, ~one frame per 10 s, 5x5 sheets). Cut the JPEGs out by each part's
  `Content-length` header (lowercase; regex with `(?i)`); the `email` module breaks the JPEGs. Stack sheets with
  `ffmpeg -filter_complex vstack` to read them. YouTube's video host (googlevideo.com) is blocked here, captions
  often answer 429 or "confirm you're not a bot"; do not try to get round that. The reliable way is the user
  sending the video files.
- Blender in the cloud: `pip install bpy==5.3.0` (Python 3.13). Rigify works headless
  (`addon_utils.enable("rigify")`, `bpy.ops.object.armature_human_metarig_add()`, `bpy.ops.pose.rigify_generate()`
  → 706-bone rig). glTF export with animation works.
- Render speed on 4 CPUs, no GPU: Cycles 1080p, 32 samples + denoise ≈ 33 s a frame; EEVEE falls back to software
  and takes ≈ 50 s a frame (EGL_BAD_MATCH warnings). So: most shots Blender → GLB → three.js + `/frame-capture`;
  Cycles only for short hero shots.
- earshot: `pip install -e repos/earshot`; `earshot make "paper slid onto a wooden table" -o paper.wav` works on
  CPU with no download.
- Shell gotcha: inside a heredoc passed to python, `'$W'` stays literal and creates a folder named `'$W'`. Expand
  paths before the heredoc or pass them as arguments.
- No rsync in the container: copy trees with `(cd src && tar cf - --exclude=.git .) | (cd dst && tar xf -)`.
- Two hyperframes skill assets (changelog-video `bg-pattern.mp4`, `bgm.mp3`) are Git LFS; pull them before copying.

## 2026-11-30 (session 2)
- Blender cloud container me: `pip install bpy==5.3.0` (Python 3.13) poora Blender module deta hai; headless Cycles CPU render, armature rig aur keyframes chalte hain (test kiya). download.blender.org network me band hai, pip wala raasta chalta hai.
- Whisper helper: `tools/whisper_words.py audio out.json --model medium --lang hi` (faster-whisper, ffmpeg decode se PyAV error nahi). Hindi word timestamps test kiye (`small` model, 15 s clip).
- YouTube se video nahi aata (googlevideo.com band, captions par 429 / bot check), lekin `yt-dlp --js-runtimes node -f sb0` storyboard (160x90 frames, ~10 s ek) aur kabhi-kabhi captions aa jaate hain. mhtml se JPEG nikalne ke liye `Content-length` header (lowercase) padh ke bytes kaato; `email` module wala tarika JPEG tod deta hai.
- Teen reference channels (Nitish Rajput, Professor Of How, Dhruv Rathee) ki editing ka saar: DOCUMENTARY-SYSTEM.md section 39.
- User ke visual orders (3D sabse zyada + high quality + rigging, data par real footage + underline, real map par map animation, advanced transitions, badalte background, emotion, storyteller): section 38.
- Sections 27, 33, 35, 36 user ke kehne par naye likhe; scene-plan approval hata diya, video type khud tay hota hai.

## 2026-11-30
- Local Whisper (free): `pip install faster-whisper`; model Hugging Face se aata hai (hosts: huggingface.co, us.aws.cdn.hf.co, cdn-lfs.hf.co + xethub hosts, animation-studio env me allowed). PyAV version error (`metadata_errors`) aaye to audio ko ffmpeg se 16 kHz mono float32 me decode karke numpy array `transcribe()` ko do. Hindi ke liye `small` chalta hai; behtar accuracy ke liye `medium`/`large-v3`.
- YouTube (yt-dlp): title/metadata chalta hai (`--js-runtimes node`), lekin video download ke liye `*.googlevideo.com` (wildcard, sirf environment Settings me) chahiye, aur YouTube cloud servers se aksar "Sign in to confirm you're not a bot" maangta hai. Bharose ka free tarika: user video file khud bheje.
- Composio use nahi hota; uske har kaam ka free tarika CLAUDE.md "Free tarike" table me.
- User ka niyam: sirf free tools; paid ki zarurat lage to bina poochhe free vikalp, lekin wahi jo paid jaisi quality de (ghatiya jugaad nahi).
- User ka niyam: audio ka treble, mids, bass aur tone main khud set karun taaki storytelling lage. Tool: `tools/storyteller_voice.sh` (`--deep` / `--bright`).
- User ka niyam: recording hi asli hai. Record karte waqt badle shabd hi timing/captions/scenes ke liye use hote hain; farq user ko dikhana aur naye daave fact-check karna.
- Duplicate saaf kiye: AGENTS.md ab CLAUDE.md ka symlink hai (dono kabhi alag nahi honge); cinematic-skill ke templates me three.js aur uska license engine wali copy ke symlink hain. Upstream repos (hyperframes registry ~81 MB, lemo-opuscar styles) ke duplicate jaan-boojh kar nahi chhede: har block/style akela install hota hai, unhe apni files chahiye.
- cinematic-skill se sirf skills + engine laaye (`repos/cinematic-skill`); voice cleanup ke liye `tools/studio_voice.sh` ready hai.
- User ka niyam: unki voice-over audio me se noise hatana aur studio-mic jaisa polish karna, emotion/pauses bachaate hue (skills/documentary step 5).
- User ka niyam: voice-over audio user khud banake dega; audio aane tak production shuru nahi. Audio ko ElevenLabs Scribe (`scribe_v1`, language `hin`) se transcribe karke timestamps lo.
- ElevenLabs free plan par library voices (jaise Hindi 'Niraj') API se nahi chalti, sirf premade voices.
- User ka Master Documentary Creation System `DOCUMENTARY-SYSTEM.md` me save kiya, `/documentary` skill banayi; ab har video isi se.
- 15 repos ko `repos/` me merge kiya; skills `.claude/skills/` symlinks se discover hoti hain.
- hyperframes ke 224 LFS files clone me pointer-only the; `git lfs pull` se laaye aur master repo me bhi LFS se rakhe (ek file 100 MB se badi hai, plain git me push nahi hoti).
