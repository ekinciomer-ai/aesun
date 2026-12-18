# Yeni seslendirme + ASR kelime zamanları -> sahne parçaları, süreler, senkron altyazı, ses zaman çizelgesi
# kullanım: duzelt.py vox.json ham.mp3 asr_kelimeler.json cikis_klasoru
import sys, json, re, difflib, subprocess, os
vox, ham, asr, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
metin = json.load(open(vox, encoding='utf-8'))['metin']
bloklar = [re.sub(r'\[[^\]]*\]', ' ', b).split() for b in metin.split('[dur 1.2]')]
def nm(w): return re.sub(r"[^a-zçğıöşü0-9]", "", w.replace('İ','i').replace('I','ı').lower())
ref = [(bi, w) for bi, b in enumerate(bloklar) for w in b]
A = json.load(open(asr, encoding='utf-8'))
hyp = [nm(x['k']) for x in A]
sm = difflib.SequenceMatcher(None, [nm(w) for _, w in ref], hyp, autojunk=False)
zam = [None]*len(ref)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal':
        for k in range(i2-i1): zam[i1+k] = (A[j1+k]['b'], A[j1+k]['s'])
    elif op == 'replace' and j2 > j1:
        b0, s0 = A[j1]['b'], A[j2-1]['s']; n = i2-i1
        for k in range(n): zam[i1+k] = (b0+(s0-b0)*k/n, b0+(s0-b0)*(k+1)/n)
# boşlukları doldur (komşulardan)
for i in range(len(zam)):
    if zam[i] is None:
        p = next((zam[j][1] for j in range(i-1, -1, -1) if zam[j]), 0.0)
        q = next((zam[j][0] for j in range(i+1, len(zam)) if zam[j]), p+0.4)
        zam[i] = (p, max(p+0.05, min(q, p+0.4)))
uyumsuz = sum(1 for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal' for _ in range(max(i2-i1,j2-j1)))
NB = len(bloklar)
bas = [min(zam[i][0] for i,(bi,_) in enumerate(ref) if bi==b) for b in range(NB)]
son = [max(zam[i][1] for i,(bi,_) in enumerate(ref) if bi==b) for b in range(NB)]
PAY0, PAY1, LEAD, TAIL = 0.12, 0.25, 0.4, 0.9
parca = [(max(0, bas[b]-PAY0), son[b]+PAY1) for b in range(NB)]
sure = [round(LEAD + (s-b) + TAIL, 2) for b, s in parca]
ST = [0.0]
for d in sure: ST.append(round(ST[-1]+d, 3))
# altyazı parçaları: cümle sonu (.?!:) ya da 7 kelime
CH = []; cur = []
def kapat():
    global cur
    if cur: CH.append(cur); cur = []
for i, (bi, w) in enumerate(ref):
    if cur and ref[i-1][0] != bi: kapat()
    off = ST[bi] + LEAD - parca[bi][0]
    cur.append([w, round(zam[i][0]+off, 3), round(zam[i][1]+off, 3)])
    if re.search(r'[.?!:]$', w) or (len(cur) >= 7 and w.endswith(',')) or len(cur) >= 9: kapat()
kapat()
chunks = []
for k, c in enumerate(CH):
    b = c[0][1]-0.15; s = c[-1][2]+0.5
    if k+1 < len(CH): s = min(s, CH[k+1][0][1]-0.17)
    chunks.append({'b': round(b,3), 's': round(s,3), 'w': c})
json.dump(chunks, open(f'{out}/altyazi.json','w',encoding='utf-8'), ensure_ascii=False)
json.dump({'parcalar': [{'kaynak_bas': round(b,3), 'kaynak_son': round(s,3)} for b,s in parca], 'sureler': sure, 'starts': ST}, open(f'{out}/plan.json','w'))
# ses zaman çizelgesi (yumuşak kesim)
f=[]; labs=[]
for i,(b,s) in enumerate(parca):
    d=int((ST[i]+LEAD)*1000); L=s-b
    f.append(f"[0:a]atrim={b:.3f}:{s:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L-0.08:.3f}:d=0.08,adelay={d}|{d}[v{i}]"); labs.append(f"[v{i}]")
f.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,apad=whole_dur={ST[-1]:.3f}[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',ham,'-filter_complex',';'.join(f),'-map','[o]','-ac','1','-ar','44100',f'{out}/ses_zaman.wav'],check=True)
print('uyumsuz kelime', uyumsuz, '/', len(ref))
print('SURELER=' + ','.join(map(str,sure)))
print('STARTS=' + ','.join(map(str,ST)))
for c in chunks: print(f"{c['b']:6.2f}-{c['s']:6.2f} " + ' '.join(w[0] for w in c['w']))
