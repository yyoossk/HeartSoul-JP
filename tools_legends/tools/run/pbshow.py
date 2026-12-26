from lgf import *
import numpy as np
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
A=[int(l.split('|')[0],16) for l in open('/home/claude/w/pbtr.txt',encoding='utf8') if l.strip()]
k,n=map(int,sys.argv[1:]);b=boot('jp','pbs%d'%k,'/tmp/rr_field_jp.ss');g=b.g;p='/tmp/_ps%d.png'%k;out=[]
for i,a in enumerate(A):
    if i%n!=k:continue
    q=M.find(struct.pack('<I',0x8000000+a));t=struct.unpack_from('<I',J,q)[0] if q>=0 else 0x8000000+a
    g.load_state('/tmp/rr_field_jp.ss');g.run(5)
    b.script(b'\x0f\x00'+struct.pack('<I',t)+b'\x09\x04\x02');seen=set();last=None;L=[];idle=0
    for s in range(400):
        g.run(20);g.shot(p);im=Image.open(p).convert('RGB').crop((0,112,240,160))
        if min(im.getpixel((225,10)))<200:
            idle+=1
            if idle>6:break
            continue
        idle=0;x=np.asarray(im).copy();r=(x[:,:,0]>180)&(x[:,:,1]<90);x[r]=248;h=x.tobytes()
        if h==last:
            if h not in seen:seen.add(h);L.append(im)
            g.hold('A');g.run(4);g.hold('none');last=None
        else:last=h
    out.append((a,L));print(hex(a),len(L),flush=True)
P=[(a,i,x) for a,L in out for i,x in enumerate(L)]
import pickle;pickle.dump([(a,i,x.tobytes()) for a,i,x in P],open('/tmp/ps%d.pkl'%k,'wb'));g.close()
