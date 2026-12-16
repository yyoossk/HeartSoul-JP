"""3ちほうばん: マップの でいりぐち（ワープ）を ぜんぶ あるいて とおって、ただしい ばしょへ でるか しらべる。
python3 warpcheck_hns.py super.ss maplist.txt out.jsonl
ワープ i に とんで（つく ばしょ）、まわりへ 1ぽ でて、もどって ワープを ふむ。
でた マップが dest_map と ちがえば NG。とおれなければ STUCK（しゃしんを /tmp/s/wc/ へ）。"""
import sys, os, re, json, struct
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
R = os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
MG = open(R + '/include/constants/map_groups.h').read()
def mapno(name):
    m = re.search(r'\b%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % name, MG)
    return (int(m.group(2)), int(m.group(1))) if m else None
ss, lst, out = sys.argv[1:4]
import glob
ID2J = {}
for f in glob.glob(R + '/data/maps/*/map.json'):
    try: jj = json.load(open(f)); ID2J[jj['id']] = jj
    except Exception: pass
os.makedirs('/tmp/s/wc', exist_ok=True)
g = GBA(R + '/pokehns.gba')
fo = open(out, 'a')
DIRS = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
OPP = {'UP': 'DOWN', 'DOWN': 'UP', 'LEFT': 'RIGHT', 'RIGHT': 'LEFT'}
def loc():
    p = g.r32(SYM['gSaveBlock1Ptr']); return (g.r8(p + 8), g.r8(p + 9))
def pos():
    oid = g.r8(SYM['gPlayerAvatar'] + 5)
    x, y = struct.unpack('<hh', g.read(SYM['gObjectEvents'] + oid * 0x24 + 0x10, 4)); return x - 7, y - 7
def step(d, n=40):
    g.hold(d); g.run(n); g.hold('none'); g.run(6)
def settle():
    # かいわや イベントが うごいていたら B で とじる
    for _ in range(40):
        if g.r8(SYM['sGlobalScriptContextStatus']) == 2 and g.r8(SYM['sLockFieldControls']) == 0: return True
        g.press('B', 4, 20)
    return False
for line in open(lst):
    d = line.strip()
    if not d: continue
    j = json.load(open(R + '/data/maps/%s/map.json' % d))
    me = mapno(j['id'])
    if not me: continue
    for i, w in enumerate(j.get('warp_events') or []):
        dm = w['dest_map']
        res = {'map': d, 'warp': i, 'x': w['x'], 'y': w['y'], 'dest': dm}
        exp = mapno(dm) if dm != 'MAP_DYNAMIC' else None
        if dm == 'MAP_DYNAMIC': res['r'] = 'SKIP'; fo.write(json.dumps(res) + '\n'); continue
        if exp is None: res['r'] = 'NODEST'; fo.write(json.dumps(res) + '\n'); continue
        g.load_state(ss)
        g.call(SYM['SetWarpDestinationToMapWarp'] | 1, me[0], me[1], i); g.run(2)
        g.call(SYM['DoWarp'] | 1); g.run(260)
        settle()
        if loc() != me: res['r'] = 'ARRIVE_ELSEWHERE'; res['at'] = loc(); fo.write(json.dumps(res) + '\n'); fo.flush(); continue
        ok = False; tried = []
        p0 = pos()
        if p0 != (w['x'], w['y']):
            # ドアから でてきた：ワープの ほうへ もどる
            dx, dy = w['x'] - p0[0], w['y'] - p0[1]
            dd = [k for k, v in DIRS.items() if v == (max(-1, min(1, dx)), max(-1, min(1, dy)))]
            for k in dd:
                step(k, 40); g.run(200); tried.append(k)
                if loc() != me: ok = True; break
        else:
            for k in ['DOWN', 'UP', 'LEFT', 'RIGHT']:
                g.load_state(ss)
                g.call(SYM['SetWarpDestinationToMapWarp'] | 1, me[0], me[1], i); g.run(2)
                g.call(SYM['DoWarp'] | 1); g.run(260); settle()
                step(k); g.run(220)
                if loc() != me:
                    # いっぽ でたら すぐ べつの マップ（やじるしの でぐち）
                    ok = True; tried.append('out-' + k); break
                if pos() == (w['x'], w['y']): continue
                step(OPP[k], 40); g.run(200); tried.append(k)
                if loc() != me: ok = True; break
                # やじるしの でぐち：ワープの うえで もう いっぽ
                step(OPP[k], 40); g.run(200)
                if loc() != me: ok = True; break
        res['tried'] = tried
        if not ok:
            res['r'] = 'STUCK'; g.shot('/tmp/s/wc/%s_%d.png' % (d, i))
        else:
            got = loc(); res['got'] = got
            res['r'] = 'OK' if got == exp else 'WRONG'
            if got == exp and dm in ID2J:
                dw = (ID2J[dm].get('warp_events') or [])
                wi = int(w['dest_warp_id']) if str(w['dest_warp_id']).isdigit() else -1
                if 0 <= wi < len(dw):
                    g.run(120); px, py = pos()
                    if abs(px - dw[wi]['x']) + abs(py - dw[wi]['y']) > 1:
                        res['r'] = 'WRONGPOS'; res['pos'] = (px, py); res['want'] = (dw[wi]['x'], dw[wi]['y'])
                        g.shot('/tmp/s/wc/%s_%d_pos.png' % (d, i))
                else:
                    res['r'] = 'BADWARPID'
            if got != exp: g.shot('/tmp/s/wc/%s_%d_wrong.png' % (d, i))
        fo.write(json.dumps(res) + '\n'); fo.flush()
    print(d, flush=True)
g.close()
