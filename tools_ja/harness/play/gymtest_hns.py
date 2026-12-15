"""ジムリーダーなどと たたかって 画面を とる（3ちほうばん）。
python3 gymtest_hns.py super.ss MAP x y dir out.png [flag]
(x,y) に とんで dir を むいて A。バトルは いちばん うえの わざで たたかう。かいわは 1まいずつ とる。"""
import sys, os, re, struct
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
from PIL import Image
R = os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
MG = open(R + '/include/constants/map_groups.h').read()
def mapno(name):
    m = re.search(r'%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % name, MG); return int(m.group(2)), int(m.group(1))
ss, mapn, x, y, d, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
g = GBA(R + '/pokehns.gba'); g.load_state(ss)
grp, num = mapno(mapn)
for a in sys.argv[7:]:
    k, v = a.split('=')
    if k == 'var': vn, vv = v.split(':'); g.call(SYM['VarSet'] | 1, int(vn, 0), int(vv, 0)); g.run(2)
    if k == 'flag': g.call(SYM['FlagSet'] | 1, int(v, 0)); g.run(2)
W = SYM['sWarpDestination']
g.w8(W, grp); g.w8(W + 1, num); g.w8(W + 2, 0xFF); g.w16(W + 4, x); g.w16(W + 6, y)
g.call(SYM['DoWarp'] | 1); g.run(300)
shots = []
def shot():
    f = '/tmp/s/_g_%s_%03d.png' % (os.getpid(), len(shots)); g.shot(f); shots.append(f)
shot()
inb = lambda: (g.r8(SYM['gMain'] + 0x439) >> 1) & 1
g.hold(d.upper()); g.run(4); g.hold('none'); g.run(10)
# かいわ → バトル → かいわ
seq = ['UP', 'LEFT', 'A', 'UP', 'LEFT', 'A', 'A', 'B', 'DOWN', 'A', 'A', 'B', 'A']
k = 0; battled = False; quiet = 0
g.press('A', 4, 30)
while k < 1400:
    if inb():
        battled = True
        g.press(seq[k % len(seq)], 4, 20)
        if k % 45 == 0: shot()
    else:
        g.press('A', 4, 40); shot() if k % 2 == 0 else None
        quiet += 1
        if battled and quiet > 40: break
        if not battled and quiet > 60: break
    k += 1
print('battled', battled, 'badges', [int(g.call(SYM['FlagGet']|1, 0x3F00+i).split()[0],16) for i in range(8)])
cols = 6; rows = (len(shots) + cols - 1) // cols
im = Image.new('RGB', (240 * cols, 160 * rows))
for i, f in enumerate(shots): im.paste(Image.open(f), (240 * (i % cols), 160 * (i // cols)))
im.save(out)
for f in shots: os.remove(f)
g.close()
