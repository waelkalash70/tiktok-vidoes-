# Letzte Bahn (Trilogie): baut index.html, hud.html, captions.html + Fahrgeräusch für einen Teil.
# Aufruf: python3 -I shared_bahn/build_bahn.py <1|2|3>
import json, sys, html, os, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
PART = int(sys.argv[1])
DIRS = {1: "2026-12-05_letzte-bahn-teil1", 2: "2026-12-06_letzte-bahn-teil2", 3: "2026-12-07_letzte-bahn-teil3"}
root = os.path.join(HERE, "..", DIRS[PART])
st = json.load(open(f"{root}/build/sentences_story.json"))
S = {s["id"]: s for s in st["sentences"]}
T = st["T"]
PI2 = 1.5708
SEAT = [-1.0, 1.2, 0.3]
WIN = [-1.57, 0.02, 62]          # Blick aus dem Fenster gegenüber
LED = [-1.5, 0.36, 55]           # Blick hoch zur Anzeige
FRONT = [-0.157, 0.05, 34]       # Blick durch die Stirntür in den nächsten Wagen
DOOR = [-0.62, 0.0, 58]          # Blick zur Tür (Bahnsteigseite)
PHONE = [-1.57, -0.05, 62]
def k(a, b, pos, view): return [a, b, *pos, *view]

if PART == 1:
    C = dict(
        vEnv=[[0, 13], [30.9, 13], [34.2, 0]],
        stations=[{"name": "OSTBAHNHOF", "type": "dark", "at": 9.0}, {"name": "ENDSTATION", "type": "black", "at": 34.2, "signs": [-3.2]}],
        doorsAnim=[[34.4, 35.2, 1]],
        led=[[0, "U5  Letzte Fahrt"], [4.4, "Nächster Halt: Ostbahnhof"], [12.0, "~Nächster Halt: Ostbahnhof"], [29.6, "Endstation"]],
        phoneUI={"mode": "lock", "time": "00:13", "date": "Samstag, 5. Dezember"},
        phone=[[12.6, 16.0]],
        leute=14.0, koepfe=24.6, amFenster=999, nPass=10, fear=24.6,
        lightsOut=[], platOut=None, clock=None, dbl=None,
        cam=[k(0, 0, SEAT, [-0.157, 0.06, 62]), k(3.9, 4.6, SEAT, LED), k(7.4, 8.4, SEAT, WIN), k(11.9, 12.5, SEAT, PHONE),
             k(16.3, 17.5, SEAT, FRONT), k(23.0, 26.0, SEAT, [-0.157, 0.05, 21]), k(31.4, 32.6, SEAT, DOOR)],
        ende=36.0,
    )
    ENDE = {"frage": "Was soll er tun?", "o1": "Aussteigen", "o2": "Sitzen bleiben"}
    sfx = [("brake.wav", 31.0, 3.0, 0.8), ("whoosh.wav", 8.2, 2.5, 0.9), ("hit.wav", 25.0, 2.5, 0.85), ("heartbeat.wav", 18.0, 6.0, 0.6),
           ("heartbeat.wav", 24.4, 6.0, 0.8), ("drone.wav", 26.0, 3.0, 0.5), ("doorbeep.wav", 33.9, 1.5, 0.7), ("doors.wav", 34.4, 1.2, 0.8)]
