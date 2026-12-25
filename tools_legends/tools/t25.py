import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
k=sys.argv[1]
s=W('/home/claude/w/out/jp.gba','k'+k,'/home/claude/w/st22.ss')
if k=='pc':
    s.do('START 60 A 60 DOWN*3 A 200 S A 60 S B 60 A 60 DOWN A 60 S A 60 S A 60 S')
if k=='mart':
    s.warp('CherrygroveCity_Mart_hns',3,4);s.shot();print(s.pos());s.do('LEFT 20 UP A 60 S A 60 S A 60 S A 60 S DOWN 20 S A 60 S UP*4 S A 60 S A 60 S A 60 S B 60 S B 60 S A 60 S')
if k=='heal':
    s.warp('CherrygroveCity_PokemonCenter_hns',7,4);s.do('UP A 60 S A 60 S A 60 S A 200 S A 60 S A 60 S A 60 S')
if k=='tr':
    s.warp('VioletCity_Gym_hns',12,13);s.shot();s.do('UP*2 200 S A 60 S A 60 S A 60 S 60 S 60 S 60 S 60 S A 90 S A 90 S 90 S A 90 S A 90 S A 90 S A 90 S A 90 S 90 S')
if k=='rt':
    s.warp('Route30_hns',20,10);s.shot();s.do('UP 200 S A 60 S A 60 S A 60 S 60 S 60 S 60 S 60 S A 90 S A 90 S 90 S A 90 S A 90 S A 90 S A 90 S A 90 S 90 S')
s.sheet(4)
