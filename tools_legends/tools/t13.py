import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t13','/home/claude/w/st16.ss')
print(s.pos(),s.go('NewBarkTown_Lab_hns',6,4),s.pos());s.do('UP/10 10 S')
s.talk(50,90,idle=8)
print(s.pos());s.sheet(6);s.g.save_state('/home/claude/w/st17.ss')
