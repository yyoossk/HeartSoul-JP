"""舞などの場面のあと、伝説のポケモンに本当に歩いて近づいて戦う: python3 tools/legend.py ロム 状態 0|1|2 （ルギア・ホウオウ・アルセウス）"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from PIL import Image
import shutil
rom,src,i=sys.argv[1],sys.argv[2],int(sys.argv[3]);tag='lg%s%d'%(rom,i)
k,v,c,x,y=(('WhirlIslands_LugiaChamber_hns',0x405f,2,29,23),('TinTower_RoofDay_hns',0x405e,2,10,14),('SinjohRuins_ArceusRoom_hns',0x40af,10,18,25))[i]
for e in('ss','pkl'):shutil.copy('/tmp/adv_%s_last.%s'%(src,e),'/tmp/adv_%s_last.%s'%(tag,e))
b=Bot(rom,None,tag);b.load('last');b.settle(20000,'A');b.snap();V=struct.pack('<2H',v,c);I=[]
def sh():
    p='/tmp/_%s.png'%tag;b.g.shot(p);I.append(Image.open(p).convert('RGB').copy())
b.script(b'\x16'+V+bytes([0x39,*MP[k],0xff])+struct.pack('<2h',x,y)+b'\x27\x02');b.run(300);b.settle()
b.script(b'\x16'+V+b'\x02');b.run(10)
for q in range(6):
    if b.busy():break
    b.move('UP',False)
for q in range(400):
    b.run(20);b.press('A',8)
    if not b.busy():
        b.run(60)
        if not b.busy():break
print(k,'場面のあと',b.pos(),hex(b.var(v)));sh();st=False
for q in range(30):
    if b.busy():break
    if not b.move('UP',False):b.press('A',20)
n=0
while n<900:
    n+=1;z=b.g.r8(0x201fdb4)
    if z:
        st=True
        if n%25==0:sh()
        if b.g.r16(0x2000530+0x56)>1:b.g.w16(0x2000530+0x56,1)
        m=b.g.r16(0x20002d8+0x58);b.g.w16(0x20002d8+0x56,m) if m else 0
    elif n%6==0 and len(I)<40:sh()
    if not b.busy():
        b.run(60)
        if not b.busy():
            if st or n>600:break
            if not b.move('UP',False):b.press('A',20)
            continue
    b.press('B' if z and n%9==0 else 'A',14)
sh();mv=[b.move(d) for d in('DOWN','UP','LEFT','RIGHT')];sh()
print('戦闘','あり' if st else '!! なし','終わった' if n<900 else '!! 終わらない',NM.get(b.where()),b.pos(),'動ける',any(mv))
c=Image.new('RGB',(8*240,(len(I)+7)//8*160))
for j,q in enumerate(I):c.paste(q,(j%8*240,j//8*160))
c.save('/home/claude/w/sh/%s.png'%tag)
