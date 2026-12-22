# deneme_ust.py <nokta> <alt> <png klasörü> <cikti.png> <sutun> : test kareleri üzerinde üst katman
import sys, os, glob, cv2, numpy as np
n, al, kl, cik, sut = sys.argv[1:6]; sys.argv = ['ust', 'x', n, al, 'x', 'x']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ.setdefault('KONU', os.path.dirname(n))
import ust
P = []
for p in sorted(glob.glob(kl + '/f_*.png')):
    f = int(os.path.basename(p)[2:7]) - 1; im = cv2.resize(cv2.imread(p), (1080, 1920), interpolation=cv2.INTER_CUBIC); ust._son.clear(); P.append(cv2.resize(ust.isle(im, f), (432, 768), interpolation=cv2.INTER_AREA))
s = int(sut)
while len(P) % s: P.append(np.zeros_like(P[0]))
cv2.imwrite(cik, np.vstack([np.hstack(P[i:i + s]) for i in range(0, len(P), s)]))
