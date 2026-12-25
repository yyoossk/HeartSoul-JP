import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t19','/home/claude/w/st20.ss')
R='Route29_hns'
print(s.go(R,65,19),s.pos())
for i in range(6):
    for d in('DOWN','LEFT','UP','RIGHT'):
        s.g.hold(d);s.g.run(3);s.g.hold('none');s.g.run(6);s.do('A 20')
    s.shot()
s.g.save_state('st21.ss');s.do('A 60 S A 60 S A 60 S A 100 S A 60 S A 60 S')
s.sheet(4)
