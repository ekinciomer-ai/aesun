import json,subprocess,os,glob
from PIL import Image
R=[]
def c(ad,Z,ks,out):
    B=dict(ev=ad,kat={},sure_={},sil={},kaldir={},golge={},gunes=[[0,35,78]],dokul=[90,91,92],huzme=[90,91],kuyu=[90,91,92,93,94]);B.update(Z)
    json.dump(dict(sure=60,yatay=0,cekim=[{'b':0,'s':99,'etiket':[]}],altyazi=[],ses=[],Z=B),open('deneme.json','w'));[os.remove(f) for f in glob.glob('k_*')]
    subprocess.run(['python3','film.py','kare',*ks],env={**os.environ,'AD':'deneme','OL':'.8','SS':'1.25','SM':'2048'},capture_output=True)
    for i,f in enumerate(sorted(glob.glob('k_*.jpg'))):Image.open(f).save(f'/tmp/tp_{out}{i}.jpg')
c('avlu',dict(sil={k:[[-9,0]] for k in('cati','yaprak','guz','cizgi','bosluk')},kam=[[0,-3.6,0,0,42,0,89],[2,-3.6,0,0,42,0,89],[4,3.6,0,0,42,0,89],[6,3.6,0,0,42,0,89]]),['1','5'],'a')
g=lambda t:{f'{a}{i}':[[(3*i),0]] for i in(1,2) for a in()}
S={}
for i in(0,1,2):
    for a in('duv','cam','yan','yab','dos','zem','mer','kor','es','ki'):S[f'{a}{i}']=[[(9-3*i)-1.3,0]]
for a in('dosT','ter','camT','esT','kiT','kapak','cizgi','arsa','balkon'):S[a]=[[-9,0]]
c('dar',dict(sil=S,kam=[[0,0,0,0,44,0,89],[9,0,0,0,44,0,89]]),['1','4.5','7.5'],'d')
c('mini',dict(sil={k:[[-9,0]] for k in('cati','asma','tente','isk','yal','kyat')},kam=[[0,0,0,0,24,90,89],[9,0,0,0,24,90,89]]),['1'],'m')
F=['a0','a1','d0','d1','d2','m0'];W=Image.new('RGB',(6*400,711))
for i,f in enumerate(F):W.paste(Image.open(f'/tmp/tp_{f}.jpg').resize((400,711),Image.LANCZOS),(i*400,0))
W.save('/tmp/k.jpg',quality=92)
