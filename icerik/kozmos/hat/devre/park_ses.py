# park_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='park_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/park.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,U[u])+d)
# uyarı sesleri: sayfadaki hesapla aynı (eski zaman ekseninde)
io=lambda e: 4*e**3 if e<.5 else 1-(-2*e+2)**3/2
sg=lambda t,a,b: min(1,max(0,(t-a)/(b-a)))
UZ,YAK=22,9; SI=an(4,U['sik']); HC=an(4,U['hic']); CB=an(3,U['cab'])
N=[[0,UZ],[CB-1.0,UZ],[CB+.7,YAK],[36,YAK],[36.9,UZ],[SI-1.2,UZ-2],[HC,3.2],[45,3.2],[46.2,UZ],[57,UZ]]
def uzak(t):
    v=N[0][1]
    for i in range(1,len(N)):
        if t>=N[i-1][0]: v=N[i-1][1]+(N[i][1]-N[i-1][1])*io(sg(t,N[i-1][0],N[i][0]))
    return v
BIP=[]; q=36.9
while q<HC: BIP.append((r(q),.1)); q+=.16+.055*max(0,uzak(q)-3.2)
BIP.append((r(HC),r(45)-r(HC)))
ev=[[r(.3),'zip',.8],[A(0,'kam'),'blip'],[A(0,'din'),'tink'],[A(0,'neden'),'blip'],[r(8),'tok',.2],[A(1,'vit'),'tok',.1]]
q=an(1,U['ses'])
while q<15.2: ev.append([r(q),'tink']); q+=1.7
HIZ=13; q=an(2,U['duv'])-UZ/HIZ
while q<an(2,U['sus'])+3 and q<25.2:
    if q>15.2: ev+=[[r(q),'zip',.6],[r(q+UZ/HIZ),'tok',.1],[r(q+2*UZ/HIZ),'tink']]
    q+=2*UZ/HIZ+1.0
q=max(26.3,an(3,U['sur'])-1.6)
while q<35.4: d=uzak(q+.3); ev+=[[r(q),'zip',.6],[r(q+2*d/HIZ),'tink']]; q+=2*d/HIZ+.9
ev+=[[r(26),'blip'],[A(3,'cab',-1),'whoosh',.9],[r(36),'whoosh',.8],[r(45.1),'whoosh',1],[r(46),'tok',.1],[r(46.4),'tok',.2],[A(5,'bak'),'blip']]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
import numpy as np,wave
SR=44100; b=np.zeros(int(SR*(z['end']+1)))
for t0,u in BIP:
    n=int(SR*u); d=np.arange(n)/SR; e=np.clip(d/.006,0,1)*np.clip((u-d)/.012,0,1); i=int(t0*SR); w=e*(np.sin(2*np.pi*1180*d)+.25*np.sin(2*np.pi*2360*d))*(.10 if u<1 else .05); b[i:i+n]+=w[:len(b)-i]
with wave.open(O+'/bip.wav','wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((b*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-i',O+'/bip.wav','-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[2:a]volume=0.9[b];[m][v][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
