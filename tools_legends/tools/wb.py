import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
def slot(k,*a):b=bytearray(give(*a));b[6]=k;return bytes(b)
def wild(tag,party,foe,lv,rom='jp',extra=b'',st='st22.ss'):
    a=run(tag+'p',b''.join(slot(i,*p) for i,p in enumerate(party))+b'\x02',rom,st);a.do('60');a.warp('CherrygroveCity_Mart_hns',3,3);a.do('60')
    st='/tmp/%s.ss'%(tag+'p');a.g.save_state(st);a.g.close();st='../../../'+st
    sc=extra+b'\xb6'+H(foe)+bytes([lv])+H(0,0)+b'\0'+H(0)+b'\xb7\x02'
    return run(tag,sc,rom,st)
if __name__=='__main__':
    k=sys.argv[1];rom=sys.argv[2] if len(sys.argv)>2 else 'jp'
    if k=='aeg':
        s=wild(k+rom,[(681,50,None,[442,588,247,533]),(143,50)],134,30,rom);s.do('240 S A 20 A 60 S 40 S 40 S 40 S 200 S RIGHT 10 A 20 A 40 S 40 S 40 S 60 S')
    if k=='zor':
        s=wild(k+rom,[(571,50,None,[399,247,53,326]),(143,50)],143,60,rom);s.do('240 S A 20 A 60 S 40 S 40 S 40 S 200 S A 60 S 40 S 100 S SELECT 60 S A 60 S 100 S')
    s.sheet(4)
