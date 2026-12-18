import sys
from multiprocessing import Pool
from PIL import Image
import render_karusel as R
fs=[int(v) for v in sys.argv[1:]]
def f(fi):
    Image.frombytes('RGB',(R.W,R.H),R.render(fi)).resize((540,960)).save(f'test/f{fi:04d}.png')
with Pool(4) as p: p.map(f,fs)
