# Schneidet Erzähler (Kevin) + Durchsage (Melissa, Lautsprecher-Filter) je Teil und platziert sie.
# Aufruf: python3 -I cut_parts.py  (im Ordner shared_bahn)
import json, subprocess, os
ROOT = "/home/user/tiktok-vidoes-/videos"
ANS = "ansage_a.mp3"
# Durchsage-Segmente (Take A): seg_start, seg_end, wort_start, wort_ende  ("/" wurde mitgesprochen → ausschneiden!)
A = {"A1": ("Nächster Halt: Ostbahnhof.", 0.0, 2.5, 0.133, 2.32),
     "A2": ("Endstation. Bitte alle aussteigen.", 3.5, 6.72, 3.68, 6.6),
     "A3": ("Bitte bleiben Sie sitzen.", 7.75, 9.62, 7.92, 9.6),
     "A4": ("Nächster Halt: Ihr Zuhause.", 10.7, 13.3, 10.88, 13.28),
     "A5": ("Zurückbleiben, bitte.", 14.3, 15.68, 14.4, 15.68)}
P = {
 1: {"dir": "2026-12-05_letzte-bahn-teil1", "take": "p1_a.mp3", "T": 40.6, "items": [
   ("s1", "Ich hab die letzte Bahn genommen.", 0.0, 1.95, 0.15, 0.08, 1.76),
   ("s2", "Das war ein Fehler.", 2.0, 3.55, 2.5, 2.37, 3.36),
   ("A1",), ("A1@", 4.6),
   ("s3", "…Sie hält nicht.", 3.6, 4.98, 10.8, 3.9, 4.8),
   ("s4", "Kein Netz. Und niemand hier.", 5.0, 7.5, 13.2, 5.19, 7.36),
   ("s5", "Moment… im nächsten Wagen sitzen Leute.", 7.52, 10.45, 17.8, 8.03, 10.32),
   ("s6", "Die waren vorhin nicht da.", 10.47, 12.15, 21.4, 10.7, 12.04),
   ("s7", "…sie sehen mich alle an.", 12.17, 13.68, 27.6, 12.32, 13.68),
   ("A2@", 30.2)]},
 2: {"dir": "2026-12-06_letzte-bahn-teil2", "take": "p2_b.mp3", "T": 37.4, "items": [
   ("s1", "Ich bleib sitzen.", 0.0, 1.45, 0.4, 0.08, 1.28),
   ("s2", "Die Türen gehen zu. Wir fahren weiter.", 1.5, 4.3, 2.6, 1.66, 4.16),
   ("s3", "Eine Nachricht. Unbekannt.", 4.4, 6.65, 7.4, 4.48, 6.52),
   ("A3@", 11.2),
   ("s4", "…Wem soll ich glauben?", 6.7, 8.33, 13.8, 6.88, 8.2),
   ("s5", "Die Lichter gehen aus. Wagen für Wagen.", 8.35, 11.2, 18.6, 8.48, 11.08),
   ("A4@", 23.5),
   ("s6", "…woher wissen die, wo ich wohne?", 11.25, 13.12, 27.0, 11.36, 13.12)]},
 3: {"dir": "2026-12-07_letzte-bahn-teil3", "take": "p3_b.mp3", "T": 37.4, "items": [
   ("s1", "Ich steig aus.", 0.0, 1.42, 0.3, 0.08, 1.32),
   ("s2", "Das ist meine Station. Aber irgendwas ist falsch.", 1.45, 5.4, 4.4, 1.6, 5.28),
   ("s3", "Die Uhr… läuft rückwärts.", 5.45, 7.8, 10.0, 5.6, 7.68),
   ("A5@", 13.2),
   ("s4", "…Da drin. Das bin ich.", 7.85, 10.08, 19.8, 8.05, 9.96),
   ("s5", "Eine neue Nachricht.", 10.1, 11.66, 25.6, 10.24, 11.56),
   ("s6", "…von meiner eigenen Nummer.", 11.7, 13.36, 28.6, 11.84, 13.36)]}}
for n, cfg in P.items():
    d = f"{ROOT}/{cfg['dir']}"; os.makedirs(f"{d}/assets/audio", exist_ok=True); os.makedirs(f"{d}/build", exist_ok=True)
    fil, mix, sent = [], [], []
    for it in cfg["items"]:
        if len(it) == 1: continue
        if it[0].endswith("@"):
            k = it[0][:-1]; txt, a, b, ws, we = A[k]; p = it[1]; src = 1; kind = "ansage"
            post = ",highpass=f=280,lowpass=f=3600,aecho=0.8:0.55:45|95:0.35|0.22,volume=1.25"
        else:
            k, txt, a, b, p, ws, we = it; src = 0; kind = "ich"; post = ""
        i = len(mix); d_ = b - a; ms = int(p * 1000)
        fil.append(f"[{src}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d_-0.06:.3f}:d=0.06{post},adelay={ms}|{ms}[v{i}]")
        mix.append(f"[v{i}]")
        sent.append({"id": k, "kind": kind, "text": txt, "start": round(ws - a + p, 3), "end": round(min(we, b) - a + p, 3)})
    fil.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad=whole_dur={cfg['T']+0.5},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cfg["take"], "-i", ANS, "-filter_complex", ";".join(fil), "-map", "[out]", "-ar", "48000", "-ac", "2", f"{d}/assets/audio/voice.wav"], check=True)
    sent.sort(key=lambda s: s["start"])
    json.dump({"lead": 0.0, "T": cfg["T"], "sentences": sent}, open(f"{d}/build/sentences_story.json", "w"), ensure_ascii=False, indent=1)
    print(n, [(s["id"], s["start"], s["end"]) for s in sent])
