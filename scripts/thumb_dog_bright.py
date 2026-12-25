from PIL import Image, ImageDraw, ImageFont
import sys, math
d = sys.argv[1]
im = Image.open(f"{d}/dog-frame1-no-text-BRIGHT.jpg").convert("RGB").resize((1280, 720), Image.LANCZOS)
dr = ImageDraw.Draw(im)
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", 104)
x, y = 40, 34
parts = [("ALSO ", (255, 200, 40)), ("YOUR DOG", (255, 255, 255))]
cx = x
for t, c in parts:
    for ox, oy in [(-4,0),(4,0),(0,-4),(0,4),(-3,-3),(3,3),(-3,3),(3,-3),(6,6)]:
        dr.text((cx+ox, y+oy), t, font=F, fill=(0, 0, 0))
    dr.text((cx, y), t, font=F, fill=c)
    cx += dr.textlength(t, font=F)
end_x = cx
# curved arrow from the end of the text to the tiny animal's head (~ (885, 265) at 1280 scale)
sx, sy = end_x + 22, 70
tx, ty = 845, 238
pts = []
for i in range(41):
    t = i / 40
    # quadratic bezier with control point up-right
    c1x, c1y = sx + 40, sy + 120
    px = (1-t)**2*sx + 2*(1-t)*t*c1x + t*t*tx
    py = (1-t)**2*sy + 2*(1-t)*t*c1y + t*t*ty
    pts.append((px, py))
for w, col in [(24, (0, 0, 0)), (14, (255, 200, 40))]:
    dr.line(pts, fill=col, width=w, joint="curve")
# arrow head
ax, ay = pts[-1]; bx, by = pts[-6]
ang = math.atan2(ay - by, ax - bx)
L = 44
for s, col in [(1.35, (0, 0, 0)), (1.0, (255, 200, 40))]:
    p1 = (ax + 6*s*math.cos(ang), ay + 6*s*math.sin(ang))
    p2 = (ax - L*s*math.cos(ang - 0.5), ay - L*s*math.sin(ang - 0.5))
    p3 = (ax - L*s*math.cos(ang + 0.5), ay - L*s*math.sin(ang + 0.5))
    dr.polygon([p1, p2, p3], fill=col)
im.save(f"{d}/thumbnail-dog-ALSO-YOUR-DOG-BRIGHT.jpg", quality=93)
im.resize((320, 180), Image.LANCZOS).save(sys.argv[2])
print(end_x)
