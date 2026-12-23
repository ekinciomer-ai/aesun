# servo_ses.py zaman.json ses.wav cikti.wav
import json,sys,subprocess
import tempfile; O=tempfile.mkdtemp()
z=json.load(open(sys.argv[1])); a=z['seg']+[z['end']]; OLD=[0,4.5,13,21,30,39,45]
def r(o):
    for k in range(len(OLD)-1):
        if o<OLD[k+1] or k==len(OLD)-2: return round(a[k]+(o-OLD[k])*(a[k+1]-a[k])/(OLD[k+1]-OLD[k]),2)
u=[.54,.685,.82] if 'servo_motor_en' not in sys.argv[1] else [.565,.745,.87]
d=[13+8*(x+.02) for x in u]
ev=[[r(1.2),'zip',1.6],[r(4.5),'blip'],[r(6.4),'whoosh',1.2],[r(7.2),'zip',2.4],[r(13),'blip'],[r(13.6),'tok',-.2],[r(14.2),'tok',.2],
    [r(d[0]),'zip',.8],[r(d[1]),'zip',.9],[r(d[2]),'zip',.8],[r(21),'blip'],[r(22.1),'tink'],[r(25.7),'zip',1.8],[r(28.2),'tink'],
    [r(30),'blip'],[r(30.9),'whoosh',1.0],[r(34.2),'zip',1.6],[r(39),'whoosh',1.4]]
json.dump(ev,open(O+'/olay.json','w'))
D='/home/user/aesun/icerik/kozmos/hat/devre'
subprocess.run(['python3',f'{D}/ses.py',O+'/muzik.wav',str(z['end']),O+'/olay.json'],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',O+'/muzik.wav','-i',sys.argv[2],'-filter_complex',
 '[1:a]aresample=44100,adelay=600|600,loudnorm=I=-15:TP=-1.5:LRA=9[v];[0:a]volume=0.38[m];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]',
 '-map','[o]','-ar','44100',sys.argv[3]],check=True); print('ok',sys.argv[3])
