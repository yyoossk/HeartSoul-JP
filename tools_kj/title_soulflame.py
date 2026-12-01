# title_soulflame.py : タイトルを「ソウルフレイム」に（案C：紺の空・青い帯・青と銀のロゴ）
# 日本版ファイアレッドの　ロゴを　もとの　いち（ひだりより）の　まま　つかい、
# 「ファイアレッド」の　もじを「ソウルフレイム」に　かきかえる。
# いろ（ロゴ・はいけい・ほのお）は　案C の　いろに　する。
#   つかいかた: python3 tools_kj/title_soulflame.py [日本版ファイアレッドのROM]
import sys, os, colorsys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(__file__)
src = open(os.path.join(HERE, 'frlg_title_jp.py'), encoding='utf-8').read()
src = src.replace("if __name__ == '__main__':\n    main()", '')
exec(src)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'

def to15(r, g, b): return round(r * 31) | round(g * 31) << 5 | round(b * 31) << 10
def hx(h): return to15(int(h[1:3], 16) / 255, int(h[3:5], 16) / 255, int(h[5:7], 16) / 255)
def hue(col, abs_h, ds=1.0, dv=1.0):
    h, s, v = colorsys.rgb_to_hsv((col & 31) / 31, (col >> 5 & 31) / 31, (col >> 10 & 31) / 31)
    return to15(*colorsys.hsv_to_rgb(abs_h, min(1, s * ds), min(1, v * dv)))

SKY, BAND_TOP, BAND_BOT = '#182858', '#3070E0', '#101848'
FLAME = lambda c: hue(c, 0.58, 0.0, 1.0)        # ほのおは　しろく
LOGO = lambda c: hue(c, 0.60, 0.6, 1.0)         # ロゴは　あおと　ぎん

