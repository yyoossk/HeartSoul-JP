import sys;sys.path.insert(0,'/home/claude/heartsoul-jp/tools_hns/harness')
from gba import GBA
g=GBA(sys.argv[1]);o=sys.argv[2]
g.run(400);g.shot(o+'0.png')
for i in range(1,12):
    g.press('START' if i<4 else 'A');g.run(150);g.shot(o+'%d.png'%i)
g.close()
