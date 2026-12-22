# montaj.py <dil> <KOD> : Blender kareleri + plan -> video
import json,subprocess,sys,os,glob
dil,kod=sys.argv[1:3]; B=os.path.dirname(os.path.abspath(__file__)); O=f'/tmp/kz/kart/{dil}'
K=json.load(open(f'{B}/kurgu.json'))['sahneler']; P=json.load(open(f'{O}/plan.json'))
def ff(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
L=[]
for sh,D in zip(K,P['sahne']):
    fr=sorted(glob.glob(f"{B}/kareler/{sh['kod']}/f_*.png")); n=len(fr)
    c=f'/tmp/kz/kart/_{dil}_{sh["kod"]}.mp4'
    # parça kareler ve plandan yeniyse yeniden basma
    if os.path.exists(c) and os.path.getmtime(c)>max(map(os.path.getmtime,fr+[f'{O}/plan.json'])): L.append(c); continue
    ff('-framerate',f'{n/(D+0.6):.4f}','-pattern_type','glob','-i',f"{B}/kareler/{sh['kod']}/f_*.png",'-vf',
       f"minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,trim=duration={D:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,format=yuv420p",
       '-c:v','libx264','-crf','16','-preset','fast',c); L.append(c)
open(f'{O}/liste.txt','w').write(''.join(f"file '{x}'\n" for x in L))
ff('-f','concat','-safe','0','-i',f'{O}/liste.txt','-c','copy',f'{O}/sessiz.mp4')
ff('-i',f'{O}/sessiz.mp4','-i',f'{O}/ses.wav','-vf',f'ass={O}/altyazi.ass','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',f'/tmp/kz/yay/tam/{kod}.mp4')
print('ok',kod)
