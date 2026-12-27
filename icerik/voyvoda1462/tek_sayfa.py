import sys,glob
from PIL import Image
F=sorted(glob.glob(sys.argv[1]+'*.jpg'));w=360;h=640;c=6
S=Image.new('RGB',(w*c,h*((len(F)+c-1)//c)))
for i,f in enumerate(F):S.paste(Image.open(f).convert('RGB').resize((w,h)),(i%c*w,i//c*h))
S.save(sys.argv[2],quality=85)
