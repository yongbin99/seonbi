#!/usr/bin/env python3
"""Make the lighter copy of the page, for an online page or a phone: python3 tools/light_copy.py [folder]   (default: work/light)
The same city and the same places, without the sharp surfaces of the local version (jongno/tex/sharp). Says when the copy grows past the limits of a Claude artifact."""
import json, hashlib, os, shutil, sys
from multiprocessing import Pool
from PIL import Image
# smaller, with no difference to be seen; js/edition.js asks for them by the other ending. Number: quality, 0: without loss (the heights of the ground must stay exact)
WEBP = {'tex/art.jpg': 86, 'tex/h_art.jpg': 86, 'tex/h_alb.jpg': 86, 'tex/h_nrm.jpg': 88, 'tex/h_gn.jpg': 88, 'tex/h_mis.jpg': 88, 'tex/normal.jpg': 88, 'tex/normal_1k.jpg': 85, 'tex/albedo.jpg': 86, 'tex/albedo_1k.jpg': 84, 'data/splat1.jpg': 90, 'data/splat2.jpg': 88, 'data/height.png': 0, 'data/outer_h.png': 0, 'data/outer_s.png': 0, 'data/noplant.png': 0, 'data/bank.png': 0}
PACKED = ['world', 'houses', 'art']  # data/NAME.json -> NAME.png, packed like the buildings (js/core.js, J)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = ROOT + '/jongno', os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ROOT + '/work/light')
MARK = OUT + '/.light_copy'
STEP, BYSIZE = 2, (1.2, 4, .65)  # stored light: exact on large surfaces, coarser on small parts (blend/fields.py, loose; the local version: 1.6 everywhere).
MOVE = .0003  # movement, in metres (there: .0002)
PLACE, CLOTH = .00015, .001  # the points of people (metres) and their places on the cloth; the local version keeps them as they are
# Always made from the local file, never from an earlier light copy
SHA = os.path.dirname(OUT) + '/light_sha256.json'  # fingerprints of what the page unpacks, for check/un.cjs


def source(p): return f'{SRC}/{p[:-3]}json' if p[:5] == 'data/' and p[5:-4] in PACKED else f'{SRC}/{p}'


def rounded(raw):
    """street goods: direction of a surface and light from the sky in steps of three. Their surfaces repeat so often that LZMA does better with them than blend/fields.py"""
    import numpy as np
    n = int.from_bytes(raw[:4], 'little'); H = json.loads(raw[4:4 + n]); b = bytearray(raw[4 + n:])
    for e in H['parts'].values():
        for o, k, t in [(e['n'], 3, np.int8), (e['s'], 2, np.uint8)] + [(f[1], 3, np.int8) for f in e.get('f', [])]:
            m = e['nv']; v = np.cumsum(np.frombuffer(bytes(b[o:o + k * m]), t).reshape(k, m), 1, dtype=t).astype(int); v = np.round(v / 3).astype(int) * 3
            b[o:o + k * m] = np.diff(v.astype(t), axis=1, prepend=np.zeros((k, 1), t)).astype(t).tobytes()
    return raw[:4 + n] + bytes(b)


def coarser(p):
    sys.path.insert(0, ROOT + '/blend'); import fields, pack
    if p[5:-4] in PACKED: raw, side = open(f'{SRC}/{p[:-3]}json', 'rb').read(), b''; raw = json.dumps(json.loads(raw), separators=(',', ':'), ensure_ascii=False).encode()
    else: raw = pack.unpng(open(f'{SRC}/{p}', 'rb').read()); fields.STEP, fields.BYSIZE, fields.MOVE, fields.PLACE, fields.CLOTH = STEP, BYSIZE, MOVE, PLACE, CLOTH; side = b'' if p == 'data/str.png' else fields.split(raw)
    if p == 'data/str.png': raw = rounded(raw)
    raw = side[3] if side else raw; b = pack.png(raw, side); assert pack.unpng(b) == raw, p
    with open(f'{OUT}/{p}.part', 'wb') as f: f.write(b)
    os.replace(f'{OUT}/{p}.part', f'{OUT}/{p}'); print(p, os.path.getsize(source(p)), '->', len(b), flush=True)
    return p[5:-4], hashlib.sha256(raw).hexdigest()


if os.path.exists(OUT) and os.listdir(OUT) and not os.path.exists(MARK): sys.exit(f'{OUT} is not empty and was not made by this script. Choose another folder.')
want = []
for d, _, fs in os.walk(SRC):
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), SRC).replace(os.sep, '/')
        if p.startswith('tex/sharp/') or p.startswith('_') or '/_' in p or (p.startswith('data/') and p.endswith(('.txt', '.bin'))): continue
        want.append(p[:-3] + 'webp' if p in WEBP else p[:-4] + 'png' if p[:5] == 'data/' and p[5:-5] in PACKED and p.endswith('.json') else p)
FROM = {p[:-3] + 'webp': p for p in WEBP}
os.makedirs(OUT, exist_ok=True); open(MARK, 'w').close()
for d, _, fs in os.walk(OUT):  # what an earlier run left behind
    for f in fs:
        p = os.path.relpath(os.path.join(d, f), OUT).replace(os.sep, '/')
        if p != '.light_copy' and p not in want: os.remove(os.path.join(d, f))
todo = []
for p in want:
    a, b = source(p), f'{OUT}/{p}'; os.makedirs(os.path.dirname(b), exist_ok=True); j = FROM.get(p)
    if j:
        a = f'{SRC}/{j}'; q = WEBP[j]
        if not os.path.exists(b) or os.path.getmtime(b) < os.path.getmtime(a):
            im = Image.open(a).convert('RGB'); im.save(b, quality=q, method=6, use_sharp_yuv=True) if q else im.save(b, lossless=True, quality=100, method=6)
            if not q: assert Image.open(b).convert('RGB').tobytes() == im.tobytes(), p
        continue
    if p == 'data/str.png' or p[5:-4] in PACKED or p.endswith('.png') and b'fiLd' in open(a, 'rb').read(99):
        if not os.path.exists(b) or os.path.getmtime(b) < os.path.getmtime(a) or os.path.getsize(b) >= os.path.getsize(a): todo.append(p)
        continue
    if os.path.exists(b): os.remove(b)
    shutil.copy2(a, b)
if todo:  # the large ones first, three at a time: each takes up to two minutes and 2 GB
    todo.sort(key=lambda p: -os.path.getsize(source(p))); h = json.load(open(SHA)) if os.path.exists(SHA) else {}
    with Pool(3) as q:
        for n, v in q.imap_unordered(coarser, todo):
            h[n] = v
            with open(SHA, 'w') as f: json.dump(h, f, indent=1)
s = open(OUT + '/js/edition.js').read(); assert 'LOCAL=true' in s
open(OUT + '/js/edition.js', 'w').write(s.replace('LOCAL=true', 'LOCAL=false'))
z = [os.path.getsize(f'{OUT}/{p}') for p in want]; t = sum(z); big = max(zip(z, want))
print(f'{OUT}: {len(want)} files, {t/2**20:.1f} MiB of 256, largest {big[1]} {big[0]/2**20:.1f} MiB of 32')
if t > 256 * 2**20 or big[0] > 32 * 2**20 or len(want) > 256: sys.exit('Too large for a Claude artifact.')
