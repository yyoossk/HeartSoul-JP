"""文字列をさがす: python3 tools/fs.py 文字… → 元の場所・参照・今の日本語版の中身"""
import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from tx import dec,jdec
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
D={' ':0,'.':0xad,':':0xf0,'/':0xba,'-':0xae,'+':0x2e,'?':0xac,'!':0xab,"'":0xb4,'%':0x5b}
def e(s):return bytes(D[c] if c in D else 0xbb+ord(c)-65 if c.isupper() else 0xd5+ord(c)-97 if c.islower() else 0xa1+int(c) for c in s)
def refs(R,a):
    p=struct.pack('<I',0x8000000+a);i=R.find(p);L=[]
    while i>=0:L.append(i);i=R.find(p,i+1)
    return L
if __name__=='__main__':
    for s in sys.argv[1:]:
        b=e(s);i=M.find(b);n=0
        while i>=0 and n<14:
            a=i
            while a>i-24 and M[a-1]!=0xff and not refs(M,a):a-=1
            r=refs(M,a)
            if r and i<0x1f80000:
                q=struct.unpack_from('<I',J,r[0])[0]-0x8000000
                print(s,hex(a),repr(dec(M,a)[0])[:60],'refs',[hex(x) for x in r[:5]],'→',hex(q),repr(jdec(J,q)[0])[:50] if 0<q<len(J) else '');n+=1
            i=M.find(b,i+1)
