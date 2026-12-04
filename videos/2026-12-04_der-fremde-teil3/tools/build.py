# Der Fremde Teil 3 "Die Auflösung": baut index.html, hud.html, captions.html
# Aufruf: python3 -I tools/build.py <projekt>
import json, sys, html, os
root = sys.argv[1]
bt = json.load(open(f"{root}/build/beats.json"))
T, ende = bt["T"], bt["ende"]
st = {"sentences": bt["sentences"]}
ENDE = {"frage": "Was würdest du tun?", "o1": "Das Handy wieder wegwerfen", "o2": "Etwas anderes tun"}
R0 = [-0.3, 0.88, 0.05]; L0 = [0.3, 0.88, 0.05]
FACE = [0.95, 1.38, -2.3]
YAW = -0.545
C = dict(
    T=T, ende=ende, lip=bt["lip"], walk=[0.0, 4.4], exposure=1.0, hemi=0.75, sun=1.4, fill=1.1,
    cam=[[0, 0, 1.62, 3.6, 0.6, 1.5, -3, 50], [4.4, 0.15, 1.62, -0.9, *FACE, 42], [10.6, 0.15, 1.62, -0.9, *FACE, 42],
         [13.8, 0.3, 1.62, -1.15, 0.95, 1.42, -2.3, 36], [26.8, 0.3, 1.62, -1.15, 0.95, 1.42, -2.3, 36],
         [27.6, 0.2, 1.62, -1.0, 0.8, 1.3, -2.0, 42], [31.8, 0.2, 1.62, -1.0, 0.8, 1.3, -2.0, 42], [32.8, 0.2, 1.6, -1.0, 0.5, 0.3, -1.7, 44], [37.0, 0.2, 1.6, -1.0, 0.5, 0.3, -1.7, 44], [38.6, 0.2, 1.62, -1.0, 1.1, 1.3, -2.8, 44]],
    frb=[[0, 1.05, -2.4, 1.5708], [4.2, 1.05, -2.4, 1.5708], [5.2, 1.0, -2.3, YAW], [27.0, 1.0, -2.3, YAW], [27.6, 0.75, -1.85, YAW],
         [31.5, 0.75, -1.85, YAW], [32.2, 1.0, -2.3, YAW]],
    frR=[[0, *R0], [7.4, *R0], [7.9, -0.1, 1.3, 0.35], [10.4, -0.1, 1.3, 0.35], [10.9, *R0], [26.6, *R0], [27.0, -0.25, 1.0, 0.15],
         [27.3, -0.25, 1.0, 0.15], [27.9, -0.1, 1.25, 0.4], [28.9, -0.1, 1.25, 0.4], [30.6, *R0]],
    frL=[[0, *L0], [10.9, *L0], [11.3, 0.06, 1.58, 0.16], [11.5, 0.06, 1.58, 0.16], [12.3, 0.1, 1.36, 0.2], [12.9, *L0],
         [16.6, *L0], [17.2, 0.05, 1.2, 0.22], [20.2, 0.05, 1.2, 0.22], [20.8, *L0]],
    scarf=[[0, -0.085, 1.0], [11.45, -0.085, 1.0], [12.3, -0.2, 1.12]],
    give=[28.9, 29.3, 29.8, 30.3], watchT=[27.0, 29.45, 29.8], kcHand=[7.45, 10.85], vanish=34.6, busGo=1.0,
    handR=[[0, 0.08, -0.5, -0.42, 0, 0, 0], [28.6, 0.08, -0.5, -0.42, 0, 0, 0], [29.2, 0.07, -0.15, -0.42, -0.2, -0.1, 0],
           [30.4, 0.08, -0.21, -0.45, -0.3, -0.1, 0], [31.6, 0.08, -0.21, -0.45, -0.3, -0.1, 0], [32.6, 0.02, -0.09, -0.34, 0, 0, -0.1],
           [37.0, 0.02, -0.09, -0.34, 0, 0, -0.1], [37.9, 0.08, -0.5, -0.42, 0, 0, 0]],
    # [t, hy, hx, gx, gy, lid, squint, wide, brow, ang, smile]
    fh=[[0, 0, 0.3, 0, 0.5, 0.15, 0, 0, 0, 0.3, 0], [4.0, 0, 0.3, 0, 0.5, 0.15, 0, 0, 0, 0.3, 0], [4.8, -0.6, 0.05, -0.3, 0, 0.1, 0, 0, 0.2, 0.4, 0],
        [5.4, 0, 0, 0, 0, 0.2, 0, 0, 0.1, 0.4, 0], [7.8, 0, 0, 0, 0, 0.25, 0, 0, 0.15, 0.5, 0], [10.8, 0, 0.15, 0, 0.3, 0.25, 0, 0, 0.1, 0.5, 0],
        [12.6, 0, 0, 0, 0, 0.15, 0, 0, 0.25, 0.6, 0.25], [16.6, 0, 0, 0, 0, 0.2, 0, 0, 0.3, 0.8, 0], [21.6, 0, 0, 0, 0, 0.15, 0, 0, 0.25, 0.5, 0.1],
        [24.6, 0, 0, 0, 0, 0.25, 0.2, 0, 0.1, 0.4, 0.55], [27.4, 0, 0.05, 0, 0.1, 0.15, 0, 0, 0.15, 0.3, 0.15], [29.0, 0, 0.2, 0, 0.6, 0.15, 0, 0, 0.15, 0.4, 0.1],
        [30.6, 0, 0, 0, 0, 0.2, 0, 0, 0.2, 0.5, 0.35]],
    blinks=[2.0, 6.1, 9.4, 12.9, 15.2, 19.4, 23.0, 26.6, 30.9, 33.5],
)
sfx = [("step.wav", x, 0.35, 0.5) for x in [0.3, 0.85, 1.4, 1.95, 2.5, 3.05, 3.6, 4.1]] + [("step.wav", x, 0.35, 0.4) for x in [4.6, 5.0, 27.1, 27.45, 31.6, 31.95]] \
    + [("bus.wav", 0.6, 3.6, 0.45), ("heartbeat.wav", 11.0, 6.0, 0.5), ("cloth.wav", 11.5, 0.8, 0.7), ("hit.wav", 12.3, 2.5, 0.4),
       ("tick.wav", 29.6, 0.3, 0.6), ("hit.wav", 33.3, 2.5, 0.2)]
