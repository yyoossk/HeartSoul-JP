import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
from PIL import Image
import tiny,struct
J=open('/home/claude/w/out/jp.gba','rb').read()
s=W('/home/claude/w/out/jp.gba','hud','/home/claude/w/st26.ss');s.do('700');g=s.g;H=0x2039e60
print(g.read(H,24).hex(),g.read(H+108,8).hex())
def redraw():
    g.press('DOWN');g.run(6);g.press('UP');g.run(6);s.shot()
# 直接 描画関数の入力だけを書きかえて描く
draw=0x8309e49
def case(name,lv,t1,t2,st=None):
    b=tiny.enc(name)
    for i in range(13):g.w8(H+i,b[i] if i<len(b) else 0)
    g.w8(H+13,lv);g.w8(H+110,t1);g.w8(H+111,t2)
    if st is not None:g.w8(H+19,st)
    g.call(draw);g.run(2);s.shot()
for a in(('オニスズメ',10,1,3),('ドラパルト',50,17,8),('ドラパルト',100,17,8),('フェアリア',100,19,17),('カクトウオ',100,2,19),('ミライドン',99,14,17),('ホウオウ',45,11,3),('バンギラス',55,6,18),('ハガネール',70,9,5)):case(*a)
for k in(1,2,3,4,5):case('ホーホー',9,1,3,k)
s.sheet(4)
