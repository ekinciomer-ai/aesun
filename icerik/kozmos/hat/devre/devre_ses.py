# devre_ses.py zaman.json ses.wav cikti.wav
import json,sys,subprocess
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,4.5,13,21,31,40,44]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
ev=[[r(.3),'tok',-.3],[r(.6),'tok',.3],[r(4.5),'blip'],[r(5),'zip',1.5],[r(13),'blip'],[r(13),'tok',-.2],[r(14),'tok',.2],[r(14.5),'zip',1.5],
    [r(21),'blip'],[r(21),'tok',0],[r(22),'tok',.2],[r(22.5),'zip',1.0],[r(23.5),'hum',r(30.5),0.35],[r(31),'blip'],[r(31),'tok',.3],[r(32),'zip',1.5],[r(40),'whoosh',1.4]]
json.dump(ev,open('/tmp/kz/olay.json','w'))
D='/home/user/aesun/icerik/kozmos/hat/devre'
subprocess.run(['python3',f'{D}/ses.py','/tmp/kz/muzik.wav',str(z['end']),'/tmp/kz/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/kz/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
