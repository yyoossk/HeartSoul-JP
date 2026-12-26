"""電源を入れてから、つづきから／はじめから／せってい の画面: title_t.py"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
def boot0(rom,tag,sav=None):
    p='/tmp/tt_%s_%s.gba'%(tag,rom);shutil.copy('/home/claude/w/out/%s.gba'%rom,p)
    s=p[:-4]+'.sav'
    if os.path.exists(s):os.remove(s)
    from gba import GBA
    return GBA(p,exe='/home/claude/w/tools/gbah')
def go(tag,keys):
    I=[]
    for rom in('jp','m9'):
        g=boot0(rom,tag);L=[];g.run(200)
        for c in keys:
            if K[c]:g.hold(K[c]);g.run(4);g.hold('none')
            g.run(110);g.shot('/tmp/_tt.png');L.append(Image.open('/tmp/_tt.png').convert('RGB').copy())
        I.append(L)
    n=len(I[0]);im=Image.new('RGB',(8*242,((n+7)//8)*324))
    for i in range(n):
        for r in(0,1):im.paste(I[r][i],(i%8*242,i//8*324+160*r))
    im.save('/tmp/tour_%s_0.png'%tag);print(tag,n)
def opt():
    for rom in('jp','m9'):
        g=boot0(rom,'opt');g.run(200)
        for c in 'S.S.S.S.S.S.A.AAAAAAAAADAAAAAAAAAAA..':
            if K[c]:g.hold(K[c]);g.run(4);g.hold('none')
            g.run(110)
        g.save_state('/tmp/ngo_%s.ss'%rom);g.shot('/tmp/ngo_%s.png'%rom)
if sys.argv[1:]==['opt']:opt();sys.exit()
go('title','S.S.S.S.S.S.A.AAAAAAAAADAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA')