elif PART == 2:
    C = dict(
        vEnv=[[0, 0], [3.0, 0], [6.0, 13], [28.5, 13], [31.4, 0]],
        stations=[{"name": "ENDSTATION", "type": "black", "S": 0, "signs": [-3.2]}, {"name": "LINDENHOF", "type": "red", "at": 31.4, "clock": True}],
        doorsAnim=[[-1, -0.5, 1], [1.9, 2.7, -1], [31.6, 32.3, 1]],
        led=[[0, "Endstation"], [3.0, "~Fahrt ins Depot"], [10.9, "Bitte sitzen bleiben"], [23.2, "Nächster Halt: Ihr Zuhause"], [29.5, "LINDENHOF"]],
        phoneUI={"mode": "chat", "time": "00:31", "contact": "Unbekannt", "sub": "keine Nummer", "avatar": "?", "red": True,
                 "msgs": [[6.2, ["Steig beim nächsten", "Halt aus."], False], [8.9, ["Egal, was die", "Durchsage sagt."], False]]},
        phone=[[5.6, 10.4], [13.7, 15.8]],
        leute=-1, koepfe=-10, amFenster=24.0, nPass=10, fear=17.0,
        lightsOut=[[17.0, -1, -9, 9], [17.6, 1, -9, 9], [19.0, 0, -5, -4], [20.5, 0, -2, 2], [22.0, 0, 4, 5]], platOut=None,
        clock=[13, 999, 0], dbl=None,
        cam=[k(0, 0, SEAT, DOOR), k(2.9, 3.9, SEAT, WIN), k(4.9, 5.5, SEAT, PHONE), k(10.4, 11.1, SEAT, LED), k(13.0, 13.6, SEAT, PHONE),
             k(16.0, 16.9, SEAT, [-0.157, 0.05, 40]), k(18.4, 19.2, SEAT, [-0.12, 0.16, 62]), k(22.4, 23.2, SEAT, LED),
             k(25.4, 26.4, SEAT, [-0.157, 0.05, 30]), k(29.4, 30.6, SEAT, DOOR)],
        ende=32.8,
    )
    ENDE = {"frage": "Wem soll er glauben?", "o1": "Der Nachricht", "o2": "Der Durchsage"}
    sfx = [("doorbeep.wav", 1.2, 1.5, 0.7), ("doors.wav", 1.9, 1.2, 0.8), ("vibrate.wav", 5.4, 0.9, 0.8), ("vibrate.wav", 8.1, 0.9, 0.8),
           ("hit.wav", 17.0, 2.5, 0.6), ("hit.wav", 19.0, 2.5, 0.6), ("hit.wav", 20.5, 2.5, 0.7), ("hit.wav", 22.0, 2.5, 0.75),
           ("heartbeat.wav", 18.0, 6.0, 0.7), ("drone.wav", 25.8, 3.0, 0.6), ("heartbeat.wav", 26.0, 6.0, 0.85), ("breath.wav", 26.8, 1.6, 0.7),
           ("brake.wav", 28.5, 3.0, 0.8), ("doors.wav", 31.6, 1.2, 0.8)]
