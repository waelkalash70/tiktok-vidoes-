# Story-Modus (23:47 Teil 2): Satz-Untertitel, Regel-Overlay, Teil-Endkarte. Keine Geldanzeige.
# Aufruf: python3 -I tools/build_story.py <projekt>
import json, sys, html
root = sys.argv[1]
st = json.load(open(f"{root}/build/sentences_story.json"))
L = st["lead"]
S = {s["id"]: {**s, "start": round(s["start"] + L, 3), "end": round(s["end"] + L, 3)} for s in st["sentences"]}

# Beats (Sekunden im Video) – 23:47 Teil 2
r = lambda x: round(x, 3)
B = {"kratz": 0.25}
B["dreh"] = r(S["s2"]["end"] + 0.4); B["up1"] = r(S["s3"]["end"] + 0.4); B["figIn"] = r(S["s4"]["end"] + 1.7)
B["regel"] = r(S["s5"]["end"] + 1.1); B["figOut"] = r(B["regel"] + 2.6); B["down"] = r(B["figOut"] + 0.4)
B["up2"] = r(S["s6"]["end"] + 0.9); B["flip"] = r(B["up2"] + 1.4); B["eyes"] = r(B["flip"] + 1.8)
B["ende"] = r(S["s7"]["end"] + 0.5)
T = round(B["ende"] + 4.6, 2)  # Entscheidungs-Endkarte braucht Lesezeit
# PFLICHT: Endkarte mit Entscheidung (2 Optionen) – Zuschauer kommentieren 1 oder 2
ENDE = {"teil": "TEIL 3", "frage": "Was soll er tun?", "o1": "Sich umdrehen", "o2": "Zur Tür rennen"}
B["T"] = T
BJ = json.dumps(B)

sfx = []
def add(src, start, dur, vol, lane=4):
    sfx.append(f'      <audio id="sfx{len(sfx)}" src="assets/sfx_story/{src}" data-start="{round(max(0, start), 3)}" data-duration="{dur}" data-volume="{vol}" data-track-index="{lane}"></audio>')
add("room.wav", 0, T, 0.5, 4)
add("scratch.wav", B["kratz"], 1.5, 0.8, 6)
add("vibrate.wav", B["regel"] - 0.7, 0.9, 0.8, 5)
add("heartbeat.wav", B["figIn"] - 0.4, 6.0, 0.7, 6)
add("hit.wav", B["figOut"], 2.5, 0.8, 7)
add("drone.wav", B["flip"] + 0.3, 3.0, 0.5, 8)
add("heartbeat.wav", B["flip"] - 0.2, 6.0, 0.85, 6)
add("hit.wav", B["eyes"], 2.5, 0.95, 7)
add("breath.wav", B["eyes"] + 0.5, 1.6, 0.8, 8)

idx = open(f"{root}/tools/story.tpl.html").read().replace("__D__", str(T)).replace("__BEATS__", BJ).replace("__SFX__", "\n".join(sfx))
open(f"{root}/index.html", "w").write(idx)

# HUD: Regel-Overlays oben, Kontostand, Endkarte
hud = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; font-family: "Nunito"; }}
    .rule {{ position: absolute; left: 124px; width: 400px; top: 296px; text-align: left; }}
    .rule .t {{ font-weight: 900; font-size: 70px; color: #ff3b3b; -webkit-text-stroke: 6px #000; paint-order: stroke fill; line-height: 1; }}
    .rule .s {{ margin-top: 8px; font-weight: 900; font-size: 38px; color: #fff; -webkit-text-stroke: 5px #000; paint-order: stroke fill; line-height: 1.15; }}
    #ende {{ position: absolute; left: 124px; width: 650px; top: 520px; text-align: center; }}
    #ende .t {{ font-weight: 900; font-size: 96px; color: #fff; line-height: 1; }}
    #ende .q {{ margin-top: 40px; font-weight: 900; font-size: 60px; color: #ffd400; line-height: 1.1; }}
    #ende .o {{ display: flex; align-items: center; gap: 26px; margin: 30px auto 0; width: 560px; padding: 22px 30px; border-radius: 26px;
      background: rgba(255,255,255,0.08); border: 3px solid rgba(255,255,255,0.35); text-align: left; }}
    #ende .o b {{ flex: none; width: 78px; height: 78px; border-radius: 50%; background: #ff3b3b; color: #fff; font-weight: 900; font-size: 50px;
      display: flex; align-items: center; justify-content: center; }}
    #ende .o b.two {{ background: #3b7bff; }}
    #ende .o span {{ font-weight: 900; font-size: 46px; color: #fff; }}
    #ende .s {{ margin-top: 38px; font-weight: 800; font-size: 38px; color: #c9c9cf; line-height: 1.25; }}
  </style>
  <div id="root" data-composition-id="hud" data-width="1080" data-height="1920">
    <div id="rule1" class="rule clip" data-start="{B['regel']}" data-duration="{round(S['s6']['end'] - B['regel'], 2)}" data-track-index="0"><div class="t">REGEL 2</div><div class="s">Sieh mich<br>NICHT an.</div></div>
    <div id="ende" class="clip" data-start="{round(B['ende'] + 0.35, 2)}" data-duration="{round(T - B['ende'] - 0.35, 2)}" data-track-index="2"><div class="t">{ENDE['teil']}</div><div class="q">{ENDE['frage']}</div><div class="o o1"><b>1</b><span>{ENDE['o1']}</span></div><div class="o o2"><b class="two">2</b><span>{ENDE['o2']}</span></div><div class="s">Schreib 1 oder 2<br>in die Kommentare</div></div>
  </div>
  <script>
    (function () {{
      const B = {BJ};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#rule1 .t", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(3)", transformOrigin: "0% 50%" }}, B.regel);
      tl.fromTo("#rule1 .s", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, B.regel + 0.12);
      tl.fromTo("#ende .t", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "power3.out" }}, B.ende + 0.35);
      tl.fromTo("#ende .q", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3 }}, B.ende + 0.75);
      tl.fromTo("#ende .o1", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, B.ende + 1.1);
      tl.fromTo("#ende .o2", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, B.ende + 1.35);
      tl.fromTo("#ende .s", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, B.ende + 1.7);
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
