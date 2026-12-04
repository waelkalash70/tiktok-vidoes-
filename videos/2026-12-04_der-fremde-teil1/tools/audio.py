# Der Fremde Teil 1: Stimmen satzweise platzieren, Schal-Hüllkurve, Musik, Atmo und Geräusche synthetisieren.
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

N = load(f"{root}/build/n_a.mp3"); F = load(f"{root}/build/f_a.mp3")
# (id, Quelle, Schnitt-Start, Schnitt-Ende, Platz im Video, Text, Sprecher)
SEG = [
    ("n1", N, 0.0, 2.98, 0.3, "Heute hat mir ein Fremder mein Handy in den Fluss geworfen.", "ich"),
    ("f1", F, 0.07, 1.75, 4.6, "Warte. Gib mir dein Handy.", "fremder"),
    ("n2", N, 3.26, 5.3, 7.0, "Was? Ich muss zu meinem Bus!", "ich"),
    ("f2", F, 2.22, 3.7, 9.9, "Genau deswegen.", "fremder"),
    ("n3", N, 5.56, 8.05, 15.4, "Bist du verrückt?! Das war mein Handy!", "ich"),
    ("n4", N, 8.3, 10.1, 19.4, "Mein Bus… weg.", "ich"),
    ("f3", F, 3.98, 6.76, 22.0, "Tut mir leid. Irgendwann verstehst du's.", "fremder"),
    ("n5", N, 10.5, 12.66, 33.4, "„Du wirst mir später danken.“", "ich"),
    ("n6", N, 12.78, 16.04, 36.3, "Und das Komische? Die Handschrift… kenn ich irgendwoher.", "ich"),
]
ENDE = 40.6; T = round(ENDE + 4.6, 2)
L = int(T * SR) + SR
voice = np.zeros(L, np.float32); frv = np.zeros(L, np.float32)
sents = []
for sid, src, a, b, at, text, who in SEG:
    s = src[int(a * SR):int(b * SR)].copy()
    f = int(0.012 * SR); s[:f] *= np.linspace(0, 1, f); s[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    # Lautheit pro Satz angleichen (leise/geflüsterte Takes anheben, max. ×2,2)
    e = np.convolve(np.abs(s), np.ones(480) / 480, "same"); vo = s[e > 0.02]
    rms = np.sqrt(np.mean(vo ** 2)) if len(vo) else 0.1
    s *= min(2.2, 0.11 / max(rms, 1e-4))
    if who == "fremder":  # leicht gedämpft (Schal vor dem Mund)
        k = np.exp(-np.arange(24) / 6.0); k /= k.sum(); s = 0.55 * s + 0.45 * np.convolve(s, k, "same")
    i = int(at * SR); voice[i:i + len(s)] += s
    if who == "fremder": frv[i:i + len(s)] += s
    e = np.convolve(np.abs(s), np.ones(480) / 480, "same"); idx = np.where(e > 0.02)[0]
    st = at + idx[0] / SR if len(idx) else at; en = at + idx[-1] / SR if len(idx) else at + len(s) / SR
    sents.append({"id": sid, "kind": who, "text": text, "start": round(st, 3), "end": round(en, 3)})
pk = np.max(np.abs(voice)); voice *= 0.89 / pk; frv *= 0.89 / pk
save(f"{root}/assets/audio/voice.wav", voice[:int(T * SR)])

fps = 30; hop = SR // fps
env = np.array([np.sqrt(np.mean(frv[i:i + hop] ** 2)) for i in range(0, int(T * SR), hop)])
env = np.clip(env / (np.percentile(env[env > 1e-4], 95) + 1e-9), 0, 1)
lip = [round(float(v), 2) for v in env]

t = np.arange(int(T * SR)) / SR
rng = np.random.default_rng(11)
def note(m): return 440 * 2 ** ((m - 69) / 12)
# Musik: warmes Pad + Spieluhr (Am F C G), wie Teil 2 → Wiedererkennung der Serie
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
pad = np.zeros_like(t); bar = 4.0
for k in range(int(T / bar) + 1):
    c = chords[k % 4]; a0 = k * bar; m = (t >= a0 - 0.5) & (t < a0 + bar + 0.8)
    tt = t[m] - a0; envp = np.clip((tt + 0.5) / 1.2, 0, 1) * np.clip((bar + 0.8 - tt) / 1.3, 0, 1)
    for n in c:
        f = note(n); pad[m] += envp * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.3)) * 0.05
