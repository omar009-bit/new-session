import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
src,out,mode,text=sys.argv[1:5]
W,H=1280,720; MAXW=470; MAXH=290
im=Image.open(src).convert('L').resize((W,H),Image.LANCZOS).convert('RGB')
a=np.asarray(im).astype(np.int16); rng=np.random.default_rng(10)
a=np.clip(a+rng.normal(0,9,a.shape[:2])[...,None],0,255).astype(np.uint8)
im=Image.fromarray(a); d=ImageDraw.Draw(im)
lines=text.split("|")
F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
size=200
while True:
    f=ImageFont.truetype(F,size)
    w=max(f.getbbox(l)[2] for l in lines)+18; h=int(size*0.95)*len(lines)
    if w<=MAXW and h<=MAXH: break
    size-=2
if mode=='red': fills=[(228,28,36)]*3; stroke=(255,255,255)
else: fills=[(255,255,255),(255,214,0),(255,214,0)]; stroke=(0,0,0)
y=30
for line,fill in zip(lines,fills):
    d.text((36,y-int(size*0.2)),line,font=f,fill=fill,stroke_width=9,stroke_fill=stroke)
    y+=int(size*0.95)
m=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',30)
d.text((W-330,22),"-4°C   05:41 AM",font=m,fill=(235,235,235))
im.save(out,quality=93); im.resize((170,96),Image.LANCZOS).save(out.replace('.jpg','-small.png'))
print(out,size,w,y)
