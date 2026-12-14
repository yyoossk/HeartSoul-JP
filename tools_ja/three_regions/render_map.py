#!/usr/bin/env python3
"""マップ（レイアウト）を PNG に描く。  render_map.py LAYOUT_ID out.png [x0 y0 w h] [--grid]
--grid で 16x16 ブロックごとに座標を書く（場所えらび用）。"""
import json, re, struct, sys, os
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.abspath(__file__)) + '/../..'
os.chdir(R)
H = open('src/data/tilesets/headers.h').read()
G = open('src/data/tilesets/graphics.h').read() + open('src/graphics.c').read()
M = open('src/data/tilesets/metatiles.h').read()

def tsinfo(sym):
    m = re.search(r'const struct Tileset %s =\s*\{(.*?)\};' % sym, H, re.S)
    b = m.group(1)
    tiles = re.search(r'\.tiles = (\w+)', b).group(1)
    pals = re.search(r'\.palettes = (\w+)', b).group(1)
    mts = re.search(r'\.metatiles = (\w+)', b).group(1)
    tp = re.search(r'%s\[\] = INCBIN_U32\("([^"]+)"' % tiles, G).group(1)
    tp = re.sub(r'\.4bpp.*$', '.4bpp', tp)
    pb = re.search(r'%s\[\]\[16\] =\s*\{(.*?)\};' % pals, G, re.S).group(1)
    pp = re.findall(r'"([^"]+)"', pb)
    mp = re.search(r'%s\[\] = INCBIN_U16\("([^"]+)"' % mts, M).group(1)
    return tp, pp, mp

def load(sym):
    tp, pp, mp = tsinfo(sym)
    t = open(tp, 'rb').read()
    pals = []
    for p in pp:
        d = open(p, 'rb').read() if os.path.exists(p) else b''
        if len(d) == 32:
            pals.append([((c & 31) << 3, ((c >> 5) & 31) << 3, ((c >> 10) & 31) << 3) for c in struct.unpack('<16H', d)])
        else:
            jp = p.replace('.gbapal', '.pal')
            ln = open(jp).read().split()[3:3 + 48] if os.path.exists(jp) else ['0'] * 48
            v = list(map(int, ln)) + [0] * 48
            pals.append([(v[i*3] & 0xf8, v[i*3+1] & 0xf8, v[i*3+2] & 0xf8) for i in range(16)])
    m = open(mp, 'rb').read()
    return t, pals, [struct.unpack_from('<8H', m, i) for i in range(0, len(m), 16)]

def render(lid, region=None, grid=False, blkdata=None):
    L = [l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id') == lid][0]
    hns = L.get('layout_version') in ('hns', 'frlg')
    NT, NM, NP = (640, 640, 7) if hns else (512, 512, 6)
    t1, p1, m1 = load(L['primary_tileset'])
    t2, p2, m2 = load(L['secondary_tileset'])
    pals = p1[:NP] + p2[NP:13] if len(p2) >= 13 else p1[:NP] + p2[NP:]
    while len(pals) < 16: pals.append([(0, 0, 0)] * 16)
    W, Hh = L['width'], L['height']
    blk = blkdata if blkdata is not None else open(L['blockdata_filepath'], 'rb').read()
    x0, y0, w, h = region or (0, 0, W, Hh)
    img = Image.new('RGB', (w * 16, h * 16), (255, 0, 255))
    px = img.load()
    cache = {}
    def tile(idx):
        if idx < NT: d, o = t1, idx * 32
        else: d, o = t2, (idx - NT) * 32
        return d[o:o + 32] if o + 32 <= len(d) else bytes(32)
    def drawmt(mid, ox, oy):
        mt = m1[mid] if mid < NM else (m2[mid - NM] if mid - NM < len(m2) else None)
        if mt is None: return
        for layer in range(2):
            for q in range(4):
                e = mt[layer * 4 + q]
                ti, hf, vf, pal = e & 0x3ff, (e >> 10) & 1, (e >> 11) & 1, e >> 12
                td = tile(ti)
                bx, by = ox + (q & 1) * 8, oy + (q >> 1) * 8
                for yy in range(8):
                    for xx in range(8):
                        b = td[yy * 4 + xx // 2]
                        c = (b >> 4) if xx & 1 else (b & 15)
                        if c == 0 and layer: continue
                        X = 7 - xx if hf else xx
                        Y = 7 - yy if vf else yy
                        px[bx + X, by + Y] = pals[pal][c] if c or layer == 0 else pals[pal][0]
    for y in range(h):
        for x in range(w):
            mx, my = x0 + x, y0 + y
            if not (0 <= mx < W and 0 <= my < Hh): continue
            v = struct.unpack_from('<H', blk, (my * W + mx) * 2)[0]
            drawmt(v & 0x3ff, x * 16, y * 16)
    if grid:
        d = ImageDraw.Draw(img)
        for y in range(h):
            for x in range(w):
                if (x0 + x) % 5 == 0 and (y0 + y) % 5 == 0:
                    d.text((x * 16 + 1, y * 16 + 1), '%d,%d' % (x0 + x, y0 + y), fill=(255, 0, 0))
    return img

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if x != '--grid']
    reg = tuple(map(int, a[2:6])) if len(a) >= 6 else None
    render(a[0], reg, '--grid' in sys.argv).save(a[1])
