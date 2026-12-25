from PIL import Image, ImageDraw, ImageFont
import sys
d, fonts, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
base = Image.open(f"{d}/dog-frame1-no-text-BRIGHT.jpg").convert("RGB").resize((1280, 720), Image.LANCZOS)
LG = f"{fonts}/luckiest-guy.ttf"; AN = f"{fonts}/anton.ttf"
def stroke_text(dr, xy, t, font, fill, sw, sc=(0,0,0)):
    dr.text(xy, t, font=font, fill=fill, stroke_width=sw, stroke_fill=sc)

# A: comic speech bubble from the dog
a = base.copy(); dr = ImageDraw.Draw(a)
f = ImageFont.truetype(LG, 118)
t = "GRANDMA?!"
w = dr.textlength(t, font=f)
bx, by, bw, bh = 40, 18, w + 80, 165
dr.polygon([(330, by+bh-10), (420, by+bh-10), (380, 215)], fill=(0,0,0))
dr.rounded_rectangle([bx-6, by-6, bx+bw+6, by+bh+6], 70, fill=(0,0,0))
dr.rounded_rectangle([bx, by, bx+bw, by+bh], 64, fill=(255,255,255))
dr.polygon([(338, by+bh-4), (412, by+bh-4), (381, 203)], fill=(255,255,255))
dr.text((bx+40, by+30), t, font=f, fill=(20,20,20))
a.save(f"{outdir}/thumb-dog-A-GRANDMA.jpg", quality=93)

# B: big Anton, yellow highlight on the key word
b = base.copy(); dr = ImageDraw.Draw(b)
f = ImageFont.truetype(AN, 138)
t1, t2 = "WE'RE ", "RELATED?!"
x, y = 36, 0
stroke_text(dr, (x, y), t1, f, (255,255,255), 9)
x2 = x + dr.textlength(t1, font=f)
w2 = dr.textlength(t2, font=f)
dr.rectangle([x2-12, y+26, x2+w2+12, y+176], fill=(255,205,0))
stroke_text(dr, (x2, y), t2, f, (15,15,15), 0)
b.save(f"{outdir}/thumb-dog-B-RELATED.jpg", quality=93)

# C: red label on the ancestor + number up top
c = base.copy(); dr = ImageDraw.Draw(c)
f = ImageFont.truetype(AN, 120)
stroke_text(dr, (40, 4), "50,000,000 YEARS", f, (255,205,0), 9)
fl = ImageFont.truetype(AN, 64)
lbl = "YOUR DOG"
lw = dr.textlength(lbl, font=fl)
lx, ly = 905, 175
dr.rectangle([lx-18, ly+4, lx+lw+18, ly+92], fill=(225,30,30))
dr.text((lx, ly), lbl, font=fl, fill=(255,255,255))
dr.polygon([(lx+40, ly+92), (lx+90, ly+92), (lx+30, ly+125)], fill=(225,30,30))
c.save(f"{outdir}/thumb-dog-C-50M-YEARS.jpg", quality=93)

# comparison at real feed size
g = Image.new("RGB", (3*384+40, 216+20), (15,15,15))
for i, im in enumerate([a, b, c]):
    g.paste(im.resize((384, 216), Image.LANCZOS), (10 + i*394, 10))
g.save(sys.argv[4])
