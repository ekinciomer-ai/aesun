# ocak_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='induksiyon_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/induksiyon.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,U[u])+d)
ev=[[r(.3),'zip',.6],[A(0,'kay'),'blip'],[A(0,'ner'),'blip'],[r(8),'whoosh',.8],[A(1,'bob'),'blip'],[A(1,'ac'),'tok',.15],[A(1,'elk'),'zip',.7],[r(16),'whoosh',.8],[A(2,'mik'),'zip',.8],[r(26),'whoosh',.8],[A(3,'don'),'zip',.6],[A(3,'isi'),'tink'],[A(3,'ici'),'blip'],[A(4,'kal',-.2),'whoosh',.7],[A(4,'kes'),'tok',.1],[A(4,'sic'),'tink'],[r(45.1),'whoosh',1],[A(5,'mk'),'blip'],[A(5,'yap'),'tok',.25]]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
import numpy as np,wave
SR=44100; b=np.zeros(int(SR*(z['end']+4)))
rng=np.random.default_rng(3)
def fokur(a,c,g):                       # kaynama: rastgele küçük baloncuk 'blop'ları
    t0=a
    while t0<c:
        f=rng.uniform(260,620); n=int(SR*.07); d=np.arange(n)/SR; w=np.sin(2*np.pi*(f*d+f*5*d*d))*np.sin(np.pi*d/.07)**2; i=int(t0*SR); b[i:i+n]+=w[:len(b)-i]*g*rng.uniform(.4,1); t0+=rng.uniform(.03,.11)
def ugul(a,c,g):                        # telin kısık uğultusu
    i,j=int(a*SR),int(c*SR); d=np.arange(j-i)/SR; z_=np.clip(np.minimum(d,d[-1]-d)/.5,0,1); b[i:j]+=(np.sin(2*np.pi*100*d)+.4*np.sin(2*np.pi*200*d))*(.7+.3*np.sin(2.6*(d+a)))*z_*g
fokur(.3,r(7.8),.05); fokur(A(3,'isi',1),A(4,'kal',2),.05); ugul(A(1,'elk'),A(4,'kes'),.03)
with wave.open(O+'/bip.wav','wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((b*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-i',O+'/bip.wav','-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[2:a]volume=0.9[b];[m][v][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
