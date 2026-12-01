# title_charizard_flame.py : タイトルの　リザードンの　ほのおの　まわりを　みほんの　え（tools_kj/title_charizard_ref.jpg）と　おなじに　する
#   リザードンの　パレット（13ばん）は　16しょく　しか　ないので、ほのおの　まわりの　マスだけ
#   ロゴの　あいている　パレット12ばん（ロゴの　192〜207ばん）を　つかって　みほんの　いろで　かきなおす。
#   つかいかた: python3 tools_kj/title_charizard_flame.py   （title_from_mock.py の　あとに　うごかす）
import os, struct
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = 'graphics/title_screen_frlg/firered_jp'
BX, BY = 105, 17                 # みほんの　え　の　ひだりうえ（がめんの　ざひょう）
OX, OY, S = 2, 4, 9.7568         # がめんの　1ドット　→　みほんの　ドット
CELLS = [(tx, ty) for ty in range(6, 10) for tx in range(13, 17)]   # ほのおの　まわりの　マス
PAL_ROW = 12

def main():
    M = np.array(Image.open(os.path.join(HERE, 'title_charizard_ref.jpg')).convert('RGB')).astype(float)
    def at(x, y):
        mx = OX + (x - BX + 0.5) * S; my = OY + (y - BY + 0.5) * S
        xs = slice(max(0, int(mx) - 2), int(mx) + 3); ys = slice(max(0, int(my) - 2), int(my) + 3)
        return M[ys, xs].reshape(-1, 3).mean(0)
    tim = Image.open(f'{OUT}/box_art_mon.png'); tp = np.array(tim)
    raw = open(f'{OUT}/box_art_mon.bin', 'rb').read()
    mp = list(struct.unpack('<%dH' % (len(raw) // 2), raw))
    tim0 = np.array(Image.open(f'{OUT}/box_art_mon.png'))
    def orig(X, Y):
        e = mp[(Y // 8) * 32 + X // 8]; t = e & 0x3FF
        return tim0[(t // 8) * 8 + Y % 8, (t % 8) * 8 + X % 8]
    pts, cols = [], []
    for tx, ty in CELLS:
        for y in range(8):
            for x in range(8):
                X, Y = tx * 8 + x, ty * 8 + y
                if not (0 <= X - BX < 111 and 0 <= Y - BY < 100): continue
                c = at(X, Y)
                if c.sum() > 75 or orig(X, Y) != 0: pts.append((X, Y)); cols.append(c)
    arr = np.array(cols).clip(0, 255).astype(np.uint8).reshape(1, -1, 3)
    q = Image.fromarray(arr).quantize(colors=15, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    qp = q.getpalette()[:45]; qi = list(q.get_flattened_data() if hasattr(q, 'get_flattened_data') else q.getdata())
    pix = {p: i + 1 for p, i in zip(pts, qi)}
    ntiles = tp.shape[0] // 8 * 8
    tiles = [tp[(t // 8) * 8:(t // 8) * 8 + 8, (t % 8) * 8:(t % 8) * 8 + 8] for t in range(ntiles)]
    for tx, ty in CELLS:
        t = np.zeros((8, 8), np.uint8)
        for y in range(8):
            for x in range(8): t[y, x] = pix.get((tx * 8 + x, ty * 8 + y), 0)
        tiles.append(t)
        mp[ty * 32 + tx] = (len(tiles) - 1) | (PAL_ROW << 12)
    rows = (len(tiles) + 7) // 8
    out = np.zeros((rows * 8, 64), np.uint8)
    for i, t in enumerate(tiles): out[(i // 8) * 8:(i // 8) * 8 + 8, (i % 8) * 8:(i % 8) * 8 + 8] = t
    im = Image.fromarray(out, 'P'); im.putpalette(tim.getpalette()); im.save(f'{OUT}/box_art_mon.png')
    open(f'{OUT}/box_art_mon.bin', 'wb').write(struct.pack('<%dH' % len(mp), *mp))
    # ロゴの　パレットの　192〜207ばんに　ほのおの　いろ
    lines = open(f'{OUT}/game_title_logo.pal').read().split('\n')
    hdr, body = lines[:3], [l for l in lines[3:] if l.strip()]
    for i in range(15):
        body[PAL_ROW * 16 + 1 + i] = '%d %d %d' % tuple(v // 8 * 8 for v in qp[i * 3:i * 3 + 3])
    open(f'{OUT}/game_title_logo.pal', 'w', newline='\r\n').write('\n'.join(hdr + body) + '\n')
    print('ok', len(tiles), 'tiles', len(pts), 'flame px')

if __name__ == '__main__':
    main()
