# title_charizard.py : タイトルの　リザードンの　いろを　ユーザーが　くれた　ファイアレッドと　おなじに　する
# （そのあと　パレットだけ　ユーザーの　みほん（くろい　リザードン）の　いろに　かえた。tools_kj/title_charizard_black.txt）
# その ROM の　タイトル画面で　とった　VRAM・パレット・IO（16しんの JSON）から　BG1（リザードン）の　え・ならび・パレット13 を　つくる
#   つかいかた: python3 tools_kj/title_charizard.py vram.json
import sys, json, struct
from PIL import Image
d = json.load(open(sys.argv[1])); OUT = 'graphics/title_screen_frlg/firered_jp'
v = bytes.fromhex(d['vram']); pl = bytes.fromhex(d['pal']); io = bytes.fromhex(d['io'])
cnt = struct.unpack_from('<H', io, 0xA)[0]; cb = (cnt >> 2) & 3; sb = (cnt >> 8) & 31
mp = v[sb * 0x800: sb * 0x800 + 1280]
ents = struct.unpack('<640H', mp)
n = max(e & 0x3FF for e in ents) + 1
n = (n + 7) // 8 * 8
cols = [struct.unpack_from('<H', pl, 13 * 32 + i * 2)[0] for i in range(16)]
rgb = lambda c: ((c & 31) * 8, (c >> 5 & 31) * 8, (c >> 10 & 31) * 8)
im = Image.new('P', (64, n // 8 * 8), 0)
p = []
for c in cols: p += list(rgb(c))
im.putpalette(p + [0] * (768 - len(p)))
px = im.load()
for t in range(n):
    base = cb * 0x4000 + t * 32
    for y in range(8):
        for x in range(8):
            b = v[base + y * 4 + x // 2]
            px[(t % 8) * 8 + x, (t // 8) * 8 + y] = (b >> 4) if x & 1 else (b & 15)
im.save(f'{OUT}/box_art_mon.png')
open(f'{OUT}/box_art_mon.bin', 'wb').write(mp)
with open(f'{OUT}/box_art_mon.pal', 'w', newline='\r\n') as f:
    f.write('JASC-PAL\n0100\n16\n')
    for c in cols: f.write('%d %d %d\n' % rgb(c))
print('tiles', n)
