"""わざ・どうぐ・とくせい・ずかんの説明が、枠の幅と行数に入っているか調べる"""
import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from fs import *
P=lambda R,a:struct.unpack_from('<I',R,a)[0]-0x8000000
def ok(a):return 0x8000000>a>0x300000 and a<0x1fff000
def stride(a):
    best=None
    for s in range(12,400,4):
        n=sum(ok(P(M,a+k*s)) for k in range(-40,40))
        if best is None or n>best[0]:best=(n,s)
        if n>=78:return s,n
    return best
def run(a,s):
    lo=a
    miss=0;b=a
    while miss<12 and b>s:
        b-=s
        if ok(P(M,b)) and dec(M,P(M,b)):lo=b;miss=0
        else:miss+=1
    b=lo;miss=0
    while miss<40:
        if ok(P(M,b)) and dec(M,P(M,b)):miss=0;yield (b-lo)//s,b
        else:miss+=1
        b+=s
def chk(name,a,w,l,s=None):
    if not s:s=stride(a)[0]
    seen=set();n=0;k=0
    for i,b in run(a,s):
        q=P(J,b);
        if q in seen or not ok(q):continue
        seen.add(q);n+=1;t=jdec(J,q);t=t[0] if t else ''
        L=t.replace('\\l','\\n').replace('\\p','\\n').split('\\n')
        import re
        ln=[len(re.sub(r'\{....\}','＠',x)) for x in L]
        if max(ln)>w or len(L)>l:k+=1;print(name,i,hex(q),max(ln),len(L),t.replace('\u3000',' '))
    print('==',name,'stride',s,'数',n,'はみ出し',k)
if __name__=='__main__':
    chk('わざ',0x9b7640,16,2);chk('どうぐ',0x94b6c0,13,3,44)
