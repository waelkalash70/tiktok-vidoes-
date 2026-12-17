#!/usr/bin/env python3
"""Baut ein Story-Video im "In this town"-Stil (9:16):
Bilder mit langsamem Zoom, Erzählstimme, gelbe Wort-für-Wort-Untertitel.

Nutzung: python3 scripts/story_video.py <projektordner> [--tempo 1.12]
Der Projektordner braucht:
  stimme.mp3   – die Erzählstimme
  words.json   – Wörter mit Zeiten [{"w": "...", "s": Start, "e": Ende}, ...]
  szenen.json  – [{"bild": "bilder/01.png", "ab": 0.0}, ...]  (ab = Startzeit in der Original-Stimme)
Ergebnis: <projektordner>/video.mp4
"""
import json, subprocess, sys, tempfile, os

W, H, FPS = 1080, 1920, 30


def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(words, tempo, path):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Wort,Inter Display,118,&H0000E5FF,&H0000E5FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,9,4,2,40,40,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for i, w in enumerate(words):
        s = w["s"] / tempo
        nxt = words[i + 1]["s"] / tempo if i + 1 < len(words) else w["e"] / tempo + 0.4
        e = min(max(w["e"] / tempo, s + 0.18), nxt) if nxt > s else s + 0.18
        txt = w["w"].strip(" ,.?!").lower() or w["w"]
        # kleiner "Pop"-Effekt beim Erscheinen
        lines.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Wort,,0,0,0,,{{\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}}{txt}")
    open(path, "w").write(head + "\n".join(lines) + "\n")


def main():
    proj = sys.argv[1]
    tempo = float(sys.argv[sys.argv.index("--tempo") + 1]) if "--tempo" in sys.argv else 1.0
    words = json.load(open(os.path.join(proj, "words.json")))
    scenes = json.load(open(os.path.join(proj, "szenen.json")))
    dur_audio = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                               "-of", "csv=p=0", os.path.join(proj, "stimme.mp3")])) / tempo
    total = dur_audio + 0.5
    tmp = tempfile.mkdtemp()
    parts = []
    for i, sc in enumerate(scenes):
        start = sc["ab"] / tempo
        end = scenes[i + 1]["ab"] / tempo if i + 1 < len(scenes) else total
        n = max(int(round((end - start) * FPS)), 1)
        z0, z1 = (1.0, 1.12) if i % 2 == 0 else (1.12, 1.0)   # abwechselnd rein/raus zoomen
        fx = sc.get("x", 0.5); fy = sc.get("y", 0.5)
        vf = (f"scale=3240:-2,zoompan=z='{z0}+({z1}-{z0})*on/{n}':"
              f"x='max(0,min(iw-iw/zoom,iw*{fx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{fy}-ih/zoom/2))':"
              f"d={n}:s={W}x{H}:fps={FPS}")
        out = os.path.join(tmp, f"p{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", os.path.join(proj, sc["bild"]),
                        "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                        "-pix_fmt", "yuv420p", out], check=True)
        parts.append(out)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    ass = os.path.join(tmp, "subs.ass")
    build_ass(words, tempo, ass)
    out = os.path.join(proj, "video.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", os.path.join(proj, "stimme.mp3"),
                    "-vf", f"ass={ass}", "-af", f"atempo={tempo},apad=pad_dur=0.5",
                    "-map", "0:v", "-map", "1:a", "-t", f"{total:.2f}",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
    print(f"Fertig: {out} ({total:.1f} s)")


if __name__ == "__main__":
    main()
