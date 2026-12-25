import sys,random,collections;sys.path.insert(0,'/home/claude/w/tools')
import lag
m=sys.argv[1];n,r,w,s=lag.lag(m,'jp',60);g=s.g
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 3);ev=[];pcs=collections.Counter();run_=0;pv=g.r16(0x2039e14)
for k in range(50):
    d=random.choice(['UP','DOWN','LEFT','RIGHT']);g.hold(d+'+B')
    for f in range(60):
        g.run(1);v=g.r16(0x2039e14)
        if v==pv:
            run_+=1;pcs[(g.pc()&~1,int(g.cmd('reg',14),16)&~1)]+=1
        else:
            if run_>1:ev.append((k*60+f,run_,s.pos()));s.shot()
            run_=0
        pv=v
print(m,ev);print([(hex(a),hex(b),c) for (a,b),c in pcs.most_common(14)])
s.i=s.i[-12:];s.sheet(4)
