import sys,pickle,glob,re;sys.path.insert(0,'/home/claude/w/tools')
from enc import enc
L=pickle.load(open('/home/claude/w/todo.pkl','rb'))
Z={'‐':'-','：':':','＞':'/','％':'{FC16}%{FC15}','＆':'{FC16}&{FC15}','<1>':'{FD02}','<2>':'{FD03}','<3>':'{FD04}','<P>':'{FD01}','<D>':'{F700}','（':' ','）':' '}
T={}
bad=set()
for f in glob.glob('/home/claude/w/tr/*.txt'):
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '|' not in l:continue
        i,t=l.split('|',1);i=int(i);T[i]=t
def conv(t):
    for a,b in Z.items():t=t.replace(a,b)
    return t.replace('{F}','%')
if __name__=='__main__':
    for i,t in sorted(T.items()):
        s=L[i][1]
        try:enc(conv(t))
        except KeyError as e:bad.add(str(e));
        a=sorted(set(re.findall(r'\{FD0[1-4]\}',s)));b=sorted(set(re.findall(r'\{FD0[1-4]\}',conv(t))))
        if a!=b:print('PH',i,a,b,s[:50],'=>',t[:40])
        for ln in re.split(r'\\[nlp]',conv(t)):
            n=len(re.sub(r'\{[^}]*\}','XXXXX',ln))
            if n>26 and i<200:print('W',i,n,ln)
    print(len(T),bad)
