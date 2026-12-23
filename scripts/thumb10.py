import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
src, out, mode, size = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
W,H=1280,720
im=Image.open(src).convert('L').resize((W,H),Image.LANCZOS).convert('RGB')
a=np.asarray(im).astype(np.int16); rng=np.random.default_rng(10)
a=np.clip(a+rng.normal(0,9,a.shape[:2])[...,None],0,255).astype(np.uint8)
im=Image.fromarray(a); d=ImageDraw.Draw(im)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',size)
if mode=='red': fills=[(228,28,36),(228,28,36)]; stroke=(255,255,255)
else: fills=[(255,255,255),(255,214,0)]; stroke=(0,0,0)
y=36
for line,fill in zip(sys.argv[5].split("|"),fills):
    d.text((40,y),line,font=f,fill=fill,stroke_width=9,stroke_fill=stroke)
    y+=int(size*1.0)
m=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',30)
d.text((W-330,22),"-4°C   05:41 AM",font=m,fill=(235,235,235))
im.save(out,quality=93)
im.resize((170,96),Image.LANCZOS).save(out.replace('.jpg','-small.png'))
print([f.getbbox(l) for l in sys.argv[5].split("|")])
