"""1文字目だけ命令の中に書かれている文を、レジスタの中身を追いながら全部のプログラムから探す（文の番地が「まとめた番地＋ずれ」の所も見つかる）"""
import sys,struct,collections;sys.path.insert(0,'/home/claude/w/tools')
from tx import dec,jdec
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
N=0x360000;H=struct.unpack('<%dH'%(N//2),M[:N])
def isstart(a):
    if not(0x360000<a<len(M)) or M[a]==0xff or M[a-1] not in(0xff,0):return False
    d=dec(M,a,300);return bool(d and 2<=len(d[0]) and sum(c.isalpha() for c in d[0])>=2)
R=[None]*16;D=[None]*16;S={};out=[];last=collections.deque(maxlen=14)
def ent(v):return v is not None and 0x8360000<=v<0xa000000
strb=collections.deque(maxlen=14)
found={}
def check(i,k,z,q):
    """k=定数, z=movs の所"""
    for v,t in last:
        a=v-0x8000001
        if 0<a<len(M) and M[a]==k and isstart(a):found.setdefault((z,a),q)
    for v,t in last:
        a=v-0x8000000
        if 0<a<len(M) and M[a]==k and isstart(a) and q-t<40:found.setdefault((z,a),q)
CMP=[None]
def setr(r,v,d,q):
    R[r]=v;D[r]=d
    if ent(v):
        last.append((v,q))
        for a in(v-0x8000001,v-0x8000000):
          if isstart(a):
            for k,z,s in strb:
                if q-s<40 and M[a]==k:found.setdefault((z,a),s)
i=0
while i<N//2:
    h=H[i];q=i*2;op=h>>11
    if h&0xff00==0xb500:
        # 関数のはじまり
        for r in range(16):R[r]=D[r]=None
        S.clear();last.clear();strb.clear()
    elif op==4:setr(h>>8&7,h&255,q,q)
    elif op==9:
        p=(q+4&~3)+4*(h&255);setr(h>>8&7,struct.unpack_from('<I',M,p)[0] if p+4<=len(M) else None,q,q)
    elif op==5:CMP[0]=(h>>8&7,h&255,q)
    elif h>>8==0xd1 and CMP[0] and CMP[0][2]==q-2:R[CMP[0][0]]=CMP[0][1];D[CMP[0][0]]=CMP[0][2]
    elif op==6:
        r=h>>8&7;setr(r,R[r]+(h&255) if R[r] is not None else None,q,q)
    elif op==7:
        r=h>>8&7;setr(r,R[r]-(h&255) if R[r] is not None else None,q,q)
    elif op==3:
        d,s=h&7,h>>3&7;b=h>>6&7
        x=b if h&0x400 else R[b]
        v=None if R[s] is None or x is None else (R[s]-x if h&0x200 else R[s]+x)
        dd=D[s] if (h&0x400 and b==0) else q
        setr(d,v,dd,q)
    elif op<3:
        s=R[h>>3&7];n=h>>6&31
        setr(h&7,None if s is None else ((s<<n)&0xffffffff if op==0 else s>>n if op==1 else None),q if n else D[h>>3&7],q)
    elif h>>10==0x10:setr(h&7,None,q,q) if h>>6&15 not in(8,10,11) else None
    elif h>>8==0x46:
        d=h&7|(h>>4&8);s=h>>3&15
        if d<15:setr(d,R[s],D[s],q)
    elif h>>8==0x44:
        d=h&7|(h>>4&8);s=h>>3&15
        if d<15:setr(d,R[d]+R[s] if R[d] is not None and R[s] is not None else None,q,q)
    elif op==0x12:S[h&255]=(R[h>>8&7],D[h>>8&7])
    elif op==0x13:
        v,d=S.get(h&255,(None,None));setr(h>>8&7,v,d,q)
    elif op==0xe:
        k=R[h&7]
        if k is not None and k<256 and D[h&7] is not None:
            strb.append((k,D[h&7],q));check(i,k,D[h&7],q)
        # 前から持っている番地
        if k is not None and k<256:
            for r in range(13):
                v=R[r]
                if ent(v) and M[v-0x8000001]==k and isstart(v-0x8000001):found.setdefault((D[h&7],v-0x8000001),q)
    elif op in(0xd,0xf,0x11) or h>>12==5 and h>>9&7>2:setr(h&7,None,q,q)
    elif op==0x1e:
        i+=1
        for r in(0,1,2,3,12):R[r]=None
    i+=1
by=collections.defaultdict(list)
for (z,a),s in found.items():
    if J[a]!=M[a] and z is not None and J[z]==M[z]:by[z].append((a,s))
if __name__=='__main__':
    for z,L in sorted(by.items()):
        print(hex(z),'%02x %04x'%(M[z],H[z//2]),'|',' / '.join('%x %r→%r (%x)'%(a,dec(M,a)[0][:16],(jdec(J,a)or'?')[0][:12],s) for a,s in L[:4]))
