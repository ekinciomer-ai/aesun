import json,sys,subprocess,glob,os
from PIL import Image
S=[int(v) for v in sys.argv[1].split(',')];HER=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
C={1:(20,0,20,760,28,38),2:(0,20,0,150,28,24),3:(4,16,-24,190,30,24),4:(0,9,0,80,24,22),5:(0,8,0,300,26,40),6:(0,14,0,130,30,24),7:(0,5,0,170,26,26),8:(4,14,0,125,26,22),9:(0,10,0,190,28,34),10:(0,24,10,280,34,26),11:(0,22,10,300,34,26),12:(0,8,20,300,24,30)}
C={int(k):v for k,v in {**C,**HER}.items()}
kam=[];t=0
for s in S:c=C[s];q=[s*620+c[0],*c[1:]];kam+=[[t,*q],[t+1.9,*q]];t+=2
B=dict(kat={},sure_={},sil={'r6':[[-9,0]]} if '-b' not in sys.argv else {f'{k}{n}':[[-9,0]] for k in 'gdf' for n in range(1,13)},kaldir={},golge={},gunes=[[0,35,46]],kam=kam,tavan=999)
json.dump(dict(sure=60,yatay=0,cekim=[{'b':0,'s':99,'etiket':[]}],altyazi=[],ses=[],Z=B),open('deneme.json','w'));[os.remove(f) for f in glob.glob('k_*')]
o=subprocess.run(['python3','film.py','kare',*[str(i*2+1) for i in range(len(S))]],env={**os.environ,'AD':'deneme','OL':'.6','SS':'1.5','SM':'4096'},capture_output=True,text=True);print('\n'.join(l for l in (o.stdout+o.stderr).split('\n') if 'GL D' not in l)[-700:])
L=sorted(glob.glob('k_*.jpg'));n=min(6,len(L));w=430;h=764;W=Image.new('RGB',(n*w,h*(-(-len(L)//n))))
for i,f in enumerate(L):W.paste(Image.open(f).resize((w,h),Image.LANCZOS),(i%n*w,i//n*h))
W.save('/tmp/k.jpg',quality=90)
