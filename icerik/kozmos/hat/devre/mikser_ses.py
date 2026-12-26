# mikser_ses.py zaman.json ses.wav cikti.wav
import json,re,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,4.5,13,21,30,39,45]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
# olay oranları sayfadaki U sözlüğünden okunur, böylece görüntü ile efekt aynı anda kalır
D='/home/user/aesun/icerik/kozmos/hat/devre'
en='mikser_en' in sys.argv[1]
m=re.search(r'const U=EN\?\{(.*?)\}:\{(.*?)\}',open(D+'/mikser.html').read())
U={k:float(v) for k,v in (p.split(':') for p in m.group(1 if en else 2).split(','))}
def an(k,u): return OLD[k]+u*(OLD[k+1]-OLD[k])
ev=[[r(.3),'zip',.8],[r(an(0,U['cevir'])),'tok',.2],[r(an(0,U['cevir'])+.4),'whoosh',1.2],[r(an(0,U['zayif'])-.9),'whoosh',1.0],[r(an(0,U['zayif'])),'zip',.6],
    [r(4.5),'whoosh',1.2],[r(an(1,U['sargi'])),'blip'],[r(an(1,U['dis'])),'zip',1.2],[r(an(1,U['orta'])),'tink'],
    [r(13),'blip'],[r(an(2,U['tam'])),'zip',.8],[r(an(2,U['guclu'])),'tink'],[r(an(2,U['yavas'])),'tok',-.2],[r(21),'blip'],[r(an(3,U['atla'])-.2),'tok',.2],[r(an(3,U['zayif2'])),'zip',.6],[r(an(3,U['hizli'])),'whoosh',1.4],
    [r(30),'blip'],[r(an(4,U['karsi'])),'tink'],[r(an(4,U['az'])),'tok',.2],[r(an(4,U['daha'])),'whoosh',1.4],[r(39.2),'blip'],[r(an(5,U['elek'])),'tok',.1]]
ev.sort(key=lambda e:e[0])
json.dump(ev,open(O+'/olay.json','w'))
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
