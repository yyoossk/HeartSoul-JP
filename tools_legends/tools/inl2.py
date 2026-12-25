import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
J=open('/home/claude/heartsoul-jp/pokehns.gba','rb').read()
res=pickle.load(open('inl.pkl','rb'));js=syms('jp.sym')
R=lambda a:a&0x1ffffff
skip={'gMenuInfoElements_Gfx','gTitleScreenBgPalettes','gPokenavConditionCancel_Gfx','gHealthboxElementsGfxTableGen4','gHealthboxElementsGfxTableGen3','gText_DefendersStatRose','gText_BattleYesNoChoice'}
out=[]
for k,(a,z,c) in res.items():
    if k[1] in skip:continue
    q=R(js[k][0]);o=R(a)
    vote=collections.Counter()
    for i,s,_ in c[::max(1,len(c)//25)]:
        b=E[o+i:o+i+dec(E,o+i)[1]]
        if len(b)<5:continue
        p=M.find(b);n=0
        while p>=0 and n<60:vote[p-i]+=1;p=M.find(b,p+1);n+=1
    B,v=vote.most_common(1)[0]
    ok=bad=0;miss=[]
    D={}
    for i,s,_ in c:
        n=dec(E,o+i)[1];n2=jdec(J,q+i)[1]
        D[E[o+i:o+i+n]]=J[q+i:q+i+n2]
        if M[B+i:B+i+n]==E[o+i:o+i+n]:
            out.append((B+i,n,J[q+i:q+i+n2],k[1]));ok+=1
        else:bad+=1;miss.append((i,s,(dec(M,B+i) or ('?',))[0]))
    pickle.dump(D,open('/tmp/D_%s.pkl'%k[1],'wb'))
    print(k[1],hex(B),v,'ok',ok,'bad',bad,miss[:5],vote.most_common(3)[1:])
pickle.dump(out,open('inl_out.pkl','wb'))
