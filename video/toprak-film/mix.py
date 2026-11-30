# Toprak Uğruna pilot — kodla üretilen telifsiz müzik + efekt (numpy), sesin altına ducking ile.
# Haber/magazin bülteni dili: jenerik vuruşu, gerilim nabzı, hızlı whoosh'lar, darbe + çınlama.
#   python3 mix.py <story_dir>  ->  audio/mix.wav  (-14 LUFS)
import sys, json, subprocess, pathlib
import numpy as np

SR = 44100
story = pathlib.Path(sys.argv[1])
cues = json.load(open(story / 'audio' / 'cues.json', encoding='utf-8'))
W = json.load(open(story / 'voice' / 'words.json', encoding='utf-8'))['words']
DUR = cues['DUR']; N = int(DUR * SR); rng = np.random.default_rng(11)
part = {}
for w in W:
    p = part.setdefault(w['part'], [w['start'], w['end']]); p[0] = min(p[0], w['start']); p[1] = max(p[1], w['end'])

def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def save(p, x):
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', str(p)], input=np.clip(st, -1, 1).astype(np.float32).tobytes(), check=True)
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); m = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(X * m, len(x))
def ad(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
def put(buf, t, x, g=1.0):
    i = int(t * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf) and j > i: buf[i:j] += x[:j - i] * g
HZ = lambda n: 440 * 2 ** (n / 12)          # n: A4'e göre yarım ses
def tone(f, d, harm=(1, .5, .25), a=.01, dec=None):
    n = int(d * SR); t = np.arange(n) / SR; x = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return x * ad(n, a, dec or d * .6)
def pad(f, d, amp=1):
    n = int(d * SR); t = (np.arange(n) / SR).astype(np.float32)
    x = sum(np.sin(2 * np.pi * f * m * t + np.sin(t * .7 + m) * .4) for m in (1, 1.003, 2.001, 3.0)) / 4
    e = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.2); return x * e * amp
def noise(d): return rng.standard_normal(int(d * SR))
def piano(f, d=1.6): return tone(f, d, (1, .45, .2, .08), .004, .55)
def kick():
    n = int(.5 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 28)) * t) * ad(n, .001, .22)
def whoosh(d=.45):
    n = int(d * SR); x = band(noise(d), 300, 5000); t = np.arange(n) / SR; return x * np.sin(np.pi * t / d) ** 2 * .5
def hit():
    x = band(noise(.6), 80, 900) * ad(int(.6 * SR), .002, .18) * .6; k = kick(); x[:len(k)] += k * 1.1; return x
def sting():   # haber jeneriği: alçak darbe + parlak çınlama akoru
    x = np.zeros(int(2.4 * SR)); k = kick(); x[:len(k)] += k * 1.2
    for n in (-21, -9, -2, 3, 7): y = tone(HZ(n), 2.4, (1, .6, .3, .15), .003, .8); x[:len(y)] += y[:len(x)] * .18
    return x
def ping(): return tone(HZ(27), 1.2, (1, .2), .001, .35) * .35
def door():   # ahşap kapı gıcırtısı: kayan frekans + sürtünme
    d = 1.3; n = int(d * SR); t = np.arange(n) / SR; f = 380 + 260 * np.sin(t * 2.2) + 120 * np.sin(t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + .5 * np.sign(np.sin(2 * np.pi * 60 * t))) * .25
    return band(x + band(noise(d), 200, 2000) * .15, 150, 3500) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2)
def boom():
    x = band(noise(1.7), 30, 200) * ad(int(1.7 * SR), .01, .6) * 1.2; k = kick(); x[:len(k)] += k * 1.5; return x
def heart(t0, t1, g):   # nabız: çift vuruş
    t = t0
    while t < t1: put(music, t, kick(), g); put(music, t + .22, kick(), g * .6); t += .9

music = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)
PLAN = {p['i']: p for p in json.load(open(story / 'plan.json', encoding='utf-8'))}
LN = []
for k, (a, b) in sorted(part.items()):
    i = int(k[1:]); LN.append((a, b, PLAN[i]['sahne']))
