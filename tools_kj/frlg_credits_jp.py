# frlg_credits_jp.py : 日本版ファイアレッドの　エンディングの　スタッフの　ぶんと　だいほんを　とりだす
#   つかいかた: python3 tools_kj/frlg_credits_jp.py [日本版ファイアレッドのROM]
import sys, struct
sys.path.insert(0, 'tools_kj')
from jp_textdec import decode
R = open(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/fr/frj.gba', 'rb').read()
TBL, NTXT, SCR, NSCR, TITLE = 0x3dbe08, 31, 0x3d857c, 51, 0x3e2326
def s(off):
    t = decode(R, off)[0].replace('[BA]', '／').replace('\\n', '\\n')
    return t
out = ['// tools_kj/frlg_credits_jp.py で　つくった　ファイル（日本版ファイアレッドの　エンディング）']
out.append('static const u8 sKjCreditsTitle[] = _("%s");' % s(TITLE))
rows = []
for i in range(NTXT):
    a, b, u = struct.unpack_from('<III', R, TBL + i * 12)
    out.append('static const u8 sKjCreditsHead%02d[] = _("%s");' % (i, s(a - 0x08000000)))
    out.append('static const u8 sKjCreditsBody%02d[] = _("%s");' % (i, s(b - 0x08000000)))
    rows.append('    { sKjCreditsHead%02d, sKjCreditsBody%02d, %s },' % (i, i, 'TRUE' if u & 0xFF else 'FALSE'))
out.append('static const struct CreditsTextHeader sKjCreditsTexts[] = {')
out += rows
out.append('    { gText_EmptyString2, gText_EmptyString2, FALSE }')
out.append('};')
out.append('static const struct CreditsScrcmd sKjCreditsScript[] = {')
for i in range(NSCR):
    c, p, d = struct.unpack_from('<BBH', R, SCR + i * 4)
    out.append('    { %d, %d, %d },' % (c, p, d))
out.append('};')
open('src/data/kj_credits_jp.h', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok')
