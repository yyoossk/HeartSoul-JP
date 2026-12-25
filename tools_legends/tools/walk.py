import sys,json,struct;sys.path.insert(0,'/home/claude/w/tools')
from play import S
from collections import deque
U='/home/claude/up/hnsx/'
LAY={l.get('id'):l for l in json.load(open(U+'data/layouts/layouts.json'))['layouts'] if l}
class W(S):
    def pos(s):v=s.g.r32(0x20009b8);return (v&0xffff)-7,(v>>16)-7
    def grid(s,m):
        j=json.load(open(U+'data/maps/%s/map.json'%m));l=LAY[j['layout']]
        d=open(U+l['blockdata_filepath'],'rb').read();w,h=l['width'],l['height']
        return j,w,h,[(struct.unpack_from('<H',d,2*i)[0]>>10)&3 for i in range(w*h)]
    def path(s,m,a,b,block=()):
        j,w,h,c=s.grid(m);q=deque([a]);P={a:None}
        while q:
            p=q.popleft()
            if p==b:break
            for k,dx,dy in(('UP',0,-1),('DOWN',0,1),('LEFT',-1,0),('RIGHT',1,0)):
                n=(p[0]+dx,p[1]+dy)
                if n in P or n in block or not(0<=n[0]<w and 0<=n[1]<h):continue
                if c[n[1]*w+n[0]] and n!=b:continue
                P[n]=(p,k);q.append(n)
        if b not in P:return None
        r=[];p=b
        while P[p]:r.append(P[p][1]);p=P[p][0]
        return r[::-1]
    def step(s,k):
        a=s.pos()
        for t in range(3):
            s.g.hold(k);s.g.run(9);s.g.hold('none');s.g.run(12)
            if s.pos()!=a:return True
        return False
    def go(s,m,x,y,lim=200):
        block=set()
        for t in range(lim):
            a=s.pos()
            if a==(x,y):return True
            p=s.path(m,a,(x,y),block)
            if not p:return False
            if not s.step(p[0]):
                d={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}[p[0]]
                if (a[0]+d[0],a[1]+d[1])==(x,y):s.g.run(60);return True
                block.add((a[0]+d[0],a[1]+d[1]))
                if len(block)>12:return False
        return False

    def talk(s,n=40,w=60,k='A',idle=4):
        import hashlib
        last=None;same=0
        for i in range(n):
            s.do('%s %d'%(k,w));s.shot()
            im=s.i[-1];row=[im.getpixel((x,119)) for x in range(16,224,8)]
            if len(set(row))>1:
                s.i.pop();same+=1
                if same>=idle:break
                last=None;continue
            h=hashlib.md5(s.i[-1].crop((0,112,240,160)).tobytes()).digest()
            if h==last:
                s.i.pop();same+=1
                if same>=idle:break
            else:same=0
            last=h
    def warp(s,m,x,y):
        g,n=json.load(open('/home/claude/w/maps.json'))[m];b=0x20009b8
        s.g.w16(b+0x1c,g|n<<8);s.g.w8(b+0x1e,0xff);s.g.w16(b+0x20,x);s.g.w16(b+0x22,y)
        s.do('B 40 START 60 UP*4 A 60 A 250')
    def sb1(s):
        x,y=s.pos();m=s.g.read(0x2000000,0x40000);p=struct.pack('<2h',x,y);i=-1;r=[]
        while 1:
            i=m.find(p,i+1)
            if i<0:return r
            if m[i+6]==0xff and m[i+0x1e]==0xff:r.append(0x2000000+i)
    def warp(s,m,x,y):
        g,n=json.load(open('/home/claude/w/maps.json'))[m]
        for b in s.sb1():s.g.w16(b+0x1c,g|n<<8);s.g.w8(b+0x1e,0xff);s.g.w16(b+0x20,x);s.g.w16(b+0x22,y)
        s.do('B 40 START 60 A 60 A 90 A 300')
