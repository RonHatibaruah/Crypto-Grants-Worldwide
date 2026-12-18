"""Draw the PNG icons and the social preview image. Run: python3 tools/make_assets.py"""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, Y, WHITE, SLATE = (16, 20, 24), (255, 216, 74), (255, 255, 255), (154, 166, 180)
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def mark(size, ss=4):
    s = size * ss; k = s / 64
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=14 * k, fill=INK)
    d.ellipse([13 * k, 13 * k, 51 * k, 51 * k], fill=Y)
    w = max(1, round(3 * k))
    d.ellipse([24 * k, 13 * k, 40 * k, 51 * k], outline=INK, width=w)
    for y, x0, x1 in ((32, 13, 51), (22.5, 17, 47), (41.5, 17, 47)):
        d.line([x0 * k, y * k, x1 * k, y * k], fill=INK, width=w)
    return im.resize((size, size), Image.LANCZOS)

for name, size in (("favicon-32.png", 32), ("apple-touch-icon.png", 180), ("icon-192.png", 192), ("icon-512.png", 512)):
    im = mark(size)
    if name == "apple-touch-icon.png":
        bg = Image.new("RGB", im.size, INK); bg.paste(im, mask=im); im = bg
    im.save(os.path.join(ROOT, name))

# 1200x630 social preview
W, H = 1200, 630
og = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(og)
d.rectangle([0, H - 150, W, H], fill=Y)
og.paste(m := mark(120), (72, 64), m)
f = lambda n: ImageFont.truetype(FONT, n)
d.text((216, 92), "Crypto Grants Worldwide", font=f(46), fill=WHITE)
d.text((216, 148), "2026 guide by Flugelsoft Labs", font=f(28), fill=SLATE)
d.text((72, 250), "Blockchain grants, accelerators,", font=f(56), fill=WHITE)
d.text((72, 318), "hackathons and government", font=f(56), fill=WHITE)
d.text((72, 386), "funding programs, worldwide", font=f(56), fill=WHITE)
d.text((72, H - 102), "50+ programs · next rounds · apply links · deadlines", font=f(34), fill=INK)
og.save(os.path.join(ROOT, "og-image.png"), optimize=True)
print("assets written")

# 1200x630 preview for the Flugelsoft Labs page
og = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(og)
d.rectangle([0, H - 150, W, H], fill=Y)
og.paste(m := mark(120), (72, 64), m)
d.text((216, 92), "Flugelsoft Labs", font=f(46), fill=WHITE)
d.text((216, 148), "for crypto and blockchain startups", font=f(28), fill=SLATE)
d.text((72, 250), "Form the team. Build the whole", font=f(56), fill=WHITE)
d.text((72, 318), "tech stack. Get guidance from", font=f(56), fill=WHITE)
d.text((72, 386), "ecosystem mentors and experts.", font=f(56), fill=WHITE)
d.text((72, H - 102), "Contact us on WhatsApp: +91-9864011106", font=f(34), fill=INK)
og.save(os.path.join(ROOT, "og-flugelsoft.png"), optimize=True)