tags = [f'      <audio id="sfx{i}" src="assets/sfx/{s}" data-start="{a}" data-duration="{d}" data-volume="{v}" data-track-index="{6 + i}"></audio>' for i, (s, a, d, v) in enumerate(sfx)]
idx = open(f"{root}/tools/scene.tpl.html").read().replace("__D__", str(T)).replace("__CFG__", json.dumps(C, ensure_ascii=False)).replace("__SFX__", "\n".join(tags))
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
    if False:
        inner = f'<div class="lab">DURCHSAGE</div><span id="capt{i}" class="t a">{html.escape(s["text"])}</span>'
    else:
        inner = f'<span id="capt{i}" class="t{" o" if s["kind"] == "oma" else ""}">{html.escape(s["text"])}</span>'
    items.append(f'    <div id="cap{i}" class="cap clip" data-start="{round(st0,3)}" data-duration="{du}" data-track-index="0"><div class="w">{inner}</div></div>')
cap = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 124px; width: 650px; top: 1010px; height: 236px; display: flex; align-items: flex-end; justify-content: center; text-align: center; }}
    .t {{ display: inline-block; font-family: "Nunito"; font-weight: 900; font-size: 58px; line-height: 1.12; color: #fff;
      -webkit-text-stroke: 7px #000; paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,.8); }}
    .t.o {{ color: #ffd27a; }}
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
print("T =", T, "ende =", ende)

# Karaoke-Untertitel ersetzen die Satz-Untertitel (User-Wunsch 2026-12-03)
import subprocess
subprocess.run([sys.executable, "-I", f"{root}/tools/captions_karaoke.py", root], check=True)
