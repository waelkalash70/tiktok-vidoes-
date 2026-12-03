# Wort-für-Wort-Untertitel (Karaoke-Stil, 2026-Trend): 1–3 Wörter pro Block, aktives Wort gelb + Pop,
# Schlüsselwörter rot, Sprecher-Label für Nebenfiguren. Wortzeiten aus den ElevenLabs-Zeitstempeln.
# Aufruf: python3 -I tools/captions_karaoke.py <projekt>
import json, sys, html
root = sys.argv[1]
T = json.load(open(f"{root}/build/beats.json"))["T"]

# Wortzeiten der verwendeten Takes (Quelle: ElevenLabs words[] der jeweiligen Generation)
N = [("Er",3.12,3.2),("hat",3.28,3.36),("genau",3.48,3.84),("das",3.92,4.08),("bestellt,",4.2,4.52),("was",4.56,4.72),("ich",4.8,4.96),("immer",5.08,5.2),("bestelle.",5.32,5.68),
     ("Das",6.08,6.16),("ist",6.24,6.32),("mein",6.4,6.56),("Schlüsselanhänger.",6.6,7.44),
     ("Den",7.76,7.92),("hat",8.0,8.08),("meine",8.133,8.24),("kleine",8.32,8.48),("Schwester",8.56,8.88),("gemacht.",8.96,9.36),("Es",9.6,9.68),("gibt",9.76,9.92),("ihn",9.96,10.0),("nur",10.04,10.24),("einmal.",10.4,10.88),
     ("…und",11.5,11.52),("er",11.56,11.6),("ist",11.68,11.84),("hier.",11.92,12.48),("In",12.72,12.8),("meiner",12.88,13.04),("Tasche.",13.12,14.0),
     ("„Morgen.",14.48,15.04),("17:04.",15.2,16.16),("Brücke.",16.32,16.72),("Komm",17.12,17.2),("nicht",17.28,17.44),("zu",17.48,17.52),("früh.“",17.6,18.0),
     ("Morgen",18.4,18.64),("finde",18.72,18.88),("ich",18.96,19.04),("raus,",19.12,19.413),("wer",19.467,19.52),("er",19.6,19.68),("ist.",19.84,20.24)]
O = [("Du",0.16,0.32),("warst",0.44,0.6),("doch",0.64,0.8),("gestern",0.88,1.28),("schon",1.32,1.52),("hier,",1.6,1.8),("Junge…",1.84,2.16),("nur",2.947,3.12),("irgendwie…",3.36,4.4),("älter.",4.48,5.28)]
K = [("Kann",0.08,0.24),("gar",0.32,0.48),("nicht",0.56,0.72),("sein.",0.92,1.4),("Ich",1.787,1.84),("war",1.92,2.08),("nicht",2.133,2.24),("mal",2.32,2.4),("in",2.44,2.48),("der",2.56,2.64),("Stadt.",2.72,3.28)]
O2 = [("Den",0.16,0.32),("hast",0.36,0.56),("du",0.6,0.64),("mir",0.72,0.8),("gestern",0.88,1.28),("gegeben…",1.36,1.84),("und",2.347,2.4),("hast",2.44,2.64),("mir",2.68,2.72),("gesagt,",2.8,3.16),("du",3.2,3.28),("holst",3.36,3.52),("ihn",3.6,3.68),("morgen",3.72,4.0),("ab.",4.08,4.56)]
# (Quelle, Schnitt-Start, Schnitt-Ende, Platz im Video, Sprecher) – identisch zu tools/audio.py
SEG = [(O, 0.155, 5.5, 2.4, "oma"), (K, 0.075, 3.4, 8.2, "ich"), (N, 3.0, 5.85, 15.0, "ich"), (N, 5.95, 7.6, 19.0, "ich"),
       (N, 7.62, 11.05, 20.9, "ich"), (N, 11.47, 14.2, 26.0, "ich"), (O2, 0.155, 4.75, 30.6, "oma"), (N, 14.3, 18.2, 36.3, "ich"), (N, 18.25, 20.5, 40.4, "ich")]