LN.sort()
# blok bazında müzik: sahne türüne göre
blocks = []
for a, b, sn in LN:
    if blocks and blocks[-1][2] == sn: blocks[-1][1] = b
    else: blocks.append([a, b, sn])
GERGIN = {'fragman', 'gece', 'ahir', 'kepce', 'gece2', 'sokak', 'berber', 'kovalama', 'flash'}
HUZUN = {'sonrasi', 'cenaze', 'final', 'kapanis', 'siyah'}
MAHKEME = {'mahkeme', 'karar', 'soru'}
mel = [5, 8, 7, 5, 3, 5, 0, 3]; mk = 0
for i, (a, b, sn) in enumerate(blocks):
    e = blocks[i + 1][0] if i + 1 < len(blocks) else DUR; d = max(.5, e - a + .6)
    if sn in GERGIN:
        put(music, a, pad(HZ(-34), d, .6)); heart(a + .3, e - .2, .45)
    elif sn in MAHKEME:
        put(music, a, pad(HZ(-29), d, .5)); t = a + .4
        while t < e: put(music, t, kick(), .25); t += 2.0
    elif sn in HUZUN:
        put(music, a, pad(HZ(-27), d, .45)); t = a + .6
        while t < e: put(music, t, piano(HZ(mel[mk % 8] - 12), 2.2), .3); t += 2.6; mk += 1
    else:
        put(music, a, pad(HZ(-27), d, .32)); t = a + .5
        while t < e: put(music, t, piano(HZ(mel[mk % 8] - 7), 1.4), .28); t += 1.6; mk += 1
for c in cues['cues']:
    ty, t = c['type'], c['t']
    if ty == 'whoosh': put(sfx, t - .2, whoosh(), .5)
    elif ty == 'hit': put(sfx, t, hit(), .8); put(sfx, t, ping(), .5)
    elif ty == 'sting': put(sfx, t, sting(), .9)
    elif ty == 'door': put(sfx, t, door(), .8)
    elif ty == 'boom': put(sfx, t, boom(), 1.0)
    elif ty == 'rewind':
        n = int(.9 * SR); tt = np.arange(n) / SR; f = 2000 - 1600 * tt / .9
        put(sfx, t, np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 * np.minimum(1, (.9 - tt) / .2) + band(noise(.9), 800, 6000) * .2, .8)
vp = story / 'voice' / 'voice.wav'; vp = vp if vp.exists() else story / 'voice' / 'voice.m4a'
voice = load(vp); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)
_k = int(.25 * SR); _c = np.cumsum(np.abs(voice).astype(np.float64)); venv = ((_c[_k:] - _c[:-_k]) / _k).astype(np.float32); venv = np.pad(venv, (_k // 2, len(voice) - len(venv) - _k // 2), mode='edge')
duck = 1 - .55 * np.clip(venv / (venv.max() * .25 + 1e-9), 0, 1)
vr = rms(voice[voice != 0]) if (voice != 0).any() else .1
music *= (vr / rms(music)) * 10 ** (-15 / 20)
sfx *= (vr / (np.abs(sfx).max() + 1e-9)) * 1.2
mix = voice + music * duck + sfx
save(story / 'audio' / 'premix.wav', mix)
# iki geçişli doğrusal loudnorm (dinamik mod sesi pompalıyor/bozuyordu)
import json as _j, re as _r
_o = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(story / 'audio' / 'premix.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
_m = _j.loads(_r.search(r'\{[^{}]*\}\s*$', _o).group(0))
_f = f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={_m['input_i']}:measured_TP={_m['input_tp']}:measured_LRA={_m['input_lra']}:measured_thresh={_m['input_thresh']}:offset={_m['target_offset']}"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(story / 'audio' / 'premix.wav'), '-af', _f, '-ar', '48000', str(story / 'audio' / 'mix.wav')], check=True)
print('mix ok', round(DUR, 1), 'sn')
