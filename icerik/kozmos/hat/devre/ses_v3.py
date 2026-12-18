# Seslendirmeyi kelime zamanlarıyla temizler ve videoya hazırlar (v3).
# - Whisper kelime zamanlarına göre konuşmayı parçalara böler; bozuk parçaları (elle verilen) atar
# - Uzun duraklamaları kısaltır (yalnız kelime ARASINDA keser, kelime kuyruğuna dokunmaz), 1.15x hızlandırır
# - Bölüm başlarını metindeki [dur 1.0] işaretlerinden bulur → zaman_<konu>.json
# - Metindeki kelimelere zaman atar → altyazi_<konu>.json (kelimeye senkron alt yazı)
# kullanım: python3 ses_v3.py <konu> ham.mp3 kelimeler.json is.json cikti_ses.wav "atilacak1|atilacak2"
import sys, json, re, subprocess, os, difflib
konu, ham, kelf, isf, out, atil = sys.argv[1:7]
atil = set(x for x in atil.split('|') if x)
D = os.path.dirname(os.path.abspath(__file__))
HIZ, LEAD, IC, ARA = 1.15, 0.6, 0.32, 0.75   # hız, ses gecikmesi, cümle içi es, bölüm arası es

def nm(s):
    s = s.replace('İ','i').replace('I','ı').lower(); return re.sub(r'[^a-zçğıöşü0-9]', '', s)
# metin → bölümler → kelimeler
metin = json.load(open(isf))['metin']
bol = [re.sub(r'\[[^\]]*\]', ' ', b).split() for b in metin.split('[dur 1.0]')]
bol = [b for b in bol if b]
ref = [(w, i) for i, b in enumerate(bol) for w in b]
W = [w for w in json.load(open(kelf)) if w['k'] not in atil]
# hizalama (bulanık): her metin kelimesine en iyi whisper kelimesi
R = [nm(w) for w, _ in ref]; H = [nm(w['k']) for w in W]
n, m = len(R), len(H); INF = 1e9
dp = [[INF]*(m+1) for _ in range(n+1)]; bk = [[None]*(m+1) for _ in range(n+1)]
for i in range(n+1): dp[i][0] = i
for j in range(m+1): dp[0][j] = j*.6
for i in range(1, n+1):
    for j in range(1, m+1):
        r = difflib.SequenceMatcher(None, R[i-1], H[j-1]).ratio()
        c = [(dp[i-1][j-1] + (1-r)*1.5, 'm'), (dp[i-1][j] + 1, 'r'), (dp[i][j-1] + .6, 'h')]
        dp[i][j], bk[i][j] = min(c)
i, j, es = n, m, {}
while i > 0 and j > 0:
    o = bk[i][j]
    if o == 'm': es[i-1] = j-1; i -= 1; j -= 1
    elif o == 'r': i -= 1
    else: j -= 1
# metin kelimesi ham zamanları (eşleşmeyenler aradeğer)
rt = [None]*n
for i in range(n):
    if i in es: rt[i] = (W[es[i]]['b'], W[es[i]]['s'])
for i in range(n):
    if rt[i] is None:
        a = next((rt[k][1] for k in range(i-1, -1, -1) if rt[k]), 0); b = next((rt[k][0] for k in range(i+1, n) if rt[k]), a+.4)
        rt[i] = (a, b)
# konuşma parçaları (whisper kelimelerinden), bölüm sınırları metin kelimelerinden
ilk = [next(k for k in range(n) if ref[k][1] == s) for s in range(len(bol))]
bas_ham = [rt[k][0] for k in ilk]
P = []
for w in W:
    a, b = max(0, w['b']-.06), w['s']+.16
    if P and a - P[-1][1] < .45: P[-1][1] = max(P[-1][1], b)
    else: P.append([a, b])
son = rt[-1][1] + .35; P[-1][1] = min(max(P[-1][1], son), son+.2)
# yeni zaman çizelgesi
cik = []; t = 0; harita = []
for k, (a, b) in enumerate(P):
    if k:
        yeni_bolum = any(P[k-1][1] <= x <= a+.05 for x in bas_ham[1:])
        t += ARA if yeni_bolum else IC
    harita.append((a, b, t)); cik.append((a, b, t)); t += b-a
def yeni(x):
    for a, b, t0 in harita:
        if x <= b: return (t0 + max(0, x-a)) / HIZ
    return (harita[-1][2] + harita[-1][1]-harita[-1][0]) / HIZ
# sesi kur (ffmpeg: parçalar + sessizlik, sonra atempo)
flt = []; ins = ''
for k, (a, b, t0) in enumerate(cik):
    flt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0,b-a-.03):.3f}:d=0.03[p{k}]")
    if k: flt.append(f"aevalsrc=0:d={t0-(cik[k-1][2]+cik[k-1][1]-cik[k-1][0]):.3f}:s=44100[s{k}]"); ins += f"[s{k}]"
    ins += f"[p{k}]"
nn = len(cik)*2-1
flt.append(f"{ins}concat=n={nn}:v=0:a=1,aresample=44100,atempo={HIZ}[o]")
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',ham,'-filter_complex',';'.join(flt),'-map','[o]','-ac','1',out], check=True)
toplam = yeni(1e9)
seg = [0.0] + [round(yeni(x)-.25+LEAD, 2) for x in bas_ham[1:]]
json.dump({'seg':seg, 'end':round(toplam+LEAD+1.8,2)}, open(f'{D}/zaman_{konu}.json','w'))
alt = [{'w':w, 't':round(yeni(rt[i][0])+LEAD,3), 'e':round(yeni(rt[i][1])+LEAD,3), 's':s} for i,(w,s) in enumerate(ref)]
json.dump(alt, open(f'{D}/altyazi_{konu}.json','w'), ensure_ascii=False)
print(json.dumps({'seg':seg,'toplam':round(toplam,2),'eslesmeyen':[ref[i][0] for i in range(n) if i not in es]}, ensure_ascii=False))
