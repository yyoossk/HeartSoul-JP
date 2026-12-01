# kanto_regionmap.py : 1しゅうめの　カントーで　つかう　ファイアレッドの　カントーの　ちずの　ばしょ（x,y,はば,たかさ）を　つくる
#  ファイアレッドの　ちずの　ならび（tools_kj/fr_region_map_layout_kanto.h、まちと　どうくつの　2そう）から　けいさんする。
#  ちずに　ない　ばしょも　ぜんぶ　いれる（なまえが　ないと　マップの　なまえの　まどで　とまる　ため）。
import re, json
L = open('tools_kj/fr_region_map_layout_kanto.h').read()
box = {}
for layer in re.split(r'\[LAYER_\w+\]\s*=', L)[1:]:
    rows = re.findall(r'\{([^{}]*MAPSEC[^{}]*)\}', layer)
    for y, r in enumerate(rows):
        for x, m in enumerate(c.strip() for c in r.split(',') if c.strip()):
            if m == 'MAPSEC_NONE': continue
            b = box.setdefault(m, [x, y, x, y]); b[0] = min(b[0], x); b[1] = min(b[1], y); b[2] = max(b[2], x); b[3] = max(b[3], y)
j = json.load(open('src/data/region_map/region_map_sections.json'))
allm = j['map_sections'] + j.get('hns_map_sections', [])
names = {m['id']: m.get('name', '') for m in allm}
out = ['// tools_kj/kanto_regionmap.py で　つくった　ファイル', 'static const struct RegionMapLocation sKjKantoEntries[MAPSEC_COUNT] = {']
done = set()
for m in allm:
    mid = m['id']
    if mid in done or mid == 'MAPSEC_NONE': continue
    done.add(mid)
    if mid in box:
        x0, y0, x1, y1 = box[mid]; x, y, w, h = x0, y0, x1 - x0 + 1, y1 - y0 + 1
    else:
        x, y, w, h = m.get('x', 0), m.get('y', 0), m.get('width', 1), m.get('height', 1)
    out.append(f'    [{mid}] = {{ {x}, {y}, {w}, {h}, COMPOUND_STRING("{names.get(mid, "")}") }},')
out.append('};')
open('src/data/region_map/kj_kanto_entries.h', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(done), 'mapsecs', len(box), 'on the Kanto map')
