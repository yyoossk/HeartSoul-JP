"""3ちほうばん: マップを ひとつずつ ワープして しゃしんを とる（びょうがの しらべ）。
python3 sweep_hns.py super.ss maplist.txt outdir"""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
R = os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
MG = open(R + '/include/constants/map_groups.h').read()
ss, lst, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
g = GBA(R + '/pokehns.gba')
for line in open(lst):
    d = line.strip()
    if not d: continue
    j = json.load(open(R + '/data/maps/%s/map.json' % d))
    m = re.search(r'%s\s*=\s*\((\d+) \| \((\d+) << 8\)\)' % j['id'], MG)
    if not m: print('nomap', d); continue
    num, grp = int(m.group(1)), int(m.group(2))
    ws = j.get('warp_events') or []
    if ws: x, y = ws[0]['x'], ws[0]['y']
    else: x, y = 5, 5
    g.load_state(ss)
    W = SYM['sWarpDestination']
    g.w8(W, grp); g.w8(W + 1, num); g.w8(W + 2, 0xFF); g.w16(W + 4, x); g.w16(W + 6, y)
    g.call(SYM['DoWarp'] | 1); g.run(150)
    g.shot('%s/%s_a.png' % (out, d))
    g.run(200)
    g.shot('%s/%s_b.png' % (out, d))
    cb = g.r32(SYM['gMain'] + 4) & ~1
    print(d, hex(cb), flush=True)
g.close()
