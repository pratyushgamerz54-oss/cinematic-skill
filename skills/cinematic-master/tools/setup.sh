#!/usr/bin/env bash
# Set up a fresh cloud container for the cinematic-master workflow. Safe to run again.
# Run from the repo root: bash skills/cinematic-master/tools/setup.sh
set -u
cd "$(dirname "$0")/../../.." || exit 1
ok(){ printf '  ok   %s\n' "$1"; }; bad(){ printf '  MISSING %s\n' "$1"; }

echo "Python packages"
python3 -c "import bpy" 2>/dev/null || pip install -q "bpy==5.3.0" >/dev/null 2>&1
python3 -c "import bpy; print(bpy.app.version_string)" >/dev/null 2>&1 && ok "Blender bpy (headless, Cycles CPU)" || bad "bpy (pip install bpy==5.3.0, needs Python 3.13)"
python3 -c "import faster_whisper" 2>/dev/null || pip install -q faster-whisper >/dev/null 2>&1
python3 -c "import faster_whisper" 2>/dev/null && ok "faster-whisper (tools/whisper_words.py)" || bad "faster-whisper"
command -v earshot >/dev/null || pip install -q -e repos/earshot >/dev/null 2>&1
command -v earshot >/dev/null && ok "earshot (sound effects)" || bad "earshot (pip install -e repos/earshot)"
[ -f requirements.txt ] && pip install -q -r requirements.txt >/dev/null 2>&1 && ok "requirements.txt"

echo "System tools"
for t in ffmpeg yt-dlp node; do command -v $t >/dev/null && ok "$t" || bad "$t"; done
[ -x /opt/pw-browsers/chromium ] || ls /opt/pw-browsers 2>/dev/null | grep -q chromium && ok "Chromium (/opt/pw-browsers)" || bad "Chromium"
ldconfig -p 2>/dev/null | grep -q libEGL || { apt-get install -y -qq libegl1 libgl1 libgles2 >/dev/null 2>&1; }
ldconfig -p 2>/dev/null | grep -q libEGL && ok "libEGL (WebGL in Chromium)" || bad "libEGL (apt-get install -y libegl1 libgl1 libgles2)"
echo "Done. Whisper downloads its model from Hugging Face on first use."
