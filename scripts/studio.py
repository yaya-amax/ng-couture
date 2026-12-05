"""Studio pass: cut each product out of its original photo and re-shoot it on one
consistent backdrop, at one scale, centred and standing on the same floor line.
Usage: .venv/Scripts/python scripts/studio.py [codes...]   (default: every product)
Writes raw/cutout/<code>.png (cached) and site/public/img/<slug>-{480,900}.webp."""
import json, os, sys, glob
from PIL import Image, ImageFilter, ImageDraw
from rembg import remove, new_session

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
products = json.load(open(os.path.join(ROOT, 'site/src/data/products.json'), encoding='utf-8'))
CUT = os.path.join(ROOT, 'raw', 'cutout'); os.makedirs(CUT, exist_ok=True)
OUT = os.path.join(ROOT, 'site', 'public', 'img')
W, H = 900, 1200
FLOOR = 0.955            # where the subject's lowest point sits
TALL = 0.86              # subject height as a share of the frame
session = None

def backdrop():
    """Warm grey seamless paper: lighter at the top, a soft vignette, a faint floor."""
    bg = Image.new('RGB', (W, H))
    top, bot = (238, 234, 229), (222, 216, 209)
    px = bg.load()
    for y in range(H):
        t = y / H
        c = tuple(round(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        for x in range(W): px[x, y] = c
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((-W*.2, -H*.05, W*1.2, H*.95), fill=255)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    light = Image.new('RGB', (W, H), (246, 243, 239))
    return Image.composite(light, bg, glow)

BG = backdrop()

def cutout(code):
    global session
    path = os.path.join(CUT, f'{code}.png')
    if os.path.exists(path): return Image.open(path)
    src = (glob.glob(os.path.join(ROOT, 'raw', 'ig', f'{code}_*')) + glob.glob(os.path.join(ROOT, 'raw', 'fb', f'{code}.jpg')))[0]
    if session is None: session = new_session('birefnet-general-lite')
    im = remove(Image.open(src).convert('RGB'), session=session, post_process_mask=True)
    im.save(path); return im

def compose(cut):
    a = cut.getchannel('A')
    bb = a.point(lambda v: 255 if v > 24 else 0).getbbox()
    # A subject cut off by the bottom of the original photo can't stand on a floor:
    # let it run off the bottom of the frame instead.
    cropped = bb[3] >= cut.height - 3
    cut = cut.crop(bb)
    if cropped:
        scale = min(H * 0.93 / cut.height, W * 0.9 / cut.width)
    else:
        scale = min(H * TALL / cut.height, W * 0.9 / cut.width)
    cut = cut.resize((round(cut.width * scale), round(cut.height * scale)), Image.LANCZOS)
    x = (W - cut.width) // 2
    y = H - cut.height if cropped else round(H * FLOOR) - cut.height
    canvas = BG.copy()
    if cropped:
        canvas.paste(cut, (x, y), cut); return canvas
    # contact shadow on the floor line, so nothing looks pasted on
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).ellipse((x + cut.width*.12, y + cut.height - 14, x + cut.width*.88, y + cut.height + 16), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas = Image.composite(Image.new('RGB', (W, H), (150, 140, 130)), canvas, sh)
    canvas.paste(cut, (x, y), cut)
    return canvas

codes = sys.argv[1:] or [p['src'] for p in products]
for p in products:
    if p['src'] not in codes: continue
    img = compose(cutout(p['src']))
    for w in (480, 900):
        c = img if w == W else img.resize((w, round(H * w / W)), Image.LANCZOS)
        c.save(os.path.join(OUT, f"{p['slug']}-{w}.webp"), 'WEBP', quality=82, method=6)
    print('done', p['src'], p['slug'])

# Extra angles for the product page gallery: <slug>-g1-900.webp, <slug>-g2-900.webp ...
for p in products:
    if p['src'] not in codes: continue
    for k, code in enumerate(p.get('gallery', []), 1):
        img = compose(cutout(code))
        for w in (480, 900):
            c = img if w == W else img.resize((w, round(H * w / W)), Image.LANCZOS)
            c.save(os.path.join(OUT, f"{p['slug']}-g{k}-{w}.webp"), 'WEBP', quality=82, method=6)
        print('gallery', p['slug'], k)
