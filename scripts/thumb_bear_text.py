from PIL import Image, ImageDraw, ImageFont
import sys
src, fonts, outdir, cmp_out = sys.argv[1:5]
base = Image.open(src).convert("RGB").resize((1280, 720), Image.LANCZOS)
AN = f"{fonts}/anton.ttf"; LG = f"{fonts}/luckiest-guy.ttf"
def st(dr, xy, t, f, fill, sw=9, sc=(0,0,0)):
    dr.text(xy, t, font=f, fill=fill, stroke_width=sw, stroke_fill=sc)

# A: DON'T SHOOT?! two lines, yellow box on SHOOT
a = base.copy(); dr = ImageDraw.Draw(a)
f = ImageFont.truetype(AN, 150)
st(dr, (34, -8), "DON'T", f, (255,255,255), 10)
w = dr.textlength("SHOOT?!", font=f)
dr.rectangle([24, 178, 24+w+28, 338], fill=(255,205,0))
dr.text((38, 150), "SHOOT?!", font=f, fill=(15,15,15))
a.save(f"{outdir}/thumb-bear-A-DONT-SHOOT.jpg", quality=93)

# B: 11 FEET TALL, big yellow number
b = base.copy(); dr = ImageDraw.Draw(b)
f1 = ImageFont.truetype(AN, 230); f2 = ImageFont.truetype(AN, 96)
st(dr, (34, -40), "11 FT", f1, (255,205,0), 11)
st(dr, (40, 236), "TALL", f2, (255,255,255), 8)
b.save(f"{outdir}/thumb-bear-B-11-FT.jpg", quality=93)

# C: NOT A GRIZZLY, red label
c = base.copy(); dr = ImageDraw.Draw(c)
f = ImageFont.truetype(AN, 118)
st(dr, (36, 0), "NOT A", f, (255,255,255), 9)
w = dr.textlength("GRIZZLY", font=f)
dr.rectangle([26, 160, 26+w+28, 300], fill=(220,30,30))
dr.text((40, 140), "GRIZZLY", font=f, fill=(255,255,255))
c.save(f"{outdir}/thumb-bear-C-NOT-A-GRIZZLY.jpg", quality=93)

g = Image.new("RGB", (3*384+40, 236), (15,15,15))
for i, im in enumerate([a, b, c]):
    g.paste(im.resize((384, 216), Image.LANCZOS), (10+i*394, 10))
g.save(cmp_out)
