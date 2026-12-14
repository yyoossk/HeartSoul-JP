"""ちほうを つなぐ どうくつ を あるいて ためす。
python3 test_links.py start.ss  -> /tmp/s/link_<name>.png（とちゅうの 画面）
ホウエンがわ の いりぐち の まえ に とんで、そこから あるいて むこうの みちへ。かえりも あるく。"""
import sys, os, re, struct, collections, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
from PIL import Image
ROOT = os.path.abspath(HERE + '/../../..')
ROM = ROOT + '/pokehns.gba'
SYM = {}
for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % ROOT):
    p = l.split()
    if len(p) == 3: SYM[p[2]] = int(p[0], 16)
MG = open(ROOT + '/include/constants/map_groups.h').read()
def mapno(name):
    m = re.search(r'%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % name, MG); return int(m.group(2)), int(m.group(1))

class T:
    def __init__(s, ss):
        s.g = GBA(ROM); s.g.load_state(ss); s.shots = []
    def loc(s):
        return s.g.r16(SYM['gMapHeader'] + 0x12)
    def pos(s):
        oid = s.g.r8(SYM['gPlayerAvatar'] + 5)
        return struct.unpack('<hh', s.g.read(SYM['gObjectEvents'] + oid * 0x24 + 0x10, 4))
    def grid(s):
        w, h, p = struct.unpack('<iiI', s.g.read(SYM['gBackupMapLayout'], 12))
        m = s.g.read(p, w * h * 2); return w, h, [struct.unpack_from('<H', m, i * 2)[0] for i in range(w * h)]
    def warp(s, mapname, wid):
        grp, num = mapno(mapname)
        s.g.call(SYM['SetWarpDestinationToMapWarp'] | 1, grp, num, wid); s.g.call(SYM['DoWarp'] | 1); s.g.run(400)
    def step(s, d, n=16):
        s.g.hold(d); s.g.run(n); s.g.hold('none'); s.g.run(8)
    def shot(s, tag):
        f = '/tmp/s/_%s_%02d.png' % (tag, len(s.shots)); s.g.shot(f); s.shots.append(f)
    def goto(s, tx, ty, final, tag, maxsteps=300):
        """(tx,ty) は マップの ざひょう。そこへ いって final の むきへ 1ぽ。マップが かわったら おわり"""
        L0 = s.loc(); bad = set()
        for _ in range(maxsteps):
            if s.loc() != L0: s.g.run(70); s.shot(tag + 'pop'); s.g.run(130); return True
            w, h, gr = s.grid(); x, y = s.pos(); X, Y = tx + 7, ty + 7
            if (x, y) == (X, Y):
                s.step(final, 24); s.g.run(120)
                if s.loc() != L0: s.g.run(70); s.shot(tag + 'pop'); s.g.run(130); return True
                s.shot(tag + 'stuck'); return False
            prev = {(x, y): None}; q = collections.deque([(x, y)])
            while q:
                c = q.popleft()
                if c == (X, Y): break
                for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                    n = (c[0] + dx, c[1] + dy)
                    if n in prev or not (0 <= n[0] < w and 0 <= n[1] < h) or (c, n) in bad: continue
                    v = gr[n[1] * w + n[0]]
                    if (v >> 10) & 3 and n != (X, Y): continue
                    prev[n] = c; q.append(n)
            if (X, Y) not in prev: s.shot(tag + 'nopath'); print('no path', (x, y), (X, Y)); return False
            c = (X, Y)
            while prev[c] != (x, y): c = prev[c]
            d = {(0, -1): 'up', (0, 1): 'down', (-1, 0): 'left', (1, 0): 'right'}[(c[0] - x, c[1] - y)]
            s.step(d)
            if s.pos() == (x, y) and s.loc() == L0:
                s.step(d); s.g.run(30)
                if s.pos() == (x, y) and s.loc() == L0:
                    for _ in range(6): s.g.press('b', 4, 10)
                    if s.pos() == (x, y): bad.add(((x, y), c))
        return False

LH = open(ROOT + '/include/constants/layouts.h').read()
def LAYID(n): return int(re.search(r'#define %s (\d+)' % n, LH).group(1))
def MAPN(n):
    return 'MAP_' + re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', n).upper()

LINKS = [  # ホウエンの みち, その ワープ番号, ホウエン へや(出口, おく), むこう へや(はしご, 出口), むこうの みち
    ('Route113', 'Route32_hns'), ('Route119', 'Route27_hns'), ('Route115', 'Route41_hns'), ('Route124', 'CinnabarIsland_hns')]
for hr, jr in LINKS:
    if len(sys.argv) > 2 and hr not in sys.argv[2:]: continue
    t = T(sys.argv[1])
    H = 'RegionLink_%s_Hoenn' % hr; J = 'RegionLink_%s_Other' % hr
    hj = json.load(open(ROOT + '/data/maps/%s/map.json' % H))
    jp = ROOT + '/data/maps/%s/map.json' % J
    jj = json.load(open(jp)) if os.path.exists(jp) else None
    hrj = json.load(open(ROOT + '/data/maps/%s/map.json' % hr)); jrj = json.load(open(ROOT + '/data/maps/%s/map.json' % jr))
    hw = int(hj['warp_events'][0]['dest_warp_id'])
    jw = int((jj or hj)['warp_events'][1]['dest_warp_id'])
    he = hrj['warp_events'][hw]; je = jrj['warp_events'][jw]
    t.warp(hrj['id'], hw); t.shot(hr); print(hr, 'start', t.loc(), t.pos())
    ok = t.goto(he['x'], he['y'], 'up', hr); t.shot(hr); print(' in hoenn room', ok, t.loc(), t.pos())
    w1 = hj['warp_events'][1]; ok = t.goto(w1['x'], w1['y'], 'down' if 'SKY_PILLAR' in hj['layout'] else 'up', hr); t.shot(hr); print(' next', ok, t.loc(), t.pos())
    if jj:
        w2 = jj['warp_events'][1]; ok = t.goto(w2['x'], w2['y'], 'down', hr); t.g.run(100); t.shot(hr); print(' out', ok, t.loc())
    print(' now', t.loc(), 'want', LAYID(jrj['layout']))
    ok = t.goto(je['x'], je['y'], 'up', hr); t.shot(hr); print(' back in', ok, t.loc())
    if jj:
        w0 = jj['warp_events'][0]; ok = t.goto(w0['x'], w0['y'], 'up', hr); t.shot(hr); print(' back in hoenn room', ok, t.loc())
    w0 = hj['warp_events'][0]; ok = t.goto(w0['x'], w0['y'], 'down', hr); t.g.run(100); t.shot(hr); print(' back out', ok, t.loc(), 'want', LAYID(hrj['layout']))
    im = Image.new('RGB', (240 * 4, 160 * ((len(t.shots) + 3) // 4)))
    for i, f in enumerate(t.shots): im.paste(Image.open(f), (240 * (i % 4), 160 * (i // 4)))
    im.save('/tmp/s/link_%s.png' % hr); t.g.close()
