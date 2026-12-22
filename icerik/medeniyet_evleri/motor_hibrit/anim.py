import glob,os,cv2,sys
from multiprocessing import Pool
def f(p):
    cv2.setNumThreads(1);from boya import boya
    n=os.path.basename(p)[:-4];o=f'anim/{n}.jpg'
    if not os.path.exists(o):
        k={}
        if n[:2] in('UF','VF'):
            import math
            u=int(n[3:])/81;u=u*u*(3-2*u)*.6+u*.4;x,y,z=24-37.5*u,-112+79*u,63-50*u**.9;ds=math.sqrt(x*x+y*y+(z-8)**2);k=dict(uz0=math.log(ds)+.12+.1*(1-u),kal=2.6+1.4*u,pus=230)
        r,_,_=boya(p,**k);cv2.imwrite(o,cv2.resize(r,(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
if __name__=='__main__':
    os.makedirs('anim',exist_ok=True)
    with Pool(2) as q:q.map(f,sorted(glob.glob('exr/M?_*.exr')+glob.glob('exr/UF_*.exr')+glob.glob('exr/VF_*.exr')),1)
