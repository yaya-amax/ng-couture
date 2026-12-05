"""Build the homepage hero: several cut-out outfits standing on ONE seamless studio
backdrop, like a lookbook lineup. Needs raw/cutout/<code>.png from studio.py.
Writes site/public/img/hero-wide.webp (desktop), hero-tall.webp (phone), og.jpg."""
import os
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUT = os.path.join(ROOT, 'raw', 'cutout')
OUT = os.path.join(ROOT, 'site', 'public', 'img')

def backdrop(W, H, cx, glow_on=True):
    top, bot = (238, 234, 229), (221, 215, 208)
    bg = Image.linear_gradient('L').resize((W, H))
    base = Image.composite(Image.new('RGB', (W, H), bot), Image.new('RGB', (W, H), top), bg)
    if not glow_on: return base
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse((cx - W * .45, -H * .1, cx + W * .45, H * .95), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(W // 10))
    return Image.composite(Image.new('RGB', (W, H), (246, 243, 239)), base, glow)

def trimmed(code):
    im = Image.open(os.path.join(CUT, f'{code}.png'))
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())

def lineup(W, H, figures, x0, x1, floor, tall, glow_on=True):
    """figures: [(code, height_factor)] placed left→right between x0 and x1."""
    canvas = backdrop(W, H, (x0 + x1) / 2, glow_on)
    shadows = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(shadows)
    placed = []
    n = len(figures)
    for i, (code, f) in enumerate(figures):
        cut = trimmed(code)
        h = H * tall * f
        s = h / cut.height
        cut = cut.resize((round(cut.width * s), round(h)), Image.LANCZOS)
        cx = x0 + (x1 - x0) * (i + .5) / n
        x = round(cx - cut.width / 2); y = round(H * floor - cut.height)
        sd.ellipse((x + cut.width * .1, y + cut.height - 16, x + cut.width * .9, y + cut.height + 18), fill=110)
        placed.append((cut, x, y, f))
    shadows = shadows.filter(ImageFilter.GaussianBlur(18))
    canvas = Image.composite(Image.new('RGB', (W, H), (150, 140, 130)), canvas, shadows)
    # draw the smaller (further back) figures first so the front ones overlap them
    for cut, x, y, f in sorted(placed, key=lambda t: t[3]):
        canvas.paste(cut, (x, y), cut)
    return canvas

# Desktop: figures only, on a plain vertical gradient that the page reproduces in CSS,
# so the text column beside it reads as the same seamless backdrop.
wide = lineup(1500, 1200, [('045', .93), ('fb_007', 1.0), ('030', .98), ('fb_008', .95)],
              x0=40, x1=1460, floor=.95, tall=.80, glow_on=False)
wide.save(os.path.join(OUT, 'hero-wide.webp'), 'WEBP', quality=84, method=6)
tall = lineup(1080, 1350, [('030', .95), ('fb_007', 1.0), ('fb_008', .93)], x0=20, x1=1060, floor=.96, tall=.86)
tall.save(os.path.join(OUT, 'hero-tall.webp'), 'WEBP', quality=84, method=6)
og = lineup(1200, 630, [('030', .95), ('fb_007', 1.0), ('fb_008', .93)], x0=260, x1=940, floor=.95, tall=.84)
og.save(os.path.join(OUT, 'og.jpg'), 'JPEG', quality=86)
print('hero ok')
