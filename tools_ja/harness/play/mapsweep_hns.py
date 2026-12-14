# 一括チェック：マップに ワープして 200フレーム すすめ、止まっていないか・画面が真っ黒でないかを みる（テスト専用）
import sys,os,json,re,struct
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from gba import GBA
from PIL import Image
ROM=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../pokehns.gba')
SETW=0x0819b5a0|1; DOWARP=0x08147658|1
maps=json.load(open(sys.argv[1])); out=sys.argv[2]
res=[]
g=GBA(ROM); 
for (name,grp,num,lay) in maps:
    g.load_state('/tmp/s/wakaba.ss')
    try:
        g.call(SETW,grp,num,0); g.call(DOWARP)
        g.run(240)
        lid=g.r16(0x02002c28+0x12)
        f='/tmp/s/sw/%s.png'%name; g.shot(f)
        im=Image.open(f).convert('L'); ext=im.getextrema()
        pc=g.pc()
        res.append((name,grp,num,lay,lid,ext[1],hex(pc),'ok' if (lid==lay and ext[1]>20) else 'NG'))
    except Exception as e:
        res.append((name,grp,num,lay,-1,0,'0','ERR %s'%e)); g.close(); g=GBA(ROM)
json.dump(res,open(out,'w'))
print(out,sum(1 for r in res if r[-1]=='ok'),'/',len(res))
