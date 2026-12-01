# frlg_intro_jp.py : はじめの　せつめいと　オーキドはかせの　はなしを　日本版ファイアレッドの　ぶんに　する
# data/text/new_game_intro_frlg.inc の　ラベルの　じゅんばんは　日本版の　ROM の　ならびと　おなじ。
#   つかいかた: python3 tools_kj/frlg_intro_jp.py [日本版ファイアレッドのROM]
import sys, re, os
sys.path.insert(0, os.path.dirname(__file__))
from jp_textdec import decode
ROM = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fr/frj.gba'
R = open(ROM, 'rb').read()
assert R[0xAC:0xB0] == b'BPRJ'
START = 0x1A9E50   # 「じぶんできめる」から（日本版 1.0）
PATH = 'data/text/new_game_intro_frlg.inc'
src = open(PATH, encoding='utf-8').read()
labels = re.findall(r'^(\w+)::', src, re.M)
FIX = {'[C6]': 'L', '[CC]': 'R', '[BB]': 'A', '{01}': '{PLAYER}', '{06}': '{KANTO_RIVAL}'}
texts = []
p = START
while len(texts) < len(labels):
    t, p = decode(R, p)
    if t: texts.append(t)
out = []
for lab, t in zip(labels, texts):
    for a, b in FIX.items(): t = t.replace(a, b)
    assert '[' not in t, (lab, t)
    parts = re.split(r'(\\n|\\l|\\p)', t + '$')
    lines, cur = [], ''
    for x in parts:
        cur += x
        if x in ('\\n', '\\l', '\\p'): lines.append(cur); cur = ''
    if cur: lines.append(cur)
    out.append(lab + '::\n' + ''.join('\t.string "%s"\n' % l for l in lines))
open(PATH, 'w', encoding='utf-8').write('\n'.join(out))
print(len(labels), 'こ')
