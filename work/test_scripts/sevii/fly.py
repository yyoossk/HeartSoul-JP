import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
fl=[0x209B,0x20A7,0x20A3,0x2084]
t.script(b''.join(t.sf(f) for f in fl)+t.warp('MAP_ONE_ISLAND',255,14,8)); g.run(400)
print('はじめ',t.loc())
g.w32(sy['gMain']+4,sy['CB2_OpenFlyMap']|1); g.run(120); g.shot('/tmp/sev/f0.png')
for k in sys.argv[1:]:
    t.press(k,10)
g.shot('/tmp/sev/f1.png'); t.press('A',30); g.shot('/tmp/sev/f2.png')
for i in range(4): t.press('A',30)
g.run(400); g.shot('/tmp/sev/f3.png'); print('おわり',t.loc(),hex(t.cb()))
