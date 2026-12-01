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

def join_plate(idx, x0=146, top=129, bot=137):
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

def draw_plate(idx, text, x0, y0, w, h, rin=2, rout=3):
    m = text_mask(text, w, h)
    on = lambda x, y: 0 <= y < h and 0 <= x < w and m[y][x]
    def near(x, y, r):
        return any(on(x + dx, y + dy) for dx in range(-r, r + 1) for dy in range(-r, r + 1) if dx * dx + dy * dy <= r * r + 1)
    for y in range(-rout - 1, h + rout + 2):
        for x in range(-rout - 1, w + rout + 2):
            X, Y = x0 + x, y0 + y
            if near(x, y, rin): idx[Y][X] = 41          # しろい　ふち
            elif near(x, y, rout): idx[Y][X] = 43       # そとがわの　くろい　ふち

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

def main2():
    os.makedirs(OUT, exist_ok=True)
    idx = logo_pixels()
    # ふるい　もじ（ファイアレッド）と　その　しろい　ふち、™を　ぜんぶ　けす
    for y in range(118, 160):
        for x in range(146 if y >= 125 else 178, 256): idx[y][x] = 0
    for y in range(147, 160):
        for x in range(137, 256): idx[y][x] = 0
    # 「ソウルフレイム」の　もじの　かたちに　そった　しろい　ふち（ファイアレッドと　おなじ　つくり）
    draw_plate(idx, 'ソウルフレイム', 150, 129, 74, 13)
    join_plate(idx)
    draw_text(idx, 'ソウルフレイム', 150, 129, 74, 13)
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
