import sys;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
k=sys.argv[1]
s=run(k,bytes.fromhex('2991082994082980086c02'))
if k=='dex':
    s.do('START 60 S DOWN A 120 S A 60 S A 120 S RIGHT 60 S RIGHT 60 S RIGHT 60 S B 90 S')
if k=='gym':
    s.warp('VioletCity_Gym_hns',9,5);s.do('UP A 60 S'+' A 60 S'*22)
s.sheet(4)
