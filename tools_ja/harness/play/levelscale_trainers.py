# 3ちほうばん のテスト用（トレーナーの レベルあわせ）
#   python3 levelscale_trainers.py <state.ss> "<テスト>"
# まえに newgame_hns.py / superteam_hns.py で つくった state を つかう
#   テスト = "ジョウトのバッジ:カントーのバッジ:ホウエンのバッジ:殿堂入り3つ(ジョウト,カントー,ホウエン):なまえ,なまえ;..."
import os
_D=os.path.dirname(os.path.abspath(__file__))
import sys,re
ss=sys.argv[1]; tests=sys.argv[2]
sys.argv=['x',ss,'/tmp/lt/x.png','pos','/tmp/lt/x.ss']
src=open(os.path.join(_D,'scen_hns.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))","HERE = _D")
i=src.index('im = Image.new')
exec(src[:i].replace("for c in sys.argv[3].split(';'):","for c in []:"))
idle()
def C(*a):
    r=g.call(*a)
    try: return int(str(r).split()[0],16)
    except Exception: return r
sp={}
for l in open(os.path.join(_D,'../../../include/constants/species.h')):
    m=re.match(r'#define SPECIES_(\w+)\s+(\d+)\s*$',l)
    if m: sp.setdefault(int(m.group(2)),m.group(1))
# トレーナーの ばんごうと gTrainers の ならび（ふつうの むずかしさ = 1848ばんめ から、1つ 52バイト）は
# ビルドで かわるので、かわったら なおす
TR={'FALKNER':402,'BROCK':424,'ROXANNE':1129,'WALLACE':1199,'LANCE':441,'BLUE':431,'RED':464,'TATE':1135,'WILL':433,'RIVAL6':448,'JUAN':1136,'CLAIR':422,'STEVEN':1668}
def setprog(jb,kb,hb,leagues):
    for k in range(8):
        (g.call(SYM['FlagSet']|1,2176+k) if k<jb else g.call(SYM['FlagClear']|1,2176+k))
        (g.call(SYM['FlagSet']|1,2184+k) if k<kb else g.call(SYM['FlagClear']|1,2184+k))
        (g.call(SYM['FlagSet']|1,16128+k) if k<hb else g.call(SYM['FlagClear']|1,16128+k))
    for f,on in zip([2207,2208,16136],leagues):
        g.call((SYM['FlagSet'] if on else SYM['FlagClear'])|1,f)
def party(name):
    g.call(SYM['CreateNPCTrainerPartyFromTrainer']|1, SYM['gTrainers']+(1848+TR[name])*52, SYM['gEnemyParty'], 1, 8) if False else g.call(SYM['CreateNPCTrainerPartyFromTrainer']|1, SYM['gEnemyParty'], SYM['gTrainers']+(1848+TR[name])*52, 1, 8)
    out=[]
    for k in range(6):
        m=SYM['gEnemyParty']+k*100
        s=C(SYM['GetMonData2']|1,m,18)
        if not s: break
        out.append('%s%d'%(sp.get(s,s),C(SYM['GetMonData2']|1,m,64)))
    return ' '.join(out)
for t in tests.split(';'):
    jb,kb,hb,L,names=t.split(':')
    setprog(int(jb),int(kb),int(hb),[c=='1' for c in L])
    cur=C(SYM['LevelScale_Curve']|1); wc=C(SYM['LevelScale_WildCap']|1)
    print(f'J{jb}K{kb}H{hb}L{L} curve={cur} wildcap={wc}')
    for n in names.split(','): print('  ',n,party(n))
