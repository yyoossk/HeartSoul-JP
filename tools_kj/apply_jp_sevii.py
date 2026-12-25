# ナナシマの　会話を　日本版ファイアレッドの　会話に　する（v1.2.0〜。何度動かしても同じ）
#  ・jp_strict.json（walk で　番地を　たしかめた　ものだけ）を　つかう。jp_align・jp_final は　まちがいが　まじるので　つかわない
#  ・とれなかった　ものは　tools_kj/jp/sevii_manual.py の　てがきの　日本語
import re, json, sys, os, glob
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'jp'))
from apply_jp import conv, to_lines
from sevii_manual import T
import kanto_maps as K
D = {k: v['jp'] for k, v in json.load(open('/home/claude/fr/jp_strict.json')).items()}
OLD = set(open('data/maps/kj_frlg_maps.txt').read().split()[:253])
eng = re.compile(r'[A-Za-z]{3,}')
done = 0; left = []
for f in [f'data/maps/{m}/scripts.inc' for m in K.kanto_maps() if m not in OLD] + ['data/scripts/kj_sevii_trainers.inc']:
    t = open(f).read()
    def rep(mm):
        global done
        lb = mm.group(1); body = mm.group(2)
        if not eng.search(re.sub(r'\{[^}]*\}', '', ''.join(re.findall(r'\.string\s+"(.*)"', body)))): return mm.group(0)
        key = lb[:-3] if lb.endswith('_Kj') else lb
        if key in T: jp = T[key]
        elif key in D: jp = conv(D[key])
        else: left.append((f, lb)); return mm.group(0)
        # 日本版で　{STR_VAR_1} に　名前を　いれて　いた　ところは　{PLAYER}
        if '{STR_VAR_1}' in jp and '{STR_VAR_1}' not in body and '{PLAYER}' in body: jp = jp.replace('{STR_VAR_1}', '{PLAYER}')
        done += 1
        return f'{lb}::\n' + to_lines(jp)
    t2 = re.sub(r'(?m)^(\w+)::\n((?:[ \t]*\.string[^\n]*\n)+)', rep, t)
    if t2 != t: open(f, 'w').write(t2)
print('done', done, 'left', len(left))
for f, lb in left: print(f, lb)
