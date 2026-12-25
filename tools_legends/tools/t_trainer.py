import sys,struct,itertools;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from wb import slot
from boss import H
w=lambda x:struct.pack('<I',0x8000000+x)
import sys
rom=sys.argv[1]
def patch(b):
    t=0x934ebc+52*402;p=struct.unpack_from('<I',b,t+8)[0]&0x1ffffff
    print('party',b[t:t+52].hex(),b[p:p+72].hex())
    F=[(681,176,50,[442,588,247,533]),(571,149,50,[399,247,53,326]),(143,17,50,[34,33,0,0])]
    q=0x1FE0000;tpl=bytes(b[p:p+36])
    for i,(sp,ab,lv,mv) in enumerate(F):
        m=bytearray(tpl);struct.pack_into('<4HHHH',m,12,*mv,sp,0,ab);m[26]=lv;b[q+36*i:q+36*i+36]=m
    b[t+8:t+12]=w(q);b[t+43]=3
P=[(143,70,None,[156,34,33,242])]*2
a=run('trp'+rom,b''.join(slot(i,*p) for i,p in enumerate(P))+b'\x02',rom);a.do('60');a.warp('CherrygroveCity_Mart_hns',3,3);a.do('60');a.g.save_state('/tmp/trp.ss');a.g.close()
sc=b'\x5c\x04\x00'+H(402)+w(0x41364c)+w(0x41364c)+bytes(4)+b'\0'+bytes(2+20+1)+b'\x02'
s=run('tr'+rom,sc,rom,'../../../tmp/trp.ss',patch);g=s.g
Z=0x201fdb4;E=0x2000530;PP=0x20002d8
def spa(a):
    pid,ot=g.r32(a),g.r32(a+4);o=list(itertools.permutations(range(4)))[pid%24].index(0)
    return ((g.r32(a+0x20+12*o)^pid^ot)&0x7ff)
for i in range(60):
    s.do('A 20')
    if g.r8(Z):break
s.do('S 200 S');last=None
for i in range(700):
    g.w16(PP+0x56,g.r16(PP+0x58));s.do('A 14' if i%3==0 else '14')
    st=([spa(E+100*k) for k in range(3)],[g.r16(E+100*k+0x56) for k in range(3)],hex(g.r32(Z+0xa8)))
    if st!=last:print(i,st);s.do('S 25 S 25 S 25 S');last=st
    if g.r8(Z)==0:break
print('end',i,g.r8(Z));s.do('60 S');s.do(' A 60 S'*6);s.sheet(8)
