# Story-Modus (23:47): Satz-Untertitel, Regel-Overlay, Teil-Endkarte. Keine Geldanzeige.
# Aufruf: python3 -I tools/build_story.py <projekt>
import json, sys, html
root = sys.argv[1]
st = json.load(open(f"{root}/build/sentences_story.json"))
L = st["lead"]
S = {s["id"]: {**s, "start": round(s["start"] + L, 3), "end": round(s["end"] + L, 3)} for s in st["sentences"]}

# Beats (Sekunden im Video) – 23:47 Teil 1
r = lambda x: round(x, 3)
B = {"msg1": 1.8}
B["wand"] = r(S["s2"]["end"] + 0.15); B["kratz"] = r(B["wand"] + 1.1); B["zurueck"] = r(B["kratz"] + 1.6)
B["klingel"] = r(S["s4"]["end"] + 0.4); B["regel"] = r(B["klingel"] + 1.4)
B["lauf"] = r(S["s5"]["end"] + 0.45); B["tuer"] = r(B["lauf"] + 2.2); B["spion"] = r(B["tuer"] + 0.5)
B["spionAus"] = r(S["s6"]["end"] + 0.5); B["msg3"] = r(B["spionAus"] + 0.9); B["dreh"] = r(B["msg3"] + 1.4)
B["glint"] = r(B["dreh"] + 3.6); B["weg"] = r(S["s7"]["start"] - 0.5); B["ende"] = r(S["s7"]["end"] + 0.45)
T = round(B["ende"] + 3.4, 2)
B["T"] = T
BJ = json.dumps(B)

sfx = []
def add(src, start, dur, vol, lane=4):
    sfx.append(f'      <audio id="sfx{len(sfx)}" src="assets/sfx_story/{src}" data-start="{round(max(0, start), 3)}" data-duration="{dur}" data-volume="{vol}" data-track-index="{lane}"></audio>')
add("room.wav", 0, T, 0.5, 4)
for k in ("msg1", "regel", "msg3"): add("vibrate.wav", B[k] - 0.95, 0.9, 0.75, 5)
add("scratch.wav", B["kratz"], 1.5, 0.8, 6)
add("doorbell.wav", B["klingel"], 1.95, 0.85, 6)
for i in range(4): add("step.wav", B["lauf"] + 0.75 + i * 0.38, 0.35, 0.6, 7 + i % 2)
add("heartbeat.wav", B["dreh"] - 0.3, 6.0, 0.8, 6)
add("hit.wav", B["glint"], 2.5, 0.9, 7)
add("drone.wav", B["weg"] - 0.1, 3.0, 0.55, 8)
add("breath.wav", B["spion"] + 0.3, 1.6, 0.6, 8)

idx = open(f"{root}/tools/story.tpl.html").read().replace("__D__", str(T)).replace("__BEATS__", BJ).replace("__SFX__", "\n".join(sfx))
open(f"{root}/index.html", "w").write(idx)

# HUD: Regel-Overlays oben, Kontostand, Endkarte
hud = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: "Nunito"; }}
    .rule {{ position: absolute; left: 124px; width: 400px; top: 296px; text-align: left; }}
    .rule .t {{ font-weight: 900; font-size: 70px; color: #ff3b3b; -webkit-text-stroke: 6px #000; paint-order: stroke fill; line-height: 1; }}
    .rule .s {{ margin-top: 8px; font-weight: 900; font-size: 38px; color: #fff; -webkit-text-stroke: 5px #000; paint-order: stroke fill; line-height: 1.15; }}
    #ende {{ position: absolute; left: 124px; width: 650px; top: 760px; text-align: center; }}
    #ende .t {{ font-weight: 900; font-size: 140px; color: #fff; -webkit-text-stroke: 8px #000; paint-order: stroke fill; }}
    #ende .s {{ font-weight: 800; font-size: 40px; color: #c9c9cf; }}
  </style>
  <div id="root" data-composition-id="hud" data-width="1080" data-height="1920">
    <div id="rule1" class="rule clip" data-start="{B['regel']}" data-duration="{round(B['spion'] - B['regel'], 2)}" data-track-index="0"><div class="t">REGEL</div><div class="s">Mach die Tür<br>NICHT auf.</div></div>
    <div id="ende" class="clip" data-start="{round(B['ende'] + 0.35, 2)}" data-duration="{round(T - B['ende'] - 0.35, 2)}" data-track-index="2"><div class="t">TEIL 2</div><div class="s">folgen, um es<br>nicht zu verpassen</div></div>
  </div>
  <script>
    (function () {{
      const B = {BJ};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#rule1 .t", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(3)", transformOrigin: "0% 50%" }}, B.regel);
      tl.fromTo("#rule1 .s", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, B.regel + 0.12);
      tl.fromTo("#ende .t", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "power3.out" }}, B.ende + 0.35);
      tl.fromTo("#ende .s", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, B.ende + 0.7);
      tl.to({{}}, {{ duration: 0.01 }}, {T} - 0.01);
      window.__timelines["hud"] = tl;
    }})();
  </script>
</template>
"""
open(f"{root}/compositions/hud.html", "w").write(hud)

# Untertitel: ganze Sätze (Stil Teil 1)
items = []
sl = list(S.values())
for i, s in enumerate(sl):
    nxt = sl[i + 1]["start"] if i + 1 < len(sl) else s["end"] + 0.6
    st0 = max(0.0, s["start"] - 0.05); du = round(max(0.3, min(s["end"] + 0.35, nxt - 0.02) - st0), 3)
    items.append(f'    <div id="cap{i}" class="cap clip" data-start="{round(st0,3)}" data-duration="{du}" data-track-index="0"><span id="capt{i}" class="t">{html.escape(s["text"])}</span></div>')
cap = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 124px; width: 650px; top: 1010px; height: 236px; display: flex; align-items: flex-end; justify-content: center; text-align: center; }}
    .t {{ display: inline-block; font-family: "Nunito"; font-weight: 900; font-size: 58px; line-height: 1.12; color: #fff;
      -webkit-text-stroke: 7px #000; paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,.8); }}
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
print("T =", T); print(BJ)
