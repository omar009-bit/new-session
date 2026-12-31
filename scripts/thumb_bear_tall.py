from PIL import Image, ImageDraw, ImageFont
import sys
src, fonts, out, cur, cmp_out = sys.argv[1:6]
im = Image.open(src).convert("RGB").resize((1280, 720), Image.LANCZOS)
dr = ImageDraw.Draw(im)
AN = f"{fonts}/anton.ttf"
f1 = ImageFont.truetype(AN, 250); f2 = ImageFont.truetype(AN, 100)
dr.text((40, -50), "11 FT", font=f1, fill=(255,205,0), stroke_width=12, stroke_fill=(0,0,0))
dr.text((48, 250), "TALL", font=f2, fill=(255,255,255), stroke_width=8, stroke_fill=(0,0,0))
im.save(out, quality=93)
c = Image.open(cur).convert("RGB")
g = Image.new("RGB", (2*384+30, 236), (15,15,15))
for i, x in enumerate([c, im]):
    g.paste(x.resize((384, 216), Image.LANCZOS), (10+i*394, 10))
g.save(cmp_out)
