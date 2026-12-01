# frlg_title_jp.py : オープニングと　タイトルを　ファイアレッドに（カントー＆ジョウト）
# 日本版ファイアレッド（BPRJ）から　タイトル画面の　え（ロゴ・リザードン・もじ・わく）を　とりだし、
# ロゴから「ファイアレッド」の　もじと　™を　けして、ポケットモンスターの　ロゴだけに　する。
# ロゴは　よこの　まんなかに　うごかす。
#   つかいかた: python3 tools_kj/frlg_title_jp.py [日本版ファイアレッドのROM]
#   できるもの: graphics/title_screen_frlg/firered_jp/（png・pal・bin）。ROM が　なくても　ビルドは　できる
import sys, os, struct
from PIL import Image

ROM = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fr/frj.gba'
OUT = 'graphics/title_screen_frlg/firered_jp'
R = open(ROM, 'rb').read()
assert R[0xAC:0xB0] == b'BPRJ', 'にほんばん　ファイアレッドでは　ない'

# タイトル画面の　コードが　つかう　ばしょ（日本版 1.0）
LOGO_PAL, LOGO_TILES, LOGO_MAP = 0x3835A4, 0x383604, 0x385018
BOX_PAL, BOX_TILES, BOX_MAP = 0x385228, 0x385248, 0x385B24
BG_PAL, CPS_TILES, CPS_MAP = 0x385CD8, 0x385CF8, 0x385FDC
BORDER_TILES, BORDER_MAP = 0x3860F0, 0x38610C
SHIFT = 24  # ロゴを　みぎへ（まんなかへ）

def lz(off):
    assert R[off] == 0x10
    size = R[off + 1] | R[off + 2] << 8 | R[off + 3] << 16
    out = bytearray(); i = off + 4
    while len(out) < size:
        flags = R[i]; i += 1
        for b in range(8):
            if len(out) >= size: break
            if flags & (0x80 >> b):
                x = R[i] << 8 | R[i + 1]; i += 2
                n = (x >> 12) + 3; d = (x & 0xFFF) + 1
                for _ in range(n): out.append(out[-d])
            else:
                out.append(R[i]); i += 1
    return bytes(out)

def pal(off, n):
    return [struct.unpack_from('<H', R, off + i * 2)[0] for i in range(n)]

def rgb(c):
    return ((c & 31) * 8, (c >> 5 & 31) * 8, (c >> 10 & 31) * 8)

def write_pal(path, cols, n):
    cols = cols + [0] * (n - len(cols))
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n%d\n' % n)
        for c in cols: f.write('%d %d %d\n' % rgb(c))

def write_tiles(path, tiles, bpp, cols, per_row):
    size = 64 if bpp == 8 else 32
    n = len(tiles) // size
    rows = (n + per_row - 1) // per_row
    im = Image.new('P', (per_row * 8, rows * 8), 0)
    p = []
    for c in cols: p += list(rgb(c))
    im.putpalette(p + [0] * (768 - len(p)))
    px = im.load()
    for t in range(n):
        for y in range(8):
            for x in range(8):
                if bpp == 8: v = tiles[t * 64 + y * 8 + x]
                else: v = tiles[t * 32 + y * 4 + x // 2] >> ((x & 1) * 4) & 15
                px[(t % per_row) * 8 + x, (t // per_row) * 8 + y] = v
    im.save(path)

def logo_pixels():
    tiles, mp = lz(LOGO_TILES), lz(LOGO_MAP)
    idx = [[0] * 256 for _ in range(160)]
    for i in range(len(mp) // 2):
        e = struct.unpack_from('<H', mp, i * 2)[0]; t = e & 0x3FF; hf = e >> 10 & 1; vf = e >> 11 & 1
        for y in range(8):
            for x in range(8):
                sx = 7 - x if hf else x; sy = 7 - y if vf else y
                idx[(i // 32) * 8 + y][(i % 32) * 8 + x] = tiles[t * 64 + sy * 8 + sx]
    return idx

def remove_firered(idx):
    # 「ファイアレッド」の　いたと　™を　けし、「Pokémon」の　だいの　みぎはしを　つくる
    new = [row[:] for row in idx]
    def bound(y):
        if y <= 128: return 150
        if y <= 138: return 149
        return 145
    for y in range(125, 160):
        b = bound(y)
        if y >= 148:
            for x in range(140, 256): new[y][x] = 0
            continue
        if y <= 126:
            for x in range(b, 256): new[y][x] = 0
            new[y][b - 1] = 43
            continue
        for x in range(b + 1, 256): new[y][x] = 0
        if 129 <= y <= 138:
            for x in range(146, b - 1): new[y][x] = 41
        new[y][b - 1] = 2; new[y][b] = 43
    for x in range(140, 150): new[147][x] = 43 if x <= 145 else 0
    return [[0] * SHIFT + row[:256 - SHIFT] for row in new]

def retile(idx):
    tiles = [bytes(64)]; index = {bytes(64): 0}; mp = []
    for ty in range(20):
        for tx in range(32):
            t = bytes(idx[ty * 8 + y][tx * 8 + x] for y in range(8) for x in range(8))
            if t not in index:
                index[t] = len(tiles); tiles.append(t)
            mp.append(index[t])
    assert len(tiles) <= 256, len(tiles)
    return b''.join(tiles), struct.pack('<%dH' % len(mp), *mp)

def main():
    os.makedirs(OUT, exist_ok=True)
    # ロゴ（8bpp）
    lp = pal(LOGO_PAL, 48)
    tiles, mp = retile(remove_firered(logo_pixels()))
    write_tiles(f'{OUT}/game_title_logo.png', tiles, 8, lp, 32)
    open(f'{OUT}/game_title_logo.bin', 'wb').write(mp)
    write_pal(f'{OUT}/game_title_logo.pal', lp, 256)
    # リザードン
    bp = pal(BOX_PAL, 16)
    write_tiles(f'{OUT}/box_art_mon.png', lz(BOX_TILES), 4, bp, 8)
    open(f'{OUT}/box_art_mon.bin', 'wb').write(lz(BOX_MAP))
    write_pal(f'{OUT}/box_art_mon.pal', bp, 16)
    # はいけい・PUSH START BUTTON・ちょさくけん・わく
    gp = pal(BG_PAL, 16)
    write_pal(f'{OUT}/background.pal', gp, 16)
    write_tiles(f'{OUT}/copyright_press_start.png', lz(CPS_TILES), 4, gp, 8)
    open(f'{OUT}/copyright_press_start.bin', 'wb').write(lz(CPS_MAP))
    write_tiles(f'{OUT}/border_bg.png', lz(BORDER_TILES), 4, gp, 4)
    open(f'{OUT}/border_bg.bin', 'wb').write(lz(BORDER_MAP))
    print('ok', len(tiles) // 64, 'logo tiles')

if __name__ == '__main__':
    main()
