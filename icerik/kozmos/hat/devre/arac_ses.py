# arac_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,4.5,13,21,30,39,45]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='arac_sarj_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/arac_sarj.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
ev=[[r(1.2),'zip',1.2],[r(4.5),'blip'],[r(6.6),'tink'],[r(8.8),'blip'],[r(an(2,U['tak'])-1),'whoosh',1.2],[r(an(2,U['tak'])+.4),'tok',.2],
    [r(an(2,U['dok'])),'zip',.8],[r(21),'blip'],[r(an(3,U['uzun'])),'zip',1.4],[r(an(3,U['yari'])),'tink'],[r(30),'blip'],
    [r(an(4,U['alti'])),'zip',.8],[r(an(4,U['kapa'])),'tok',-.3],[r(an(4,U['kapa'])+.8),'zip',1.6],[r(39),'whoosh',1.2],
    [r(an(5,U['cik'])+.4),'tok',-.3]]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
