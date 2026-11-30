#!/usr/bin/env bash
# Clean a voice-over and give it a studio-mic sound, keeping its emotion.
# usage: tools/studio_voice.sh in.(mp3|wav) out.wav [--no-isolate]
# 1) ElevenLabs Audio Isolation (removes room/background noise; key injected by proxy)
# 2) ffmpeg: rumble cut, gentle denoise, de-click, de-ess, warm/presence EQ,
#    light compression (ratio 2.5, so whispers and peaks keep their dynamics), -16 LUFS.
# Never changes speed or pitch.
set -euo pipefail
in="$1"; out="$2"; iso="${3:-}"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
src="$in"
if [ "$iso" != "--no-isolate" ]; then
  if curl -sf -X POST https://api.elevenlabs.io/v1/audio-isolation \
       -H "xi-api-key: dummy" -F "audio=@${in}" -o "$tmp/iso.mp3"; then
    src="$tmp/iso.mp3"; echo "isolation: ok"
  else
    echo "isolation: failed, using ffmpeg only" >&2
  fi
fi
ffmpeg -hide_banner -loglevel error -y -i "$src" -af "\
highpass=f=75,\
afftdn=nr=10:nf=-45:tn=1,\
adeclick,\
deesser=i=0.35,\
equalizer=f=120:t=q:w=1.0:g=2,\
equalizer=f=350:t=q:w=1.2:g=-2,\
equalizer=f=3500:t=q:w=1.0:g=2.5,\
equalizer=f=11000:t=h:w=0.7:g=1.5,\
acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,\
loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -ac 1 -c:a pcm_s24le "$out"
echo "wrote $out"
