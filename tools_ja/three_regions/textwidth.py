#!/usr/bin/env python3
"""文章の 1ぎょうの はばを ゲームの GetStringWidth で はかって、メッセージわくから はみだす ものを さがす。
textwidth.py state.ss out.json [ファイル...]   （ファイルを わたさないと ホウエン・ナナシマ・3ちほうばんの ぜんぶ）"""
import sys, os, re, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); R = HERE + '/../../'
sys.path.insert(0, R + 'tools_ja/harness')
from gba import GBA
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %spokehns.elf' % R) if len(l.split()) >= 3}
CM = {}; TOK = {}
for line in open(R + 'charmap.txt', encoding='utf-8'):
    line = line.split('@')[0].strip()
    m = re.match(r"^'(.+)'\s*=\s*([0-9A-Fa-f ]+)$", line)
    if m: CM[m.group(1)] = bytes(int(x, 16) for x in m.group(2).split()); continue
    m = re.match(r'^(\w+)\s*=\s*([0-9A-Fa-f ]+)$', line)
    if m: TOK[m.group(1)] = bytes(int(x, 16) for x in m.group(2).split())
def enc(s):
    out = b''; i = 0
    while i < len(s):
        if s[i] == '\\':
            out += {'n': b'\xfe', 'l': b'\xfa', 'p': b'\xfb'}.get(s[i + 1], b''); i += 2; continue
        if s[i] == '{':
            j = s.index('}', i); t = s[i + 1:j]
            out += TOK.get(t, b''); i = j + 1; continue
        if s[i] == '$': break
        out += CM.get(s[i], b'\x00'); i += 1
    return out
def parse(path):
    d = {}; cur = None
    for line in open(path, encoding='utf-8'):
        m = re.match(r'^(\w+)::?\s*$', line)
        if m: cur = m.group(1); continue
        m = re.match(r'\s*\.string "(.*)"', line)
        if m and cur: d[cur] = d.get(cur, '') + m.group(1)
        elif line.strip() and not line.startswith('\t.string'): cur = None
    return d
files = sys.argv[3:]
if not files:
    extra = set(l.strip() for l in open(R + 'data/maps/hns_extra.txt') if l.strip())
    for dd in sorted(os.listdir(R + 'data/maps')):
        f = R + 'data/maps/%s/scripts.inc' % dd
        if not os.path.exists(f) or dd.startswith('BattleFrontier'): continue
        if dd.endswith('_Frlg') and dd not in extra: continue
        files.append(f)
    files += [R + 'data/scripts/sevii_common.inc', R + 'data/scripts/ferry_3regions.inc', R + 'data/scripts/strongest_champion.inc']
g = GBA(R + 'pokehns.gba'); g.load_state(sys.argv[1])
BUF = SYM['gStringVar4']
res = []
for f in files:
    for lab, t in parse(f).items():
        if not re.search(r'[ぁ-んァ-ン]', t): continue
        b = enc(t)
        lines = re.split(rb'[\xfe\xfa\xfb]', b)
        for ln in lines:
            if not ln: continue
            for k, c in enumerate(ln + b'\xff'): g.w8(BUF + k, c)
            w = int(str(g.call(SYM['GetStringWidth'] | 1, 1, BUF, 0)).split()[0], 16)
            res.append((os.path.relpath(f, R), lab, w, len(ln)))
g.close()
json.dump(res, open(sys.argv[2], 'w'), ensure_ascii=False)
print(len(res))