else:
    PLAT = [2.6, 1.6, -3.2]
    C = dict(
        vEnv=[[0, 0]],
        vTrain=[[0, 0], [17.0, 0], [17.4, 0.8], [22.3, 0.8], [25.5, 15]],
        stations=[{"name": "LINDENHOF", "type": "red", "S": 0, "clock": True}],
        doorsAnim=[[-1, -0.5, 1], [14.4, 15.0, -1]],
        led=[[0, "LINDENHOF"], [13.0, "Zurückbleiben bitte"]],
        phoneUI={"mode": "chat", "time": "00:13", "contact": "Du", "sub": "Meine Nummer", "avatar": "D", "red": True,
                 "msgs": [[25.9, ["Du hättest sitzen", "bleiben sollen."], True]]},
        phone=[[25.0, 29.7]],
        leute=999, koepfe=999, amFenster=999, nPass=0, fear=19.5,
        lightsOut=[], platOut=[30.3, 32.6], clock=[13, 9.6, 0.35], dbl=[14.4, 20.3], dblZ=-0.44,
        cam=[k(0, 0, SEAT, DOOR), k(0.5, 1.8, [0.6, 1.6, -3.0], [-1.3, 0.0, 62]), k(1.8, 3.6, PLAT, [-1.57, 0.12, 60]),
             k(4.2, 5.4, PLAT, [-1.57, 0.2, 52]), k(8.3, 9.4, PLAT, [-1.57, 0.46, 38]), k(14.6, 16.6, PLAT, [1.57, 0.02, 58]),
             k(19.3, 20.4, [2.2, 1.6, -3.2], [1.57, 0.02, 44]), k(23.2, 24.4, PLAT, [1.2, 0.0, 60]), k(24.4, 24.9, PLAT, [1.2, -0.05, 62]),
             k(29.6, 30.4, PLAT, [0.0, 0.08, 62])],
        ende=32.8,
    )
    ENDE = {"frage": "Was soll er tun?", "o1": "Zurückschreiben", "o2": "Der Bahn nachrennen"}
    sfx = [("step.wav", 0.9, 0.35, 0.8), ("step.wav", 1.5, 0.35, 0.8), ("step.wav", 2.1, 0.35, 0.8), ("step.wav", 2.7, 0.35, 0.8), ("step.wav", 3.3, 0.35, 0.8),
           ("drone.wav", 9.5, 3.0, 0.5), ("doorbeep.wav", 13.9, 1.5, 0.7), ("doors.wav", 14.4, 1.2, 0.8),
           ("heartbeat.wav", 17.5, 6.0, 0.75), ("hit.wav", 20.6, 2.5, 0.95), ("breath.wav", 21.2, 1.6, 0.7), ("whoosh.wav", 23.4, 2.5, 0.9),
           ("vibrate.wav", 24.6, 0.9, 0.8), ("heartbeat.wav", 27.0, 6.0, 0.8), ("hit.wav", 28.7, 2.5, 0.8)]
    sfx += [("tick.wav", 9.6 + i * 0.5, 0.12, 0.9) for i in range(7)]
C["T"] = T
ende = C["ende"]
# Gong vor jeder Durchsage
for s in st["sentences"]:
    if s["kind"] == "ansage": sfx.append(("chime.wav", round(s["start"] - 1.55, 2), 2.6, 0.55))

# Fahrgeräusch: Lautstärke folgt der Geschwindigkeit
def piece(keys, scale, base):
    e = f"{keys[-1][1]}"
    for (t0, v0), (t1, v1) in reversed(list(zip(keys, keys[1:]))):
        e = f"if(lt(t,{t1}),{v0}+({v1}-{v0})*(t-{t0})/{max(1e-3, t1 - t0)},{e})"
    e = f"if(lt(t,{keys[0][0]}),{keys[0][1]},{e})"
    return f"{base}+{scale}*({e})"
vk = C.get("vTrain") if PART == 3 else C["vEnv"]
expr = piece(vk, 0.8 / 13, 0.18 if PART != 3 else 0.08)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{root}/assets/sfx_bahn/rumble.wav", "-t", str(T),
                "-af", f"volume='{expr}':eval=frame", f"{root}/assets/sfx_bahn/rumble_part.wav"], check=True)
sfx.insert(0, ("rumble_part.wav", 0, T, 0.9))

tags = [f'      <audio id="sfx{i}" src="assets/sfx_bahn/{s}" data-start="{round(max(0, a), 3)}" data-duration="{d}" data-volume="{v}" data-track-index="{4 + i % 4}"></audio>'
        for i, (s, a, d, v) in enumerate(sfx)]
os.makedirs(f"{root}/tools", exist_ok=True); os.makedirs(f"{root}/compositions", exist_ok=True)
shutil.copy(f"{HERE}/bahn.tpl.html", f"{root}/tools/bahn.tpl.html"); shutil.copy(__file__, f"{root}/tools/build_bahn.py")
idx = open(f"{HERE}/bahn.tpl.html").read().replace("__D__", str(T)).replace("__CFG__", json.dumps(C, ensure_ascii=False)).replace("__SFX__", "\n".join(tags))
open(f"{root}/index.html", "w").write(idx)

