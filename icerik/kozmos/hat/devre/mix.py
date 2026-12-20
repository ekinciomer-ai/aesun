# Seslendirmeye göre zaman çizelgesi + ses karışımı
# kullanım: python3 mix.py <konu> <ses.wav (ses_hazirla çıktısı)> <cikti.wav> '<ses_hazirla JSON>'   (konu: el_feneri | sac_kurutma)
import sys, json, subprocess, re, numpy as np, os
konu, mp3, out = sys.argv[1:4]
ana = konu[:-3] if konu.endswith('_en') else konu   # EN sürüm aynı olay çizelgesini kullanır
D = os.path.dirname(os.path.abspath(__file__))
N = {'el_feneri':6, 'sac_kurutma':5}[ana]
# 1) bölüm başları: ses_hazirla.py çıktısı (4. argüman, JSON)
LEAD = 0.6
if sys.argv[4] == 'hazir':   # ses_v3.py zaman dosyasını zaten yazdı
    z = json.load(open(f'{D}/zaman_{konu}.json')); seg, end = z['seg'], z['end']
else:
    info = json.loads(sys.argv[4])
    seg = [0.0] + [round(x+LEAD,2) for x in info['starts'][1:]]
    end = round(info['toplam'] + LEAD + 1.8, 2)
    json.dump({'seg':seg,'end':end}, open(f'{D}/zaman_{konu}.json','w'))
print('seg', seg, 'end', end)
# 2) eski olay zamanlarını gerçek zamana çevir (warp'ın tersi, örnekleyerek)
if ana=='el_feneri':
    OLD=[3.5,10.5,18.5,26,33.2,38]
    def warp(tr):
        a=seg; a1=a[1]
        if tr<a1-2.8: return -1
        if tr<a1: return tr-(a1-2.8)
        for k in range(1,6):
            s_=a[k]; e_=a[k+1] if k<5 else end
            if tr<e_ or k==5:
                oS=OLD[k-1]-.7; oE=OLD[k]-.7 if k<5 else 38
                return min(oE, oS+(tr-s_)*(oE-oS)/(e_-s_))
else:
    OLD=[3.5,11,19,28,33]
    def warp(tr):
        a=seg
        if tr<a[1]: return min(tr*1.1,2.8)
        for k in range(1,5):
            s_=a[k]; e_=a[k+1] if k<4 else end
            if tr<e_ or k==4:
                oS=OLD[k-1]-.7; oE=OLD[k]-.7 if k<4 else 33
                return min(oE, oS+(tr-s_)*(oE-oS)/(e_-s_))
ts = np.arange(0,end,1/200); ws=np.array([warp(x) for x in ts])
def real(o):
    i = np.argmax(ws>=o); return float(ts[i])
ev = json.load(open(f'{D}/olaylar_{ana}.json'))
ev2=[]
for e in ev:
    e=list(e); t0=e[0]; e[0]=real(t0)
    if e[1] in ('motor','hum'): e[2]=real(e[2])
    if e[1] in ('zip','whoosh'): e[2]=max(.3, real(t0+e[2])-e[0])
    ev2.append(e)
if ana=='el_feneri': ev2 += [[0.3,'tok',0.0],[0.9,'tink']]
json.dump(ev2, open('/tmp/olay_gercek.json','w'))
subprocess.run(['python3',f'{D}/ses.py','/tmp/muzik.wav',str(end),'/tmp/olay_gercek.json'],check=True)
# 3) karışım: müzik+efekt %38, ses önde
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/muzik.wav','-i',mp3,'-filter_complex',
  f'[1:a]aresample=44100,adelay={int(LEAD*1000)}|{int(LEAD*1000)},loudnorm=I=-15:TP=-1.5:LRA=9,volume=1.0[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
  '-map','[o]','-ar','44100',out],check=True)
print('tamam', out)
