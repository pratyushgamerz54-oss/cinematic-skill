#!/usr/bin/env bash
# Storytelling narration polish for the user's own voice-over (Documentry-skills rule, 2026-11-30):
# clean noise, then tune bass / mids / treble / tone so it sounds like a close-mic storyteller:
# warm and full low end, clear (not muddy) mids, soft presence, gentle air, no harsh "s".
# Keeps emotion: light compression, never changes speed or pitch, never cuts pauses.
# usage: tools/storyteller_voice.sh in.(mp3|wav|m4a) out.wav [--no-isolate] [--deep|--bright]
#   --deep   : thin or high voice -> more body (bass/low-mid warmth)
#   --bright : dull or boomy voice -> less boom, more clarity
#   --genre=crime|history|science|horror|reel : tone for the film's kind (user, 1 Dec 2026: "jispe video bana rhe
#     hai uske type ka"), applied on top of the voice preset:
#     crime   = close, serious, a little darker on top, firmer   (investigations, 26/11)
#     history = warmer, softer, lamp-lit storyteller
#     science = clearer and brighter, crisp consonants
#     horror  = darker, more body, more dynamics for whispers
#     reel    = phone speakers: less low end, more presence, louder (-14 LUFS)
#   --tame : harsh, shouty, distorted or "loudspeaker" voice (user, 2 Dec 2026): repairs clipping, cuts the
#     boxy/megaphone 1 kHz tone, pulls 2-5 kHz down only when it gets loud (dynamic EQ), softer presence, more body,
#     gentler peaks. Check first with: python3 tools/voice_check.py in.mp3
set -euo pipefail
in="$1"; out="$2"; shift 2
iso=1; voice=normal; genre=none; tame=0
for a in "$@"; do case "$a" in --no-isolate) iso=0;; --tame) tame=1;; --deep) voice=deep;; --bright) voice=bright;; --genre=*) genre="${a#--genre=}";; esac; done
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
# genre deltas: bass, presence, air (dB), compressor ratio, high-pass (Hz), loudness (LUFS)
hp=70; ratio=2.2; lufs=-16; db=0; dp=0; da=0
case "$genre" in
  crime)   db=0.5;  dp=0.8;  da=-1.0; ratio=2.6;;
  history) db=1.0;  dp=-0.3; da=-0.5; ratio=2.0;;
  science) db=0;    dp=1.0;  da=1.0;  ratio=2.3;;
  horror)  db=1.0;  dp=0;    da=-1.5; ratio=1.9;;
  reel)    db=-1.0; dp=1.5;  da=0.5;  ratio=2.8; hp=90; lufs=-14;;
  none) ;;
  *) echo "unknown --genre=$genre" >&2; exit 2;;
esac
add() { python3 -c "print(round($1+$2,2))"; }
bass=$(add $bass $db); pres=$(add $pres $dp); air=$(add $air $da)
# --tame: repair chain before the tone EQ, and a softer top / fuller body
pre=""
if [ "$tame" = 1 ]; then
  pre="adeclip=w=55:o=75:a=8:t=10,equalizer=f=1100:t=q:w=1.4:g=-3,adynamicequalizer=dfrequency=3200:dqfactor=1.2:tfrequency=3200:tqfactor=1.2:threshold=12:ratio=2.5:range=6:attack=3:release=80:mode=cut,"
  bass=$(add $bass 1.0); pres=$(add $pres -0.5); ratio=2.8
fi
# fine-tune after measuring/listening (optional): BASS_DB, BOOM_DB, MUD_DB, PRES_DB, AIR_DB override the preset
bass=${BASS_DB:-$bass}; boom=${BOOM_DB:-$boom}; mud=${MUD_DB:-$mud}; pres=${PRES_DB:-$pres}; air=${AIR_DB:-$air}
ffmpeg -hide_banner -loglevel error -y -i "$src" -af "\
${pre}highpass=f=${hp},\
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
acompressor=threshold=-22dB:ratio=${ratio}:attack=10:release=150:makeup=2,\
alimiter=limit=0.89:level=false:attack=3,\
loudnorm=I=${lufs}:TP=-1.5:LRA=10" -ar 48000 -ac 1 -c:a pcm_s24le "$out"
echo "wrote $out (voice=$voice genre=$genre tame=$tame bass=$bass presence=$pres air=$air ratio=$ratio ${lufs} LUFS)"
