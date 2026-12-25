# ナナシマ（1しゅうめの　カントー）を　hns ビルドに　いれる（v1.2.0〜。何度動かしても同じ）
#  ・すでに　ある　わりあて（へんすう・フラグ・トレーナーの　ばんごう）は　かえない（セーブの　なかみが　かわらない　ように）
#  ・フラグ: hns の　フラグの　ばしょに　あきが　ないので、SaveBlock3 の　うしろ（kjSeviiFlags）に　おく
#            ばんごうは 0x2000〜（かくしアイテムの　ばんごうが　とどく　はんい）。tools_kj/kj_sevii_flags.txt の　じゅんばん
#  ・へんすう: これも　あきが　ないので　SaveBlock3 の　うしろ（kjSeviiVars）に　おく（ばんごう 0x4100〜）
#  ・トレーナー: いまの　カントーの　トレーナーの　うしろに　たす
import re, sys, os, glob, json
sys.path.insert(0, os.path.dirname(__file__))
import kanto_maps as K

SEVII_START = 0x2000
OLD = set(open('data/maps/kj_frlg_maps.txt').read().split()[:253])   # v1.1 までの　カントー編の　マップ
SEV = [m for m in K.kanto_maps() if m not in OLD]
COMMON_SEVII = ['data/scripts/kj_sevii_tutors.inc', 'data/scripts/kj_sevii_trainers.inc']   # ナナシマの　わざおしえ
files = [f'data/maps/{m}/scripts.inc' for m in SEV] + COMMON_SEVII
jsons = [f'data/maps/{m}/map.json' for m in SEV]

def rd(f): return open(f).read()

# ---------- フラグ ----------
kanto = rd('tools_kj/kj_flags.txt').split()
KEEP = re.compile(r'FLAG_(TEMP_|BADGE|KJ_|UNUSED|HIDE_MAP_NAME_POPUP|DONT_TRANSITION_MUSIC|PENDING_DAYCARE_EGG\b|RECEIVED_HM_ROCK_SMASH\b|SYS_(?!SEVII_MAP|UNLOCKED_TANOBY|PC_STORAGE_DISABLED))')
# ↑ そだてやの　タマゴは　hns の　そだてや（C の　daycare.c）と　おなじ　フラグ。
#   いわくだきの　フラグも　hns の　フラグ（hns の　いわくだきの　スクリプトが　みる）
# ちずの　フラグ（C の　ちずの　プログラムも　つかう）は　なまえを　かえずに　FLAG_KJ_ へ　つなぐ
ALIAS = re.compile(r'FLAG_(WORLD_MAP_\w+|SYS_SEVII_MAP_\w+|SYS_UNLOCKED_TANOBY_RUINS|SYS_PC_STORAGE_DISABLED|USED_CUT_ON_RUIN_VALLEY_BRAILLE|TUTOR_(?:FRENZY_PLANT|BLAST_BURN|HYDRO_CANNON))$')
rm = rd('src/region_map.c')
KJH = rd('include/constants/flags_kj.h')
found = set()
for f in files + jsons:
    for n in re.findall(r'\bFLAG_\w+', rd(f)):
        if not KEEP.match(n) and n not in kanto: found.add(n)
    # まえに　FLAG_KJ_ に　かえた　もの（カントーの　フラグと　flags_kj.h の　フラグ　いがい）
    for n in re.findall(r'\bFLAG_KJ_(\w+)', rd(f)):
        b = 'FLAG_' + n
        if b not in kanto and not re.search(r'#define FLAG_KJ_' + n + r'\b', KJH): found.add(b)
fr_hdr = rd('include/constants/flags_frlg.h')
for n in re.findall(r'\bFLAG_WORLD_MAP_\w+', rm):
    if re.search(r'(ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN)_ISLAND|MT_EMBER|TANOBY|SEVAULT|ALTERING|DOTTED|ICEFALL|LOST_CAVE|ROCKET_WAREHOUSE|TRAINER_TOWER|BERRY_FOREST|KINDLE|CAPE_BRINK|BOND|RESORT|WATER_LAB|MEADOW|MEMORIAL|OUTCAST|GREEN_PATH|WATER_PATH|RUIN_VALLEY|CANYON|PATTERN', n):
        found.add(n)
