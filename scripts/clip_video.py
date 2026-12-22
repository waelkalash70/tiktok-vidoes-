#!/usr/bin/env python3
"""Baut aus einem animierten Clip das fertige TikTok-Video (1080x1920):
gelbe Wort-für-Wort-Untertitel, Clip-Geräusche, Musik und (optional) Erzählstimme.

Nutzung: python3 scripts/clip_video.py <clip.mp4> <words.json> <musik.mp3> <ausgabe.mp4>
         [--stimme stimme.mp3] [--pause 7.05,8.65]   (Musik-Pause vor der Pointe)
"""
import argparse, json, os, subprocess, tempfile
from story_video import build_ass

p = argparse.ArgumentParser()
p.add_argument("clip"); p.add_argument("words"); p.add_argument("musik"); p.add_argument("out")
p.add_argument("--stimme"); p.add_argument("--pause")
a = p.parse_args()

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", a.clip]))
ass = os.path.join(tempfile.mkdtemp(), "subs.ass")
build_ass(json.load(open(a.words)), 1.0, ass)

mute = ""
if a.pause:
    s, e = a.pause.split(",")
    mute = f",volume=0:enable='between(t,{s},{e})'"
clip_vol = 0.35 if a.stimme else 0.9
fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,"
      f"unsharp=5:5:0.6,ass={ass}[v];"
      f"[0:a]volume={clip_vol}[g];"
      f"[1:a]atrim=0:{dur},volume=0.35{mute},afade=t=out:st={dur-0.8}:d=0.8[m];")
inputs = ["-i", a.clip, "-i", a.musik]
if a.stimme:
    inputs += ["-i", a.stimme]
    fc += "[2:a]volume=1.3[s];[g][m][s]amix=inputs=3:duration=first:normalize=0,"
else:
    fc += "[g][m]amix=inputs=2:duration=first:normalize=0,"
fc += "loudnorm=I=-14:TP=-1.5,aresample=48000[a]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc,
                "-map", "[v]", "-map", "[a]", "-t", str(dur), "-c:v", "libx264", "-preset", "medium",
                "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", a.out], check=True)
print("Fertig:", a.out, f"({dur:.1f} s)")
