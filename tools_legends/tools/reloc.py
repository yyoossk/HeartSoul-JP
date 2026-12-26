"""動かした文の番地を「まとめた番地＋ずれ」の元として使っている所を探す（動かすと、ずれの先が別の文になる）"""
import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from tx import dec,jdec
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
N=0x360000;H=struct.unpack('<%dH'%(N//2),M[:N])
def slen(d,a):return d.find(b'\xff',a)-a
R=[None]*16;S={};out={}
def note(q,b,n):
    if n and (b,n) not in out:out[b,n]=q
i=0
while i<N//2:
    h=H[i];q=i*2;op=h>>11
    if h&0xff00==0xb500:R=[None]*16;S={}
    elif op==9:
        p=(q+4&~3)+4*(h&255);r=h>>8&7;R[r]=None
        if p+4<=N:
            v,w=struct.unpack_from('<I',M,p)[0],struct.unpack_from('<I',J,p)[0]
            if v!=w and 0x8360000<=v<0xa000000 and 0x8360000<=w<0xa000000:R[r]=(p,0)
    elif op in(6,7):
        r=h>>8&7
        if R[r]:R[r]=(R[r][0],R[r][1]+(h&255)*(1 if op==6 else -1));note(q,*R[r])
    elif op==3:
        d,s=h&7,h>>3&7;b=h>>6&7
        if h&0x400:
            R[d]=(R[s][0],R[s][1]+(b if not h&0x200 else -b)) if R[s] else None
            if R[d]:note(q,*R[d])
        else:
            z=R[s] or R[b];R[d]=None
            if z:note(q,z[0],'r')
    elif op==0:R[h&7]=R[h>>3&7] if not h>>6&31 else None
    elif op in(1,2,4):R[h>>8&7 if op==4 else h&7]=None
    elif h>>8==0x46:
        d=h&7|(h>>4&8)
        if d<15:R[d]=R[h>>3&15]
    elif h>>8==0x44:
        d=h&7|(h>>4&8);z=R[d] or R[h>>3&15]
        if z:note(q,z[0],'r')
        if d<15:R[d]=None
    elif op==0x12:S[h&255]=R[h>>8&7]
    elif op==0x13:R[h>>8&7]=S.get(h&255)
    elif op in(0xd,0xf,0x11):
        z=R[h>>3&7]
        if z:
            n=(h>>6&31)*{0xd:4,0xf:1,0x11:2}[op]
            if op==0xd:note(q,z[0],'w')
            note(q,z[0],z[1]+n)
        R[h&7]=None
    elif op==0x1e:
        i+=1
        for r in(0,1,2,3,12):R[r]=None
    i+=1
for (p,n),q in sorted(out.items(),key=lambda x:(x[0][0],str(x[0][1]))):
    v,w=[struct.unpack_from('<I',d,p)[0]-0x8000000 for d in(M,J)]
    L=slen(M,v)
    if n in('r',) or n=='w' or n<0 or n>L:
        t=(dec(M,v+n) if isinstance(n,int) else None);u=jdec(J,w+n) if isinstance(n,int) else None
        print(hex(p),'at',hex(q),'+%s'%n,'L%d'%L,repr((dec(M,v)or'?')[0][:24]),'→',repr((jdec(J,w)or'?')[0][:16]),'||',repr((t or'?')[0][:30]),'→',repr((u or'?')[0][:24]))
