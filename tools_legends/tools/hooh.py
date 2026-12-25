import sys;sys.path.insert(0,'/home/claude/w/tools')
import bt
from sc import run
from boss import give,H
from wb import slot
def go(i,rom,fol,tag,dy=4,d='UP',n=6,x0=None,extra=b''):
    k,g,n_,t,j,x,y,s_,h,fl,mv=bt.B[i];fl=int(fl,16)
    p=slot(0,fol,70)+slot(1,143,100)
    s=run(tag,p+(b'\x2a'+H(fl) if fl else b'')+extra+b'\x39'+bytes([g,n_,255])+H(x,y+dy)+b'\x27\x02',rom);s.do('300')
    for q in range(n):s.step(d)
    s.do('40');return s
if __name__=='__main__':
    i,rom,fol,tag=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]),sys.argv[4]
    s=go(i,rom,fol,tag);s.shot();print(s.pos(),bt.B[i][5:7])
    s.do('A 60 S'+' A 60 S'*14);s.sheet(8)
