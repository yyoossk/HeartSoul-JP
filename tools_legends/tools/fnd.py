# en.sym の関数を M9 の中からさがす（BL と定数を伏せて比べる）
import sys,struct,re;sys.path.insert(0,'/home/claude/w/tools')
from lib import *
S=byname(syms('/home/claude/w/en.sym'))
def find(n,ln=None):
    a,sz,_=S[n];a&=0x1fffffe;sz=ln or sz;b=E[a:a+sz];p=b'';i=0;lit=set()
    j=0
    while j<sz-1:
        h=struct.unpack_from('<H',b,j)[0]
        if h>>11==9:
            t=((a+j+4)&~3)+4*(h&255)-a
            if t<sz:lit|={t,t+2}
        j+=2
    while i<sz-1:
        h=struct.unpack_from('<H',b,i)[0]
        if i in lit:p+=b'..';i+=2;continue
        if h>>11 in(0x1e,0x1f):p+=b'.'+bytes([91,(h>>11<<3),45,(h>>11<<3)|7,93]);i+=2;continue
        p+=re.escape(b[i:i+2]);i+=2
    r=[m.start() for m in re.finditer(p,M[:0x340000],re.S)]
    return a,sz,[(hex(x),[hex(struct.unpack_from('<I',M,x+t)[0]) for t in sorted(lit) if t%4==(-a)%4 and t+4<=sz]) for x in r[:4]]
if __name__=='__main__':
    for n in sys.argv[1:]:
        print(n,find(n) if n in S else 'nosym')
