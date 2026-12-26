import os
os.environ['TZ']='X-15'
from mt import *
from lm2 import go
def walk(b,ds,F=None,n=16):
    for d in ds:b.g.hold(K[d]);b.g.run(n);b.g.hold('none');b.g.run(12)
def grab(b,F,nm=None):
    p='/tmp/_g%s.png'%b.tag;b.g.run(1);b.g.shot(p);F.append(Image.open(p).convert('RGB').copy())
def sheet(F,out):
    o=Image.new('RGB',(8*242,-(-len(F)//8)*162))
    for i,x in enumerate(F):o.paste(x,(i%8*242,i//8*162))
    o.save(out);print(out,len(F))
def elm():
    b=boot('jp','elm','/home/claude/w/st16.ss');g=b.g;F=[]
    walk(b,'UUUUU')
    for i in range(75):
        g.hold('A');g.run(4);g.hold('none');g.run(70)
    grab(b,F);go(b,'BBBB',None,w=40);grab(b,F);print(b.pos() if hasattr(b,'pos') else '')
    walk(b,'DRRRU',n=20);grab(b,F)
    for i in range(14):
        g.hold('A');g.run(4);g.hold('none');g.run(120);grab(b,F)
    for k in 'DDDAAAA':
        g.hold(K[k]);g.run(4);g.hold('none');g.run(90);grab(b,F)
    g.save_state('/tmp/elm.ss');sheet(F,'/tmp/blog/elm.png')
def field():
    F=[]
    for nm,m,x,y,ks in(('r29','Route29_hns',30,12,'LLRR'),('gold','GoldenrodCity_hns',20,20,'LLRR'),('lake','LakeOfRage_hns',32,31,'..UU'),('ecru','EcruteakCity_hns',20,20,'LLRR'),('mt','MtMoon_Outside_hns',13,13,'..UU'),('ruin','RuinsOfAlph_Outside_hns',23,17,'..UU')):
        try:
            b=boot('jp','fl'+nm,RICH);b.script(W(m,x,y));b.g.run(400);grab(b,F);walk(b,[c for c in ks if c!='.']);b.g.run(60);grab(b,F)
            for i in range(3):
                b.g.hold('A');b.g.run(4);b.g.hold('none');b.g.run(120);grab(b,F)
            b.g.close()
        except Exception as e:print(nm,repr(e))
    sheet(F,'/tmp/blog/field.png')
def arena():
    F=[]
    for s in('/tmp/x9.ss','/tmp/x2.ss'):
        b=boot('jp','ar',s)
        for i in range(24):b.g.run(16);grab(b,F)
        b.g.close()
    sheet(F,'/tmp/blog/arena.png')
def bat():
    F=[]
    for nm,sp_,lv,mp,x,y,mv in(('a',25,30,'Route29_hns',30,12,[53,19,14,89]),('b',131,40,'Route29_hns',30,12,[85,58,57,53]),('c',149,50,'EcruteakCity_hns',20,20,[53,126,14,89])):
        from lbt import par,WB,give
        b=boot('jp','bt'+nm,'/home/claude/w/st22.ss');par([give({'a':6,'b':25,'c':6}[nm],50,None,mv)])(b);b.script(W(mp,x,y));b.g.run(400);b.script(WB(sp_,lv));b.g.run(700);grab(b,F);b.g.run(500);grab(b,F);b.g.hold('A');b.g.run(4);b.g.hold('none')
        for i in range(14):b.g.run(12);grab(b,F)
        b.g.close()
    sheet(F,'/tmp/blog/bat.png')
def elm2():
    b=boot('jp','elm2','/home/claude/w/st16.ss');g=b.g;F=[]
    walk(b,'UUUUU')
    for i in range(75):
        g.hold('A');g.run(4);g.hold('none');g.run(70)
    go(b,'BBBB',None,w=40)
    for c in 'DRRR':
        g.hold(K[c]);g.run(9);g.hold('none');g.run(30);print(c,b.pos())
        if b.pos()[0]>=9:break
    g.hold('UP');g.run(9);g.hold('none');g.run(30);grab(b,F);print(b.pos())
    for k in 'AAAAAADDDAUUA':
        g.hold(K[k]);g.run(4);g.hold('none');g.run(130);grab(b,F)
    sheet(F,'/tmp/blog/elm.png')
def hole():
    import adv
    m=adv.getmap(adv.MP['LakeOfRage_hns']);print([(o['x'],o['y'],hex(o['s'])) for o in m.obj])
    F=[];b=boot('jp','hole',RICH);g=b.g;b.script(W('LakeOfRage_hns',33,34));g.run(500);grab(b,F)
    for k in 'DDDAAAA.AAAA.AA.AAAA':
        if K.get(k):g.hold(K[k]);g.run(9 if k!='A' else 4);g.hold('none')
        g.run(140);grab(b,F);print(b.pos(),end=' ')
    sheet(F,'/tmp/blog/hole.png');g.save_state('/tmp/hole.ss')
def misc():
    F=[]
    def one(st,keys,script=None,w=70,run=300):
        b=boot('jp','mi',st);g=b.g
        if script:b.script(script);g.run(run)
        grab(b,F);go(b,keys,F,w=w);g.close()
    one('/tmp/tag0.ss','....',w=200)
    one(RICH,'EB')
    one('/tmp/o_dexnav_jp.ss','.R')
    one('/tmp/rr_gear_jp.ss','.A')
    one('/home/claude/w/st1.ss','.')
    one('/home/claude/w/st2.ss','DD')
    one(RICH,'S')
    sheet(F,'/tmp/blog/misc.png')
def boss():
    F=[]
    import adv
    for nm,m,x,y in(('gya','LakeOfRage_hns',32,28),('moon','MtMoon_Outside_hns',16,5),('mew','CeruleanCave_B2F_hns',8,14),('zap','Route10_hns',5,48)):
        for r in(('U',0,1),('L',1,0),('R',-1,0)):
            b=boot('jp','bo'+nm,RICH);g=b.g
            b.script(W(m,x+r[1],y+r[2]));g.run(500)
            g.hold(K[r[0]]);g.run(4);g.hold('none');g.run(40);grab(b,F)
            for i in range(3):g.hold('A');g.run(4);g.hold('none');g.run(150);grab(b,F)
            g.close()
    sheet(F,'/tmp/blog/boss.png')
if __name__=='__main__':globals()[sys.argv[1]]()