found |= {'FLAG_SYS_PC_STORAGE_DISABLED', 'FLAG_SYS_SEVII_MAP_123', 'FLAG_SYS_SEVII_MAP_4567', 'FLAG_SYS_UNLOCKED_TANOBY_RUINS', 'FLAG_TUTOR_FRENZY_PLANT', 'FLAG_TUTOR_BLAST_BURN', 'FLAG_TUTOR_HYDRO_CANNON'}
LIST = 'tools_kj/kj_sevii_flags.txt'
names = rd(LIST).split() if os.path.exists(LIST) else []
names += sorted(found - set(names))
open(LIST, 'w').write('\n'.join(names) + '\n')
h = ['#ifndef GUARD_CONSTANTS_FLAGS_KJ_SEVII_H', '#define GUARD_CONSTANTS_FLAGS_KJ_SEVII_H',
     '// ソウルフレイム: ナナシマの　フラグ（tools_kj/add_sevii.py で作成。手で直さない）',
     '// セーブの　SaveBlock3 の　kjSeviiFlags に　はいる（hns の　フラグの　ばしょには　あきが　ない）',
     f'#define KJ_SEVII_FLAGS_START 0x{SEVII_START:X}', f'#define KJ_SEVII_FLAGS_COUNT {len(names)}',
     '#define KJ_SEVII_FLAGS_BYTES 64',
     '// 0x2100〜: トレーナーの　ばんごう KJ_MAX_TRAINERS_COUNT〜KJ_MAX_TRAINERS_COUNT_ALL の　たたかった　フラグ（TRAINER_FLAG_ID）',
     f'#define KJ_SEVII_TRAINER_FLAGS_START 0x{SEVII_START + 256:X}']
assert len(names) <= 256
for i, n in enumerate(names):
    h.append(f'#define FLAG_KJ_{n[5:]:60s} 0x{SEVII_START + i:X}')
for n in names:
    if ALIAS.match(n): h.append(f'#undef {n}\n#define {n} FLAG_KJ_{n[5:]}')
h += ['#endif', '']
open('include/constants/flags_kj_sevii.h', 'w').write('\n'.join(h))
ren = [n for n in names if not ALIAS.match(n)] + kanto
pat = re.compile(r'\b(' + '|'.join(re.escape(n) for n in sorted(ren, key=len, reverse=True)) + r')\b')
for f in files + jsons:
    s = rd(f); t = pat.sub(lambda m: 'FLAG_KJ_' + m.group(1)[5:], s)
    if t != s: open(f, 'w').write(t)
print('sevii flags', len(names))

# ---------- へんすう ----------
#  hns の　へんすうの　ばしょにも　あきが　ないので　SaveBlock3 の　kjSeviiVars に　おく（ばんごう 0x4100〜）
fr = rd('include/constants/vars_frlg.h'); vb = rd('include/constants/vars.h'); kj = rd('include/constants/vars_kj.h')
used = set()
for f in files + jsons: used |= set(re.findall(r'\bVAR_\w+', rd(f)))
found = sorted(v for v in used if re.search(r'#define\s+' + v + r'\b', fr) and not re.search(r'#define\s+' + v + r'\b', vb)
               and not re.search(r'#define ' + v + r'\b', kj))
