# ポケットモンスター トライの タイトル画面を つくる
#   python3 tools_ja/title_tri/make_title.py
#   title.jpg（タイトルの え）→ 240x160・240色・8bpp の BG（graphics/title_screen/tri/bg_*.raw）
#   「PUSH START BUTTON」は push_start_position.jpg と おなじ ばしょに、ドットの もじで かく（BG1・パレット15）
import os, struct
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '../../graphics/title_screen/tri')
os.makedirs(OUT, exist_ok=True)

def gba(c):
    r, g, b = c[:3]
    return (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)

# --- BG0: タイトルの え ---
img = Image.open(os.path.join(D, 'title.jpg')).convert('RGB').resize((240, 160), Image.LANCZOS)
q = img.quantize(colors=240, method=Image.Quantize.MEDIANCUT, kmeans=8, dither=Image.Dither.NONE)
pal = q.getpalette()[:240 * 3]
cols = [gba(pal[i * 3:i * 3 + 3]) for i in range(240)]
px = q.load()
tiles = []; index = {}; tmap = [0] * (32 * 32)
def tile_bytes(tx, ty, fx=False, fy=False):
    out = bytearray()
    for y in range(8):
        yy = 7 - y if fy else y
        for x in range(8):
            xx = 7 - x if fx else x
            out.append(px[tx * 8 + xx, ty * 8 + yy])
    return bytes(out)
for ty in range(20):
    for tx in range(30):
        found = None
        for fx in (False, True):
            for fy in (False, True):
                t = tile_bytes(tx, ty, fx, fy)
                if t in index:
                    found = (index[t], fx, fy); break
            if found: break
        if not found:
            t = tile_bytes(tx, ty)
            index[t] = len(tiles); tiles.append(t); found = (index[t], False, False)
        n, fx, fy = found
        tmap[ty * 32 + tx] = n | (0x400 if fx else 0) | (0x800 if fy else 0)
open(os.path.join(OUT, 'bg_tiles.raw'), 'wb').write(b''.join(tiles))
open(os.path.join(OUT, 'bg_map.raw'), 'wb').write(struct.pack('<1024H', *tmap))
open(os.path.join(OUT, 'bg_pal.raw'), 'wb').write(struct.pack('<240H', *cols))
print('bg tiles', len(tiles))

# --- BG1: PUSH START BUTTON（もじ 5x7 を よこに ふとく・しろ＋した2だんは グレー・くろい ふち） ---
FONT = {
 'P': ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
 'U': ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'S': [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
 'H': ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
 'T': ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
 'A': [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
 'R': ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
 'B': ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
 'O': [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
 'N': ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
 ' ': ["...", "...", "...", "...", "...", "...", "..."],
}
TEXT = 'PUSH START BUTTON'
W = sum(len(FONT[c][0]) + 2 for c in TEXT) - 1   # ふとい もじ（よこに 1ドット ふやす）
X0 = (240 - W) // 2      # push_start_position.jpg と おなじ まんなか
Y0 = 119                 # push_start_position.jpg の もじの たかさ（240x160 に なおして）
canvas = [[0] * 240 for _ in range(160)]
x = X0
for c in TEXT:
    g = FONT[c]
    for yy, row in enumerate(g):
        for xx, ch in enumerate(row):
            if ch == '#':
                for bx in (0, 1):
                    canvas[Y0 + yy][x + xx + bx] = 3 if yy >= 5 else 2
    x += len(g[0]) + 2
for y in range(160):
    for x in range(240):
        if canvas[y][x] == 0:
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < 160 and 0 <= xx < 240 and canvas[yy][xx] in (2, 3):
                        canvas[y][x] = 1
ptiles = [bytes(32)]; pidx = {bytes(32): 0}; pmap = [0] * (32 * 32)
for ty in range(20):
    for tx in range(30):
        b = bytearray()
        for y in range(8):
            for x in range(0, 8, 2):
                lo = canvas[ty * 8 + y][tx * 8 + x]; hi = canvas[ty * 8 + y][tx * 8 + x + 1]
                b.append(lo | (hi << 4))
        b = bytes(b)
        if b not in pidx:
            pidx[b] = len(ptiles); ptiles.append(b)
        pmap[ty * 32 + tx] = pidx[b] | (15 << 12)
ppal = [0, gba((16, 16, 24)), gba((248, 248, 248)), gba((184, 184, 192))] + [0] * 12
open(os.path.join(OUT, 'push_tiles.raw'), 'wb').write(b''.join(ptiles))
open(os.path.join(OUT, 'push_map.raw'), 'wb').write(struct.pack('<1024H', *pmap))
open(os.path.join(OUT, 'push_pal.raw'), 'wb').write(struct.pack('<16H', *ppal))
print('push tiles', len(ptiles), 'x', X0, 'w', W)

# みほん（ゲームと おなじ 見た目）
prev = Image.new('RGB', (240, 160)); pp = prev.load()
for y in range(160):
    for x in range(240):
        c = canvas[y][x]
        if c:
            v = ppal[c]
        else:
            v = cols[px[x, y]]
        pp[x, y] = ((v & 31) << 3, ((v >> 5) & 31) << 3, ((v >> 10) & 31) << 3)
prev.save(os.path.join(D, 'preview.png'))
