# Check and Connect Family Services: trifold brochure

- `brochure.html`: the brochure (open in Chrome to view). Page 1 = outside, page 2 = inside.
- `check-and-connect-brochure.pdf`: print-ready PDF, 2 pages, 11 x 8.5 in landscape.

## Printing
- US Letter, landscape, **Actual size / 100%** (not "Fit to page").
- Double-sided, **flip on short edge**. Print one test copy and fold it before printing many.
- Letter fold: fold the inside right panel (Membership Options) in first, then fold the left panel over it. The front cover ends up on top.
- The edges are cream or navy all the way to the paper edge. Home printers leave a thin white margin; a print shop can print edge to edge.

## Swap in your own photos
Put your photos in `images/originals/` with these names, then ask Claude to rebuild the photos and the PDF:
- `cover.jpg`: front cover
- `inside.jpg`: inside left ("When You Can't Be There, We Can.")
- `experience.jpg`: inside right ("The Check and Connect Experience")

Wide (landscape) photos with the people near the center work best. The soft cream fade and warm glow are added automatically by `make-photos.py`.

## Contact details
In `brochure.html`, search for `CONTACT:` and replace the phone, email and website placeholders.
