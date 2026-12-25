import sys;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
k=sys.argv[1]
# 4つ わざの ポケモンに わざを おぼえさせる / トレーナー など
if k=='gymw':
    s=run(k,bytes.fromhex('2991082994082980086c02'));s.warp('VioletCity_Gym_hns',9,5);s.do('UP'+' A 60'*34);s.do(' A 60 S'*30)
if k=='lv':
    # リザードン L51 に ふしぎなアメ
    import struct
    s=run(k,bytes.fromhex('2991081a008066001a0180630009006c02'))
    s.do('120 A 90 B 90 B 60 START 60 DOWN*4 A 90 RIGHT 60 DOWN S A 60 A 90 DOWN S A 90 S 60 S'+' A 90 S'*21)
s.sheet(4)
