import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
k=sys.argv[1]
s=W('/home/claude/w/out/jp.gba','k'+k,'/home/claude/w/st22.ss')
if k=='mart':
    s.warp('CherrygroveCity_Mart_hns',3,3);s.do('LEFT 20 A 60 S A 60 S A 60 S A 60 S UP*5 S A 60 S A 60 S A 60 S B 60 S B 60 S A 60 B 60 S B 60 B 60 START 60 B 60')
    s.g.save_state('st23.ss')
if k=='ev':
    s.do('START 60 A 60 DOWN*2 A 60 A 60 UP*4 A 60 RIGHT UP*3 LEFT DOWN*2 S'+' A 60'*34+' B 60 B 60 B 60 B 60')
    s.do('START 60 A 60 DOWN A 60 DOWN*8 S A 90 S DOWN A 90 S A 90 S A 90 S A 200 S A 200 S A 200 S A 200 S A 90 S A 90 S A 90 S')
if k=='bp':
    s.warp('Route30_hns',20,10);s.do('UP 200 A 60 A 60 A 60 60 SELECT 60 S DOWN 20 S RIGHT 20 S A 60 S 60 S A 40 S A 60 S 60 S 60 S 60 S A 60 A 60 S 60 S 60 S 60 S A 60 S A 60 S A 60 S')
s.sheet(4)
