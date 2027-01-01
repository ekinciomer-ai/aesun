# supurge_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='supurge_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/supurge.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+(U[u] if isinstance(u,str) else u)*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,u)+d)
ev=[[r(.3),'whoosh',.8],[A(0,'dur'),'tok',.2],[A(0,'don'),'zip',.8],[A(0,'neden'),'blip'],[r(8),'whoosh',.8],[A(1,'pen'),'tink'],[A(1,'isi'),'zip',.6],[A(1,'gor'),'blip'],[r(16),'whoosh',.8]]
q=17.0
while q<25: ev.append([r(q),'tink']); q+=1.8
ev+=[[A(2,'car'),'tok',.1],[A(2,'goz'),'blip'],[A(2,'vari'),'blip'],[A(3,'uza'),'zip',.8],[A(3,'yok'),'blip'],[A(3,'bil'),'blip'],[A(3,'drd'),'tok',.25],[A(4,'ger'),'zip',.8],[A(4,'ile'),'blip'],[A(4,'gri'),'tink'],[A(4,'yer'),'whoosh',.9],[r(45.1),'whoosh',.9],[A(5,'hal'),'tok',.1],[A(5,'bos'),'blip'],[A(5,'toz',-.9),'whoosh',.8]]
for k in range(4): ev.append([A(5,'sil',.3*k),'zip',.3])
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
import numpy as np,wave
# tekerlek motoru: robot yürürken alçak vızıltı, durunca susar
SR=44100; n=int(SR*(z['end']+1)); tt=np.arange(n)/SR; b=np.zeros(n)
for p,q,g in [(0,an(0,'dur'),1),(an(0,'don')+.4,7.5,.8),(16.4,an(3,'uza')-.4,.8),(an(4,'ger')-.1,an(4,'ger')+1.1,1),(an(4,'ile'),44.9,1),(45.1,an(5,'hal')+.8,1)]:
    p,q=r(p),r(q); b+=np.clip((tt-p)/.15,0,1)*np.clip((q-tt)/.12,0,1)*g*(.018*np.sin(2*np.pi*176*tt)+.010*np.sin(2*np.pi*352*tt+.6*np.sin(2*np.pi*11*tt)))
with wave.open(O+'/bip.wav','wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((b*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-i',O+'/bip.wav','-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[2:a]volume=0.9[b];[m][v][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
