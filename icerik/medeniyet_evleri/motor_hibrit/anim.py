import glob,os,cv2,sys
from multiprocessing import Pool
def f(p):
    cv2.setNumThreads(1);from boya import boya
    n=os.path.basename(p)[:-4];o=f'anim/{n}.jpg'
    if not os.path.exists(o):
        r,_,_=boya(p);cv2.imwrite(o,cv2.resize(r,(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
if __name__=='__main__':
    os.makedirs('anim',exist_ok=True)
    with Pool(2) as q:q.map(f,sorted(glob.glob('exr/M?_*.exr')),1)
