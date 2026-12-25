import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
def H(*a):return b''.join(struct.pack('<H',x) for x in a)
def give(sp,lv,item=None,mv=None,ab=None):
    fl=(1<<2)|(1<<4);a=[]
    if item is not None:fl|=1;a.append(item)
    a.append(26)
    if ab is not None:fl|=8;a.append(ab)
    a.append(253)
    if mv:
        for i,m in enumerate(mv):fl|=1<<(17+i);a.append(m)
    return b'\x23\x15\xa6\x2b\x0a\x00\x06'+H(sp,lv)+struct.pack('<I',fl)+H(*a)
if __name__=='__main__':
    tag,a,rom=sys.argv[1],int(sys.argv[2],16),sys.argv[3]
    s=run(tag,give(150,100)+give(143,100)+b'\x05'+struct.pack('<I',0x8000000+a),rom)
    s.do('S'+' A 60 S'*30);s.sheet(8)
