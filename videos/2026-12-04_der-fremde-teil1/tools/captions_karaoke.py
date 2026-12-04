# Wort-für-Wort-Untertitel (Karaoke-Stil, 2026-Trend): 1–3 Wörter pro Block, aktives Wort gelb + Pop,
# Schlüsselwörter rot, Sprecher-Label für Nebenfiguren. Wortzeiten aus den ElevenLabs-Zeitstempeln.
# Aufruf: python3 -I tools/captions_karaoke.py <projekt>
import json, sys, html
root = sys.argv[1]
T = json.load(open(f"{root}/build/beats.json"))["T"]

W = json.load(open(f"{root}/build/words.json"))
N, F = W["N"], W["F"]
# (Quelle, Schnitt-Start, Schnitt-Ende, Platz im Video, Sprecher) – identisch zu tools/audio.py
SEG = [(N, 0.0, 2.98, 0.3, "ich"), (F, 0.07, 1.75, 4.6, "fremder"), (N, 3.26, 5.3, 7.0, "ich"), (F, 2.22, 3.7, 9.9, "fremder"),
       (N, 5.56, 8.05, 15.4, "ich"), (N, 8.3, 10.1, 19.4, "ich"), (F, 3.98, 6.76, 22.0, "fremder"), (N, 10.5, 12.66, 33.4, "ich"), (N, 12.78, 16.04, 36.3, "ich")]
KEY = {"Fremder", "Handy", "Fluss", "Bus", "deswegen", "verrückt", "weg", "danken", "Handschrift", "irgendwoher", "verstehst"}
SPEAKER = {"fremder": "FREMDER"}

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
    .lab {{ margin-bottom: 14px; padding: 6px 18px; border-radius: 14px; background: #c9ced8; color: #14161c; font-family: "Inter"; font-weight: 900;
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
