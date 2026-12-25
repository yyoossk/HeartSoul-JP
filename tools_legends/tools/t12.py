import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t12','/home/claude/w/st14.ss')
print(s.pos(),s.go('NewBarkTown_hns',10,9),s.pos());s.do('120 S')
for i in range(28):s.do('A 70 S')
print(s.pos());s.sheet(6);s.g.save_state('/home/claude/w/st15.ss')
