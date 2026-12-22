import glob,cv2,numpy as np,sys
F=sorted(glob.glob(''+sys.argv[2]+'/*.jpg'),key=lambda f:[float(x) for x in f.split('/')[1][1:-4].split('_')]);I=[cv2.resize(cv2.imread(f),(340,604),interpolation=cv2.INTER_AREA) for f in F];n=int(sys.argv[1]);I+= [I[0]*0]*(-len(I)%n)
cv2.imwrite('kontak.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
