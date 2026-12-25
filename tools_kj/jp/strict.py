# walk で たしかめた 番地 と、その あいだ（りょうはしが たしかで、つづきが ぴったり あう もの）だけ
import json, re, glob
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
PF = '/home/claude/pokefirered'
W = {k: int(v, 16) for k, v in json.load(open('/home/claude/fr/jp_walk.json')).items()}
out = dict(W); added = 0
def nxt(a): return decode(a)[1]
for f in glob.glob(PF + '/data/maps/*/text.inc') + glob.glob(PF + '/data/text/*.inc'):
    labs = re.findall(r'(?m)^(\w+)::\n\s*\.string', open(f).read())
    idx = [i for i, l in enumerate(labs) if l in W]
    for x, y in zip(idx, idx[1:]):
        if y - x <= 1: continue
        a = W[labs[x]]; addrs = []
        for k in range(y - x):
            a = nxt(a); addrs.append(a)
        if addrs[-1] == W[labs[y]] and all(decode(b)[2] == 0 for b in addrs[:-1]):
            for k, b in enumerate(addrs[:-1]): out[labs[x + 1 + k]] = b; added += 1
res = {k: {'addr': hex(v), 'jp': decode(v)[0]} for k, v in out.items()}
json.dump(res, open('/home/claude/fr/jp_strict.json', 'w'), ensure_ascii=False, indent=0)
print('walk', len(W), 'gap', added, 'total', len(res))
