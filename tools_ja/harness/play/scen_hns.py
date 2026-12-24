"""かんたんな シナリオ じっこう（3ちほうばん テスト）。
python3 scen_hns.py in.ss out.png "cmd;cmd;..." [save.ss]
cmd: warp MAP x y | var N V | flag N | clr N | gender 0/1 | walk DIR n | a n (Aを n回、毎回 しゃしん) | wait n | shot | bat (バトルが おわるまで)"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
from PIL import Image
R = os.environ.get('HNS_ROM_DIR') or os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
MG = open(R + '/include/constants/map_groups.h').read()
def mapno(name):
    m = re.search(r'%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % name, MG); return int(m.group(2)), int(m.group(1))
g = GBA(R + '/pokehns.gba'); g.load_state(sys.argv[1])
shots = []
def shot():
    f = '/tmp/s/_c_%s_%03d.png' % (os.getpid(), len(shots)); g.shot(f); shots.append(f)
inb = lambda: (g.r8(SYM['gMain'] + 0x439) >> 1) & 1
seq = ['B','B','UP','LEFT','A','UP','LEFT','A','A','A','A', 'B','B','UP','LEFT','A','UP','RIGHT','A','A','A','A', 'B','B','UP','LEFT','A','DOWN','LEFT','A','A','A','A', 'B','B','UP','LEFT','A','DOWN','RIGHT','A','A','A','A']
def idle(n=300):
    k = 0
    while k < n and not (g.r8(SYM['sGlobalScriptContextStatus']) == 2 and g.r8(SYM['sLockFieldControls']) == 0):
        g.press('A', 4, 30); k += 1
        if k % 4 == 0: shot()
    return k

from collections import deque
def ppos():
    oid = g.r8(SYM['gPlayerAvatar'] + 5); b = SYM['gObjectEvents'] + oid * 0x24 + 0x10
    return g.r16(b) - 7, g.r16(b + 2) - 7
def curmap():
    sb = g.r32(SYM['gSaveBlock1Ptr']); return g.r8(sb + 8), g.r8(sb + 9)
def busy():
    return not (g.r8(SYM['sGlobalScriptContextStatus']) == 2 and g.r8(SYM['sLockFieldControls']) == 0)
def bfs(tx, ty, noobj=False):
    B = SYM['gBackupMapLayout']; W = g.r32(B); H = g.r32(B + 4); mp = g.r32(B + 8)
    raw = g.read(mp, W * H * 2)
    occ = set()
    for i in range(16):
        ob = SYM['gObjectEvents'] + i * 0x24
        if g.r8(ob) & 1 and i != g.r8(SYM['gPlayerAvatar'] + 5) and not noobj and g.r8(ob + 8) != 0xFE:
            occ.add((g.r16(ob + 0x10), g.r16(ob + 0x12)))
    ev = g.r32(SYM['gMapHeader'] + 4); nw = g.r8(ev + 1); wp = g.r32(ev + 8)
    for i in range(nw):
        occ.add((g.r16(wp + 8 * i) + 7, g.r16(wp + 8 * i + 2) + 7))
    lay = g.r32(SYM['gMapHeader']); ts1 = g.r32(lay + 16); ts2 = g.r32(lay + 20)
    a1 = g.read(g.r32(ts1 + 16), 1024); a2 = g.read(g.r32(ts2 + 16), 1024) if ts2 else b''
    def beh(x, y):
        v = raw[(y * W + x) * 2] | raw[(y * W + x) * 2 + 1] << 8; m = v & 0x3FF
        if m < 512: return a1[m * 2]
        m -= 512
        return a2[m * 2] if m * 2 < len(a2) else 0
    JUMP = {0x38: 'RIGHT', 0x39: 'LEFT', 0x3a: 'UP', 0x3b: 'DOWN'}
    def ok(x, y):
        if not (7 <= x < W - 8 and 7 <= y < H - 7): return False
        v = raw[(y * W + x) * 2] | raw[(y * W + x) * 2 + 1] << 8
        return (v & 0x0C00) == 0 and (x, y) not in occ
    def el(x, y): return (raw[(y * W + x) * 2 + 1] >> 4) & 0xF
    pob = SYM['gObjectEvents'] + g.r8(SYM['gPlayerAvatar'] + 5) * 0x24
    e0 = g.r8(pob + 0x0B) & 0xF
    def eok(e, x, y):
        t = el(x, y); return e == 0 or t == 0 or t == 15 or t == e
    def ne(e, x, y):
        t = el(x, y); return e if t == 15 else t
    sx, sy = ppos(); sx += 7; sy += 7; tx += 7; ty += 7
    st = (sx, sy, e0)
    prev = {st: None}; q = deque([st]); hit = None
    D = {'UP': (0, -1), 'DOWN': (0, 1), 'LEFT': (-1, 0), 'RIGHT': (1, 0)}
    while q:
        c = q.popleft()
        if (c[0], c[1]) == (tx, ty): hit = c; break
        for d, (dx, dy) in D.items():
            n = (c[0] + dx, c[1] + dy)
            if not (0 <= n[0] < W and 0 <= n[1] < H): continue
            b = beh(*n)
            if b in JUMP:
                if JUMP[b] != d: continue
                n2 = (n[0] + dx, n[1] + dy)
                if ok(*n2):
                    s2 = (n2[0], n2[1], ne(c[2], *n2))
                    if s2 not in prev: prev[s2] = (c, d); q.append(s2)
                continue
            if (ok(*n) and eok(c[2], *n)) or n == (tx, ty):
                s2 = (n[0], n[1], ne(c[2], *n))
                if s2 not in prev: prev[s2] = (c, d); q.append(s2)
    if hit is None: return None
    path = []; c = hit
    while prev[c]: c, d = prev[c][0], prev[c][1]; path.append(d)
    return path[::-1]
def keep_alive():
    # たたかいの とちゅうは じぶんの ポケモンの HP と PP を へらさない（gBattleMons だけ かきかえる。てもちの データは さわらない）
    B = SYM['gBattleMons']
    for b in (0, 2):
        m = B + b * 0x88
        if g.r16(m) == 0: continue
        mx = g.r16(m + 0x2e)
        if mx: g.w16(m + 0x2a, mx)
        for j in range(4):
            if g.r8(m + 0x25 + j) < 5: g.w8(m + 0x25 + j, 10)

def handle_event():
    for w in range(8):
        g.run(30)
        if inb() or not busy(): break
        g.press('A', 4, 20)
    if not inb():
        for w in range(80):
            if not busy(): break
            g.press('A', 4, 30)
            if w % 3 == 0: shot()
            if inb(): break
    if inb():
        k = 0
        while inb() and k < 1500:
            keep_alive(); g.press(seq[k % len(seq)], 4, 20); k += 1
            if k % 120 == 0: shot()
        g.run(120)
        for w in range(60):
            if not busy(): break
            if w % 2 == 0: shot()
            g.press('A', 4, 30)

def goto_b(x, y):
    r = 'giveup'
    g.call(SYM['VarSet'] | 1, 0x4021, 250); g.run(1)
    if not busy(): g.call(SYM['HealPlayerParty'] | 1); g.run(1)
    for tr in range(12):
        r = goto(x, y); g.run(20)
        if r == 'event':
            handle_event()
            continue
        break
    return r
def edge_target(d):
    B = SYM['gBackupMapLayout']; W = g.r32(B) - 15; H = g.r32(B + 4) - 14
    raw = g.read(g.r32(B + 8), (W + 15) * (H + 14) * 2)
    def ok(x, y):
        X, Y = x + 7, y + 7; v = raw[(Y * (W + 15) + X) * 2] | raw[(Y * (W + 15) + X) * 2 + 1] << 8
        return (v & 0x0C00) == 0
    sx, sy = ppos(); best = None
    cand = [(x, 0) for x in range(W)] if d == 'UP' else [(x, H - 1) for x in range(W)] if d == 'DOWN' else [(0, y) for y in range(H)] if d == 'LEFT' else [(W - 1, y) for y in range(H)]
    for (x, y) in sorted(cand, key=lambda c: abs(c[0] - sx) + abs(c[1] - sy)):
        if ok(x, y) and bfs(x, y) is not None: return x, y
    return None
def goto(tx, ty):
    m0 = curmap()
    for it in range(40):
        if ppos() == (tx, ty): return 'ok'
        if busy(): return 'event'
        if curmap() != m0: return 'mapchange'
        pth = bfs(tx, ty)
        if pth is None: pth = bfs(tx, ty, True)
        if pth is None: return 'nopath'
        if not pth: return 'ok'
        for d in pth[:8]:
            before = ppos()
            g.hold(d); g.run(16); g.hold('none'); g.run(2)
            if busy() or curmap() != m0: break
            if ppos() == before:
                g.hold(d); g.run(16); g.hold('none'); g.run(4)
    return 'giveup'
for c in sys.argv[3].split(';'):
    p = c.split()
    if not p: continue
    if p[0] == 'idle': print('idle', idle())
    elif p[0] == 'ev': handle_event(); shot(); print('ev', ppos(), curmap())
    elif p[0] == 'warp':
        idle()
        grp, num = mapno(p[1]); W = SYM['sWarpDestination']
        g.w8(W, grp); g.w8(W + 1, num); g.w8(W + 2, 0xFF); g.w16(W + 4, int(p[2])); g.w16(W + 6, int(p[3]))
        g.call(SYM['DoWarp'] | 1); g.run(300); shot()
    elif p[0] == 'var': g.call(SYM['VarSet'] | 1, int(p[1], 0), int(p[2], 0)); g.run(2)
    elif p[0] == 'cb2': g.call(SYM['SetMainCallback2'] | 1, SYM[p[1]] | 1); g.run(int(p[2]) if len(p) > 2 else 120); shot()
    elif p[0] == 'seen':   # ずかんの みた を まとめて つける（dexSeen の場所を 1回の よびだしで さがす）
        sb1 = g.r32(SYM['gSaveBlock1Ptr'])
        before = bytes(g.read(sb1, 0x4000))
        g.call(SYM['GetSetPokedexFlag'] | 1, 9, 2); g.run(2)
        after = bytes(g.read(sb1, 0x4000)); off = [k for k in range(0x4000) if after[k] != before[k]][0] - 1
        for k in range((int(p[1]) + 7) // 8): g.w8(sb1 + off + k, 0xFF)
        print('seen at', hex(off))
    elif p[0] == 'py': exec(c.strip()[3:])   # かくにん用：python を そのまま うごかす（; は つかえない）
    elif p[0] == 'flag': g.call(SYM['FlagSet'] | 1, int(p[1], 0)); g.run(2)
    elif p[0] == 'clr': g.call(SYM['FlagClear'] | 1, int(p[1], 0)); g.run(2)
    elif p[0] == 'gender': g.w8(g.r32(SYM['gSaveBlock2Ptr']) + 8, int(p[1])); g.run(2)
    elif p[0] == 'walk':
        for i in range(int(p[2])):
            g.hold(p[1].upper()); g.run(16); g.hold('none'); g.run(2)
        g.run(30); shot()
    elif p[0] == 'a':
        for i in range(int(p[1])): g.press('A', 4, 40); shot()
    elif p[0] == 'b':
        for i in range(int(p[1])): g.press('B', 4, 40); shot()
    elif p[0] == 'key':
        for i in range(int(p[2]) if len(p) > 2 else 1): g.press(p[1].upper(), 4, 20)
        shot()
    elif p[0] == 'wait': g.run(int(p[1])); shot()
    elif p[0] == 'shot': shot()
    elif p[0] == 'save': g.shot(p[1])   # いまの 画面を そのファイル名で のこす
    elif p[0] == 'heal': g.call(SYM['HealPlayerParty'] | 1); g.run(2)
    elif p[0] == 'talkall':
        m0 = curmap(); home = ppos(); objs = []
        for i in range(16):
            ob = SYM['gObjectEvents'] + i * 0x24
            if g.r8(ob) & 1 and i != g.r8(SYM['gPlayerAvatar'] + 5) and not (g.r8(ob + 1) & 0x20):
                objs.append((g.r16(ob + 0x10) - 7, g.r16(ob + 0x12) - 7))
        for (ox, oy) in objs:
            if curmap() != m0: break
            done = False
            for (dx, dy, f) in ((0, 1, 'UP'), (0, -1, 'DOWN'), (1, 0, 'LEFT'), (-1, 0, 'RIGHT')):
                if bfs(ox + dx, oy + dy) is None: continue
                r = goto_b(ox + dx, oy + dy)
                if r != 'ok' or curmap() != m0: break
                g.press(f, 4, 10); g.press('A', 4, 40)
                for w in range(25):
                    shot()
                    if not busy(): break
                    g.press('A', 4, 40)
                print('talk', ox, oy, 'ok'); done = True; break
            if not done: print('talk', ox, oy, 'skip')
    elif p[0] == 'menu':
        mf = lambda: g.call(SYM['FuncIsActiveTask'] | 1, SYM['Task_HandleMultichoiceInput'] | 1).split()[0] != '0'
        for k in range(40):
            if mf(): break
            g.press('A', 4, 30); shot()
        g.run(20)
        for k in range(int(p[1])): g.press('DOWN', 4, 12)
        shot(); g.press('A', 4, 40); shot(); print('menu', mf())
    elif p[0] == 'talk':
        g.call(SYM['HealPlayerParty'] | 1); g.run(1)
        g.press(p[1], 4, 10); g.press('A', 4, 30); handle_event(); shot(); print('talk', p[1], ppos(), curmap())
    elif p[0] == 'goto':
        r = goto_b(int(p[1]), int(p[2]))
        shot(); print('goto', p[1], p[2], r, ppos(), curmap())
    elif p[0] == 'edge':
        t = edge_target(p[1].upper()); print('edge target', t)
        k0 = 0
        while busy() and k0 < 300: g.run(4); k0 += 1
        r = None
        if t: r = goto_b(*t); print('goto', t, r)
        m0 = curmap(); k = 0
        while r == 'ok' and curmap() == m0 and k < 6 and not busy():
            g.hold(p[1].upper()); g.run(16); g.hold('none'); g.run(2); k += 1
        g.run(60); shot(); print('edge', p[1], ppos(), curmap())
    elif p[0] == 'exit':
        m0 = curmap(); k = 0
        while curmap() == m0 and k < 40 and not busy():
            g.hold(p[1].upper()); g.run(16); g.hold('none'); g.run(2); k += 1
        g.run(60); k0 = 0
        while busy() and k0 < 300: g.run(4); k0 += 1
        shot(); print('exit', p[1], ppos(), curmap())
    elif p[0] == 'pos':
        oid = g.r8(SYM['gPlayerAvatar'] + 5); b = SYM['gObjectEvents'] + oid * 0x24 + 0x10
        print('pos', g.r16(b) - 7, g.r16(b + 2) - 7)
    elif p[0] == 'bat':
        k = 0
        while not inb() and k < 200: g.press('A', 4, 20); k += 1
        k = 0
        while inb() and k < 2000:
            keep_alive(); g.press(seq[k % len(seq)], 4, 20)
            if k % (int(p[1]) if len(p) > 1 else 60) == 0: shot()
            k += 1
        g.run(60); shot()
if len(sys.argv) > 4: g.save_state(sys.argv[4])
cols = 6; rows = max(1, (len(shots) + cols - 1) // cols)
im = Image.new('RGB', (240 * cols, 160 * rows))
for i, f in enumerate(shots): im.paste(Image.open(f), (240 * (i % cols), 160 * (i // cols)))
im.save(sys.argv[2])
for f in shots: os.remove(f)
g.close()
