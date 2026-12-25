import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
from PIL import Image
s=W('/home/claude/w/out/jp.gba','b','/home/claude/w/st20.ss')
print(s.go('Route29_hns',65,19),s.pos())
for d in('DOWN','LEFT','UP','RIGHT'):
    s.g.hold(d);s.g.run(3);s.g.hold('none');s.g.run(6);s.do('A 20')
s.g.save_state('st21.ss')
for r,n in(('m9','bo'),('jp','bj')):
    s=W('/home/claude/w/out/%s.gba'%r,n,'/home/claude/w/st21.ss')
    s.do('20 S 60 S A 20 S 40 S 60 S 60 S RIGHT 30 S 60 S SELECT 40 S');s.sheet(3)
a=Image.open('sh/bo.png');b=Image.open('sh/bj.png')
im=Image.new('RGB',(1440,480));im.paste(a,(0,0));im.paste(b,(720,0));im.save('sh/q.png')
