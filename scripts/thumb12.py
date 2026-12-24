import sys
from PIL import Image, ImageDraw, ImageFont
# usage: thumb12.py src out mode "LINE1|LINE2"   (text sits in the open sky, top-left, never on the animals)
src,out,mode,text=sys.argv[1:5]
W,H=1280,720; X0=175; MAXW=440; MAXH=250
im=Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(im)
lines=text.split("|"); F='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
size=200
while True:
    f=ImageFont.truetype(F,size)
    w=max(f.getbbox(l)[2] for l in lines)+18; h=int(size*0.95)*len(lines)
    if w<=MAXW and h<=MAXH: break
    size-=2
if mode=='red': fills=[(228,28,36)]*3; stroke=(255,255,255)
else: fills=[(255,255,255),(255,214,0),(255,214,0)]; stroke=(0,0,0)
y=24
for line,fill in zip(lines,fills):
    lw=f.getbbox(line)[2]
    d.text((X0+(MAXW-lw)//2,y-int(size*0.2)),line,font=f,fill=fill,stroke_width=9,stroke_fill=stroke)
    y+=int(size*0.95)
im.save(out,quality=93); im.resize((168,94),Image.LANCZOS).save(out.replace('.jpg','-small.png'))
print(out,size,w,y)
