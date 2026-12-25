import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
from enc import enc
J=open('/home/claude/heartsoul-jp/pokehns.gba','rb').read()
a=byname(syms('en.sym'));b=byname(syms('jp.sym'))
def find(d,x):
    p=d.find(x);o=[]
    while p>=0:o.append(p);p=d.find(x,p+1)
    return o
def n(s):return enc(s)
for nm in('Bulbasaur','Ivysaur','Venusaur','Charmander','BULBASAUR','IVYSAUR','VENUSAUR'):
    print(nm,[hex(x) for x in find(E,n(nm))][:8],[hex(x) for x in find(M,n(nm))][:8])
print({k:(hex(a[k][0]),a[k][1]) for k in('gSpeciesInfo','gTrainers')})
for nm in('FALKNER','WHITNEY','LANCE','JOEY','KAI','YUNA'):
    print(nm,[hex(x) for x in find(E,n(nm))][:12],[hex(x) for x in find(M,n(nm))][:12])