KEY = {"gestern", "älter", "Stadt", "bestelle", "Schlüsselanhänger", "Schwester", "einmal", "Tasche", "17:04", "Brücke", "früh", "morgen", "Morgen"}
SPEAKER = {"oma": "VERKÄUFERIN"}

blocks = []
for src, a, b, at, who in SEG:
    words = [(w, round(at + s - a, 3), round(at + e - a, 3)) for w, s, e in src if a <= s < b]
    cur = []
    for i, w in enumerate(words):
        cur.append(w)
        end_punct = w[0].rstrip("“").endswith((".", ",", "…", "?", "!"))
        if len(cur) == 3 or end_punct or i == len(words) - 1:
            blocks.append({"who": who, "words": cur}); cur = []
items, anims = [], []
for i, bl in enumerate(blocks):
    st = max(0.0, bl["words"][0][1] - 0.06)
    nxt = blocks[i + 1]["words"][0][1] - 0.06 if i + 1 < len(blocks) else T
    en = min(bl["words"][-1][2] + 0.45, nxt - 0.01)
    spans = []
    for j, (w, s, e) in enumerate(bl["words"]):
        core = w.strip("„“…,.!?").rstrip()
        cls = "w k" if core in KEY else "w"
        spans.append(f'<span id="w{i}_{j}" class="{cls}">{html.escape(w)}</span>')
        anims.append([f"#w{i}_{j}", s, e, core in KEY])
    lab = f'<div class="lab">{SPEAKER[bl["who"]]}</div>' if bl["who"] in SPEAKER else ""
    items.append(f'    <div id="b{i}" class="blk clip" data-start="{round(st, 3)}" data-duration="{round(en - st, 3)}" data-track-index="0"><div class="in" id="bi{i}">{lab}<div class="line">{" ".join(spans)}</div></div></div>')
    anims.append([f"#bi{i}", st, None, None])

cap = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .blk {{ position: absolute; left: 110px; width: 680px; top: 1040px; height: 300px; display: flex; align-items: center; justify-content: center; text-align: center; }}
    .in {{ display: flex; flex-direction: column; align-items: center; }}
    .line {{ font-family: "Nunito"; font-weight: 900; font-size: 86px; line-height: 1.1; color: #fff;
      -webkit-text-stroke: 11px #000; paint-order: stroke fill; text-shadow: 0 6px 0 rgba(0,0,0,.85), 0 10px 24px rgba(0,0,0,.6); }}
    .w {{ display: inline-block; margin: 0 0.14em; transform-origin: 50% 70%; }}
    .w.k {{ color: #ff4b4b; }}
    .lab {{ margin-bottom: 14px; padding: 6px 18px; border-radius: 14px; background: #ff7aa8; color: #2a0614; font-family: "Inter"; font-weight: 900;
      font-size: 28px; letter-spacing: 3px; box-shadow: 0 4px 0 rgba(0,0,0,.6); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(items)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {json.dumps(anims)}.forEach(([sel, s, e, key]) => {{
        if (e === null) {{ tl.fromTo(sel, {{ scale: 0.72, y: 18, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.14, ease: "back.out(3)" }}, s); return; }}
        tl.fromTo(sel, {{ scale: 1, color: key ? "#ff4b4b" : "#ffffff" }}, {{ scale: 1.16, color: key ? "#ff4b4b" : "#ffd400", duration: 0.07, ease: "power2.out" }}, s);
        tl.to(sel, {{ scale: 1, color: key ? "#ff4b4b" : "#ffffff", duration: 0.12, ease: "power2.in" }}, Math.max(s + 0.08, e));
      }});
      tl.to({{}}, {{ duration: 0.01 }}, {T} - 0.01);
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
"""
open(f"{root}/compositions/captions.html", "w").write(cap)
print(len(blocks), "Blöcke")
for bl in blocks[:6]: print(bl["who"], [w[0] for w in bl["words"]], bl["words"][0][1])
