"""戦闘の文を細かく見る: 左上の文の窓だけを6フレームごとに集める"""
from lb import *
import numpy as np
def turns(n,G,foe,keys,rom='jp',st=Z,script=None,wait=520,box=(0,0,123,26),full=True,first=900,after=None,mid=None):
    b=boot(rom,'t'+n,st%rom if '%' in st else st);g=b.g
    if G is not None:par(G,after)(b)
    elif after:after(b)
    if foe:b.script(WB(*foe))
    elif script:b.script(script)
    seen={};I=[];F=[];p='/tmp/_t%s%s.png'%(n,rom)
    def snap():
        g.shot(p);im=Image.open(p).convert('RGB');a=np.asarray(im.crop(box)).min(2)>170
        if a.sum()<20:return
        h=a.tobytes()
        if h not in seen:seen[h]=1;I.append(im.crop(box))
    def full_():
        g.shot(p);F.append(Image.open(p).convert('RGB').copy())
    try:
        for t in range(first//6):
            g.run(6);snap()
            if script and t%20==19:g.hold("A");g.run(4);g.hold("none");full_()
        full_()
        for ks in keys:
            if mid and callable(ks):ks(b);continue
            for k in ks:
                if k=='.':g.run(60);snap();continue
                g.hold(K[k]);g.run(4);g.hold('none')
                for t in range(4):g.run(6);snap()
                if k in'BSELR':full_()
            for t in range(wait//6):
                g.run(6);snap()
                if t%30==20:full_()
            full_()
    except Exception as e:print('!!',n,repr(e))
    try:g.close()
    except Exception:pass
    try:os.remove('/tmp/tour_t%s_%s.gba'%(n,rom))
    except OSError:pass
    # 途中まで出た文を省く：次の絵が前の絵の白をふくむ
    A=[np.asarray(x).min(2)>170 for x in I];keep=[i for i in range(len(I)) if not(i+1<len(I) and (A[i]&~A[i+1]).sum()<=2)]
    I=[I[i] for i in keep] or [Image.new('RGB',(10,10))]
    w,h=box[2]-box[0],box[3]-box[1];o=Image.new('RGB',(6*(w+3),-(-len(I)//6)*(h+3)))
    for i,x in enumerate(I):o.paste(x,(i%6*(w+3),i//6*(h+3)))
    o.save('/tmp/h_T%s_%s.png'%(n,rom))
    o=Image.new('RGB',(8*242,-(-len(F)//8)*162))
    for i,x in enumerate(F):o.paste(x,(i%8*242,i//8*162))
    o.save('/tmp/h_F%s_%s.png'%(n,rom));print(n,rom,len(I),len(F),flush=True)
def mv(*L):
    o=[];x=0
    for i in L:o.append('l'*((i-x)%4)+'A');x=i
    return o
C={
 'up':([give(150,60,None,[14,97,106,294])],(129,5),mv(0,1,2,3,0,0)),
 'dn':([give(150,60,None,[45,103,184,313])],(143,60),mv(0,1,2,3,1)),
 'abl':([give(150,60,None,[182,104,116,240])],(143,60),mv(3,2,1,0)),
 'wea':([give(150,60,None,[241,258,201,433])],(143,60),mv(0,1,2,3)),
 'trap':([give(150,60,None,[212,171,281,174])],(143,60),mv(1,2,0,3)),
 'ter':([give(150,60,None,[191,390,446,115])],(143,60),mv(0,1,2,3)),
 'wall':([give(150,60,None,[113,219,54,194])],(143,60),mv(0,1,2,3)),
 'ohko':([give(150,60,None,[90,120,153,38])],(143,60),mv(0,3,3,1)),
 'multi':([give(150,60,None,[3,24,41,167])],(143,60),mv(0,1,2,3)),
 'field':([give(150,60,None,[580,604,581,678])],(143,60),mv(0,1,2,3)),
 'mix':([give(150,60,None,[133,187,54,113])],(129,5),mv(0,1,2,3,3)),
 'st':([give(150,60,None,[95,92,86,261])],(143,60),mv(0,1,2,3)),
 'rec':([give(150,60,None,[156,105,73,182])],(113,40),mv(3,2,0,1)),
 'sp':([give(150,60,None,[164,18,162,120])],(113,40),mv(0,2,3)),
}
def bag(*L):
    def f(b):
        for i,n in L:b.script(b'\x44'+h16(i)+h16(n)+b'\x02');b.g.run(20)
    return f
def hp(v,st_=0):
    def f(b):
        b.g.w16(0x20002D8+0x56,v)
        if st_:b.g.w32(0x20002D8+0x50,st_)
    return f
if __name__=='__main__':
    for t in sys.argv[1:]:turns(t,*C[t])
