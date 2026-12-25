import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
k=sys.argv[1]
b=bytearray(open('/home/claude/w/out/jp.gba','rb').read())
b[0x48fce8:0x48fcec]=bytes({'ball':[1,0],'cand':[102,0]}.get(k,[1,0]))+bytes([28,0])
p='/tmp/jp_%s.gba'%k;open(p,'wb').write(b)
s=W(p,'k'+k,'/home/claude/w/st22.ss')
if k=='cand':
    s.do(('START 60 A 60 DOWN*2 A 60 A 60 UP*9 A 60 UP*5 S')+' A 60'*34+' B 60 B 60 B 60 B 60')
s.warp('CherrygroveCity_Mart_hns',3,3);s.do('LEFT 20 A 60 A 60 A 60 A 60 UP*4 A 60 A 60 A 60 S A 60 B 60 B 60 B 60 B 60')
if k=='ball':
    s.warp('Route29_hns',65,19);s.do('60 S');s.g.save_state('st24.ss')
    print(s.pos())
    import random;random.seed(2)
    def inb():
        s.shot();im=s.i.pop();return im.getpixel((2,124))==im.getpixel((2,150)) and im.getpixel((78,140))==im.getpixel((78,150)) and max(im.getpixel((10,156)))<60
    for t in range(200):
        s.step(random.choice(['LEFT','RIGHT','UP','DOWN']));s.g.press('A');s.g.run(20)
        if inb():break
    print(t);s.do('60 S');s.g.save_state('st26.ss')
    s.do('R 60 S A 60 S A 60 S L 60 S A 60 S 60 S 60 S 60 S 60 S 60 S A 60 S A 60 S A 60 S')
else:
    s.do('START 60 DOWN*2 A 90 RIGHT 60 DOWN S A 60 S A 90 S DOWN*2 S A 90 S 90 S A 90 S A 90 S A 200 S 200 S 200 S 200 S A 90 S A 90 S A 90 S')
    s.g.save_state('st25.ss')
s.sheet(4)
