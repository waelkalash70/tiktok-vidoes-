# Der Fremde Teil 1 "Der Fremde": baut index.html, hud.html, captions.html
# Aufruf: python3 -I tools/build.py <projekt>
import json, sys, html, os
root = sys.argv[1]
bt = json.load(open(f"{root}/build/beats.json"))
T, ende = bt["T"], bt["ende"]
st = {"sentences": bt["sentences"]}
ENDE = {"frage": "Was soll er tun?", "o1": "Ihn suchen", "o2": "Vergessen und weitermachen"}
R0 = [-0.3, 0.88, 0.05]; L0 = [0.3, 0.88, 0.05]
FACE = [-0.1, 1.38, -0.9]
C = dict(
    T=T, ende=ende, lip=bt["lip"], walk=[0.0, 4.0], exposure=1.0, hemi=0.75, sun=1.4, fill=1.1,
    cam=[[0, 0, 1.62, 3.6, 0.15, 1.42, -3, 50], [4.0, 0.02, 1.62, 0.6, *FACE, 42], [10.9, 0.02, 1.62, 0.6, *FACE, 42],
         [11.7, 0.02, 1.6, 0.55, -0.05, 1.2, -0.5, 48], [12.3, 0.02, 1.6, 0.55, -0.05, 1.25, -0.5, 48],
         [13.1, 1.05, 1.74, -0.25, 4.6, -3.5, -1.9, 55], [14.3, 1.1, 1.76, -0.3, 5.5, -4, -1.8, 50],
         [15.4, 0.02, 1.62, 0.6, *FACE, 42], [18.0, 0.02, 1.62, 0.6, *FACE, 42], [19.0, 0.0, 1.62, 0.6, 4.5, 1.3, -17.5, 30],
         [21.0, 0.0, 1.62, 0.6, 4.5, 1.3, -17.5, 30], [21.9, 0.02, 1.62, 0.6, *FACE, 42], [26.4, 0.02, 1.62, 0.6, *FACE, 42],
         [28.2, 0.02, 1.62, 0.6, -0.2, 1.3, -6, 44]],
    frb=[[0, 1.05, -2.4, 1.5708], [3.0, 1.05, -2.4, 1.5708], [3.5, 1.0, -2.3, 0.6], [4.6, -0.25, -0.9, 0], [10.8, -0.25, -0.9, 0],
         [11.4, -0.2, -0.3, 0], [12.1, -0.2, -0.3, 0], [12.45, -0.2, -0.3, 1.45], [13.6, -0.2, -0.3, 1.45], [14.4, -0.2, -0.3, 0],
         [15.0, -0.25, -0.9, 0], [23.9, -0.25, -0.9, 0], [24.5, -0.2, -0.35, 0], [25.9, -0.2, -0.35, 0], [26.6, -0.25, -0.6, 3.1416],
         [31, -0.35, -6.2, 3.1416], [40.6, -0.45, -14.5, 3.1416]],
    frR=[[0, *R0], [11.1, *R0], [11.5, -0.15, 1.2, 0.4], [12.2, -0.2, 1.3, 0.25], [12.55, -0.25, 1.75, -0.25], [12.8, -0.15, 1.55, 0.6],
         [13.3, -0.3, 1.0, 0.3], [14.2, *R0]],
    frL=[[0, *L0], [4.4, *L0], [4.8, 0.18, 1.25, 0.38], [6.0, 0.18, 1.25, 0.38], [6.6, *L0], [21.8, *L0], [22.4, 0.05, 1.25, 0.2],
         [23.6, 0.05, 1.25, 0.2], [24.0, 0.28, 0.95, 0.12], [24.4, 0.28, 0.95, 0.12], [24.8, 0.15, 1.25, 0.4], [25.9, *L0]],
    grab=[11.45, 11.75, 12.0, 12.25], give=[24.8, 25.2, 25.5, 25.9],
    phoneT=[11.75, 12.8, 0, 13.9], splashAt=[5.5, -4.0, -1.8], noteT=[24.4, 25.25, 25.55],
    handL=[[0, -0.06, -0.175, -0.4, -0.45, 0.2, 0.05], [3.8, -0.06, -0.175, -0.4, -0.45, 0.2, 0.05], [4.6, -0.07, -0.2, -0.42, -0.6, 0.2, 0],
           [6.8, -0.07, -0.2, -0.42, -0.6, 0.2, 0], [7.3, -0.06, -0.13, -0.42, -0.4, 0.15, 0], [9.6, -0.06, -0.13, -0.42, -0.4, 0.15, 0],
           [10.3, -0.07, -0.2, -0.42, -0.6, 0.2, 0], [10.9, -0.07, -0.2, -0.42, -0.6, 0.2, 0], [11.4, -0.03, -0.12, -0.46, -0.9, 0.1, 0],
           [11.9, -0.03, -0.12, -0.46, -0.9, 0.1, 0], [12.4, -0.05, -0.5, -0.4, -0.9, 0.1, 0]],
    handR=[[0, 0.08, -0.5, -0.42, 0, 0, 0], [24.6, 0.08, -0.5, -0.42, 0, 0, 0], [25.1, 0.07, -0.15, -0.42, -0.2, -0.1, 0],
           [26.2, 0.08, -0.21, -0.45, -0.3, -0.1, 0], [30.8, 0.08, -0.21, -0.45, -0.3, -0.1, 0], [31.8, 0.03, -0.05, -0.5, 0.0, 0, -0.15]],
    noteOpen=[[0, 0], [32.0, 0], [32.9, 1]], busGo=18.3,
    # [t, hy, hx, gx, gy, lid, squint, wide, brow, ang]
    fh=[[0, 0, 0.35, 0, 0.5, 0.1, 0, 0, 0, 0.3], [2.8, 0, 0.35, 0, 0.5, 0.1, 0, 0, 0, 0.3], [3.3, -0.7, 0.0, -0.4, 0, 0, 0, 0.5, 0.5, 0.2],
        [4.6, 0, 0, 0, 0, 0, 0, 0.25, 0.5, 0.4], [6.4, 0, 0.05, 0, 0.1, 0, 0, 0, 0.3, 0.6], [9.9, 0, 0, 0, 0, 0, 0.35, 0, -0.1, -0.2],
        [11.3, 0, 0.3, 0, 0.8, 0.2, 0.1, 0, 0, 0.2], [12.3, 0, 0.15, 0, 0.3, 0, 0.2, 0, 0, 0], [13.2, 0, 0.45, 0, 0.7, 0, 0, 0, 0.2, 0.5],
        [14.6, 0, 0, 0, 0, 0, 0, 0, 0.3, 0.7], [15.6, 0, 0.15, 0, 0.5, 0.3, 0, 0, 0.2, 0.8], [18.2, 0, 0.2, 0.3, 0.5, 0.3, 0, 0, 0.2, 0.8],
        [21.6, 0, 0, 0, 0, 0, 0, 0, 0.45, 0.9], [24.4, 0, 0.25, 0.1, 0.7, 0.1, 0, 0, 0.3, 0.7], [25.8, 0, 0, 0, 0, 0.2, 0.15, 0, 0.3, 0.7],
        [26.6, 0, 0, 0, 0, 0, 0, 0, 0.2, 0.5]],
    blinks=[1.5, 5.6, 8.4, 10.5, 14.8, 17.0, 20.3, 23.1, 25.0, 28.0, 32.0, 36.0],
)
sfx = [("step.wav", x, 0.35, 0.5) for x in [0.3, 0.85, 1.4, 1.95, 2.5, 3.05, 3.6]] + [("step.wav", x, 0.35, 0.4) for x in [3.7, 4.1, 4.45, 11.0, 11.35, 14.6, 24.1]] \
    + [("step.wav", 26.7 + i * 0.37, 0.35, round(0.4 - i * 0.03, 2)) for i in range(12)] \
    + [("whoosh.wav", 12.5, 0.7, 0.7), ("splash.wav", 13.9, 1.6, 0.85), ("bus.wav", 17.9, 3.6, 0.55), ("paper.wav", 25.2, 0.9, 0.6), ("paper.wav", 32.0, 0.9, 0.7),
       ("heartbeat.wav", 33.2, 6.0, 0.45), ("hit.wav", 33.4, 2.5, 0.25)]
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
