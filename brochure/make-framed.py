"""Bakes a gold picture frame (matching the website) around each brochure photo.

Uses the photos in images/originals/ (cover.jpg, inside.jpg, experience.jpg) and writes
images/cover-framed.jpg, images/inside-framed.jpg and images/experience-framed.jpg.
Everything is baked into the image, so the PDF prints the same at any print shop.
Run:  python3 make-framed.py
"""
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
import numpy as np
import os

DPI = 300
CREAM = (251, 246, 236)      # brochure page colour
MAT = (251, 242, 222)        # ivory mat, same as the website
# name: (width in, height in, crop centre) of the whole framed picture on the brochure
SIZES = {
    'cover': (2.85, 2.75, (0.55, 0.4)),
    'inside': (2.85, 2.15, (0.5, 0.3)),
    'experience': (2.78, 2.7, (0.5, 0.35)),
}
STOPS = [(0, (122, 85, 24)), (.18, (233, 203, 126)), (.36, (185, 138, 50)), (.52, (244, 220, 152)),
         (.70, (168, 122, 39)), (.86, (226, 191, 108)), (1, (118, 81, 26))]
here = os.path.dirname(os.path.abspath(__file__))


def gilded(w, h):
    """Diagonal gold gradient like the website's frame moulding."""
    y, x = np.mgrid[0:h, 0:w]
    t = (x / w + y / h) / 2
    out = np.zeros((h, w, 3))
    for (p0, c0), (p1, c1) in zip(STOPS, STOPS[1:]):
        m = (t >= p0) & (t <= p1)
        f = ((t - p0) / (p1 - p0))[m][:, None]
        out[m] = np.array(c0) * (1 - f) + np.array(c1) * f
    return Image.fromarray(out.astype(np.uint8))


def framed(name, win, hin, centre):
    W, H = int(win * DPI), int(hin * DPI)
    sx, top, bottom = int(0.05 * DPI), int(0.03 * DPI), int(0.11 * DPI)   # room for the shadow
    fw, fh = W - 2 * sx, H - top - bottom
    mould, mat = int(0.085 * DPI), int(0.085 * DPI)

    canvas = Image.new('RGB', (W, H), CREAM)
    # soft warm shadow under the frame
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).rectangle((sx + 4, top + 18, sx + fw - 4, top + fh + 14), fill=150)
    canvas.paste((120, 86, 34), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))

    frame = gilded(fw, fh)
    d = ImageDraw.Draw(frame)
    # thin highlight and dark lines along the moulding edges, like carved gilt
    d.rectangle((0, 0, fw - 1, fh - 1), outline=(92, 62, 16), width=2)
    d.rectangle((3, 3, fw - 4, fh - 4), outline=(255, 236, 186), width=2)
    d.rectangle((mould - 4, mould - 4, fw - mould + 3, fh - mould + 3), outline=(92, 62, 16), width=3)
    # ivory mat
    d.rectangle((mould, mould, fw - mould - 1, fh - mould - 1), fill=MAT)
    # photo
    pw, ph = fw - 2 * (mould + mat), fh - 2 * (mould + mat)
    src = 'inside-clean' if name == 'inside' else name   # the clean, chair-free photo the website uses
    photo = ImageOps.fit(Image.open(os.path.join(here, 'images', 'originals', src + '.jpg')).convert('RGB'),
                         (pw, ph), centering=centre)
    photo = ImageEnhance.Color(photo).enhance(1.05)
    frame.paste(photo, (mould + mat, mould + mat))
    d.rectangle((mould + mat, mould + mat, mould + mat + pw - 1, mould + mat + ph - 1), outline=(150, 112, 40), width=2)
    # recessed shadow just inside the moulding, so the mat sits behind the frame
    inner = Image.new('L', (fw, fh), 0)
    ImageDraw.Draw(inner).rectangle((mould, mould, fw - mould, mould + 10), fill=90)
    ImageDraw.Draw(inner).rectangle((mould, mould, mould + 8, fh - mould), fill=60)
    inner = inner.filter(ImageFilter.GaussianBlur(5))
    mask = Image.new('L', (fw, fh), 0)
    ImageDraw.Draw(mask).rectangle((mould, mould, fw - mould - 1, fh - mould - 1), fill=255)
    frame.paste((80, 52, 12), (0, 0), Image.fromarray(np.minimum(np.array(inner), np.array(mask))))

    canvas.paste(frame, (sx, top))
    canvas.save(os.path.join(here, 'images', name + '-framed.jpg'), quality=92, dpi=(DPI, DPI))


for n, (w, h, c) in SIZES.items():
    framed(n, w, h, c)
    print('made', n)
