# はなしかけて バトルを さいごまで すすめ、とちゅうの 画面を ぜんぶ とる（いれかえは しない）
#   python3 battlewatch.py <state.ss> <out.png> MAP_xxx x y 向き
import os,sys
_D=os.path.dirname(os.path.abspath(__file__))
SS,OUT,MP,X,Y,DIR=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6].upper()
sys.argv=['x',SS,OUT,'pos','/tmp/battlewatch.ss']
src=open(os.path.join(_D,'scen_hns.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))","HERE = _D")
i=src.index('im = Image.new')
exec(src[:i].replace("for c in sys.argv[3].split(';'):","for c in []:"))
idle()
grp,num=mapno(MP); W=SYM['sWarpDestination']
g.w8(W,grp); g.w8(W+1,num); g.w8(W+2,0xFF); g.w16(W+4,X); g.w16(W+6,Y); g.call(SYM['DoWarp']|1); g.run(300); idle()
g.press(DIR,4,20); g.press('A',4,40); shot()
PM=SYM['CB2_UpdatePartyMenu']
seen=False
for k in range(400):
    cb=g.r32(SYM['gMain']+4)
    if inb(): seen=True
    if (cb|1)==(PM|1): g.press('B',4,40)
    else: g.press('A',4,40)
    keep_alive() if inb() else None
    shot()
    if seen and not inb() and not busy(): break
    if not seen and k>8 and not busy(): break
from PIL import Image
sh=shots[-120:]
im=Image.new('RGB',(240*8,160*((len(sh)+7)//8)))
for j,f in enumerate(sh): im.paste(Image.open(f),(240*(j%8),160*(j//8)))
im.save(OUT); print('done',len(shots))
