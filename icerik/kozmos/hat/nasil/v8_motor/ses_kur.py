# ses_kur.py <dil> <ham.mp3> <kelimeler.json> : V8 motor sesini sahnelere kurar (bölüm = sahne), ASS altyazı + plan yazar
# Çıktı: /tmp/kz/v8/<dil>/{ses.wav, altyazi.ass, plan.json}
import json, re, difflib, subprocess, sys, os
dil, mp, kel = sys.argv[1:4]
B = os.path.dirname(os.path.abspath(__file__)); N = os.path.dirname(B)
H = []
for x in json.load(open(kel)):       # whisper "V8" -> "V" + "8"
    r = re.match(r'^\W*[Vv]-?8(.*)$', x['k'].strip())
    if r: o = (x['b']+x['s'])/2; H += [{'k': 'V', 'b': x['b'], 's': o}, {'k': '8', 'b': o, 's': x['s']}]
    else: H.append(x)
m = json.load(open(f'{B}/ses_{dil}.json'))['metin']
P = [re.sub(r'\[[^\]]*\]', '', x).strip() for x in m.split('[dur 1.2]') if x.strip()]
SAY = {'2': 'iki', '4': 'dört', '8': 'sekiz'} if dil == 'tr' else {'2': 'two', '4': 'four', '8': 'eight'}
def nm(w): w = SAY.get(w.strip('.,'), w); return re.sub(r"[^a-zçğıöşü0-9']", "", w.replace('İ','i').replace('I','ı').lower())
ref_w = [w for x in P for w in x.split()]
ref = [(ti, nm(w)) for ti, x in enumerate(P) for w in x.split()]
hyp = [nm(x['k']) for x in H]
sm = difflib.SequenceMatcher(None, [w for _, w in ref], hyp, autojunk=False)
z = [None]*len(ref)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2-i1): z[i1+k] = (H[j1+k]['b'], H[j1+k]['s'])
    elif op == 'replace':
        n = i2-i1; b0, s0 = H[j1]['b'], H[j2-1]['s']
        for k in range(n): z[i1+k] = (b0+(s0-b0)*k/n, b0+(s0-b0)*(k+1)/n)
for i in range(len(z)):          # boşluk: komşulardan
    if z[i] is None:
        p = next((z[j][1] for j in range(i-1, -1, -1) if z[j]), 0.0)
        q = next((z[j][0] for j in range(i+1, len(z)) if z[j]), p+0.4)
        z[i] = (p, max(p+0.05, q))
LEAD, ARA, SONP, HIZ = 0.5, 0.8, 1.6, 1.08
t = LEAD; filt = []; labs = []; W = []; sahne = []
for ti in range(len(P)):
    idx = [k for k, (q, _) in enumerate(ref) if q == ti]
    runs=[[idx[0]]]
    for k in idx[1:]:
        if z[k][0]-z[runs[-1][-1]][1] > 1.0: runs.append([k])
        else: runs[-1].append(k)
    s0 = t-(LEAD if ti == 0 else ARA/2)
    for ri, rn in enumerate(runs):
        a = max(0, z[rn[0]][0]-0.06); b = z[rn[-1]][1]+0.12
        L = (b-a)/HIZ; lab = f'c{ti}_{ri}'
        filt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,atempo={HIZ},afade=t=in:d=0.02,afade=t=out:st={L-0.06:.3f}:d=0.06,adelay={int(t*1000)}|{int(t*1000)}[{lab}]"); labs.append(f'[{lab}]')
        for k in rn:
            W.append([ti, ref_w[k], round(t+(z[k][0]-a)/HIZ, 3), round(t+(z[k][1]-a)/HIZ, 3)])
        if ri+1 < len(runs): t += L+0.4
    t += L+ARA
    sahne.append(round(t-ARA/2-s0, 3))
toplam = t-ARA/2+SONP; sahne[-1] = round(sahne[-1]+SONP, 3)
O = f'/tmp/kz/v8/{dil}'; os.makedirs(O, exist_ok=True)
filt.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,apad=whole_dur={toplam:.3f}[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mp,'-filter_complex',';'.join(filt),'-map','[o]','-ac','1','-ar','44100',f'{O}/ses.wav'], check=True)
json.dump({'sahne': sahne, 'toplam': round(toplam, 3)}, open(f'{O}/plan.json', 'w'))
ust = open(f'{N}/denetim/ass_ust.txt').read()
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
TUR = "&H0028A0FF&"; sat = []
b1, b2 = ("V8 motor neden", "homurdanır") if dil == "tr" else ("Why does", "a V8 rumble")
ust_y = "ASLINDA NASIL ÇALIŞIR" if dil == 'tr' else "SO THAT'S HOW"
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(3.2)},Ust,,0,0,0,,{{\\fad(200,250)}}{ust_y}")
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(3.2)},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}{b1}\\N{b2}{{\\c{TUR}}}?")
for ti in range(len(P)):
    ws = [x for x in W if x[0] == ti]; g = []; G = []
    for k in range(len(ws)-1, 0, -1):      # altyazıda "V sekiz" -> "V8"
        if ws[k-1][1] == 'V' and ws[k][1] in ('sekiz', 'eight'): ws[k-1:k+1] = [[ti, 'V8', ws[k-1][2], ws[k][3]]]
    for x in ws:
        g.append(x)
        if len(g) >= 3 or x[1].endswith((',', '.', '?', '!', ':')): G.append(g); g = []
    if g: G.append(g)
    for gi, g in enumerate(G):
        for j, x in enumerate(g):
            bas = x[2]; bit = g[j+1][2] if j+1 < len(g) else x[3]+0.15
            if j+1 == len(g) and gi+1 < len(G): bit = min(bit, G[gi+1][0][2])
            bit = max(bit, bas+0.08)
            parca = ' '.join((f"{{\\c{TUR}}}{y[1]}{{\\c&H00FFFFFF&}}" if y is x else y[1]) for y in g)
            sat.append(f"Dialogue: 0,{ts(bas)},{ts(bit)},Alt,,0,0,0,,{parca}")
open(f'{O}/altyazi.ass', 'w').write(ust+'\n'.join(sat)+'\n')
print(dil, 'sahne', sahne, 'toplam', round(toplam, 2))