def text_mask(text, w, h, shear=0.22):
    big = 4
    f = ImageFont.truetype(FONT, h * big, index=0)
    l, t, r, b = f.getbbox(text)
    im = Image.new('L', (r - l + h * big, (b - t) + 4), 0)
    ImageDraw.Draw(im).text((-l + h * big // 2, -t + 2), text, font=f, fill=255)
    im = im.transform(im.size, Image.AFFINE, (1, shear, -shear * im.size[1], 0, 1, 0), Image.BILINEAR)
    bb = im.getbbox(); im = im.crop(bb)
    im = im.resize((w, h), Image.LANCZOS)
    return [[im.getpixel((x, y)) > 110 for x in range(w)] for y in range(h)]

GRAD = [18, 18, 20, 20, 20, 22, 22, 25, 25, 29, 29, 32, 32]

def draw_text(idx, text, x0, y0, w, h):
    m = text_mask(text, w, h)
    on = lambda x, y: 0 <= y < h and 0 <= x < w and m[y][x]
    for y in range(-2, h + 2):
        for x in range(-2, w + 2):
            if on(x, y):
                idx[y0 + y][x0 + x] = GRAD[min(len(GRAD) - 1, y * len(GRAD) // h)]
            elif any(on(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                idx[y0 + y][x0 + x] = 30
            elif on(x - 2, y - 2) or on(x - 1, y - 2) or on(x - 2, y - 1):
                idx[y0 + y][x0 + x] = 16          # かげ

def draw_board(idx, xl, x0, y0, w, h, pad=3, shear=0.22):
    # もじの　うしろの　しろい　いた（もじの　はばに　あわせ、みぎはしは　もじと　おなじ　かたむき）
    top, bot = y0 - pad, y0 + h + pad - 1
    for y in range(top - 1, bot + 2):
        xr = x0 + w + pad + int(round((bot - y) * shear))
        for x in range(xl, xr + 2):
            edge = y in (top - 1, bot + 1) or x >= xr
            idx[y][x] = 43 if edge else 41

def join_plate(idx, x0=146, top=129, bot=143):
    # 「Pokémon」の　いたと　「ソウルフレイム」の　しろい　ふちを　かさねずに　くっつける
    for y in range(142, 148):
        for x in range(x0 - 2, x0 + 3): idx[y][x] = 0
    for y in range(top, bot + 1):
        x = x0
        while x < x0 + 14 and idx[y][x] in (0, 43): idx[y][x] = 41; x += 1
    for y in (top - 1, bot + 1):
        x = x0
        while x < x0 + 14 and idx[y][x] == 0: idx[y][x] = 43; x += 1
    for y in range(118, 148):     # 「Pokémon」の　いたの　みぎはしに　くろい　ふちを　つける
        if idx[y][x0 - 1] not in (0, 43) and idx[y][x0] == 0: idx[y][x0] = 43

def draw_plate(idx, text, x0, y0, w, h, rin=3, rout=1, down=1, solid_from=4):
    # ファイアレッドの　ように　もじを　ぎんいろの　ふとい　ふちで　つつむ。
    # もじの　あいだも　うめて　ひとつの　かたまりに　する（うえの　ふちは　もじの　でこぼこの　まま）
    m = text_mask(text, w, h)
    on = lambda x, y: 0 <= y < h and 0 <= x < w and m[y][x]
    H, W = h + 2 * (rin + rout) + down + 2, w + 2 * (rin + rout) + 2
    ox, oy = rin + rout + 1, rin + rout + 1
    sil = [[False] * W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            tx, ty = x - ox, y - oy
            for dy in range(-rin, rin + 1 + down):
                for dx in range(-rin, rin + 1):
                    if dx * dx + min(abs(dy), rin) ** 2 <= rin * rin + 1 and on(tx + dx, ty - dy):
                        sil[y][x] = True; break
                if sil[y][x]: break
    for y in range(oy + solid_from, H):          # したの　ほうは　よこに　うめる
        xs = [x for x in range(W) if sil[y][x]]
        if xs:
            for x in range(xs[0], xs[-1] + 1): sil[y][x] = True
    for y in range(H):
        for x in range(W):
            X, Y = x0 - ox + x, y0 - oy + y
            if sil[y][x]: idx[Y][X] = 41
            elif any(0 <= y + dy < H and 0 <= x + dx < W and sil[y + dy][x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                idx[Y][X] = 43

def draw_emblem(idx, cx, cy, r):
    for y in range(cy - r - 2, cy + r + 3):
        for x in range(cx - r - 2, cx + r + 3):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r - 1.5: idx[y][x] = GRAD[min(12, max(0, int((y - (cy - r)) * 13 / (2 * r))))]
            elif d <= r: idx[y][x] = 39
            elif d <= r + 1.6: idx[y][x] = 43
    m = text_mask('魂', 2 * r - 6, 2 * r - 6, 0.0)
    n = 2 * r - 6
    for y in range(n):
        for x in range(n):
            if m[y][x]: idx[cy - r + 3 + y][cx - r + 3 + x] = 39
            elif any(0 <= y + dy < n and 0 <= x + dx < n and m[y + dy][x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                idx[cy - r + 3 + y][cx - r + 3 + x] = 43

# 「ソウルフレイム」の　しろい　いた：ファイアレッドと　おなじ　つくり（うえは　もじの　かたちに　そい、
# もじから　3ドット　あけ、したは　ぎんいろの　かげ、みぎは　ななめ）
XT, YT, TW, TH = 149, 128, 76, 15
GRADROW=[9,4,4,4,10,10,7,7,7,9,9,6,6,8,8,8,5,5,5,11,11,11,12,12,2,2]
BOT=146
NB=1
def right_edge(y):           # ファイアレッドの いたの みぎはしの かたむき
    return 231 - (y - 128) * 2 // 5
def fr_plate(idx, x0=150):
    m = text_mask('ソウルフレイム', TW, TH)
    tops = {}
    for x in range(TW):
        ys = [y for y in range(TH) if m[y][x]]
        if ys: tops[XT + x] = YT + ys[0]
    # もじの うえの はしから 3ドット うえを いたの うえに（となり 3ドットも みる）
    T = {}
    for x in range(x0, 240):
        c = [tops[x + d] for d in range(-NB, NB + 1) if x + d in tops]
        T[x] = (min(c) - 3) if c else None
    for x in range(x0, 240):
        if T[x] is None and x < 200: T[x] = 125
    for x in range(x0 + 1, 239):                 # 1ドットだけの でこぼこは ならす
        if T[x - 1] is not None and T[x - 1] == T[x + 1] != T[x]: T[x] = T[x - 1]
    for y in range(125, 160):
        for x in range(x0, 256): idx[y][x] = 0
    S = set()
    for x in range(x0, 240):
        if T[x] is None: continue
        for y in range(max(125, T[x]), BOT + 1):
            if x <= right_edge(y): S.add((x, y))
    for (x, y) in S:
        dt = 0
        while (x, y - dt - 1) in S: dt += 1
        if y == BOT: c = 12 if x % 9 else 11
        elif y == BOT - 1: c = GRADROW[min(len(GRADROW)-1,(x - x0) * len(GRADROW) // 80)]
        elif y == BOT - 2: c = 3
        elif dt == 0: c = 2
        elif dt == 1: c = GRADROW[min(len(GRADROW)-1,(x - x0) * len(GRADROW) // 80)]
        else: c = 41
        if (x + 1, y) not in S and y < BOT: c = 2 if dt == 0 else 5
        idx[y][x] = c
    for y in range(118, 152):
        for x in range(x0, 256):
            if (x, y) in S: continue
            if any((x + dx, y + dy) in S for dx in (-1, 0, 1) for dy in (-1, 0, 1)) and idx[y][x] == 0:
                idx[y][x] = 43
def main2():
    os.makedirs(OUT, exist_ok=True)
    idx = logo_pixels()
    # ふるい　もじ（ファイアレッド）と　その　いた、™を　けす（「Pokémon」との　つなぎめは　ファイアレッドの　まま）
    for y in range(118, 125):
        for x in range(184, 256): idx[y][x] = 0
    fr_plate(idx)
    draw_text(idx, 'ソウルフレイム', XT, YT, TW, TH)
    # （たましいの　マークは　つけない）
    tiles, mp = retile(idx)
    lp = pal(LOGO_PAL, 48)
    lp = [LOGO(c) if 18 <= i <= 36 else c for i, c in enumerate(lp)]
    write_tiles(f'{OUT}/game_title_logo.png', tiles, 8, lp, 32)
    open(f'{OUT}/game_title_logo.bin', 'wb').write(mp)
    write_pal(f'{OUT}/game_title_logo.pal', lp, 256)
    gp = pal(BG_PAL, 16)
    gp[11] = hx(SKY); gp[12] = hx(BAND_BOT); gp[15] = hx(BAND_TOP)
    gp[13] = FLAME(gp[13]); gp[14] = FLAME(gp[14])
    write_pal(f'{OUT}/background.pal', gp, 16)
    # ほのおの　スプライト
    im = Image.open('graphics/title_screen_frlg/firered/flames.png'); q = im.getpalette()[:48]
    fp = [(q[i * 3] >> 3) | (q[i * 3 + 1] >> 3) << 5 | (q[i * 3 + 2] >> 3) << 10 for i in range(16)]
    sky = hx(SKY)
    h0 = colorsys.rgb_to_hsv((sky & 31) / 31, (sky >> 5 & 31) / 31, (sky >> 10 & 31) / 31)[0]
    for i in range(2, 7): fp[i] = FLAME(fp[i])
    fp[7] = hue(sky, h0, 0.9, 1.25); fp[8] = hue(sky, h0, 0.8, 1.5); fp[9] = hue(sky, h0, 0.7, 1.8)
    write_pal(f'{OUT}/flames.pal', fp, 16)
    print('ok', len(tiles) // 64, 'logo tiles')

if __name__ == '__main__':
    main2()
