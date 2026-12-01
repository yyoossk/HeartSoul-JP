# title_from_mock.py : タイトルの　ロゴを　みほんの　え（tools_kj/title_mock_ref.jpg の　したはんぶん）と　おなじに　する
#   みほんは　タイトル画面（240×160）の　88〜159ぎょうめを　3ばいに　して　ちょうせい　した　もの。
#   「ポケットモンスター」「Pokémon」の　かたちは　いまの　ロゴの　まま　いろだけ　みほんに、
#   「魂」の　マークと「ソウルフレイム」の　いたは　みほんの　かたちと　いろ　そのまま。
#   つかいかた: python3 tools_kj/title_from_mock.py   （title_soulflame.py の　あとに　うごかす）
import os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ns = {'__file__': os.path.join(HERE, 'title_soulflame.py')}
src = open(ns['__file__'], encoding='utf-8').read().replace("if __name__ == '__main__':\n    main2()", '')
exec(src, ns)

SX, SY, OX, OY = 5.535, 5.485, 0, 406.0     # みほんの　え　→　がめんの　ざひょう
Y0, Y1 = 88, 152                            # かきかえる　ぎょう
K = 100                                     # あたらしい　いろの　かず（パレットの　48ばんから）

def main():
    M = np.array(Image.open(os.path.join(HERE, 'title_mock_ref.jpg')).convert('RGB')).astype(float)
    BG = np.array(Image.open(os.path.join(HERE, 'title_bg_ref.png')).convert('RGB')).astype(float)
    def at(gx, gy):
        x = OX + (gx + 0.5) * SX; y = OY + (gy - 88 + 0.5) * SY
        return M[max(0, int(y) - 1):int(y) + 2, max(0, int(x) - 1):int(x) + 2].reshape(-1, 3).mean(0)
    # いまの　ロゴ（title_soulflame.py と　おなじ　てじゅん）
    idx = ns['logo_pixels']()
    for y in range(118, 125):
        for x in range(184, 256): idx[y][x] = 0
    ns['fr_plate'](idx); ns['draw_text'](idx, 'ソウルフレイム', 149, 128, 76, 15)
    S = {}; mask = {}
    for gy in range(Y0, Y1):
        for gx in range(240):
            c = at(gx, gy); S[gx, gy] = c
            d = np.abs(c - BG[gy, gx]).sum()
            emb = 176 <= gx <= 228 and gy < 126          # 「魂」の　マーク
            plate = gx >= 146 and 118 <= gy < 150         # 「ソウルフレイム」の　いた
            mask[gx, gy] = (d > 90) if (emb or plate) else (idx[gy][gx] != 0)
    # ひとつだけ　はなれた　てんは　けす
    for (gx, gy), m in list(mask.items()):
        if m and not any(mask.get((gx + dx, gy + dy)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            mask[gx, gy] = False
    pts = [k for k, m in mask.items() if m]
    arr = np.array([S[k] for k in pts]).clip(0, 255).astype(np.uint8).reshape(1, -1, 3)
    q = Image.fromarray(arr).quantize(colors=K, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    qp = q.getpalette()[:K * 3]; qi = list(q.getdata())
    to15 = lambda r, g, b: (r >> 3) | (g >> 3) << 5 | (b >> 3) << 10
    newcols = [to15(qp[i * 3], qp[i * 3 + 1], qp[i * 3 + 2]) for i in range(K)]
    for gy in range(Y0, Y1):
        for gx in range(256): idx[gy][gx] = 0
    for k, i in zip(pts, qi): idx[k[1]][k[0]] = 48 + i
    tiles, mp = ns['retile'](idx)
    lp = ns['pal'](ns['LOGO_PAL'], 48)
    lp = [ns['LOGO'](c) if 18 <= i <= 36 else c for i, c in enumerate(lp)] + newcols
    OUT = ns['OUT']
    ns['write_tiles'](f'{OUT}/game_title_logo.png', tiles, 8, lp, 32)
    open(f'{OUT}/game_title_logo.bin', 'wb').write(mp)
    ns['write_pal'](f'{OUT}/game_title_logo.pal', lp, 256)
    print('ok', len(tiles) // 64, 'tiles', len(lp), 'colors')

if __name__ == '__main__':
    main()
