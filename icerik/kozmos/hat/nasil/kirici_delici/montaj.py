# montaj.py <dil> <KOD> : Blender kareleri + plan -> video
import json,subprocess,sys,os,glob
dil,kod=sys.argv[1:3]; B=os.path.dirname(os.path.abspath(__file__)); O=f'/tmp/kz/delici/{dil}'
K=json.load(open(f'{B}/kurgu.json'))['sahneler']; P=json.load(open(f'{O}/plan.json'))
def ff(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
L=[]; DON=float(os.environ.get('DON','0'))
for sh,D in zip(K,P['sahne']):
    g=f'/tmp/kz/delici/m/{sh["kod"]}.mp4'; c=f'/tmp/kz/delici/_{dil}_{sh["kod"]}.mp4'      # g: bulutta basılan sahne (kozmos-delici-cikti)
    T=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',g],capture_output=True,text=True).stdout.strip().strip(','))
    L.append(c)
    if os.path.exists(c) and os.path.getmtime(c)>os.path.getmtime(f'{O}/plan.json'): continue
    pts=f'PTS*{(D+0.6)/T:.5f}'
    if sh['kod']=='s6_bak' and DON:      # "delmeden önce" cümlesi başlarken makine geri çekilsin
        a=DON*(D+0.6); k=5.6/13.25*T; pts=f"if(lt(T\\,{k:.3f})\\,T*{a/k:.5f}\\,{a:.4f}+(T-{k:.3f})*{(D+0.6-a)/(T-k):.5f})/TB"
    ff('-i',g,'-vf',f"setpts={pts},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,trim=duration={D:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,format=yuv420p",
       '-c:v','libx264','-crf','16','-preset','fast',c)
open(f'{O}/liste.txt','w').write(''.join(f"file '{x}'\n" for x in L))
ff('-f','concat','-safe','0','-i',f'{O}/liste.txt','-c','copy',f'{O}/sessiz.mp4')
ff('-i',f'{O}/sessiz.mp4','-i',f'{O}/ses.wav','-vf',f'ass={O}/altyazi.ass','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',f'/tmp/kz/yay/tam/{kod}.mp4')
print('ok',kod)
