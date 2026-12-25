import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
def run(tag,script,rom='jp',st='st22.ss',patch=None):
    b=bytearray(open('/home/claude/w/out/%s.gba'%rom,'rb').read())
    a=0x1FF0000;b[a:a+len(script)]=script
    b[0x48fca8:0x48fcad]=b'\x05'+struct.pack('<I',0x8000000+a)
    if patch:patch(b)
    p='/tmp/sc_%s.gba'%tag;open(p,'wb').write(b)
    s=W(p,'k'+tag,'/home/claude/w/'+st)
    s.warp('CherrygroveCity_Mart_hns',3,4);s.do('DOWN A 60');return s
