#!/usr/bin/env python3
"""ちほうを つなぐ どうくつ（Extended Cut と おなじ ばしょ）を つくる。なんど うごかしても おなじ けっか。
 ホウエンがわ の みち → ホウエンふう の どうくつ → (はしご/おく) → ジョウト・カントーふう の へや → むこうの みち
"""
import json, struct, os, re
R = os.path.dirname(os.path.abspath(__file__)) + '/../..'
os.chdir(R)
LAY = {l['id']: l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}

# (なまえ, ホウエンの みち, (x,y), [(dx,dy,mt)...], ホウエン へや layout, (exit), (おく),
#            むこうの みち, (x,y), [(dx,dy,mt)...], むこう へや layout, mapsec ホウエン, mapsec むこう)
LINKS = [
    ('Route113', 'Route113', (95, 7), [(0, 0, 0xa7)], 'LAYOUT_TERRA_CAVE_ENTRANCE', (8, 18), (14, 1),
     'Route32_hns', (19, 30), [(0, 0, 0xa9)], None, 'MAPSEC_REGION_LINK_113_HOENN', None, 'REGION_JOHTO'),
    ('Route119', 'Route119', (31, 33), [(0, 0, 0xa7)], 'LAYOUT_SKY_PILLAR_ENTRANCE', (6, 16), (14, 4),
     'Route27_hns', (103, 20), [(0, 0, 0xa9)], None, 'MAPSEC_REGION_LINK_119_HOENN', None, 'REGION_JOHTO'),
    ('Route115', 'Route115', (26, 9), [(0, 0, 0x261)], 'LAYOUT_ARTISAN_CAVE_1F', (10, 17), (6, 5),
     'Route41_hns', (47, 74), [(0, 0, 0x368)], 'LAYOUT_DIGLETTS_CAVE_ENTRANCE_NORTH_HNS', 'MAPSEC_REGION_LINK_115_HOENN', 'MAPSEC_REGION_LINK_115_OTHER', 'REGION_JOHTO'),
    ('Route124', 'Route124', (28, 11), [(0, 0, 0xa7)], 'LAYOUT_CAVE_OF_ORIGIN_ENTRANCE', (9, 20), (9, 5),
     'CinnabarIsland_hns', (38, 32), [(0, 0, 0xa9)], None, 'MAPSEC_REGION_LINK_124_HOENN', None, 'REGION_KANTO'),
]
GROUP = 'gMapGroup_RegionLinks_Hns'

def mapid(name):
    return 'MAP_' + re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '_', name).upper()

def setblocks(lid, x, y, edits):
    l = LAY[lid]; p = l['blockdata_filepath']; b = bytearray(open(p, 'rb').read())
    for dx, dy, mt in edits:
        o = ((y + dy) * l['width'] + x + dx) * 2
        v = struct.unpack_from('<H', b, o)[0]
        if dy == 0:  # いりぐち: とおれる・たかさは したの マスと おなじ
            below = struct.unpack_from('<H', b, o + l['width'] * 2)[0]
            v = below & 0xf000
        struct.pack_into('<H', b, o, (v & ~0x3ff) | mt)
    open(p, 'wb').write(b)

def addwarp(mapname, x, y, dest, destid):
    p = 'data/maps/%s/map.json' % mapname; j = json.load(open(p))
    ws = j['warp_events']
    for i, w in enumerate(ws):
        if w['x'] == x and w['y'] == y:
            w.update(dest_map=dest, dest_warp_id=str(destid)); break
    else:
        ws.append({'x': x, 'y': y, 'elevation': 0, 'dest_map': dest, 'dest_warp_id': str(destid)}); i = len(ws) - 1
    json.dump(j, open(p, 'w'), indent=2, ensure_ascii=False); open(p, 'a').write('\n')
    return i

def mkmap(name, layout, music, mapsec, region, warps):
    d = 'data/maps/' + name; os.makedirs(d, exist_ok=True)
    j = {'id': mapid(name), 'name': name, 'layout': layout, 'music': music, 'region_map_section': mapsec,
         'requires_flash': False, 'weather': 'WEATHER_NONE', 'map_type': 'MAP_TYPE_UNDERGROUND',
         'allow_cycling': True, 'allow_escaping': True, 'allow_running': True, 'show_map_name': True,
         'battle_scene': 'MAP_BATTLE_SCENE_NORMAL', 'connections': 0, 'object_events': [],
         'warp_events': [{'x': x, 'y': y, 'elevation': 0, 'dest_map': dm, 'dest_warp_id': str(di)} for x, y, dm, di in warps],
         'coord_events': [], 'bg_events': [], 'game_version': 'hns', 'region': region}
    json.dump(j, open(d + '/map.json', 'w'), indent=2); open(d + '/map.json', 'a').write('\n')
    open(d + '/scripts.inc', 'w').write('%s_MapScripts::\n\t.byte 0\n' % name)

g = json.load(open('data/maps/map_groups.json'))
if GROUP not in g['group_order']:
    g['group_order'].append(GROUP); g[GROUP] = []
inc = []
for (nm, hr, (hx, hy), hed, hlay, hexit, hback, jr, (jx, jy), jed, jlay, hsec, jsec, jreg) in LINKS:
    H = 'RegionLink_%s_Hoenn' % nm; J = 'RegionLink_%s_Other' % nm
    setblocks(json.load(open('data/maps/%s/map.json' % hr))['layout'], hx, hy, hed)
    setblocks(json.load(open('data/maps/%s/map.json' % jr))['layout'], jx, jy, jed)
    hw = addwarp(hr, hx, hy, mapid(H), 0)
    jid = json.load(open('data/maps/%s/map.json' % jr))['id']
    ladder = jlay is not None
    jw = addwarp(jr, jx, jy, mapid(J) if ladder else mapid(H), 1)
    mkmap(H, hlay, 'MUS_CAVE_OF_ORIGIN', hsec, 'REGION_HOENN',
          [(hexit[0], hexit[1], json.load(open('data/maps/%s/map.json' % hr))['id'], hw),
           (hback[0], hback[1], mapid(J) if ladder else jid, 0 if ladder else jw)])
    if ladder:
        mkmap(J, jlay, 'MUS_HG_UNION_CAVE', jsec, jreg, [(4, 3, mapid(H), 1), (3, 5, jid, jw)])
    elif os.path.isdir('data/maps/' + J):
        import shutil; shutil.rmtree('data/maps/' + J)
    for m in ((H, J) if ladder else (H,)):
        if m not in g[GROUP]: g[GROUP].append(m)
        inc.append('\t.include "data/maps/%s/scripts.inc"\n' % m)
    if not ladder and J in g[GROUP]: g[GROUP].remove(J)
json.dump(g, open('data/maps/map_groups.json', 'w'), indent=2); open('data/maps/map_groups.json', 'a').write('\n')
s = open('data/event_scripts.s').read()
anchor = '\t.include "data/scripts/sevii_common.inc"\n'
s = re.sub(r'\t\.include "data/maps/RegionLink_[^"]*"\n', '', s)
s = s.replace(anchor, anchor + ''.join(inc)); open('data/event_scripts.s', 'w').write(s)
print('ok')
