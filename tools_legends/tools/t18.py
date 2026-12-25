import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t18','/home/claude/w/st19.ss')
s.do('B 60 B 60 B 60')
L='NewBarkTown_Lab_hns';N='NewBarkTown_hns'
print(s.go(L,6,4),s.pos());s.do('UP/10');s.talk(30,70)
print(s.go(L,6,9),s.pos());s.talk(14,70)
print(s.go(L,6,12),s.pos());s.do('DOWN/20 150');print(s.pos());s.talk(5,60)
s.g.save_state('st19.ss')
for y in(12,13,14,11,15):
    if s.go(N,0,y):break
print(s.pos());s.talk(10,60);s.do('LEFT/40 60 S')
print(s.pos());s.sheet(6);s.g.save_state('st20.ss')
