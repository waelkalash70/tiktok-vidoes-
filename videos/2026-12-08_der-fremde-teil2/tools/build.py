# Der Fremde Teil 2 "Die Spur": baut index.html, hud.html, captions.html
# Aufruf: python3 -I tools/build.py <projekt>
import json, sys, html, os
root = sys.argv[1]
bt = json.load(open(f"{root}/build/beats.json"))
T, ende = bt["T"], bt["ende"]
st = {"sentences": bt["sentences"]}
ENDE = {"frage": "Was soll er tun?", "o1": "Zur Polizei gehen", "o2": "Selbst eine Falle stellen"}
C = dict(
    T=T, ende=ende, lip=bt["lip"],
    cam=[[0, 0.12, 1.62, 1.7, 0.2, 1.33, -0.4, 44], [2.6, 0.12, 1.62, 1.62, 0.22, 1.32, -0.4, 44],
         [7.0, 0.27, 1.33, 0.8, 0.5, 1.295, -0.08, 40], [13.0, 0.27, 1.33, 0.8, 0.5, 1.295, -0.08, 40],
         [14.6, 0.1, 1.55, 1.15, 0.1, 1.1, 0.2, 44], [17.8, 0.1, 1.55, 1.15, 0.1, 1.1, 0.2, 44],
         [19.4, 0.05, 1.6, 1.0, -0.05, 1.6, -0.7, 34], [24.8, 0.05, 1.6, 1.0, -0.05, 1.6, -0.7, 34],
         [26.4, 0.02, 1.5, 0.78, 0.0, 1.0, 0.32, 36], [31.3, 0.02, 1.5, 0.78, 0.0, 1.0, 0.32, 36],
         [33.6, 0.03, 1.55, 0.85, -0.05, 1.58, -0.7, 34]],
    # [t, hy, hz, hx, gx, gy, lid, squint, wide, brow, browL, browR, ang, smile]
    oma=[[0, 0.45, 0, 0.25, 0.5, 0.4, 0, 0, 0, 0.1, 0, 0, 0, 0.3], [2.6, 0.0, 0, 0.02, 0, 0, 0, 0, 0, 0.15, 0, 0, 0, 0.4],
         [5.0, 0.4, 0, 0.2, 0.5, 0.35, 0, 0.2, 0, 0, 0, 0, 0, 0.2], [13.0, 0.4, 0, 0.2, 0.5, 0.35, 0, 0.2, 0, 0, 0, 0, 0, 0.1],
         [14.0, 0.05, 0, 0.28, 0, 0.7, 0, 0, 0, 0.2, 0, 0, 0, 0], [16.0, 0.05, 0.05, 0.25, 0, 0.6, 0, 0, 0.6, 0.6, 0, 0, 0.2, -0.1],
         [18.6, 0.0, 0.14, 0.02, 0, -0.1, 0, 0.7, 0, 0.1, 0.6, -0.3, -0.4, 0.05], [21.2, 0.0, 0.12, 0.0, 0, 0, 0, 0.45, 0, 0.3, 0.3, 0, -0.1, 0.1],
         [23.6, 0.0, 0.04, -0.02, 0, -0.05, 0, 0, 0.5, 0.7, 0, 0, 0.5, -0.1], [25.0, -0.1, 0, 0.35, -0.1, 0.7, 0, 0, 0, 0.3, 0, 0, 0.3, 0],
         [27.0, 0.0, 0, 0.02, 0, 0, 0, 0, 0.1, 0.4, 0, 0, 0.7, -0.3], [33.0, 0.02, -0.08, 0.0, 0, 0, 0, 0, 0.15, 0.45, 0, 0, 0.8, -0.35]],
    blinks=[1.6, 4.9, 8.6, 12.2, 16.3, 19.1, 22.0, 25.7, 28.7, 31.2, 33.3],
    omaHands=[[0, 0.3, 1.2, -0.08, -0.25, 1.04, -0.42], [1.3, 0.3, 1.2, -0.08, -0.25, 1.04, -0.42], [2.3, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42],
              [24.6, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42], [25.0, 0.15, 1.04, -0.42, -0.12, 1.045, -0.3], [26.2, 0.15, 1.04, -0.42, 0.0, 1.045, 0.04],
              [27.4, 0.15, 1.04, -0.42, -0.25, 1.04, -0.42]],
    monYaw=[[0, 1.0], [1.4, -0.28]],
    bon=[[0, -0.12, -0.3, 0], [24.8, -0.12, -0.3, 0], [24.81, -0.12, -0.3, 1], [25.0, -0.12, -0.3, 1], [26.2, 0.0, 0.06, 1]],
    cctv=[[0, 46, -0.2, 1.0, 0.6], [7.2, 46, -0.2, 1.0, 0.6], [8.8, 6, 0.18, 0.72, 0.76], [11.0, 6, 0.18, 0.72, 0.76], [12.0, 15, -0.15, 1.62, 0.78]],
    zoomLabel=[[0, ""], [7.6, "ZOOM 5x"], [11.2, "ZOOM 3x"]],
    fr=[[0, -0.2, 0.25, 0], [3.8, -0.25, 0.35, 0], [4.6, -0.25, 0.35, 1], [6.8, -0.25, 0.3, 1], [7.4, -0.2, 0.25, 0], [12.1, -0.2, 0.25, 0], [12.7, 1.0, -0.4, 0]],
    lookUp=12.3,
    hand=[[0, 0, 0], [13.4, 0, 0], [14.6, 1, 0.3], [17.6, 1, 0.1], [18.4, 0, 0]], handUp=14.6,
)
sfx = [("heartbeat.wav", 14.9, 6.0, 0.55), ("hit.wav", 15.35, 2.5, 0.45), ("hit.wav", 12.5, 2.5, 0.3)]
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
