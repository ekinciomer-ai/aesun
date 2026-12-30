# zil_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='kapi_zili_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/kapi_zili.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,U[u])+d)
VUR=[(A(0,'bas',.16),1),(A(0,'cek',.22),2),(A(3,'vur'),1),(A(4,'vu2'),2)]
ev=[[r(.3),'zip',.6],[A(0,'neden'),'blip'],[r(8),'whoosh',.8],[A(1,'tra'),'blip'],[A(1,'zay'),'tink'],[r(16),'whoosh',.8],[A(2,'ba2'),'tok',.1],[A(2,'mik'),'zip',.8],[A(3,'kay'),'zip',.4],[A(4,'ce2'),'tok',.1],[A(4,'son'),'blip'],[r(45.1),'whoosh',1],[A(5,'kam',-.4),'tok',.2]]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
import numpy as np,wave
SR=44100; b=np.zeros(int(SR*(z['end']+4)))
def not_(t0,f,g,son=1.1):          # metal plaka: temel + uyumsuz üst tonlar, uzun sönüm
    n=int(SR*3); d=np.arange(n)/SR; w=sum(k*np.sin(2*np.pi*f*o*d)*np.exp(-d*son*s) for o,k,s in((1,1,1),(2.76,.32,2.4),(5.4,.12,5)))*np.clip(d/.002,0,1); i=int(max(0,t0)*SR); b[i:i+n]+=w[:len(b)-i]*g
for t0,p_ in VUR: not_(t0,659.3 if p_==1 else 523.3,.20)
h=A(5,'hop'); 
for k,f in enumerate((784,988,1175)): not_(h+.15*k,f,.05,5)     # kameralı zil: kısa elektronik ses
with wave.open(O+'/bip.wav','wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((b*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-i',O+'/bip.wav','-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[2:a]volume=0.9[b];[m][v][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
