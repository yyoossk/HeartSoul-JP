# ボスの前まで行って話しかける: bt.py idx rom [keys]
import sys,struct,json;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
B=json.load(open('/home/claude/w/bosses.json'))
def goto(i,rom,party=((150,100,None,[94,58,85,105]),(143,100)),extra=b'',tag=None):
    k,g,n,t,j,x,y,s,h,fl,mv=B[i];fl=int(fl,16)
    # まわりの通れるマス
    from walk import W
    import types
    jj,w,hh,c=W.grid(None,k)
    for d,(dx,dy) in(('UP',(0,1)),('LEFT',(1,0)),('RIGHT',(-1,0)),('DOWN',(0,-1))):
        X,Y=x+dx,y+dy
        if 0<=X<w and 0<=Y<hh and c[Y*w+X]==0:break
    sc=b''.join(give(*p) for p in party)+(b'\x2a'+H(fl) if fl else b'')+extra+b'\x39'+bytes([g,n,255])+H(X,Y)+b'\x27\x02'
    s=run(tag or 'b%d%s'%(i,rom),sc,rom);s.do('300');s.dir=d;s.boss=B[i];s.tgt=(X,Y);return s
if __name__=='__main__':
    i=int(sys.argv[1]);s=goto(i,sys.argv[2]);s.shot();print(i,B[i][0],s.pos(),s.tgt,s.dir)
    s.do(s.dir+' S A 60 S'+' A 60 S'*13);s.sheet(8)
