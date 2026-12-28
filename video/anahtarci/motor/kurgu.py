# python kurgu.py sec   : 4 okumadan en iyisini seçer, sessizliği kırpar -> ses_secim.json + plan.json + voice.wav + zaman.json
# python kurgu.py film <kare klasörü> <çıktı.mp4> : kareler + altyazı + mix.wav -> 1080x1920
import json, os, subprocess, sys, glob, numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(B); sys.path.insert(0, 'motor'); import plan as PL
SR = 48000; oku = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).copy()
def sec():
    el = json.load(open('ayar.json')).get('sec', {}) if os.path.exists('ayar.json') else {}; R = {int(p.split('_')[-1][:-5]): json.load(open(p)) for p in glob.glob('ses/metin_tr/rapor_*.json')}; perde = {}
    for r, (m, k) in PL.M.items():
        for t in R: perde.setdefault(k, []).append(R[t][r]['perde'])
    orta = {k: np.median([x for x in v if x]) for k, v in perde.items()}; print(orta); S, SG = {}, {}
    for r, (m, k) in PL.M.items():
        hz = len(m) / 14.5 + .25; puan = {t: R[t][r]['benzer'] * 3 - abs(np.log2(max(60, R[t][r]['perde']) / orta[k])) * 1.2 - max(0, abs(R[t][r]['sure'] - hz) / hz - .25) for t in R}; t = el.get(r) or max(puan, key=puan.get); q = R[t][r]
        x = oku(f'ses/metin_tr/{r}_{t}.mp3'); n = SR // 100; e = np.sqrt([np.mean(x[i:i + n] ** 2) for i in range(0, len(x) - n, n)]); ses = np.where(e > .03 * e.max())[0]; a = max(0, ses[0] * n - int(.04 * SR)); b = min(len(x), ses[-1] * n + int(.12 * SR), int((q['kelime'][-1][2] + .20) * SR)); f = int(.012 * SR); y = x[a:b]; y[:f] *= np.linspace(0, 1, f); f = int(.08 * SR); y[-f:] *= np.linspace(1, 0, f)
        y = y * (.085 / np.sqrt(np.mean(y[np.abs(y) > .01] ** 2))); w = SR // 12; en = [float(np.sqrt(np.mean(y[i:i + w] ** 2))) for i in range(0, len(y), w)]; mx = np.percentile(en, 92); SG[r] = y
        S[r] = dict(sure=round(len(y) / SR, 3), env=[round(min(1, v / mx), 2) for v in en], kel=[[c[0], round(c[1] - a / SR, 2), round(c[2] - a / SR, 2)] for c in q['kelime']]); print(r, t, q['benzer'], q['perde'], S[r]['sure'], '|', q['dokum'])
    json.dump(S, open('ses_secim.json', 'w'), ensure_ascii=False); P = PL.kur(S); json.dump(P, open('plan.json', 'w'), ensure_ascii=False); V = np.zeros(int(P['sure'] * SR) + SR, np.float32); Z = {}
    for c in P['cekim']:
        Z[c['id']] = [c['bas'], c['bas'] + c['n'] / 12]
        for r in c['r']: u = c['bas'] + r['bas']; Z[r['ad']] = [u, u + r['sure']]; i = int(u * SR); V[i:i + len(SG[r['ad']])] += SG[r['ad']]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', 'voice.wav'], input=V.tobytes(), check=True); json.dump(dict(parca=Z, DUR=P['sure'], words=[]), open('zaman.json', 'w')); print('SÜRE', P['sure'], sum(c['n'] for c in P['cekim']))
def film(kd, cik):
    from PIL import Image, ImageDraw, ImageFont
    P = json.load(open('plan.json')); FT = '../../icerik/cibali1633/M900.ttf'; F = ImageFont.truetype(FT, 74); FB = ImageFont.truetype(FT, 82); FK = ImageFont.truetype(FT, 54); RENK = dict(rifat='#FFE9A8', nazli='#FFFFFF', tolga='#BFF3E4'); bel = {}
    def yazi(s, f, y, renk, ust=1):
        k = (s, y, renk)
        if k in bel: return bel[k]
        im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); L, a = [], ''
        for w in s.split():
            if d.textlength((a + ' ' + w).strip(), f) > 930: L.append(a); a = w
            else: a = (a + ' ' + w).strip()
        L.append(a)
        if '\n' in s: L = s.split('\n')
        elif len(L) == 2 and s not in ('x',):
            W = s.split(); L = min(([' '.join(W[:i]), ' '.join(W[i:])] for i in range(1, len(W))), key=lambda q: max(d.textlength(z, f) for z in q))
        for i, z in enumerate(L): d.text((540, y + (i - (len(L) - 1) / 2) * f.size * 1.16), z, font=f, fill=renk, anchor='mm', stroke_width=9, stroke_fill='#2a1712')
        bel[k] = im; return im
    def parca(r):      # repliği okunur parçalara böl (≈26 harf), kelime zamanına oturt
        W = r['metin'].split(); K = r.get('kel') or []; n = len(W); T = [K[i][1] if len(K) == n else r['sure'] * sum(len(q) + 1 for q in W[:i]) / (len(r['metin']) + 1) for i in range(n)]; O, C = [], [[]]
        for i, w in enumerate(W):
            C[-1].append(i)
            if w[-1] in '.?!' and i < n - 1 and len(' '.join(W[k] for k in C[-1])) > 7: C.append([])
        for c in C:      # uzun cümleyi dengeli böl; tek kelime artmasın
            uz = lambda a: len(' '.join(W[k] for k in a))
            if uz(c) <= 38: O.append(c)
            else: k = min(range(1, len(c)), key=lambda k: abs(uz(c[:k]) - uz(c[k:]))); O += [c[:k], c[k:]]
        a = O.pop()
        O.append(a); return [(max(0, T[a[0]]) if j else 0, ' '.join(W[i] for i in a)) for j, a in enumerate(O)]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '12', '-i', '-', '-i', 'mix.wav', '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', cik], stdin=subprocess.PIPE)
    for c in P['cekim']:
        PR = [(r, parca(r)) for r in c['r']]
        for n in range(c['n']):
            t = n / 12; im = Image.open(f"{kd}/{c['id']}_{n:03d}.jpg").convert('RGB').resize((1080, 1920), Image.LANCZOS)
            for r, Q in PR:
                u = t - r['bas']
                if -.05 <= u < r['sure'] + .22: q = [z for b, z in Q if b - .06 <= max(u, 0)][-1]; k = yazi(q, F, 1440, RENK[r['kim']]); im.paste(k, (0, 0), k)
            et = {'g1': 'O GECE', 'p1': 'PAZAR SABAHI'}.get(c['id'])
            if et and .15 < t < (1.5 if et == 'O GECE' else 1.7): k = yazi(et, FK, 330, '#FFE9A8'); im.paste(k, (0, 0), k)
            if c['id'] == 's2' and t > .5:
                k = yazi('Annenizin,\nbabanızın evinin\nanahtarı\nhâlâ sizde mi?', FB, 1130, '#FFF6E0'); g = min(1, (t - .5) / .4)
                if g < 1: k = k.copy(); k.putalpha(k.getchannel('A').point(lambda v: int(v * g)))
                im.paste(k, (0, 0), k)
            p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(cik)
if __name__ == '__main__': sec() if sys.argv[1] == 'sec' else film(*sys.argv[2:4])
