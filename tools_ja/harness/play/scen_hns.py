"""かんたんな シナリオ じっこう（3ちほうばん テスト）。
python3 scen_hns.py in.ss out.png "cmd;cmd;..." [save.ss]
cmd: warp MAP x y | var N V | flag N | clr N | gender 0/1 | walk DIR n | a n (Aを n回、毎回 しゃしん) | wait n | shot | bat (バトルが おわるまで)"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
from PIL import Image
R = os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
MG = open(R + '/include/constants/map_groups.h').read()
def mapno(name):
    m = re.search(r'%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % name, MG); return int(m.group(2)), int(m.group(1))
g = GBA(R + '/pokehns.gba'); g.load_state(sys.argv[1])
shots = []
def shot():
    f = '/tmp/s/_c_%s_%03d.png' % (os.getpid(), len(shots)); g.shot(f); shots.append(f)
inb = lambda: (g.r8(SYM['gMain'] + 0x439) >> 1) & 1
seq = ['UP', 'LEFT', 'A', 'UP', 'LEFT', 'A', 'A', 'B', 'DOWN', 'A', 'A', 'B', 'A']
def idle(n=300):
    k = 0
    while k < n and not (g.r8(SYM['sGlobalScriptContextStatus']) == 2 and g.r8(SYM['sLockFieldControls']) == 0):
        g.press('A', 4, 30); k += 1
        if k % 4 == 0: shot()
    return k
for c in sys.argv[3].split(';'):
    p = c.split()
    if not p: continue
    if p[0] == 'idle': print('idle', idle())
    elif p[0] == 'warp':
        idle()
        grp, num = mapno(p[1]); W = SYM['sWarpDestination']
        g.w8(W, grp); g.w8(W + 1, num); g.w8(W + 2, 0xFF); g.w16(W + 4, int(p[2])); g.w16(W + 6, int(p[3]))
        g.call(SYM['DoWarp'] | 1); g.run(300); shot()
    elif p[0] == 'var': g.call(SYM['VarSet'] | 1, int(p[1], 0), int(p[2], 0)); g.run(2)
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
    elif p[0] == 'pos':
        oid = g.r8(SYM['gPlayerAvatar'] + 5); b = SYM['gObjectEvents'] + oid * 0x24 + 0x10
        print('pos', g.r16(b) - 7, g.r16(b + 2) - 7)
    elif p[0] == 'bat':
        k = 0
        while not inb() and k < 200: g.press('A', 4, 20); k += 1
        k = 0
        while inb() and k < 2000:
            g.press(seq[k % len(seq)], 4, 20)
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
