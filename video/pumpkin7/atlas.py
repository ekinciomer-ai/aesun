from PIL import Image,ImageDraw,ImageFont
import numpy as np
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',16)
o=[]
for c in range(32,127):
    im=Image.new('L',(10,16));ImageDraw.Draw(im).text((0,-2),chr(c),font=f,fill=255);o.append(np.array(im))
np.array(o,np.uint8).tofile('atlas.bin')
