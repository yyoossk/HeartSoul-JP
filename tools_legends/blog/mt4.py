import sys
from mt2 import *
sys.path.insert(0,'/home/claude/w/tools');sys.argv=['x','opt0']
import importlib.util
src=open('/home/claude/w/tools/title_t.py').read().split("if sys.argv[1:]==['opt']")[0]
_go=go
exec(src)
go=_go
F=[]
g=boot0('jp','bn');g.run(120)
def sh():
    g.shot('/tmp/_bn.png');F.append(Image.open('/tmp/_bn.png').convert('RGB').copy())
for i in range(12):g.run(24);sh()
g.hold('START');g.run(4);g.hold('none')
for i in range(4):g.run(60);sh()
g.close()
b=boot('jp','m5','/home/claude/w/meg3.ss')
b.g.hold('DOWN');b.g.run(4);b.g.hold('none');b.g.run(40);grab(b,F)
b.g.hold('UP');b.g.run(4);b.g.hold('none');b.g.run(40);grab(b,F);b.g.close()
b=boot('jp','m6','/tmp/tag0.ss')
for i in range(12):b.g.run(90);grab(b,F)
b.g.close()
x=Image.open('/tmp/h_Fln_jp.png');print(x.size)
b=boot('jp','m7','/tmp/o_dexnav_jp.ss');go(b,'RRLL',F,w=60);b.g.close()
sheet(F,'/tmp/blog/e.png')
F=[]
b=boot('jp','m8',RICH);b.script(W('IlexForest_hns',19,30));b.g.run(500);grab(b,F);walk(b,'LL');grab(b,F);b.g.close()
b=boot('jp','m9x',RICH);b.script(W('Route29_hns',12,10));b.g.run(500);grab(b,F);walk(b,'LLL');grab(b,F)
for i in range(5):b.g.hold('A');b.g.run(4);b.g.hold('none');b.g.run(100);grab(b,F)
for m,x,y in(('AzaleaTown_hns',20,14),('NewBarkTown_hns',12,10),('OlivineCity_hns',20,20)):
    b.script(W(m,x,y));b.g.run(500);walk(b,'DD');b.g.run(40);grab(b,F)
sheet(F,'/tmp/blog/f.png')
