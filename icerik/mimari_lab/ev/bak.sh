# bak.sh ad t1 t2 .. -> /tmp/k.jpg
cd /home/claude/ev; a=$1; shift; npx esbuild ev.js --bundle --minify --format=iife --outfile=ev.bundle.js --log-level=warning; python3 bolumler.py $a || exit 1; rm -f k_*
AD=$a OL=.5 SS=1.5 SM=2048 python3 film.py kare "$@" 2>&1 | grep -v "GL D"
python3 - <<'P'
import glob
from PIL import Image,ImageDraw
L=sorted(glob.glob('k_*.jpg'));n=(len(L)+1)//2 if len(L)>5 else len(L);W=Image.new('RGB',(n*400,711*(-(-len(L)//n))))
for i,f in enumerate(L):
    m=Image.open(f).resize((400,711),Image.LANCZOS);ImageDraw.Draw(m).text((6,14),f[2:-4],fill='red');W.paste(m,(i%n*400,i//n*711))
W.save('/tmp/k.jpg',quality=90)
P
