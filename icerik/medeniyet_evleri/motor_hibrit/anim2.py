import glob,os,cv2,math
from multiprocessing import Pool
# sahne: (kamera yolu, hedef, kal, pus)
Y={'VH':(lambda u:((-64+28*u,-128+30*u,66-14*u),(-4+6*u,34,10-1*u)),2.8,300),'VS':(lambda u:((-292+66*u,-128+62*u,150-38*u),(-20-14*u,-4+1*u,-2-6*u)),2.4,300),'VO':(lambda u:((-40+26*u,-106+34*u,42-15*u),(-2*u+0+0*u+2*u+2*u,34-10*u,1.)),2.6,220),'VU':(lambda u:((-102+40*u,-214+50*u,110-22*u),(-18-10*u,64-14*u,-2)),2.6,300),'VB':(lambda u:((-84+44*u,-232+46*u,116-24*u),(3-6*u,42-12*u,-2)),2.6,300),'VA':(lambda u:((64-50*u,-206+60*u,130-24*u),(-4-4*u,104-16*u,-8)),2.6,300),'VD':(lambda u:((-52+40*u,-150+68*u,96-46*u),(5,20-24*u,0)),2.6,260),'VY':(lambda u:((-46+40*u,-140+66*u,74-38*u),(0,20-16*u,0)),2.6,260),'V9':(lambda u:((-34+34*u,-130+66*u,82-46*u),(2+4*u,44-6*u,0)),2.6,260),'VZ':(lambda u:((-44+30*u,-205+74*u,100-38*u),(6+8*u,95-10*u,24+6*u)),2.6,300),'V3':(lambda u:((44-62*u,-172+91*u,96-39*u),(6-6*u,30-24*u,2+4*u)),2.6,420),'D3':(lambda u:((-10+13*u,-37.5+7*u,18.6-3.2*u),(1-1*u,15,9.2+.4*u)),2.6,0),'V8':(lambda u:((-26+30*u,-150+70*u,92-44*u),(4+4*u,62-8*u,2+4*u)),2.6,260),'D8':(None,3.2,0),'V7':(lambda u:((-2+16*u,-158+92*u,70-44*u),(-9+30*u,16-12*u,-1+4*u)),2.6,230),'D7':(None,3.4,0),'V4':(lambda u:((66-34*u,-104+44*u,72-36*u),(-40,-44,14)),2.6,230),'V5':(lambda u:((36-20*u,-80+36*u,58-31*u),(1.5,0,9)),2.6,260),'D5':(None,3.4,0),'S4':(None,4.,0),'K6':(None,4.,0),'V6':(lambda u:((64-52*u,-112+77*u,60-49*u),(0,6,8)),2.6,420)}
NFM={'K6':80}
try:   # bölüm klasöründe ucus.py varsa kamera yolu oradan
    from ucus import Y as _Y;Y.update(_Y)
except ImportError:pass
def f(p):
    cv2.setNumThreads(1);from boya import boya
    n=os.path.basename(p)[:-4];o=f'anim/{n}.jpg'
    if os.path.exists(o):return
    ad,q=n.split('_');u=int(q)/(NFM.get(ad,60)-1);u=u*u*(3-2*u)*.6+u*.4;yol,kal,pus=Y[ad]
    if yol:a,b=yol(u);uz=math.log(math.dist(a,b))+.15;kal+=1.0*u
    else:uz={'D5':3.4,'D7':3.75,'D8':3.0}.get(ad,2.8)
    r,_,_=boya(p,uz0=uz,kal=kal,pus=pus);cv2.imwrite(o,cv2.resize(r,(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
if __name__=='__main__':
    os.makedirs('anim',exist_ok=True)
    with Pool(2) as q:q.map(f,sorted(glob.glob('exr/*_0??.exr')),1)
