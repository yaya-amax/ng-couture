"""Resize the chosen source photos into web-ready WebP files in site/public/img.
Run from the repo root:  python scripts/process_images.py
Sources live in raw/ (gitignored); the selection is driven by site/src/data/products.json."""
import json, glob, os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site', 'public', 'img')
os.makedirs(OUT, exist_ok=True)
products = json.load(open(os.path.join(ROOT, 'site', 'src', 'data', 'products.json'), encoding='utf-8'))

def src(code):
    hits = glob.glob(os.path.join(ROOT, 'raw', 'ig', f'{code}_*'))
    if not hits: raise SystemExit(f'missing source {code}')
    return hits[0]

def save(im, name, widths):
    for w in widths:
        c = im.copy()
        if c.width > w: c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
        c.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=80, method=6)

def crop_34(im):
    """Centre-crop to 3:4 portrait so every card on the rail and grid matches."""
    W, H = im.size; target = 3 / 4
    if W / H > target:
        nw = round(H * target); x = (W - nw) // 2; return im.crop((x, 0, x + nw, H))
    nh = round(W / target); y = max(0, (H - nh) // 3); return im.crop((0, y, W, y + nh))

for p in products:
    im = Image.open(src(p['src'])).convert('RGB')
    save(crop_34(im), p['slug'], [480, 900])

# Hero and story images (uncropped aspect)
for code, name in [('029', 'hero'), ('049', 'made-to-order'), ('019', 'jewelry'), ('014', 'jewelry-2')]:
    save(Image.open(src(code)).convert('RGB'), name, [800, 1400])

# Monogram from the Sep 13 flyer: a stopgap until the client sends the original logo file.
fl = Image.open(src('020')).convert('RGB'); W, H = fl.size
fl.crop((round(W*.215), round(H*.012), round(W*.485), round(H*.205))).save(os.path.join(OUT, 'logo-crop.png'))
print('ok', len(products))