box = np.zeros_like(t); arp = [69, 72, 76, 72, 65, 69, 72, 69, 64, 67, 72, 67, 67, 71, 74, 71]
for j in range(int(T / 0.5)):
    a0 = j * 0.5 + 0.02
    if 12.0 < a0 < 15.0: continue  # Stille-Moment beim Wurf
    n = arp[j % 16] + 12; i0 = int(a0 * SR); ln = int(1.4 * SR)
    tt = np.arange(ln) / SR; f = note(n)
    s = (np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 3 * f * tt)) * np.exp(-tt * 4.5) * 0.06
    box[i0:i0 + ln] += s[:max(0, min(ln, len(box) - i0))]
music = pad + box
ve = np.convolve(np.abs(voice[:len(t)]), np.ones(4800) / 4800, "same"); duck = 1 - 0.45 * np.clip(ve / 0.05, 0, 1)
music *= duck * np.clip(t / 0.3, 0, 1) * np.clip((T - t) / 1.5, 0, 1)
music *= 1 - 0.6 * np.exp(-((t - 13.6) / 1.2) ** 2)
save(f"{root}/assets/audio/music.wav", music / max(1e-6, np.max(np.abs(music))) * 0.5)

# Atmo: Wind + Fluss-Rauschen + ferner Verkehr
def lp(x, n): return np.convolve(x, np.ones(n) / n, "same")
wn = rng.standard_normal(len(t)); wind = lp(wn, 60) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t) ** 2)
river = lp(rng.standard_normal(len(t)), 8) - lp(rng.standard_normal(len(t)), 200)
traffic = lp(rng.standard_normal(len(t)), 400) * 3
amb = wind / np.max(np.abs(wind)) * 0.35 + river / np.max(np.abs(river)) * 0.25 + traffic / np.max(np.abs(traffic)) * 0.25
save(f"{root}/assets/audio/amb.wav", amb / np.max(np.abs(amb)) * 0.4)

def sfx(name, x):
    x = x / max(1e-6, np.max(np.abs(x))) * 0.8; save(f"{root}/assets/sfx/{name}.wav", x)
# Wurf-Wusch
tw = np.arange(int(0.7 * SR)) / SR; n0 = rng.standard_normal(len(tw))
bp = lp(n0, 6) - lp(n0, 30); sfx("whoosh", bp * np.sin(np.pi * np.clip(tw / 0.7, 0, 1)) ** 2)
# Platschen (Einschlag + Tropfen)
ts = np.arange(int(1.6 * SR)) / SR; n1 = rng.standard_normal(len(ts))
spl = (lp(n1, 3) * np.exp(-ts * 9) + 0.6 * lp(n1, 20) * np.exp(-ts * 4)) + 0.4 * np.sin(2 * np.pi * 70 * ts) * np.exp(-ts * 12)
for d in [0.18, 0.31, 0.45, 0.6]:
    m = ts >= d; tt = ts[m] - d; spl[m] += 0.25 * np.sin(2 * np.pi * (900 + 1400 * tt) * tt) * np.exp(-tt * 40)
sfx("splash", spl)
# Bus: Türzischen + Motor anfahren
tb = np.arange(int(3.6 * SR)) / SR; n2 = rng.standard_normal(len(tb))
hiss = (n2 - lp(n2, 4)) * np.exp(-((tb - 0.35) / 0.18) ** 2) * 0.5
f0 = 38 + 22 * np.clip((tb - 0.8) / 2.5, 0, 1); ph = np.cumsum(2 * np.pi * f0 / SR)
eng = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sign(np.sin(3 * ph)) * 0.3) * np.clip((tb - 0.6) / 0.4, 0, 1) * np.clip((3.6 - tb) / 1.5, 0, 1)
sfx("bus", hiss + eng * 0.5 + lp(n2, 50) * 2 * np.clip((tb - 0.6) / 0.5, 0, 1) * np.clip((3.6 - tb) / 1.5, 0, 1))
# Papier
tp = np.arange(int(0.9 * SR)) / SR; n3 = rng.standard_normal(len(tp))
cr = np.zeros_like(tp)
for k in range(14):
    d = 0.02 + k * 0.06 + rng.random() * 0.03; m = tp >= d; tt = tp[m] - d; cr[m] += n3[m] * np.exp(-tt * 60) * (0.5 + rng.random())
sfx("paper", cr - lp(cr, 6) * 0.5)

json.dump({"T": T, "ende": ENDE, "sentences": sents, "lip": lip}, open(f"{root}/build/beats.json", "w"), ensure_ascii=False, indent=1)
for s in sents: print(s["id"], s["start"], s["end"], s["text"])
print("T", T)
