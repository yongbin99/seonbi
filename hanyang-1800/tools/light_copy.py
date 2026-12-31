#!/usr/bin/env python3
"""Make the lighter copy of the page, for an online page or a phone: python3 tools/light_copy.py [folder]   (default: work/light)
The same city and the same places, without the sharp surfaces of the local version (jongno/tex/sharp). Says when the copy grows past the limits of a Claude artifact."""
import os, shutil, sys
from PIL import Image
# smaller, with no difference to be seen; js/edition.js asks for them by the other ending. Number: quality, 0: without loss (the heights of the ground must stay exact)
WEBP = {'tex/art.jpg': 86, 'tex/h_art.jpg': 86, 'tex/h_alb.jpg': 86, 'tex/h_nrm.jpg': 88, 'tex/h_gn.jpg': 88, 'tex/h_mis.jpg': 88, 'data/splat2.jpg': 88, 'data/height.png': 0, 'data/outer_h.png': 0}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = ROOT + '/jongno', os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ROOT + '/work/light')
MARK = OUT + '/.light_copy'
if os.path.exists(OUT) and os.listdir(OUT) and not os.path.exists(MARK): sys.exit(f'{OUT} is not empty and was not made by this script. Choose another folder.')
want = []
for d, _, fs in os.walk(SRC):
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), SRC).replace(os.sep, '/')
        if p.startswith('tex/sharp/') or p.startswith('_') or '/_' in p or (p.startswith('data/') and p.endswith(('.txt', '.bin'))): continue
        want.append(p[:-3] + 'webp' if p in WEBP else p)
FROM = {p[:-3] + 'webp': p for p in WEBP}
os.makedirs(OUT, exist_ok=True); open(MARK, 'w').close()
for d, _, fs in os.walk(OUT):  # what an earlier run left behind
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, '/')
        if p != '.light_copy' and p not in want: os.remove(os.path.join(d, f))
for p in want:
    a, b = f'{SRC}/{p}', f'{OUT}/{p}'; os.makedirs(os.path.dirname(b), exist_ok=True); j = FROM.get(p)
    if j:
        a = f'{SRC}/{j}'; q = WEBP[j]
        if not os.path.exists(b) or os.path.getmtime(b) < os.path.getmtime(a):
            im = Image.open(a).convert('RGB'); im.save(b, quality=q, method=6, use_sharp_yuv=True) if q else im.save(b, lossless=True, quality=100, method=6)
            if not q: assert Image.open(b).convert('RGB').tobytes() == im.tobytes(), p
        continue
    if os.path.exists(b): os.remove(b)
    shutil.copy2(a, b)
s = open(OUT + '/js/edition.js').read(); assert 'LOCAL=true' in s
open(OUT + '/js/edition.js', 'w').write(s.replace('LOCAL=true', 'LOCAL=false'))
z = [os.path.getsize(f'{OUT}/{p}') for p in want]; t = sum(z); big = max(zip(z, want))
print(f'{OUT}: {len(want)} files, {t/2**20:.1f} MiB of 256, largest {big[1]} {big[0]/2**20:.1f} MiB of 32')
if t > 256 * 2**20 or big[0] > 32 * 2**20 or len(want) > 256: sys.exit('Too large for a Claude artifact.')
