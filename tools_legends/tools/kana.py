# 会話入力の「あいうえおモード」：単語を五十音で分けなおす（code.py から使う）
import struct,re
from tx import dec,jdec
u=lambda D,a:struct.unpack_from('<I',D,a)[0]
CELL='あいうえおかきくけこさしすせそたちつてなはふまやらわ'
def build(M,R,alloc,enc,s,E):
    a=s['gEasyChatGroups'][0]&0x1ffffff;n=22
    pt=b''.join(b'.{8}'+re.escape(E[a+12*i+8:a+12*i+12]) for i in range(1,12))
    GT=re.search(pt,M[:0x1400000],re.S).start()-12
    T=0xb0696c;A=b'\xfc\x11\x0b\xbb'
    def text(w):
        g,i=w>>9,w&0x1ff;p=u(R,GT+12*g+4)&0x1ffffff
        if VL[g]:
            if kind[g]=='sp':q=0x94F92C+i*0x10C+0x2C
            else:q=u(R,0x9B68F4+i*0x44)&0x1ffffff
        else:
            if i>=struct.unpack_from('<H',M,GT+12*g+8)[0]:return None
            q=u(R,p+12*i)&0x1ffffff
        x=jdec(R,q);return x and x[0]
    VL={};kind={}
    for g in range(n):
        p=u(M,GT+12*g+4)&0x1ffffff;v=u(M,p);VL[g]=not 0x8000000<=v<0xa000000
        kind[g]='mv' if g in(18,19) else 'sp'
    W=[]
    for i in range(27):
        p,k=u(M,T+8*i)&0x1ffffff,u(M,T+8*i+4)
        L=struct.unpack_from('<%dH'%k,M,p);j=0
        while j<k:
            if L[j]==0xFFFF and j+1<k:
                c=L[j+1];W.append(list(L[j+2:j+2+c]));j+=2+c
            else:W.append([L[j]]);j+=1
    small=dict(zip('ぁぃぅぇぉゃゅょっ','あいうえおやゆよつ'))
    def norm(c):
        if 'ァ'<=c<='ヶ':c=chr(ord(c)-0x60)
        import unicodedata as U
        c=U.normalize('NFD',c)[0];return small.get(c,c)
    row={**{c:'な' for c in 'なにぬねの'},**{c:'は' for c in 'はひ'},**{c:'ふ' for c in 'ふへほ'},'と':'て',**{c:'ま' for c in 'まみむめも'},**{c:'や' for c in 'やゆよ'},**{c:'ら' for c in 'らりるれろ'},**{c:'わ' for c in 'わをん'}}
    B=[[] for _ in range(27)];bad=0
    for w in W:
        t=text(w[0])
        if not t:bad+=1;t=''
        t2=t.lstrip('　「『‥');c=norm(t2[0]) if t2 else '';c=row.get(c,c);i=CELL.index(c)+1 if c and c in CELL else 0
        B[i].append((''.join(norm(x) for x in t2),t,w))
    for i,b in enumerate(B):
        b.sort(key=lambda x:(x[0],x[1]));o=[]
        for _,_,w in b:o+=w if len(w)==1 else [0xFFFF,len(w)]+w
        q=alloc(struct.pack('<%dH'%len(o),*o) or b'\0\0',4);R[T+8*i:T+8*i+8]=struct.pack('<II',q+0x8000000,len(o))
    C=lambda n:b'\xfc\x11'+bytes([n]);K=lambda c:enc(c)[:-1]
    for r,(a_,e) in enumerate(((0,6),(6,12),(12,19),(19,26))):
        o=C(11)
        for j,c in enumerate(CELL[a_:e]):o+=(C(24) if j==3 else C(4) if j else b'')+K(c)
        if r==0:o+=C(24)+K('そのほか')
        q=alloc(o+b'\xff',1);R[0xb038d4+4*r:0xb038d8+4*r]=struct.pack('<I',q+0x8000000)
    assert max(map(len,B))<=270
    print('五十音',sum(map(len,B)),[len(b) for b in B],'文なし',bad);return B,GT
