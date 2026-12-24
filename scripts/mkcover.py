from PIL import Image, ImageDraw, ImageFont
import textwrap, sys, os

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def cover(path, title, kicker, seed=0):
    palettes = [((16,32,52),(240,246,252),(94,214,166)),
                ((28,22,40),(245,240,250),(190,160,240)),
                ((20,40,34),(240,250,244),(120,220,170)),
                ((40,26,18),(252,244,236),(245,170,110)),
                ((18,30,46),(238,246,255),(120,180,240)),
                ((36,20,28),(252,240,246),(240,140,180))]
    bg, fg, accent = palettes[seed % len(palettes)]
    im = Image.new("RGB", (800, 450), bg)
    d = ImageDraw.Draw(im)
    # accent shapes
    d.rectangle([0, 0, 800, 8], fill=accent)
    d.ellipse([620, -120, 940, 200], fill=tuple(min(255, c+18) for c in bg))
    d.ellipse([-140, 330, 180, 650], fill=tuple(min(255, c+12) for c in bg))
    # kicker
    fk = ImageFont.truetype(FONT_R, 22)
    d.text((56, 56), kicker.upper(), font=fk, fill=accent)
    # title
    ft = ImageFont.truetype(FONT_B, 46)
    lines = textwrap.wrap(title, width=24)[:4]
    y = 120
    for line in lines:
        d.text((56, y), line, font=ft, fill=fg)
        y += 56
    # footer rule
    d.line([56, 386, 200, 386], fill=accent, width=4)
    im.save(path, "JPEG", quality=88)

if __name__ == "__main__":
    pass
