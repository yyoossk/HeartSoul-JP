import sys,re,os,glob,pickle,collections
sys.path.insert(0,'tools')
from enc import enc
A='/home/claude/up/hnsx/';B='/home/claude/heartsoul-jp/'
LIT=re.compile(r'"((?:[^"\\\n]|\\.)*)"')
GR=re.compile(r'(?:"(?:[^"\\\n]|\\.)*"\s*)+')
def ext(t):
    t=re.sub(r'//[^\n"]*\n','\n',t)
    out=[];last=0
    for m in GR.finditer(t):
        ctx=re.sub(r'\s+','',GR.sub('$',t[max(0,m.start()-260):m.start()]))[-70:]
        out.append((ctx,''.join(LIT.findall(m.group()))))
    return out
import difflib
P=collections.defaultdict(collections.Counter);bad=collections.Counter()
fs=[f for r in('src','data','include') for e in('*.c','*.h','*.inc','*.s','*.party','*.pory') for f in glob.glob(A+r+'/**/'+e,recursive=True)]
n=0
for f in fs:
    g=B+f[len(A):]
    if not os.path.exists(g):continue
    a=open(f,encoding='utf-8',errors='replace').read();b=open(g,encoding='utf-8',errors='replace').read()
    if a==b:continue
    x=ext(a);y=ext(b)
    if not x or not y:continue
    if len(x)<20000:
        sm=difflib.SequenceMatcher(None,[c for c,_ in x],[c for c,_ in y],autojunk=False)
        for i,j,k in sm.get_matching_blocks():
            for q in range(k):
                s,t=x[i+q][1],y[j+q][1]
                if s==t or not re.search('[A-Za-z]',s):continue
                try:es=enc(s);jt=enc(t)
                except Exception as e:bad[str(e)[:30]]+=1;continue
                P[es][jt]+=1;n+=1
print(n,len(P),bad.most_common(20))
pickle.dump(dict(P),open('srcpairs.pkl','wb'))
M=pickle.load(open('un2.pkl','rb'))
rom=open('out/m9.gba','rb').read()
from tx import dec
un=pickle.load(open('un.pkl','rb'))
hit=sum(1 for a,l,s in un if rom[a:a+l] in P);print('hit',hit)
