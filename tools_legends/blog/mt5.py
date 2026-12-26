import sys;sys.path.insert(0,'/tmp')
from mt2 import *
F=[]
for i in (1,2,3,4,5,6,7,8):
    try:
        b=boot('jp','s','/home/claude/w/st%d.ss'%i);go(b,'RL',F,w=90);go(b,'DDDDDD',None,w=20);grab(b,F);b.g.close()
    except Exception as e:print(i,e)
sheet(F,'/tmp/blog/set.png')
b=boot('jp','elm3','/home/claude/w/st16.ss');g=b.g;F=[]
walk(b,'UUUUU')
for i in range(75):
    g.hold('A');g.run(4);g.hold('none');g.run(70)
go(b,'BBBB',None,w=40)
for c in 'DRRR':g.hold(K[c]);g.run(9);g.hold('none');g.run(30)
g.hold('UP');g.run(9);g.hold('none');g.run(30);go(b,'A',F,w=130)
for i in range(9):
    g.hold('R');g.run(4);g.hold('none');g.run(90);grab(b,F)
sheet(F,'/tmp/blog/start.png')
