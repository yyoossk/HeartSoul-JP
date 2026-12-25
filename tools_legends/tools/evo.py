import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
from wb import slot,wild
k,rom=sys.argv[1],sys.argv[2]
P=[(67,37,None,[2,67,43,116]),(143,50)]
if k=='candy':
    s=run(k+rom,b''.join(slot(i,*p) for i,p in enumerate(P))+bytes.fromhex('1a008066001a0180630009006c02'),rom)
    s.do('120 A 90 B 90 B 60 START 60 DOWN*2 A 90 RIGHT 60 DOWN S A 60 A 90 S A 90 S 60 S'+' A 90 S'*22)
else:
    s=wild(k+rom,P,143,60,rom)
    m=s.g.read(0x2000000,0x40000)
    # 相手のHPを1にする代わりに、たたかって勝つ
    s.do('240 S A 20'+' A 60'*70+' S'+' A 60 S'*30)
s.g.save_state('/tmp/evo_%s.ss'%k);s.sheet(8)
