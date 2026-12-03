# Der Fremde Teil 2 "Die Spur": baut index.html, hud.html, captions.html
# Aufruf: python3 -I tools/build.py <projekt>
import json, sys, html, os
root = sys.argv[1]
bt = json.load(open(f"{root}/build/beats.json"))
T, ende = bt["T"], bt["ende"]
st = {"sentences": bt["sentences"]}
ENDE = {"frage": "Was soll er tun?", "o1": "Zur Polizei gehen", "o2": "Selbst eine Falle stellen"}
C = dict(
    T=T, ende=ende, lip=bt["lip"], walk=[0.0, 2.5],
    cam=[[0, -0.55, 1.62, 2.35, -0.1, 1.45, -0.7, 50], [2.6, 0.08, 1.62, 1.45, -0.05, 1.5, -0.7, 44],
         [4.2, 0.05, 1.6, 1.05, -0.05, 1.43, -0.7, 36], [11.3, 0.05, 1.6, 1.05, -0.05, 1.43, -0.7, 36],
         [13.8, 0.27, 1.33, 0.8, 0.5, 1.295, -0.08, 40], [24.4, 0.27, 1.33, 0.8, 0.5, 1.295, -0.08, 40],
         [25.6, 0.1, 1.55, 1.15, 0.1, 1.1, 0.2, 44], [28.6, 0.1, 1.55, 1.15, 0.1, 1.1, 0.2, 44],
         [30.0, 0.05, 1.6, 1.0, -0.05, 1.43, -0.7, 36], [34.8, 0.05, 1.6, 1.0, -0.05, 1.43, -0.7, 36],
         [36.2, 0.02, 1.5, 0.78, 0.0, 1.0, 0.32, 36], [40.2, 0.02, 1.5, 0.78, 0.0, 1.0, 0.32, 36],
         [42.4, 0.03, 1.58, 0.85, -0.05, 1.43, -0.7, 36]],
    # [t, hy, hz, hx, gx, gy, lid, squint, wide, brow, browL, browR, ang, smile]
    oma=[[0, 0.2, 0, 0.25, 0, 0.6, 0, 0, 0, 0, 0, 0, 0, 0.1], [1.2, 0.0, 0, 0.0, 0, -0.05, 0, 0, 0.4, 0.5, 0, 0, 0, 0.45],
         [3.6, 0.0, 0.1, 0.0, 0, 0, 0, 0.4, 0, 0.2, 0.4, 0, 0, 0.3], [6.2, 0.0, 0.06, 0.0, 0, 0, 0, 0, 0.3, 0.6, 0, 0, 0.4, 0.1],
         [9.6, 0.0, -0.08, 0.0, 0, 0, 0, 0.35, 0, 0.1, 0.6, -0.3, -0.4, 0.1], [11.0, 0.0, -0.05, 0.0, 0.2, 0, 0, 0.2, 0, 0.1, 0.3, 0, -0.2, 0.15],
         [11.8, 0.45, 0, 0.25, 0.5, 0.4, 0, 0, 0, 0.1, 0, 0, 0, 0.1], [14.5, 0.3, 0, 0.15, 0.3, 0.2, 0, 0.2, 0, 0, 0, 0, 0, 0.05],
         [24.0, 0.3, 0, 0.15, 0.3, 0.2, 0, 0.2, 0, 0, 0, 0, 0, 0.05], [25.0, 0.05, 0, 0.28, 0, 0.7, 0, 0, 0, 0.2, 0, 0, 0, 0],
         [26.8, 0.05, 0.05, 0.25, 0, 0.6, 0, 0, 0.6, 0.6, 0, 0, 0.2, -0.1], [29.6, 0.0, 0, 0.02, 0, 0, 0, 0, 0.1, 0.35, 0, 0, 0.3, 0.15],
         [31.0, -0.05, 0, 0.25, -0.1, 0.6, 0, 0, 0, 0.3, 0, 0, 0.2, 0.1], [32.6, 0.0, 0.05, 0.0, 0, 0, 0, 0, 0.2, 0.5, 0, 0, 0.5, 0.05],
         [37.0, 0.0, 0, 0.02, 0, 0, 0, 0, 0.1, 0.4, 0, 0, 0.7, -0.3], [42.0, 0.02, -0.08, 0.0, 0, 0, 0, 0, 0.15, 0.45, 0, 0, 0.8, -0.35]],
    blinks=[1.0, 4.6, 7.9, 10.6, 13.9, 18.2, 22.5, 26.9, 29.6, 33.6, 37.2, 39.9, 42.3],
    omaHands=[[0, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42], [11.0, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42], [11.4, 0.3, 1.2, -0.08, -0.25, 1.04, -0.42],
              [12.8, 0.3, 1.2, -0.08, -0.25, 1.04, -0.42], [13.6, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42],
              [30.2, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42], [30.5, 0.15, 1.04, -0.42, -0.12, 1.045, -0.3], [31.7, 0.15, 1.04, -0.42, 0.0, 1.045, 0.04],
              [32.8, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42]],
    monYaw=[[0, 1.0], [11.4, 1.0], [12.8, -0.28]],
    bon=[[0, -0.12, -0.3, 0], [30.3, -0.12, -0.3, 0], [30.31, -0.12, -0.3, 1], [30.5, -0.12, -0.3, 1], [31.7, 0.0, 0.06, 1]],
    cctv=[[0, 46, -0.2, 1.0, 0.6], [17.2, 46, -0.2, 1.0, 0.6], [18.8, 6, 0.18, 0.72, 0.76], [22.0, 6, 0.18, 0.72, 0.76], [23.0, 15, -0.15, 1.62, 0.78]],
    zoomLabel=[[0, ""], [17.6, "ZOOM 5x"], [22.2, "ZOOM 3x"]],
    fr=[[0, -0.2, 0.25, 0], [14.8, -0.25, 0.35, 0], [15.6, -0.25, 0.35, 1], [17.0, -0.25, 0.3, 1], [17.6, -0.2, 0.25, 0], [23.1, -0.2, 0.25, 0], [23.7, 1.0, -0.4, 0]],
    lookUp=23.3,
    hand=[[0, 0, 0], [24.6, 0, 0], [25.8, 1, 0.3], [28.6, 1, 0.1], [29.4, 0, 0]], handUp=25.8,
)
sfx = [("bell.wav", 0.05, 2.0, 0.8), ("step.wav", 0.45, 0.35, 0.6), ("step.wav", 1.0, 0.35, 0.6), ("step.wav", 1.55, 0.35, 0.6), ("step.wav", 2.1, 0.35, 0.6), ("heartbeat.wav", 25.4, 6.0, 0.55), ("hit.wav", 26.1, 2.5, 0.45), ("hit.wav", 23.5, 2.5, 0.3)]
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
