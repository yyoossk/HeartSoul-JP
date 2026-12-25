import sys;sys.path.insert(0,'/home/claude/w/tools')
import os;os.chdir('/home/claude/w')
from lib import *
from tx import *
from enc import enc
import pickle
P=pickle.load(open('pairs.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'))
R=open('out/jp.gba','rb').read()
for t in sys.argv[1:]:
    b=enc(t,eos=False);p=M.find(b)
    while p>=0:
        a=p
        while M[a-1]!=0xFF and p-a<40 and M[a-1]!=0:a-=1
        e=M.index(b'\xff',p)+1;x=M[a:e]
        print(t,hex(a),dec(M,a),[hex(r) for r in refs(M,a+0x8000000,1)][:4],'P',[jdec(k,0)[0] for k in P.get(x,{})][:2],'S',[jdec(k,0)[0] for k in S.get(x,{})][:2],'now',(jdec(R,a) or [''])[0][:30])
        p=M.find(b,p+1)
