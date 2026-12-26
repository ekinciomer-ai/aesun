import sys,glob,cv2,numpy as np
o,h=sys.argv[1],int(sys.argv[2]);I=[]
for p in sys.argv[3:]:
    a=cv2.imread(p);a=cv2.resize(a,(h*9//16,h),interpolation=cv2.INTER_AREA);I.append(a)
cv2.imwrite(o,np.hstack(I),[1,88])
