import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t14','/home/claude/w/st17.ss')
s.do('B 60 B 60 B 60 B 60')
print(s.pos(),s.go('NewBarkTown_Lab_hns',9,5),s.pos());s.do('UP/10 10 S')
s.talk(40,90,idle=6)
print(s.pos());s.sheet(6);s.g.save_state('/home/claude/w/st18.ss')
