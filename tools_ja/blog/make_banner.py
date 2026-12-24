# トライの バナー画像（ソウルフレイムの バナーと おなじ かたち：720x430）
#   python3 tools_ja/blog/make_banner.py <タイトル画面 240x160 の png> <ちいさい 画面1> <2> <3> <出力.png>
import sys
from PIL import Image, ImageDraw, ImageFont
title, s1, s2, s3, out = sys.argv[1:6]
W, H = 720, 430
im = Image.new('RGB', (W, H))
d = ImageDraw.Draw(im)
# くろから すこし あかみの ある くろへの グラデーション（色ちがいの レックウザ）
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(22 + 26 * t), int(20 + 8 * t), int(26 + 10 * t)))
F = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
fb = ImageFont.truetype(F, 30, index=0)   # JP
fs = ImageFont.truetype(F, 15, index=0)
d.text((18, 12), 'ポケットモンスター トライ', font=fb, fill=(240, 200, 80))
d.text((20, 58), 'ジョウト・カントー・ホウエン・ナナシマを 好きな じゅんばんで めぐる ぼうけん', font=fs, fill=(235, 235, 235))
GOLD = (201, 150, 26); RED = (179, 48, 58)
def put(path, x, y, w, h, col):
    a = Image.open(path).convert('RGB').crop((0, 0, 240, 160))
    # 2ばいの せいすうばいなら ドットのまま、ちいさく するときは なめらかに（ドットが つぶれないように）
    a = a.resize((w, h), Image.NEAREST if w % 240 == 0 else Image.LANCZOS)
    d.rectangle([x - 2, y - 2, x + w + 1, y + h + 1], fill=col)
    im.paste(a, (x, y))
put(title, 20, 92, 480, 320, GOLD)
for i, s in enumerate((s1, s2, s3)):
    put(s, 534, 92 + i * 110, 162, 108, RED)
im.save(out)
