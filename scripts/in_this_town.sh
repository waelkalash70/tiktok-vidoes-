#!/usr/bin/env bash
# "In this town"-Video (9:16) aus drei Bildern bauen – ohne Credits.
# Nutzung: scripts/in_this_town.sh <bild1> <bild2> <bild3> <ausgabe.mp4> "<Text 1>" "<Text 2>" "<Text 3>"
#   bild1: die Stadt (alle machen etwas)   bild2: die Figur in der Stadt ("…except me")   bild3: Pointe
# Sound (z. B. der "In this town"-Trend-Sound) danach in der TikTok-App hinzufügen.
set -euo pipefail

I1="$1"; I2="$2"; I3="$3"; OUT="$4"
T1="$5"; T2="$6"; T3="$7"

FONT="${FONT:-/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf}"
FPS=30; W=1080; H=1920
D1=105; D2=75; D3=90   # Frames: 3,5 s / 2,5 s / 3 s

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
printf '%s' "$T1" | fold -s -w 22 > "$TMP/t1.txt"
printf '%s' "$T2" | fold -s -w 22 > "$TMP/t2.txt"
printf '%s' "$T3" | fold -s -w 22 > "$TMP/t3.txt"

txt() { # $1 = Textdatei, $2 = Höhe (Anteil)
  printf "drawtext=fontfile=%s:textfile=%s:fontsize=78:line_spacing=14:text_align=C:fontcolor=white:borderw=7:bordercolor=black:x=(w-text_w)/2:y=h*%s" "$FONT" "$1" "$2"
}

# Shot 1: Stadt, langsamer Schwenk nach rechts
ffmpeg -y -loglevel error -loop 1 -i "$I1" -vf "scale=4320:-2,zoompan=z=1.15:x='(iw-iw/zoom)*on/$D1':y='(ih-ih/zoom)/2':d=$D1:s=${W}x${H}:fps=$FPS,$(txt "$TMP/t1.txt" 0.08)" \
  -frames:v $D1 -c:v libx264 -pix_fmt yuv420p "$TMP/s1.mp4"

# Shot 2: Figur in der Stadt, Zoom auf die Figur (rechte Bildhälfte)
ffmpeg -y -loglevel error -loop 1 -i "$I2" -vf "scale=4320:-2,zoompan=z='1+0.25*on/$D2':x='iw*0.68-(iw/zoom/2)':y='ih*0.45-(ih/zoom/2)':d=$D2:s=${W}x${H}:fps=$FPS,$(txt "$TMP/t2.txt" 0.08)" \
  -frames:v $D2 -c:v libx264 -pix_fmt yuv420p "$TMP/s2.mp4"

# Shot 3: Pointe – Figur nah, langsamer Zoom
ffmpeg -y -loglevel error -loop 1 -i "$I3" -vf "scale=4320:-2,zoompan=z='1+0.08*on/$D3':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$D3:s=${W}x${H}:fps=$FPS,$(txt "$TMP/t3.txt" 0.70)" \
  -frames:v $D3 -c:v libx264 -pix_fmt yuv420p "$TMP/s3.mp4"

# Harte Schnitte (Trend-Stil) + stille Tonspur
ffmpeg -y -loglevel error -i "$TMP/s1.mp4" -i "$TMP/s2.mp4" -i "$TMP/s3.mp4" \
  -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100 \
  -filter_complex "[0:v][1:v][2:v]concat=n=3:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -map 3:a -shortest -c:v libx264 -preset slow -crf 18 -r $FPS -c:a aac -b:a 128k -movflags +faststart "$OUT"

echo "Fertig: $OUT"
