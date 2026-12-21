# kapi_ses.py zaman.json ses.wav cikti.wav
import json,sys,subprocess
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,4.5,13,21,30,39,45]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
ev=[[r(.2),'tok',-.3],[r(.5),'tok',.3],[r(1.6),'hum',r(4.2),0.4],[r(4.5),'blip'],[r(6.2),'tok',-.4],[r(6.5),'hum',r(11.6),0.3],[r(13),'blip'],[r(14.8),'tok',.1],
    [r(21),'blip'],[r(23.2),'zip',1.3],[r(26.5),'tok',.1],[r(29.6),'tok',.3],[r(30),'blip'],[r(30.8),'hum',r(36.5),0.45],[r(36.7),'tok',.1],[r(39),'whoosh',1.4]]
json.dump(ev,open('/tmp/kz/olay.json','w'))
D='/home/user/aesun/icerik/kozmos/hat/devre'
subprocess.run(['python3',f'{D}/ses.py','/tmp/kz/muzik.wav',str(z['end']),'/tmp/kz/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/kz/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
