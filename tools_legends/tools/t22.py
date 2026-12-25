import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
from PIL import Image
ims=[]
for r in('m9','jp'):
    s=W('/home/claude/w/out/%s.gba'%r,'u'+r,'/home/claude/w/st20.ss')
    print(s.go('Route29_hns',65,19),s.pos())
    for d in('DOWN','LEFT','UP','RIGHT'):
        s.g.hold(d);s.g.run(3);s.g.hold('none');s.g.run(6);s.do('A 20')
    if r=='jp':s.g.save_state('st21.ss')
    s.do('S 30 S 60 S 60 S R 30 S B 30 S SELECT 30 S B 30 S START 30 S');s.sheet(3);ims.append(Image.open('sh/u%s.png'%r))
a,b=ims;im=Image.new('RGB',(1440,a.height));im.paste(a,(0,0));im.paste(b,(720,0));im.save('sh/q.png')
