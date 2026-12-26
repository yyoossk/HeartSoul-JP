"""マップの人・看板の台本を、その場で直接動かして画面を集める: gctour.py マップ名…"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
import adv,outst
def scripts(m):
    L=[]
    for t in ('obj','npc','objs','sign','bg'):
        pass
    return L
if __name__=='__main__':
    k=sys.argv[1];keys=sys.argv[2];m=adv.getmap(adv.MP[k]);print({a:(type(getattr(m,a)).__name__) for a in dir(m) if a[0]!='_'})
    J=open('/home/claude/w/out/jp.gba','rb').read()
    S=[]
    for a in ('obj','npc','sign','bg','talk'):
        for o in getattr(m,a,[]) or []:
            if isinstance(o,dict) and o.get('s',0)>0x8000000 and o['s'] not in S:S.append(o['s'])
    print(len(S),[hex(x) for x in S])
    if keys=='-':sys.exit()
    for rom in('jp','m9'):outst.out(rom,k,int(sys.argv[3]),int(sys.argv[4]),'gc')
    for i,s in enumerate(S):
        if len(sys.argv)>5 and str(i) not in sys.argv[5].split(','):continue
        tour('gc%d'%i,'/tmp/o_gc_%s.ss',b'\x05'+struct.pack('<I',s),keys,mx=120)
