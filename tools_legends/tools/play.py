import sys;sys.path.insert(0,'/home/claude/heartsoul-jp/tools_hns/harness')
from gba import GBA
from PIL import Image
class S:
    def __init__(s,rom,name,st=None):
        s.g=GBA(rom,exe='/home/claude/w/tools/gbah');s.n=name;s.i=[]
        if st:s.g.load_state(st)
    def shot(s):
        p='/tmp/_%s.png'%s.n;s.g.shot(p);s.i.append(Image.open(p).convert('RGB').copy())
    def do(s,keys):
        """e.g. 'A*3 60 S UP/30' ; S=shot"""
        for k in keys.split():
            if k=='S':s.shot();continue
            if k.isdigit():s.g.run(int(k));continue
            n=1
            if '*' in k:k,n=k.split('*');n=int(n)
            h=None
            if '/' in k:k,h=k.split('/');h=int(h)
            for _ in range(n):
                if h:s.g.hold(k);s.g.run(h);s.g.hold('none');s.g.run(8)
                else:s.g.press(k);s.g.run(24)
    def sheet(s,cols=4):
        r=(len(s.i)+cols-1)//cols
        im=Image.new('RGB',(cols*240,r*160))
        for k,x in enumerate(s.i):im.paste(x,((k%cols)*240,k//cols*160))
        im.save('/home/claude/w/sh/%s.png'%s.n);s.i=[]
