#!/usr/bin/env python3
"""3ちほうばん: ワカバの みなと を つくる（なんど うごかしても おなじ）。
- ワカバタウンの みなみの もりに 2マスの こみちを ひらく（x=10,11 y=24〜38）
- その みなみに「ワカバの みなと」（NewBarkTown_Port_hns）を つなぐ：もりの こみち → くさはら → うみ（ふねと ふなのり）"""
import json, struct, os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../..'
os.chdir(R)
W, PH = 30, 18
COL = 1 << 10

def u(mt, solid, elev):
    return (mt & 0x3ff) | (COL if solid else 0) | (elev << 12)

# --- ワカバタウン ---
L = json.load(open('data/layouts/layouts.json'))
lay = [l for l in L['layouts'] if l.get('id') == 'LAYOUT_NEW_BARK_TOWN_HNS'][0]
NW, NH = lay['width'], lay['height']
orig = 'data/layouts/NewBarkTown_hns/map.bin'
bak = 'tools_ja/three_regions/NewBarkTown_hns_map.orig.bin'
if not os.path.exists(bak):
    open(bak, 'wb').write(open(orig, 'rb').read())
b = bytearray(open(bak, 'rb').read())
g = lambda x, y: struct.unpack_from('<H', b, (y * NW + x) * 2)[0]
def s(x, y, v): struct.pack_into('<H', b, (y * NW + x) * 2, v)
GE = (g(10, 22) >> 12) & 0xf          # くさ・みちの たかさ
TE = (g(10, 30) >> 12) & 0xf          # きの たかさ
grass = lambda x, y: [[0x000, 0x001], [0x008, 0x009]][y % 2][x % 2]
for y in range(24, NH):
    for x in (10, 11):
        s(x, y, u(grass(x, y), False, GE))
    if y >= 26:                        # きの はし（こみちがわ）
        lt = g(9, y) & 0x3ff; rt = g(12, y) & 0x3ff
        s(9, y, u({0x015: 0x013, 0x01d: 0x01b}.get(lt, lt), True, TE))
        s(12, y, u({0x014: 0x012, 0x01c: 0x01a}.get(rt, rt), True, TE))
open(orig, 'wb').write(bytes(b))

# --- ワカバの みなと（30x18）---
pb = bytearray(W * PH * 2)
def ps(x, y, mt, solid, elev=None):
    struct.pack_into('<H', pb, (y * W + x) * 2, u(mt, solid, TE if elev is None else elev))
def tree(x, y):                        # 014/015 と 01c/01d を こうごに（ワカバの みなみの もりと つづく）
    return [[0x014, 0x015], [0x01c, 0x01d]][(y + 1) % 2][x % 2]
for y in range(PH):
    for x in range(W):
        ps(x, y, tree(x, y), True)
# こみち（y=0〜5）
for y in range(0, 6):
    for x in (10, 11): ps(x, y, grass(x, y), False, GE)
    t9 = tree(9, y); t12 = tree(12, y)
    ps(9, y, {0x015: 0x013, 0x01d: 0x01b}[t9], True)
    ps(12, y, {0x014: 0x012, 0x01c: 0x01a}[t12], True)
# くさはら の うえの きの したの ぎょう（y=5）
for x in range(2, 28):
    if x in (10, 11): continue
    ps(x, 5, 0x024 if x % 2 == 0 else 0x025, True)
ps(9, 5, 0x023, True); ps(12, 5, 0x022, True)
# くさはら（y=6〜8）と うみ（y=9〜）
for y in range(6, PH):
    for x in range(2, 28):
        if y <= 8: ps(x, y, grass(x, y), False, GE)
        elif y == 9: ps(x, y, 0x122 if x == 2 else 0x124 if x == 27 else 0x123, False, 1)
        else: ps(x, y, 0x12a if x == 2 else 0x12c if x == 27 else 0x12b, False, 1)
# かんばん
ps(8, 7, 0x003, True, GE)
# よこの もりの はし
for y in range(5, PH):
    ps(1, y, 0x023 if y == 5 else {0x015: 0x013, 0x01d: 0x01b}[tree(1, y)], True)
    ps(28, y, 0x022 if y == 5 else {0x014: 0x012, 0x01c: 0x01a}[tree(28, y)], True)
os.makedirs('data/layouts/NewBarkTown_Port_hns', exist_ok=True)
open('data/layouts/NewBarkTown_Port_hns/map.bin', 'wb').write(bytes(pb))
bd = bytearray(8)
for i in range(4): struct.pack_into('<H', bd, i * 2, u(0x12b, False, 1))
open('data/layouts/NewBarkTown_Port_hns/border.bin', 'wb').write(bytes(bd))

ids = [l.get('id') for l in L['layouts']]
if 'LAYOUT_NEW_BARK_TOWN_PORT_HNS' not in ids:
    i = ids.index('LAYOUT_NEW_BARK_TOWN_HNS')
    L['layouts'].append({
        'id': 'LAYOUT_NEW_BARK_TOWN_PORT_HNS', 'name': 'NewBarkTown_Port_hns_Layout', 'width': W, 'height': PH,
        'primary_tileset': lay['primary_tileset'], 'secondary_tileset': lay['secondary_tileset'],
        'border_filepath': 'data/layouts/NewBarkTown_Port_hns/border.bin',
        'blockdata_filepath': 'data/layouts/NewBarkTown_Port_hns/map.bin',
        'game_version': 'hns', 'layout_version': 'hns'})
    json.dump(L, open('data/layouts/layouts.json', 'w'), indent=2, ensure_ascii=False); open('data/layouts/layouts.json', 'a').write('\n')
print('ok', GE, TE)
