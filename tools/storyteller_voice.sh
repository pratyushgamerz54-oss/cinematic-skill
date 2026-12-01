#!/usr/bin/env bash
# Storytelling narration polish for the user's own voice-over (Documentry-skills rule, 2026-11-30):
# clean noise, then tune bass / mids / treble / tone so it sounds like a close-mic storyteller:
# warm and full low end, clear (not muddy) mids, soft presence, gentle air, no harsh "s".
# Keeps emotion: light compression, never changes speed or pitch, never cuts pauses.
# usage: tools/storyteller_voice.sh in.(mp3|wav|m4a) out.wav [--no-isolate] [--deep|--bright]
#   --deep   : thin or high voice -> more body (bass/low-mid warmth)
#   --bright : dull or boomy voice -> less boom, more clarity
set -euo pipefail
in="$1"; out="$2"; shift 2
iso=1; voice=normal
for a in "$@"; do case "$a" in --no-isolate) iso=0;; --deep) voice=deep;; --bright) voice=bright;; esac; done
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
src="$in"
if [ "$iso" = 1 ]; then
  if curl -sf -X POST https://api.elevenlabs.io/v1/audio-isolation \
       -H "xi-api-key: dummy" -F "audio=@${in}" -o "$tmp/iso.mp3"; then
    src="$tmp/iso.mp3"; echo "isolation: ok"
  else
    echo "isolation: failed, using ffmpeg only" >&2
  fi
fi
# bass (body) / boom / low-mid mud / presence / sibilance zone / air
case "$voice" in
  deep)   bass=3.5; boom=0;   mud=-2.0; pres=2.0; air=2.0;;
  bright) bass=1.0; boom=-2;  mud=-3.0; pres=3.0; air=2.5;;
  *)      bass=2.5; boom=-0.5; mud=-2.5; pres=2.0; air=2.0;;
esac
# fine-tune after measuring/listening (optional): BASS_DB, BOOM_DB, MUD_DB, PRES_DB, AIR_DB override the preset
bass=${BASS_DB:-$bass}; boom=${BOOM_DB:-$boom}; mud=${MUD_DB:-$mud}; pres=${PRES_DB:-$pres}; air=${AIR_DB:-$air}
ffmpeg -hide_banner -loglevel error -y -i "$src" -af "\
highpass=f=70,\
afftdn=nr=10:nf=-45:tn=1,\
adeclick,\
equalizer=f=110:t=q:w=0.9:g=${bass},\
equalizer=f=180:t=q:w=1.2:g=${boom},\
equalizer=f=320:t=q:w=1.3:g=${mud},\
equalizer=f=800:t=q:w=1.5:g=-0.8,\
equalizer=f=2800:t=q:w=1.2:g=${pres},\
deesser=i=0.4,\
equalizer=f=6500:t=q:w=1.5:g=-1.0,\
equalizer=f=12000:t=h:w=0.7:g=${air},\
acompressor=threshold=-22dB:ratio=2.2:attack=10:release=150:makeup=2,\
alimiter=limit=0.89:level=false,\
loudnorm=I=-16:TP=-1.5:LRA=10" -ar 48000 -ac 1 -c:a pcm_s24le "$out"
echo "wrote $out ($voice)"
