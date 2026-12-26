import sys;sys.path.insert(0,'/tmp')
from mt2 import *
F=[]
b=boot('jp','s','/home/claude/w/st1.ss');g=b.g;go(b,'RL',None,w=60)
for i in range(8):
    grab(b,F);g.hold('R');g.run(4);g.hold('none');g.run(150)
    if i==4:
        for j in range(3):g.hold('L');g.run(4);g.hold('none');g.run(150);grab(b,F)
        break
b.g.close()
b=boot('jp','s2','/tmp/lg_pb2_jp.ss');grab(b,F);go(b,'BA',F,w=120);go(b,'AAA',F,w=120)
sheet(F,'/tmp/blog/pg.png')
