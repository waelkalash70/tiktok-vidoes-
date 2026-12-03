# Der Fremde Teil 2: Stimmen satzweise platzieren, Lippen-Hüllkurve, Musik + Atmo synthetisieren.
# Aufruf: python3 -I tools/audio.py <projekt>
import json, subprocess, sys, wave
import numpy as np
root = sys.argv[1]
SR = 48000

def load(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def save(p, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype(np.int16)
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

N = load(f"{root}/build/n_b.mp3"); O = load(f"{root}/build/o_b.mp3"); K = load(f"{root}/build/k2_a.mp3"); O2 = load(f"{root}/build/o2_a.mp3")
# (id, Quelle, Schnitt-Start, Schnitt-Ende, Platz im Video, Text, Sprecher)
SEG = [
    ("o1", O, 0.155, 5.5, 2.4, "Du warst doch gestern schon hier, Junge… nur irgendwie älter.", "oma"),
    ("k2", K, 0.075, 3.4, 8.2, "Kann gar nicht sein. Ich war nicht mal in der Stadt.", "ich"),
    ("n2", N, 3.0, 5.85, 15.0, "Er hat genau das bestellt, was ich immer bestelle.", "ich"),
    ("n3", N, 5.95, 7.6, 19.0, "Das ist mein Schlüsselanhänger.", "ich"),
    ("n4", N, 7.62, 11.05, 20.9, "Den hat meine kleine Schwester gemacht. Es gibt ihn nur einmal.", "ich"),
    ("n5", N, 11.47, 14.2, 26.0, "…und er ist hier. In meiner Tasche.", "ich"),
    ("o2", O2, 0.155, 4.75, 30.6, "Den hast du mir gestern gegeben… und hast mir gesagt, du holst ihn morgen ab.", "oma"),
    ("n6", N, 14.3, 18.2, 36.3, "„Morgen. 17:04. Brücke. Komm nicht zu früh.“", "ich"),
    ("n7", N, 18.25, 20.5, 40.4, "Morgen finde ich raus, wer er ist.", "ich"),
]
ENDE = 43.0; T = round(ENDE + 4.6, 2)
L = int(T * SR) + SR
voice = np.zeros(L, np.float32); oma = np.zeros(L, np.float32)
sents = []
for sid, src, a, b, at, text, who in SEG:
    s = src[int(a * SR):int(b * SR)].copy()
    f = int(0.012 * SR); s[:f] *= np.linspace(0, 1, f); s[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    i = int(at * SR); voice[i:i + len(s)] += s
    if who == "oma": oma[i:i + len(s)] += s
    # Sprechzeit aus Energie (Anfang/Ende des hörbaren Teils)
    e = np.convolve(np.abs(s), np.ones(480) / 480, "same"); idx = np.where(e > 0.02)[0]
    st = at + idx[0] / SR if len(idx) else at; en = at + idx[-1] / SR if len(idx) else at + len(s) / SR
    sents.append({"id": sid, "kind": who, "text": text, "start": round(st, 3), "end": round(en, 3)})
pk = np.max(np.abs(voice)); voice *= 0.89 / pk
save(f"{root}/assets/audio/voice.wav", voice[:int(T * SR)])

# Lippen-Hüllkurve der Verkäuferin (30 fps)
fps = 30; hop = SR // fps
env = np.array([np.sqrt(np.mean(oma[i:i + hop] ** 2)) for i in range(0, int(T * SR), hop)])
env = np.clip(env / (np.percentile(env[env > 1e-4], 95) + 1e-9), 0, 1)
lip = [round(float(v), 2) for v in env]

# Musik: warmes, geheimnisvolles Pad + Spieluhr-Arpeggio (kein Horror)
t = np.arange(int(T * SR)) / SR
def note(m): return 440 * 2 ** ((m - 69) / 12)
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
pad = np.zeros_like(t); bar = 4.0
for k in range(int(T / bar) + 1):
    c = chords[k % 4]; a0 = k * bar; m = (t >= a0 - 0.5) & (t < a0 + bar + 0.8)
    tt = t[m] - a0; envp = np.clip((tt + 0.5) / 1.2, 0, 1) * np.clip((bar + 0.8 - tt) / 1.3, 0, 1)
    for n in c:
        f = note(n); pad[m] += envp * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.3)) * 0.05
box = np.zeros_like(t); arp = [69, 72, 76, 72, 65, 69, 72, 69, 64, 67, 72, 67, 67, 71, 74, 71]
for j in range(int(T / 0.5)):
    a0 = j * 0.5 + 0.02; n = arp[j % 16] + 12; i0 = int(a0 * SR); ln = int(1.4 * SR)
    tt = np.arange(ln) / SR; f = note(n)
    s = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 3 * f * tt)) * np.exp(-tt * 4.5) * 0.06
    box[i0:i0 + ln] += s[:max(0, min(ln, len(box) - i0))]
music = pad + box
# Ducking unter der Stimme
ve = np.convolve(np.abs(voice[:len(t)]), np.ones(4800) / 4800, "same"); duck = 1 - 0.45 * np.clip(ve / 0.05, 0, 1)
music *= duck
music *= np.clip(t / 0.3, 0, 1) * np.clip((T - t) / 1.5, 0, 1)
save(f"{root}/assets/audio/music.wav", music / max(1e-6, np.max(np.abs(music))) * 0.5)
# Atmo: Kühltheke-Brummen + Raumrauschen
rng = np.random.default_rng(7); br = np.cumsum(rng.standard_normal(len(t))); br -= np.convolve(br, np.ones(2400) / 2400, "same")
amb = br / np.max(np.abs(br)) * 0.25 + 0.04 * np.sin(2 * np.pi * 100 * t) + 0.02 * np.sin(2 * np.pi * 50 * t)
save(f"{root}/assets/audio/amb.wav", amb / np.max(np.abs(amb)) * 0.4)

# Türglocke
tb = np.arange(int(2.0 * SR)) / SR; bell = np.zeros_like(tb)
for d0, f0 in [(0, 1318.5), (0.16, 1046.5)]:
    m = tb >= d0; tt = tb[m] - d0
    bell[m] += (np.sin(2 * np.pi * f0 * tt) + 0.5 * np.sin(2 * np.pi * f0 * 2.76 * tt) * np.exp(-tt * 6)) * np.exp(-tt * 3.2) * 0.4
save(f"{root}/assets/sfx/bell.wav", bell / np.max(np.abs(bell)) * 0.7)
json.dump({"T": T, "ende": ENDE, "sentences": sents, "lip": lip, "lipStart": 0}, open(f"{root}/build/beats.json", "w"), ensure_ascii=False, indent=1)
for s in sents: print(s["id"], s["start"], s["end"], s["text"])
print("T", T)
