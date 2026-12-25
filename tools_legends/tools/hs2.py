# ホウオウ／ルギアの戦いを最後まで: hs2.py rom boss(hooh|lugia) how(catch|win) tag
import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
from wb import slot
B=lambda g:g.r32(0x3003f80)+4
tag=sys.argv[4]
def fill(g,keep=3):
    a=g.read(B(g),80);n=420-keep
    open('/tmp/fill.bin','wb').write(a*n+bytes(80*keep));g.cmd('poke','%X'%(B(g)),'/tmp/fill.bin')
def play(rom,who,how,tag,party6=True):
    P=[(249 if who=='hooh' else 250,70),(150,100,None,[94,58,85,105])]+[(143,100)]*4
    sc=b''.join(slot(i,*p) for i,p in enumerate(P))+give(25,33)+b'\x44'+H(4,9)
    if who=='hooh':sc+=b'\x16'+H(0x405E,2)+b'\x2a'+H(0x3d)+b'\x2a'+H(0x3e)+b'\x39'+bytes([24,49,255])+H(10,14)+b'\x27\x02'
    else:sc+=b'\x2a'+H(0x3e)+b'\x39'+bytes([24,39,255])+H(29,6)+b'\x27\x02'
    s=run(tag,sc,rom);s.do('300');g=s.g;fill(g);s.ref=g.read(B(g),0x8344);cmp(s,'fill')
    if who=='hooh':
        s.do('UP/40 60')
        for i in range(48):s.do('A 60')
        s.do('B 60 B 60 B 60')
        for _ in range(5):s.step('UP')
    else:s.do('DOWN')
    s.do('60');s.shot();g.save_state('/tmp/%s.ss'%tag);return s
def cmp(s,t):
    m=s.g.read(0x2000000,0x40000);a=s.ref[0:80];r=[]
    i=m.find(a)
    while i>=0:
        n=0
        while m[i+80*n:i+80*n+80]==a:n+=1
        r.append((hex(0x2000000+i),n));i=m.find(a,i+80*n)
    print(tag,t,'copies',r,hex(s.g.r32(0x3003f80)),flush=True)
if __name__=='__main__':
    rom,who,how,tag=sys.argv[1:5];s=play(rom,who,how,tag);g=s.g
    s.do(' A 60'*14);cmp(s,'arena start')
    # アリーナ：ハートの場所を さがして へらないようにする
    m=g.read(0x2000000,0x20000);Z=0x201fdb4
    for t in range(400):
        g.w8(0x200416e,5);s.do('A 6')
        if t%25==0:s.shot()
        if g.r8(Z) and t>30:break
    print('arena end',t);cmp(s,'after arena');s.shot();s.do('300 S')
    if how=='catch':
        from catch import aim
        for q in range(6):
            aim(s);s.shot();s.do('A 200');s.shot()
            if g.r8(Z)==0:break
            s.do('A 60 B 60 200')
    else:
        for q in range(160):
            g.w16(0x20002d8+0x56,g.r16(0x20002d8+0x58));s.do('A 40')
            if q%12==0:s.shot()
            if g.r8(Z)==0:break
    g.save_state('/tmp/%s_end.ss'%tag);print('battle over',g.r8(Z));cmp(s,'after battle')
    for i in range(14):s.do('120 S A')
    cmp(s,'field');print(s.pos());s.sheet(9)
