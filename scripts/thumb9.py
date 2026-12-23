import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
src, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
W,H=1280,720
im=Image.open(src).convert('L').resize((W,H),Image.LANCZOS).convert('RGB')
# grain
a=np.asarray(im).astype(np.int16); rng=np.random.default_rng(9)
a=np.clip(a+rng.normal(0,9,a.shape[:2])[...,None],0,255).astype(np.uint8)
im=Image.fromarray(a); d=ImageDraw.Draw(im)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',150)
if mode=='red':
    fills=[(228,28,36),(228,28,36)]; stroke=(255,255,255)
else:
    fills=[(255,255,255),(255,214,0)]; stroke=(0,0,0)
y=40
for line,fill in zip(["NO","FRILL?!"],fills):
    d.text((44,y),line,font=f,fill=fill,stroke_width=10,stroke_fill=stroke)
    y+=150
m=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',30)
d.text((W-330,22),"31°C   02:14 AM",font=m,fill=(235,235,235))
im.save(out,quality=93)
im.resize((170,96),Image.LANCZOS).save(out.replace('.jpg','-small.png'))
