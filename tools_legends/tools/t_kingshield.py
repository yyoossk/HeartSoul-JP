import sys;sys.path.insert(0,'/home/claude/w/tools')
from wb import wild
P=0x20002d8;Z=0x201fdb4
s=wild('ks',[(681,50,None,[442,588,247,533]),(143,50)],143,60);g=s.g
import itertools
def spa(a):
    pid,ot=g.r32(a),g.r32(a+4)
    o=list(itertools.permutations(range(4)))[pid%24].index(0)
    return ((g.r32(a+0x20+12*o)^pid^ot)&0x7ff)
sp=lambda i=0:spa(P+100*i)
hp=lambda:(g.w16(P+0x56,g.r16(P+0x58)),g.w16(0x2000530+0x56,g.r16(0x2000530+0x58)))
s.do('240 S')
def until(key,want,n=80):
    for i in range(n):
        hp();s.do(key+' 20')
        if sp()==want:
            print(key,want,i,[g.r16(P+x) for x in(0x5a,0x5c)]);s.do('S 25 S 25 S 25 S 25 S');return 1
    print('NG',key,want,sp());s.do('S');return 0
until('A',1156);s.do('200 RIGHT 20 S');until('A',681);s.do('200 LEFT 20 S');until('A',1156)
s.do('200 S SELECT 60 S RIGHT 10 S A 60 S A 60 S A 200 S')
print('sw',g.r32(Z+0xa4)==P,hex(g.r32(Z+0xa4)),sp(),sp(1))
# 全滅
for i in range(300):
    g.w16(P+0x56,min(1,g.r16(P+0x56)));g.w16(P+100+0x56,min(1,g.r16(P+100+0x56)))
    s.do('A 30')
    if g.r8(Z)==0:break
print('end',i);s.do('S 300 A 60 S A 60 A 60 A 60 A 60 S 300 S');print('after',sp(),sp(1),s.pos())
s.sheet(8)
