import sys,struct,json,pickle
sys.path.insert(0,'/home/claude/w/tools')
from lib import *
import sd
mp=json.load(open('/home/claude/w/maps.json'));byid={tuple(v):k for k,v in mp.items()}
en=byname(syms('/home/claude/w/en.sym'))
u=lambda o:struct.unpack_from('<I',M,o)[0]
P=lambda v:0x8000000<=v<0xa000000
# gMapGroups: table of pointers to group tables
def findgroups():
    # header: layout,events,scripts,connections
    def ishdr(a):
        return P(u(a)) and all(P(u(a+4*i)) or u(a+4*i)==0 for i in(1,2,3))
    import re
    n=len(set(v[0] for v in mp.values()))
    cnt=max(v[0] for v in mp.values())+1
    for o in range(0x340000,0x1f80000,4):
        ok=True
        for g in(0,1,2,3):
            v=u(o+4*g)
            if not P(v) or v&3:ok=False;break
            w=u(v&0x1ffffff)
            if not P(w) or w&3 or not ishdr(w&0x1ffffff) :ok=False;break
        if ok:
            lay=u(u(u(o)&0x1ffffff)&0x1ffffff)&0x1ffffff
            if 0<u(lay)<500 and 0<u(lay+4)<500 and P(u(lay+12)):return o
if __name__=='__main__':
    G=findgroups();print(hex(G))
    sites=[r-1 for r in refs(M,0x846b5c2,1) if M[r-1]==4 and r-1!=0x46b6d5 and r-1!=0x46b6e3]+[r-1 for t in(0x846b6d4,0x846b6dc) for r in refs(M,t,1) if M[r-1] in(4,5)]
    out=[]
    for k,(g,n) in mp.items():
        h=u((u(G+4*g)&0x1ffffff)+4*n)&0x1ffffff
        ev=u(h+4)
        if not P(ev):continue
        e=ev&0x1ffffff
        for t,(cnt,p,sz,so) in enumerate(((M[e],u(e+4),24,16),(M[e+2],u(e+12),16,12),(M[e+3],u(e+16),12,8))):
            for i in range(cnt):
                o=(p&0x1ffffff)+sz*i;s=u(o+so)
                if not P(s):continue
                s&=0x1ffffff
                # reach
                seen=set();st=[s];hit=set()
                while st and len(seen)<60:
                    a=st.pop()
                    if a in seen:continue
                    seen.add(a)
                    try:ls=sd.dis(M,a,60)
                    except Exception:continue
                    for l in ls:
                        q=l.split();ad=int(q[0][:-1],16)
                        if ad in sites:hit.add(ad)
                        if q[1] in('goto','call') :st.append(int(q[2],16)&0x1ffffff)
                        if q[1] in('goto_if','call_if'):st.append(int(q[3],16)&0x1ffffff)
                if hit:
                    if t==0:x,y,fl=struct.unpack_from('<hh',M,o+4)+(struct.unpack_from('<H',M,o+20)[0],)
                    else:x,y=struct.unpack_from('<HH',M,o);fl=0
                    out.append([k,g,n,t,i,x,y,hex(s),[hex(z) for z in hit],hex(fl),struct.unpack_from('<H',M,o+2)[0] if t==0 else 0]);print(out[-1])
    print(set(map(hex,sites))-set(z for o in out for z in o[8]))
    json.dump(out,open('/home/claude/w/bosses.json','w'))
