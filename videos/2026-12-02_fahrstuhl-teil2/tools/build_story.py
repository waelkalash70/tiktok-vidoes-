# Story-Modus (Fahrstuhl-Deal): Satz-Untertitel, Regel-Overlays, Kontostand, Teil-Endkarte.
# Aufruf: python3 -I tools/build_story.py <projekt>
import json, sys, html
root = sys.argv[1]
st = json.load(open(f"{root}/build/sentences_story.json"))
L = st["lead"]
S = {s["id"]: {**s, "start": round(s["start"] + L, 3), "end": round(s["end"] + L, 3)} for s in st["sentences"]}

# Beats (Sekunden im Video)
B = {
    "regel1": S["s2"]["start"], "tuer": S["s4"]["start"] - 0.1, "minus1": S["s5"]["start"],
    "geld": S["s6"]["start"], "minus3": S["s7"]["start"], "regel2": S["s8"]["start"],
    "atmen": S["s10"]["start"], "ende": S["s10"]["end"] + 0.2,
}
B["fahrt"] = B["tuer"] + 1.6
B["minus2"] = round((B["geld"] + B["minus3"]) / 2 + 0.6, 3)
B["stopp"] = B["minus3"] + 0.5
T = round(B["ende"] + 2.9, 2)
B["T"] = T
BJ = json.dumps(B)

# Soundeffekte (selbst synthetisiert, assets/sfx_story)
sfx = []
def add(src, start, dur, vol, lane=4):
    sfx.append(f'      <audio id="sfx{len(sfx)}" src="assets/sfx_story/{src}" data-start="{round(max(0, start), 3)}" data-duration="{dur}" data-volume="{vol}" data-track-index="{lane}"></audio>')
add("hum.wav", 0, round(B["ende"] + 0.3, 2), 0.45, 4)
for k in ("regel1", "geld", "regel2"): add("vibrate.wav", B[k] - 0.95, 0.9, 0.7, 5)
add("doors.wav", B["tuer"], 1.2, 0.5, 6)
add("ding.wav", B["stopp"], 1.6, 0.35, 6)
add("drone.wav", B["minus3"] - 0.2, 3.0, 0.6, 7)
add("breath.wav", B["atmen"] - 0.25, 1.6, 0.9, 6)
add("breath.wav", B["atmen"] + 1.25, 1.6, 0.75, 7)

idx = open(f"{root}/tools/story.tpl.html").read().replace("__D__", str(T)).replace("__BEATS__", BJ).replace("__SFX__", "\n".join(sfx))
open(f"{root}/index.html", "w").write(idx)

# HUD: Regel-Overlays oben, Kontostand, Endkarte
hud = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: "Nunito"; }}
    .rule {{ position: absolute; left: 124px; width: 400px; top: 296px; text-align: left; }}
    .rule .t {{ font-weight: 900; font-size: 70px; color: #ffd400; -webkit-text-stroke: 6px #000; paint-order: stroke fill; line-height: 1; }}
    .rule .s {{ margin-top: 8px; font-weight: 900; font-size: 38px; color: #fff; -webkit-text-stroke: 5px #000; paint-order: stroke fill; line-height: 1.15; }}
    #konto {{ position: absolute; right: 192px; top: 300px; text-align: right; }}
    #konto .k {{ font-weight: 800; font-size: 28px; color: #fff; letter-spacing: .18em; text-shadow: 0 2px 8px #000; }}
    #konto .v {{ font-weight: 900; font-size: 50px; color: #5fe07a; -webkit-text-stroke: 4px #000; paint-order: stroke fill; font-variant-numeric: tabular-nums; }}
    #ende {{ position: absolute; left: 124px; width: 650px; top: 760px; text-align: center; }}
    #ende .t {{ font-weight: 900; font-size: 140px; color: #fff; -webkit-text-stroke: 8px #000; paint-order: stroke fill; }}
    #ende .s {{ font-weight: 800; font-size: 40px; color: #c9c9cf; }}
  </style>
  <div id="root" data-composition-id="hud" data-width="1080" data-height="1920">
    <div id="rule1" class="rule clip" data-start="{B['regel1']}" data-duration="{round(B['fahrt'] + 0.6 - B['regel1'], 2)}" data-track-index="0"><div class="t">REGEL 1</div><div class="s">Drück KEINEN Knopf.</div></div>
    <div id="rule2" class="rule clip" data-start="{B['regel2']}" data-duration="{round(B['ende'] - B['regel2'], 2)}" data-track-index="0"><div class="t">REGEL 2</div><div class="s">Egal was du hörst.<br>Dreh dich NICHT um.</div></div>
    <div id="konto" class="clip" data-start="{round(B['geld'] - 0.6, 2)}" data-duration="{round(B['ende'] - B['geld'] + 0.6, 2)}" data-track-index="1"><div class="k">KONTOSTAND</div><div id="kv" class="v">0,00 €</div></div>
    <div id="ende" class="clip" data-start="{round(B['ende'] + 0.35, 2)}" data-duration="{round(T - B['ende'] - 0.35, 2)}" data-track-index="2"><div class="t">TEIL 3</div><div class="s">folgen, um es<br>nicht zu verpassen</div></div>
  </div>
  <script>
    (function () {{
      const B = {BJ};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#rule1 .t", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(3)", transformOrigin: "0% 50%" }}, B.regel1);
      tl.fromTo("#rule1 .s", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, B.regel1 + 0.12);
      tl.fromTo("#rule2 .t", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(3)", transformOrigin: "0% 50%" }}, B.regel2);
      tl.fromTo("#rule2 .s", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, B.regel2 + 0.12);
      const kv = document.getElementById("kv"), o = {{ v: 0 }};
      tl.fromTo(o, {{ v: 0 }}, {{ v: 1000, duration: 0.9, ease: "power2.out", onUpdate: () => {{ kv.textContent = o.v.toLocaleString("de-DE", {{ minimumFractionDigits: 2, maximumFractionDigits: 2 }}) + " €"; }} }}, B.geld + 0.15);
      tl.fromTo("#konto", {{ scale: 1 }}, {{ scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, transformOrigin: "100% 50%" }}, B.geld + 1.0);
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
