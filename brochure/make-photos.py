"""Bakes the soft cream fade and warm golden glow into the brochure photos.

Put your own photos in images/originals/ named cover.jpg, inside.jpg, middle.jpg and experience.jpg,
then run:  python3 make-photos.py
It writes images/cover.jpg, images/inside.jpg and images/experience.jpg, which the brochure uses.
(Baking the fade into the photo keeps the PDF free of see-through effects, so it prints the same everywhere.)
"""
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import os
CREAM = (251, 246, 236)
GLOW = (246, 222, 172)
DPI = 300
# name: (width in, height in) of the photo area on the brochure
SIZES = {'cover': (3.6875, 3.0), 'inside': (3.6875, 2.75), 'experience': (3.625, 2.1), 'middle': (3.6875, 2.85)}
here = os.path.dirname(os.path.abspath(__file__))

def radial(w, h, inner, outer):
    """Ellipse mask: 255 inside `inner` (fraction of radius), fading to 0 at `outer`."""
    m = Image.new('L', (w, h), 0)
    steps = 120
    d = ImageDraw.Draw(m)
    for i in range(steps, -1, -1):
        t = i / steps
        r = outer - (outer - inner) * (1 - t)
        v = int(255 * (1 - t) ** 1.0)
        d.ellipse([w/2 - r*w/2, h/2 - r*h/2, w/2 + r*w/2, h/2 + r*h/2], fill=v)
    return m.filter(ImageFilter.GaussianBlur(min(w, h) * 0.02))

for name, (win, hin) in SIZES.items():
    src = os.path.join(here, 'images', 'originals', name + '.jpg')
    if not os.path.exists(src):
        continue
    W, H = int(win * DPI), int(hin * DPI)
    photo = ImageOps.fit(Image.open(src).convert('RGB'), (W, H), centering=(0.5, 0.45))
    canvas = Image.new('RGB', (W, H), CREAM)
    glow = Image.new('RGB', (W, H), GLOW)
    canvas = Image.composite(glow, canvas, radial(W, H, 0.55, 1.15).point(lambda v: int(v * 0.8)))
    inner, outer = (0.8, 1.02) if name == 'experience' else (0.62, 0.98)  # wider clear area keeps the phone visible
    canvas = Image.composite(photo, canvas, radial(W, H, inner, outer))
    canvas.save(os.path.join(here, 'images', name + '.jpg'), quality=90, dpi=(DPI, DPI))
    print('made images/%s.jpg' % name)
