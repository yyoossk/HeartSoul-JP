from lgf import *
from boss import give
WB=lambda s,lv:sp(0)+b'\xb6'+h16(s)+bytes([lv])+h16(0)+bytes(5)+b"\xb7\x27\x02"
Z='/home/claude/w/st22.ss'
def par(G,after=None):
    def f(b):
        g=b.g;g.run(60);cnt=lambda:sum(g.r32(0x20002D8+100*i)!=0 for i in range(6));c0=cnt()
        for q in G:b.script(q+b'\x02');g.run(40)
        A=0x20002D8;x=g.read(A,100*c0);y=g.read(A+100*c0,100*(cnt()-c0))
        open('/tmp/_pt%s.bin'%b.tag,'wb').write(y+x);g.cmd('poke','%X'%A,'/tmp/_pt%s.bin'%b.tag);g.run(10)
        if after:after(b)
    return f
J={}
def T(n,moves,foe=(143,60),me=(150,60),plan='',mx=45,item=None):
    J[n]=dict(st=Z,pre=par([give(me[0],me[1],item,moves)]),script=WB(*foe),plan=plan,mx=mx,region=(0,0,240,160))
N=lambda i:'W'+{0:'',1:'R',2:'D',3:'RD'}[i]+'A'
def seq(*L):  # わざの所は、まえに選んだ所から始まる
    o='';x=y=0
    for i in L:
        a,b=i%2,i//2;o+='W'+('R' if a>x else 'L' if a<x else '')+('D' if b>y else 'U' if b<y else '')+'A';x,y=a,b
    return o
T('up1',[14,97,106,294],plan=seq(0,1,2,3,0,0,0))
T('dn1',[45,103,184,313],plan=seq(0,1,2,3,1,1,1))
T('up2',[133,187,54,113],plan=seq(0,1,2,3,3))
T('st1',[95,92,86,261],plan=seq(0,1,2,3))
T('sp1',[156,105,73,182],plan=seq(3,2,0,1))
T('sp2',[164,18,162,120],plan=seq(0,2,1),foe=(25,40))
if __name__=='__main__':
    for t in sys.argv[1:]:film(t,**J[t])
