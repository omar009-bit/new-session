import sys
from PIL import Image, ImageDraw, ImageFont
src,out,mode,text=sys.argv[1:5]
W,H=1280,720; MAXW=520; MAXH=270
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
y=40
for line,fill in zip(lines,fills):
    d.text((36,y-int(size*0.2)),line,font=f,fill=fill,stroke_width=9,stroke_fill=stroke)
    y+=int(size*0.95)
m=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',28)
d.text((36,H-58),"CAM 03   12°C   02:47 AM",font=m,fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0))
im.save(out,quality=93); im.resize((168,94),Image.LANCZOS).save(out.replace('.jpg','-small.png'))
print(out,size,w,y)