B = {"ende": ende, "T": T}
BJ = json.dumps(B)
hud = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: "Nunito"; }}
    #ende {{ position: absolute; left: 124px; width: 650px; top: 600px; text-align: center; }}
    #ende .q {{ font-weight: 900; font-size: 66px; color: #ffd400; line-height: 1.1; }}
    #ende .o {{ display: flex; align-items: center; gap: 26px; margin: 30px auto 0; width: 560px; padding: 22px 30px; border-radius: 26px;
      background: rgba(255,255,255,0.08); border: 3px solid rgba(255,255,255,0.35); text-align: left; }}
    #ende .o b {{ flex: none; width: 78px; height: 78px; border-radius: 50%; background: #ff3b3b; color: #fff; font-weight: 900; font-size: 50px;
      display: flex; align-items: center; justify-content: center; }}
    #ende .o b.two {{ background: #3b7bff; }}
    #ende .o span {{ font-weight: 900; font-size: 44px; color: #fff; }}
    #ende .s {{ margin-top: 38px; font-weight: 800; font-size: 38px; color: #c9c9cf; line-height: 1.25; }}
  </style>
  <div id="root" data-composition-id="hud" data-width="1080" data-height="1920">
    <div id="ende" class="clip" data-start="{round(ende + 0.35, 2)}" data-duration="{round(T - ende - 0.35, 2)}" data-track-index="2"><div class="q">{ENDE['frage']}</div><div class="o o1"><b>1</b><span>{ENDE['o1']}</span></div><div class="o o2"><b class="two">2</b><span>{ENDE['o2']}</span></div><div class="s">Schreib 1 oder 2<br>in die Kommentare</div></div>
  </div>
  <script>
    (function () {{
      const B = {BJ};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#ende .q", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, B.ende + 0.6);
      tl.fromTo("#ende .o1", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, B.ende + 0.95);
      tl.fromTo("#ende .o2", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, B.ende + 1.2);
      tl.fromTo("#ende .s", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, B.ende + 1.55);
      tl.to({{}}, {{ duration: 0.01 }}, {T} - 0.01);
      window.__timelines["hud"] = tl;
    }})();
  </script>
</template>
"""
open(f"{root}/compositions/hud.html", "w").write(hud)

items = []; sl = st["sentences"]
for i, s in enumerate(sl):
    nxt = sl[i + 1]["start"] if i + 1 < len(sl) else s["end"] + 0.6
    st0 = max(0.0, s["start"] - 0.05); du = round(max(0.3, min(s["end"] + 0.35, nxt - 0.02) - st0), 3)
    if s["kind"] == "ansage":
        inner = f'<div class="lab">DURCHSAGE</div><span id="capt{i}" class="t a">{html.escape(s["text"])}</span>'
    else:
        inner = f'<span id="capt{i}" class="t">{html.escape(s["text"])}</span>'
    items.append(f'    <div id="cap{i}" class="cap clip" data-start="{round(st0,3)}" data-duration="{du}" data-track-index="0"><div class="w">{inner}</div></div>')
cap = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 124px; width: 650px; top: 1010px; height: 236px; display: flex; align-items: flex-end; justify-content: center; text-align: center; }}
    .t {{ display: inline-block; font-family: "Nunito"; font-weight: 900; font-size: 58px; line-height: 1.12; color: #fff;
      -webkit-text-stroke: 7px #000; paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,.8); }}
    .t.a {{ color: #ffab2e; }}
    .lab {{ display: block; margin: 0 auto 10px; font-family: "Inter"; font-weight: 900; font-size: 28px; letter-spacing: 6px; color: #ffab2e;
      -webkit-text-stroke: 4px #000; paint-order: stroke fill; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(items)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {json.dumps([[i, max(0.0, s["start"] - 0.05)] for i, s in enumerate(sl)])}.forEach(([i, t]) => tl.fromTo("#capt" + i, {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.12 }}, t));
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
"""
open(f"{root}/compositions/captions.html", "w").write(cap)
print("Teil", PART, "T =", T, "ende =", ende)
