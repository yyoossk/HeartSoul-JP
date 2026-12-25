import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
from PIL import Image
def cmp(st,keys,cols=4,out='q',roms=('m9','jp')):
    ims=[]
    for r in roms:
        s=W('/home/claude/w/out/%s.gba'%r,out+r,st);s.do(keys);s.sheet(cols);ims.append(Image.open('/home/claude/w/sh/%s.png'%(out+r)))
    a,b=ims;im=Image.new('RGB',(a.width+b.width,max(a.height,b.height)));im.paste(a,(0,0));im.paste(b,(a.width,0));im.save('/home/claude/w/sh/%s.png'%out)
if __name__=='__main__':cmp('/home/claude/w/'+sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 4,sys.argv[4] if len(sys.argv)>4 else 'q')
