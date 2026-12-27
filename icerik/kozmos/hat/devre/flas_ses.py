# flas_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='flas_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/flas.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,U[u])+d)
ev=[[r(.3),'zip',.8],[A(0,'isik',-.1),'tok',.2],[A(0,'isik'),'whoosh',1.0],[A(0,'pil',-1.2),'whoosh',1.2],[A(0,'pil'),'tink'],
    [r(8),'blip'],[A(1,'dusuk',-.2),'tok',-.2],[A(1,'devre'),'zip',.8],[A(1,'volt'),'zip',1.2],[r(16),'blip'],[A(2,'kon'),'tink'],[A(2,'kova'),'zip',1.4],[A(2,'hazir'),'tink'],
    [r(26),'blip'],[A(3,'bas'),'tok',.2],[A(3,'bos',-.2),'whoosh',1.0],[A(3,'tup'),'blip'],[A(3,'parlar',-.2),'whoosh',1.2],[r(36),'blip'],[A(4,'yeni'),'zip',1.4],[r(45),'blip'],[A(5,'led'),'tink'],[A(5,'acma'),'tok',-.2]]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
