"""戦闘が始まって「どうする？」が出た所の状態を作る: batst.py → /tmp/bs_<名前>_<rom>.ss"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
S={'low':(19,3),'wild':(25,50),'wild2':(143,60),'ghost':(94,55)}
def go(n,sc,pre=None):
    for rom in('jp','m9'):
        b=boot(rom,'bs'+n,'/tmp/rr_field_%s.ss'%rom);g=b.g
        if pre:pre(b)
        b.script(sc);g.run(900)
        for i in range(12):
            g.hold('B');g.run(4);g.hold('none');g.run(60)
        g.run(120);g.save_state('/tmp/bs_%s_%s.ss'%(n,rom));g.shot('/tmp/bs_%s_%s.png'%(n,rom));print(n,rom,hex(g.r32(0x30036a4)))
from boss import give
Z='/home/claude/w/st22.ss'
WB=lambda sp_,lv:sp(0)+b'\xb6'+h16(sp_)+bytes([lv])+h16(0)+bytes(5)+b"\xb7\x27\x02"
# 名前: (手持ち, 相手, レベル)
P={'evo':([give(10,6,None,[94,33,81,58])],113,3),            # レベルが上がる・進化・新しい技
   'dbl':([give(150,100,None,[94,58,85,105]),give(143,100)],None,0),
   'mega':([give(6,100,None,[53,89,19,14]),give(143,100),give(9,50),give(3,50)],242,70),
   'weak':([give(129,5,None,[150]),give(143,5)],150,70),     # 負ける・入れかえ
   'st':([give(94,60,None,[92,95,109,86]),give(143,60)],242,60)} # 状態
def early(n):
    G,sp_,lv=P[n]
    for rom in('jp','m9'):
        b=boot(rom,'be'+n,Z);g=b.g;g.run(60)
        cnt=lambda:sum(g.r32(0x20002D8+100*i)!=0 for i in range(6));c0=cnt()
        for q in G:b.script(q+b'\x02');g.run(40)
        A=0x20002D8;x=g.read(A,100*c0);y=g.read(A+100*c0,100*(cnt()-c0));print(c0,cnt())
        open('/tmp/_pt.bin','wb').write(y+x);g.cmd('poke','%X'%A,'/tmp/_pt.bin')
        g.save_state('/tmp/be_%s_%s.ss'%(n,rom))
        if sp_:
            b.script(WB(sp_,lv));g.run(900)
            for i in range(12):
                g.hold('B');g.run(4);g.hold('none');g.run(60)
            g.run(60)
        g.save_state('/tmp/bs_%s_%s.ss'%(n,rom));g.shot('/tmp/bs_%s_%s.png'%(n,rom));print(n,rom)
def extra(n):
    for rom in('jp','m9'):
        if n=='tr':
            b=boot(rom,'ex'+n,'/tmp/o_r30_%s.ss'%rom);g=b.g
            import adv
            m=adv.getmap(adv.MP['Route30_hns']);S=[o['s'] for o in m.obj if o['s']>0x8000000 and M_[o['s']-0x8000000]==0x5c]
            b.script(b'\x05'+struct.pack('<I',S[0]))
        else:
            b=boot(rom,'ex'+n,'/tmp/rr_%s_%s.ss'%('field' if n=='wd' else 'opt',rom));g=b.g
            if n=='g4':
                for k in ['R']+['DOWN']*4+['RIGHT','B','B','B']:g.hold(k);g.run(4);g.hold('none');g.run(60)
                g.run(120)
            b.script(sp(0)+b'\xb6'+h16(25)+bytes([50])+h16(0)+((h16(143)+bytes([50])+h16(0)) if n=='wd' else bytes(5))+b'\xb7\x27\x02')
        g.run(700 if n=='tr' else 900)
        for i in range(12):
            g.hold('A' if n=='tr' and i<5 else 'B');g.run(4);g.hold('none');g.run(90)
        g.run(200);g.save_state('/tmp/bs_%s_%s.ss'%(n,rom));g.shot('/tmp/bs_%s_%s.png'%(n,rom));print(n,rom)
M_=open('/home/claude/w/out/m9.gba','rb').read()
if __name__=='__main__':
    for n in sys.argv[1:] or [*S,*P]:
        if n in('tr','wd','g4'):extra(n)
        elif n in P:early(n)
        else:sp_,lv=S[n];go(n,WB(sp_,lv))
