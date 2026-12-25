import sys,collections,bisect,re;sys.path.insert(0,'/home/claude/w/tools')
from play import S
def prof(g,n=60,top=22):
    fl=[l.split() for l in open('/tmp/gs/funcs.txt')];fs=[int(x[0],16) for x in fl];nm={int(x[0],16):x[1] for x in fl}
    g.cmd('prof',n,'/tmp/prof.txt');c=collections.Counter()
    for l in open('/tmp/prof.txt'):
        a,v=l.split();a=int(a,16);v=int(v)
        c[fs[bisect.bisect_right(fs,a)-1] if a>=0x8000000 else (a&~0xff if a else 0)]+=v
    t=sum(c.values())
    for f,v in c.most_common(top):print('%x %-34s %.1f%%'%(f,nm.get(f,''),100*v/t))
if __name__=='__main__':
    s=S(sys.argv[2],'prof',sys.argv[1]);g=s.g
    a=g.r16(0x2039e14);g.run(60);print('fps',g.r16(0x2039e14)-a);s.shot();s.sheet(1);prof(g)
