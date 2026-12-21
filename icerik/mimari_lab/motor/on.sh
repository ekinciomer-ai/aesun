set -e
npx esbuild sehir.js --bundle --minify --format=iife --outfile=sehir.bundle.js --log-level=error; python3 bolum.py; rm -f k_*; python3 film.py kare "$@" | grep -v "GL Driver" || true
python3 -c "
import glob
from PIL import Image
L=sorted(glob.glob('k_*.jpg'));n=len(L);c=min(n,4);r=(n+c-1)//c;w=500;h=889;W=Image.new('RGB',(c*w,r*h))
for i,f in enumerate(L):W.paste(Image.open(f).resize((w,h)),(i%c*w,i//c*h))
W.save('/tmp/k.jpg',quality=88)"
