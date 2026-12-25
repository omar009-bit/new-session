from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
d = sys.argv[1]
B = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
R = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

# Profile picture 800x800
Image.open(f"{d}/profile-raw.jpg").convert("RGB").resize((800, 800), Image.LANCZOS).save(f"{d}/profile-picture-800.png")

# Banner 2560x1440; everything inside the safe area x507-2053, y508-931
src = Image.open(f"{d}/banner-bg.jpg").convert("RGB")
W, H = 2560, 1440
S = 1.12
strip = src.crop((0, 0, 24, src.height))
sh = int(src.height * S); top = 720 - int(380 * S)
strip = strip.resize((W, sh), Image.LANCZOS)
bg = Image.new("RGB", (W, H))
bg.paste(strip.crop((0, 0, W, 1)).resize((W, top)), (0, 0))
bg.paste(strip, (0, top))
bg.paste(strip.crop((0, sh - 1, W, sh)).resize((W, H - top - sh)), (0, top + sh))
bg = bg.filter(ImageFilter.GaussianBlur(8))
def paste_crop(box, x_left):
    c = src.crop(box); w, h = int(c.width * S), int(c.height * S)
    c = c.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle([45, 45, w - 45, h - 45], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(40))
    bg.paste(c, (x_left, 720 - int((380 - box[1]) * S)), m)
    return w
L = (25, 230, 520, 540)    # cat + wildcat, chicken + dinosaur
Rb = (835, 230, 1310, 540) # dog + wolf, horse + eohippus
paste_crop(L, 515)
rw = int((Rb[2] - Rb[0]) * S)
paste_crop(Rb, 2045 - rw)
left_end = 515 + int((L[2] - L[0]) * S)
gap_c = (left_end + (2045 - rw)) // 2

dr = ImageDraw.Draw(bg)
def text_c(y, t, font, fill):
    w = dr.textlength(t, font=font)
    dr.text((gap_c - w / 2 + 4, y + 4), t, font=font, fill=(0, 0, 0))
    dr.text((gap_c - w / 2, y), t, font=font, fill=fill)
f1 = ImageFont.truetype(B, 80)
f2 = ImageFont.truetype(R, 28)
text_c(575, "ANIMALS", f1, (255, 255, 255))
text_c(662, "UNWOUND", f1, (255, 200, 60))
y = 788
dr.rounded_rectangle([gap_c - 150, y, gap_c + 190, y + 8], 4, fill=(255, 255, 255))
for k in (0, 1):
    x = gap_c - 182 - k * 28
    dr.polygon([(x, y + 4), (x + 26, y - 12), (x + 26, y + 20)], fill=(255, 200, 60))
text_c(825, "Every animal was once something else.", f2, (225, 240, 238))
bg.save(f"{d}/channel-banner-2560x1440.jpg", quality=92)

pv = bg.copy(); ImageDraw.Draw(pv).rectangle([507, 508, 2053, 931], outline=(255, 0, 0), width=4)
pv.resize((1280, 720)).save(sys.argv[2])
print("gap", left_end, 2045 - rw)