VLIST = 'tools_kj/kj_sevii_vars.txt'
vnames = rd(VLIST).split() if os.path.exists(VLIST) else []
vnames += [v for v in found if v not in vnames]
open(VLIST, 'w').write('\n'.join(vnames) + '\n')
assert len(vnames) <= 48
vh = ['#ifndef GUARD_CONSTANTS_VARS_KJ_SEVII_H', '#define GUARD_CONSTANTS_VARS_KJ_SEVII_H',
      '// ソウルフレイム: ナナシマの　へんすう（tools_kj/add_sevii.py で作成。手で直さない）',
      '// セーブの　SaveBlock3 の　kjSeviiVars に　はいる（v1.2.4〜 48こ。C だけが　つかう　ファイアレッドの　へんすうも　ここ）', '#define KJ_SEVII_VARS_START 0x4100', '#define KJ_SEVII_VARS_COUNT 48']
for i, v in enumerate(vnames): vh.append(f'#undef {v}\n#define {v} 0x{0x4100 + i:X}')
vh += ['#endif', '']
open('include/constants/vars_kj_sevii.h', 'w').write('\n'.join(vh))
print('sevii vars', len(vnames))

# ---------- トレーナー ----------
ok = rd('include/constants/opponents_kj.h')
have = set(re.findall(r'#define (TRAINER_\w+)\s+\d+', ok))
party = rd('src/data/trainers_frlg.party')
blocks = {re.match(r'=== (TRAINER_\w+) ===', b).group(1): b for b in re.split(r'(?m)^(?==== )', party) if b.startswith('===')}
order = [n for n in re.findall(r'(?m)^=== (TRAINER_\w+) ===', party)]
used = set()
for f in files: used |= set(re.findall(r'\bTRAINER_\w+', rd(f)))
newt = [n for n in order if n in used and n not in have and n != 'TRAINER_NONE']
if newt:
    last = max(int(x) for x in re.findall(r'#define TRAINER_\w+\s+(\d+)', ok))
    cnt = int(re.search(r'KJ_TRAINERS_COUNT (\d+)', ok).group(1))
    mx = int(re.search(r'KJ_MAX_TRAINERS_COUNT (\d+)', ok).group(1))
    assert last + len(newt) < 1200   # KJ_MAX_TRAINERS_COUNT_ALL
    ok = ok.replace(f'#define KJ_TRAINERS_COUNT {cnt}', f'#define KJ_TRAINERS_COUNT {cnt + len(newt)}')
    ok = ok.replace('#endif', '// ナナシマ（v1.2.0〜）\n' + ''.join(f'#define {n:50s} {last + 1 + i}\n' for i, n in enumerate(newt)) + '#endif')
    open('include/constants/opponents_kj.h', 'w').write(ok)
    JPN = json.load(open('tools_kj/jp/trainer_names.json'))
    def jp_name(nm, b):
        j = JPN.get(nm)
        if not j or j in ('みてい', 'ダミー'): return b
        return re.sub(r'(?m)^Name: .*$', 'Name: ' + j, b, count=1)
    with open('src/data/trainers_kj.party', 'a') as fp:
        for n in newt: fp.write('\n' + jp_name(n, blocks[n]).strip('\n') + '\n')
print('sevii trainers', len(newt))

# ---------- バッジ・殿堂入り（patch_frlg_scripts と　おなじ） ----------
for f in files:
    s = rd(f)
    t = re.sub(r'\bFLAG_BADGE0([1-8])_GET\b', lambda m: f'FLAG_BADGE{int(m.group(1))+8:02d}_GET', s)
    t = re.sub(r'\bFLAG_SYS_GAME_CLEAR\b', 'FLAG_KJ_KANTO_CHAMPION', t)
    if t != s: open(f, 'w').write(t)
# ひでんマシン06（いわくだき）を　もらったら　hns の　フラグも　たてる（hns の　いわくだきの　スクリプトが　みるため）
for f in files:
    s = rd(f)
    t = re.sub(r'(?m)^(\tgiveitem ITEM_HM06\b[^\n]*\n)(?!\tsetflag FLAG_RECEIVED_HM_ROCK_SMASH)', r'\1\tsetflag FLAG_RECEIVED_HM_ROCK_SMASH @ ソウルフレイム\n', s)
    if t != s: open(f, 'w').write(t)
