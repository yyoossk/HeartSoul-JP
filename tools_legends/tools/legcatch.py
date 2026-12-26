"""戦闘の始まりから、マスターボールで捕まえて、そのあとの話を最後まで進める: legcatch.py ロム 状態ファイル 番号"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from PIL import Image
from catch import aim
rom,st,i=sys.argv[1:4]
b=Bot(rom,st,'lc'+i);g=b.g;I=[];b.snap()
def sh():
    p='/tmp/_lc%s.png'%i;g.shot(p);I.append(Image.open(p).convert('RGB').copy())
B0=set(b.party());v={'0':0x405f,'1':0x405e,'2':0x40af}[i]
def balls():
    b.snap();return b.items
t=0;sh();aim(b.s);b.run(30);sh();b.press('A',60);sh()
while g.r8(0x201fdb4) and t<200:
    t+=1
    m=g.r16(0x20002d8+0x58);g.w16(0x20002d8+0x56,m) if m else 0
    b.run(30)
    if t%2==0:sh()
    if t>12:b.press('B' if t%3 else 'A',10)
q=0;calm=0
while calm<3 and q<250:
    q+=1
    if q%3==0:sh()
    if b.busy():calm=0;b.press('B' if q%3 else 'A',14)
    else:calm+=1;b.run(40)
mv=[b.move(d) for d in('DOWN','UP','LEFT','RIGHT')];b.settle();b.run(60);sh();b.snap()
print(i,'戦闘',t,'終わった' if t<200 and q<250 else '!! 終わらない',NM.get(b.where()),b.pos(),'動ける',any(mv),'変数',hex(b.var(v)),'増えた手持ち',len(set(b.party())-B0))
c=Image.new('RGB',(8*240,(len(I)+7)//8*160))
for j,k in enumerate(I):c.paste(k,(j%8*240,j//8*160))
c.save('sh/lc%s.png'%i)
