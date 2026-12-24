# スクリプトの ラベルを その場で うごかし（バトルも さいごまで すすめ）、画面を とる
#   python3 runlabel.py <state.ss> <out.png> <ラベル> [まえの そうさ] [あとで みる フラグ]
#   まえの そうさ: "flag N;clr N;var N V;item ITEM個数;caught SPECIES" を ; で つなぐ（数字は 0x も可）
#   ラベルが return で おわる（call で よぶ）ものは、ラベルの まえに "call:" を つける
import os,sys,struct
_D=os.path.dirname(os.path.abspath(__file__))
SS,OUT,LABEL=sys.argv[1],sys.argv[2],sys.argv[3]
PRE=sys.argv[4] if len(sys.argv)>4 else ''; CHK=sys.argv[5] if len(sys.argv)>5 else ''
sys.argv=['x',SS,OUT,'pos',OUT+'.ss']
src=open(os.path.join(_D,'scen_hns.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))","HERE = _D")
i=src.index('im = Image.new')
exec(src[:i].replace("for c in sys.argv[3].split(';'):","for c in []:"))
idle()
for c in [c.strip() for c in PRE.split(';') if c.strip()]:
    p=c.split()
    if p[0]=='flag': g.call(SYM['FlagSet']|1,int(p[1],0))
    elif p[0]=='clr': g.call(SYM['FlagClear']|1,int(p[1],0))
    elif p[0]=='var': g.call(SYM['VarSet']|1,int(p[1],0),int(p[2],0))
    elif p[0]=='item': g.call(SYM['AddBagItem']|1,int(p[1],0),int(p[2],0) if len(p)>2 else 1)
    elif p[0]=='caught':
        n=int(str(g.call(SYM['SpeciesToNationalPokedexNum']|1,int(p[1],0))).split()[0],16)
        g.call(SYM['GetSetPokedexFlag']|1,n,2); g.call(SYM['GetSetPokedexFlag']|1,n,3)
    g.run(2)
buf=SYM['gBlockSendBuffer']
if LABEL.startswith('call:'):
    b=bytes([0x04])+struct.pack('<I',SYM[LABEL[5:]])+bytes([0x02])
    for j,x in enumerate(b): g.w8(buf+j,x)
    g.call(SYM['ScriptContext_SetupScript']|1,buf)
else:
    g.call(SYM['ScriptContext_SetupScript']|1,SYM[LABEL])
g.run(30); shot()
PM=SYM['CB2_UpdatePartyMenu']; seen=False
for k in range(500):
    if inb(): seen=True
    if (g.r32(SYM['gMain']+4)|1)==(PM|1): g.press('B',4,40)
    else: g.press('A',4,40)
    if inb(): keep_alive()
    shot()
    if k>5 and not inb() and not busy(): break
g.run(200); idle(); shot()
for f in [x for x in CHK.split(',') if x]:
    print('flag',f,int(str(g.call(SYM['FlagGet']|1,int(f,0))).split()[0],16))
print('pos',ppos(),'map',curmap())
g.save_state(OUT+'.ss')
from PIL import Image
sh=shots[-96:]
im=Image.new('RGB',(240*8,160*((len(sh)+7)//8)))
for j,f in enumerate(sh): im.paste(Image.open(f),(240*(j%8),160*(j//8)))
im.save(OUT)
