import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
def res(): return g.r16(sy['gSpecialVar_Result'])
def has_item(it):
    t.script(b'\x47'+struct.pack('<HH',it,1)); g.run(3); return res()
def flag(f):
    sb3=g.r32(sy['gSaveBlock3Ptr']); i=f-0x2000; return (g.r8(sb3+0xC0+i//8)>>(i%8))&1
which=sys.argv[1]
if which=='r36':
    t.script(t.sf(0x2003)+t.sf(0x036)+t.sf(0x1F7)+t.warp('MAP_ROUTE36_HNS',255,46,21)); g.run(400)
    print('はじめ', t.loc(), 'かたいいし', has_item(437))
    for n in range(2):
        t.press('UP',20); t.press('A',60); g.shot(f'/tmp/sev/{which}_{n}_first.png')
        for i in range(40):
            t.press('A',16)
            if i%8==0: g.shot(f'/tmp/sev/r36_{n}_{i:02d}.png')
        for i in range(5): t.press('B',16)
        print(n,'かたいいし',has_item(437),'フラグ',flag(0x20A9))
else:
    t.script(t.sf(0x20A8)+t.warp('MAP_ROUTE34_HNS',255,31,35)); g.run(400)
    print('はじめ', t.loc(), 'フラグ',flag(0x20A8))
    for n in range(2):
        t.press('UP',20); t.press('A',60); g.shot(f'/tmp/sev/{which}_{n}_first.png')
        for i in range(24):
            t.press('A',16)
            if i%4==0: g.shot(f'/tmp/sev/r34_{n}_{i:02d}.png')
        for i in range(5): t.press('B',16)
        print(n,'フラグ',flag(0x20A8))
