# tost_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,8,16,26,36,45,57]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='tost_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/tost.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
A=lambda k,u,d=0: r(an(k,U[u])+d)
ev=[[r(.3),'zip',.8],[A(0,'fis'),'blip'],[A(0,'kol0'),'tok',.2],[A(0,'kol0',.5),'tink'],[A(0,'kol0',1.7),'tok',.2],[A(0,'kol0',2.2),'tink'],[A(0,'neden'),'blip'],
    [r(8),'tok',.2],[A(1,'kol'),'zip',1.2],[A(1,'kol',1.6),'tok',.1],[A(1,'elek'),'zip',.8],[r(16),'blip'],[A(2,'tel'),'tink'],[A(2,'kor',-.3),'whoosh',1.2],[A(2,'kizar'),'blip'],
    [r(26),'blip'],[A(3,'mik'),'tink'],[A(3,'ceker'),'zip',.8],[A(3,'yok',-.2),'tok',-.2],[A(3,'yok'),'tink'],[r(36.4),'tok',.2],[r(37),'tok',.1],[A(4,'say'),'blip'],[A(4,'kes'),'tok',-.2],
    [A(4,'firla',-.05),'whoosh',.8],[A(4,'firla'),'tink'],[r(45),'blip'],[A(5,'catal'),'tok',-.2],[A(5,'cek'),'zip',.8],[A(5,'sogu'),'tink']]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
