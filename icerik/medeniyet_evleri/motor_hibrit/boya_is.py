"""python boya_is.py <cikti_klasoru> sahne=uz0,kal,gok,pus ... : EX klasöründeki exr -> png, _c, _id"""
import sys,os,cv2,numpy as np
from boya import boya
EX=os.environ.get('EX','/home/claude/c/exr');K=sys.argv[1];os.makedirs(K,exist_ok=True)
for a in sys.argv[2:]:
    ad,q=a.split('=');u,k,g,p=(float(v) for v in q.split(','));r,c,i=boya(f'{EX}/{ad}.exr',ad[0]=='F',gok=bool(g),uz0=u,kal=k,pus=p)
    cv2.imwrite(f'{K}/{ad}.png',r,[16,1]);cv2.imwrite(f'{K}/{ad}_c.png',c,[16,1]);np.save(f'{K}/{ad}_id.npy',np.rint(i).astype(np.uint8))
