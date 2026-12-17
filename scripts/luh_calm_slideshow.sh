#!/usr/bin/env bash
# Baut aus einem Bild eine 9:16-TikTok-Slideshow ("luh calm fit"-Stil), ganz ohne Credits.
# Nutzung: scripts/luh_calm_slideshow.sh <bild.png> <ausgabe.mp4> ["Text 1" "Text 2" "Text 3"]
# Den Trend-Sound fügst du danach in der TikTok-App hinzu.
set -euo pipefail

IMG="${1:?Bild fehlt}"
OUT="${2:?Ausgabedatei fehlt}"
T1="${3:-luh calm fit}"
T2="${4:-0 effort}"
T3="${5:-rate it 1-10}"

FONT="${FONT:-/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf}"
FPS=30
D=90            # Frames pro Shot (3 s)
W=1080; H=1920

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# Text im TikTok-Look: weiß, dicker schwarzer Rand. $2 = Höhe (Anteil der Bildhöhe)
txt() {
  printf "drawtext=fontfile=%s:text='%s':fontsize=96:fontcolor=white:borderw=7:bordercolor=black:x=(w-text_w)/2:y=h*%s" "$FONT" "$1" "${2:-0.70}"
}

# Shot 1: ganzer Körper, langsamer Zoom hinein
ffmpeg -y -loglevel error -loop 1 -i "$IMG" -vf "scale=4320:-2,zoompan=z='1+0.08*on/$D':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$D:s=${W}x${H}:fps=$FPS,$(txt "$T1")" \
  -frames:v $D -c:v libx264 -pix_fmt yuv420p "$TMP/s1.mp4"

# Shot 2: Nahaufnahme der Maske (oberer Bildteil), langsamer Zoom hinein
ffmpeg -y -loglevel error -loop 1 -i "$IMG" -vf "crop=iw*0.46:ih*0.46:iw*0.10:0,scale=2160:-2,zoompan=z='1.0+0.10*on/$D':x='iw/2-(iw/zoom/2)':y='ih*0.35-(ih/zoom/2)':d=$D:s=${W}x${H}:fps=$FPS,$(txt "$T2" 0.12)" \
  -frames:v $D -c:v libx264 -pix_fmt yuv420p "$TMP/s2.mp4"

# Shot 3: ganzer Körper, langsamer Zoom heraus
ffmpeg -y -loglevel error -loop 1 -i "$IMG" -vf "scale=4320:-2,zoompan=z='1.12-0.12*on/$D':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$D:s=${W}x${H}:fps=$FPS,$(txt "$T3")" \
  -frames:v $D -c:v libx264 -pix_fmt yuv420p "$TMP/s3.mp4"

# Zusammenfügen mit weichen Übergängen + stille Tonspur (für TikTok-Kompatibilität)
ffmpeg -y -loglevel error -i "$TMP/s1.mp4" -i "$TMP/s2.mp4" -i "$TMP/s3.mp4" \
  -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100 \
  -filter_complex "[0][1]xfade=transition=fade:duration=0.4:offset=2.6[a];[a][2]xfade=transition=fade:duration=0.4:offset=5.2,format=yuv420p[v]" \
  -map "[v]" -map 3:a -shortest -c:v libx264 -preset slow -crf 18 -r $FPS -c:a aac -b:a 128k -movflags +faststart "$OUT"

echo "Fertig: $OUT"
