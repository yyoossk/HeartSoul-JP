# kanto_regionmap.py : 1しゅうめの　カントーで　つかう　ファイアレッドの　カントーの　ちずの　ばしょ（x,y,はば,たかさ）を　つくる
#  src/data/region_map/region_map_layout_kanto.h の　マスから　けいさんし、なまえは region_map_sections.json から
import re, json
L = open('src/data/region_map/region_map_layout_kanto.h').read()
rows = re.findall(r'\{([^{}]*MAPSEC[^{}]*)\}', L)
box = {}
for y, r in enumerate(rows):
    for x, m in enumerate(c.strip() for c in r.split(',') if c.strip()):
        if m == 'MAPSEC_NONE': continue
        b = box.setdefault(m, [x, y, x, y]); b[0] = min(b[0], x); b[1] = min(b[1], y); b[2] = max(b[2], x); b[3] = max(b[3], y)
j = json.load(open('src/data/region_map/region_map_sections.json'))
names = {m['id']: m['name'] for m in j['map_sections'] + j.get('hns_map_sections', []) if 'name' in m}
out = ['// tools_kj/kanto_regionmap.py で　つくった　ファイル', 'static const struct RegionMapLocation sKjKantoEntries[MAPSEC_COUNT] = {']
for m, (x0, y0, x1, y1) in box.items():
    out.append(f'    [{m}] = {{ {x0}, {y0}, {x1 - x0 + 1}, {y1 - y0 + 1}, COMPOUND_STRING("{names.get(m, "")}") }},')
out.append('};')
open('src/data/region_map/kj_kanto_entries.h', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(box), 'mapsecs')
