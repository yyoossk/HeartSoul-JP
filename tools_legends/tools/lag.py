import sys,random,struct,json;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from walk import W
from boss import H
PRE=b'\x25\xd0\x00'
C=[0x2039e14,0x203b92c]
def lag(m,rom="jp",n=3000,keep=False,pre=b""):
    g_,n_=json.load(open('/home/claude/w/maps.json'))[m]
    j,w,h,c=W.grid(None,m);random.seed(3)
    # いちばん広い空き地
    best=None
    for t in range(4000):
        x,y=random.randrange(2,max(3,w-2)),random.randrange(2,max(3,h-2))
        sc_=sum(c[yy*w+xx]==0 for xx in range(max(0,x-5),min(w,x+6)) for yy in range(max(0,y-4),min(h,y+5))) if c[y*w+x]==0 else 0
        if best is None or sc_>best[0]:best=(sc_,x,y)
    _,x,y=best
    s=run("lag"+m[:30]+str(len(pre)),pre+b'\x29\xc0\x08'+b'\x39'+bytes([g_,n_,255])+H(x,y)+b'\x27\x02',rom);s.do('200');g=s.g
    a=[g.r16(q) for q in C];worst=0;k=0;frz=0;last=None
    while k<n:
        d=random.choice(['UP','DOWN','LEFT','RIGHT']);b=[g.r16(q) for q in C]
        g.hold(d+'+B');g.run(60);k+=60
        e=[g.r16(q) for q in C];q=60-max((y-x)&0xffff for x,y in zip(b,e));worst=max(worst,q);q>8 and (s.shot(),s.g.save_state('/home/claude/w/slow_%s_%d.ss'%(m,k)),print(m,k,q,s.pos()))
    g.hold('none');s.shot()
    z=[g.r16(q) for q in C];r=[(q-p)&0xffff for p,q in zip(a,z)]
    return n,r,worst,s
if __name__=='__main__':
    for m in sys.argv[2:]:
        try:n,r,wo,s=lag(m,sys.argv[1],pre=PRE);print(m,n,r,'worst/60:',wo,s.pos(),flush=True);s.i[-1].save('sh/lag_%s.png'%m);s.g.close()
        except Exception as e:print(m,'ERR',repr(e)[:80])
