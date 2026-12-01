# room_clock.py : サトシの　へやの　かべの　かみを　とけいに　する
# generic_building_1_frlg に　とけいの　タイル4まいと　メタタイル2つを　たして、
# マサラタウンの　じぶんの　いえ　2かいの　かべ（11,0）（11,1）を　それに　かえる。
# なんど　うごかしても　おなじに　なる（すでに　たして　あれば　なにも　しない）。
import struct, os
from PIL import Image
D = 'data/tilesets/secondary/generic_building_1_frlg'
PRIM = 'data/tilesets/primary/building_frlg'
MAP = 'data/layouts/PalletTown_PlayersHouse_2F_Frlg/map.bin'
NPT = 640           # FRLG の　プライマリの　タイル・メタタイルの　かず
PAL = 2             # プライマリの　パレット2（しろ・こげちゃ・くろ）
W, BR, DK, GR = 4, 15, 1, 2

def clock_pixels():
    px = [[0] * 16 for _ in range(16)]
    cx = cy = 7.5
    for y in range(16):
        for x in range(16):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= 5.6: px[y][x] = W
            elif d <= 6.6: px[y][x] = BR
            elif d <= 7.6: px[y][x] = DK
    for x, y in ((7, 2), (8, 2), (13, 7), (13, 8), (7, 13), (8, 13), (2, 7), (2, 8)):
        px[y][x] = GR
    for y in range(3, 8): px[y][8] = DK          # ながい　はり（12じ）
    for x, y in ((5, 6), (6, 7), (7, 7), (4, 5)): px[y][x] = DK   # みじかい　はり（10じ）
    px[7][8] = px[8][8] = px[8][7] = px[7][7] = DK
    return px

def main():
    mt = bytearray(open(f'{D}/metatiles.bin', 'rb').read())
    at = bytearray(open(f'{D}/metatile_attributes.bin', 'rb').read())
    m = bytearray(open(MAP, 'rb').read())
    cur = struct.unpack_from('<H', m, (0 * 12 + 11) * 2)[0] & 0x3FF
    if cur >= NPT:
        print('clock: すでに　ある'); return
    im = Image.open(f'{D}/tiles.png')
    pal = im.getpalette(); w, h = im.size
    ntiles = (w // 8) * (h // 8)
    new = Image.new('P', (w, h + 8)); new.putpalette(pal); new.paste(im, (0, 0))
    px = clock_pixels()
    for t in range(4):
        tx, ty = (t % 2) * 8, (t // 2) * 8
        for y in range(8):
            for x in range(8):
                new.putpixel((t * 8 + x, h + y), px[ty + y][tx + x])
    new.save(f'{D}/tiles.png')
    base = NPT + ntiles
    pm = open(f'{PRIM}/metatiles.bin', 'rb').read()
    pa = open(f'{PRIM}/metatile_attributes.bin', 'rb').read()
    top = struct.unpack_from('<8H', pm, 0x96 * 16)
    bot = struct.unpack_from('<8H', pm, 0xA6 * 16)
    e = lambda n: (base + n) | (PAL << 12)
    # 0x96: うえの　はんぶんは　かべ、したの　はんぶんに　とけいの　うえ
    t1 = list(top[:4]) + [0, 0, e(0), e(1)]
    # 0xA6: うえの　はんぶんに　とけいの　した
    t2 = list(bot[:4]) + [e(2), e(3), 0, 0]
    ids = []
    for ent, src in ((t1, 0x96), (t2, 0xA6)):
        ids.append(NPT + len(mt) // 16)
        mt += struct.pack('<8H', *ent)
        at += pa[src * 4:src * 4 + 4]
    open(f'{D}/metatiles.bin', 'wb').write(mt)
    open(f'{D}/metatile_attributes.bin', 'wb').write(at)
    for (x, y), mid in (((11, 0), ids[0]), ((11, 1), ids[1])):
        o = (y * 12 + x) * 2
        v = struct.unpack_from('<H', m, o)[0]
        struct.pack_into('<H', m, o, (v & ~0x3FF) | mid)
    open(MAP, 'wb').write(m)
    print('clock: タイル', hex(base), 'メタタイル', [hex(i) for i in ids])

if __name__ == '__main__':
    main()
