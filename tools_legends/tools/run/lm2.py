from lgf import *
def go(b,keys,F=None,w=40,p='/tmp/_g.png'):
    g=b.g
    for k in keys:
        if K.get(k):g.hold(K[k]);g.run(4);g.hold('none')
        g.run(w)
        if F is not None:g.shot(p);F.append(Image.open(p).convert('RGB').copy())
def sheet(F,out):
    U=[];s=set()
    for f in F:
        q=f.tobytes()
        if q not in s:s.add(q);U.append(f)
    o=Image.new('RGB',(8*242,-(-len(U)//8)*162))
    for i,x in enumerate(U):o.paste(x,(i%8*242,i//8*162))
    o.save(out);print(out,len(U))
def pb(r='jp'):
    b=boot(r,'pb','/tmp/rr_field_%s.ss'%r);g=b.g;p='/tmp/_pb.png'
    b.script(sv(0x8004,1)+sp(164)+b'\x27\x02');go(b,'....A.A.A.A.',w=60)
    for t in range(120):
        g.run(60);g.shot(p);im=Image.open(p).convert('RGB')
        if min(im.getpixel((205,90)))>240 and min(im.getpixel((205,76)))>240 and min(im.getpixel((20,150)))>240:
            break
        if t%6==5:g.hold('A');g.run(4);g.hold('none')
    print('はい・いいえ',t);go(b,'B',w=600);g.save_state('/tmp/lg_pb2_%s.ss'%r);F=[];go(b,'.',F)
    go(b,'SDDDDA.RDDDDDDDA...',F,w=60);go(b,'DUA..A..A........A......A.....'+'...A'*8,F,w=90);sheet(F,'/tmp/pb_%s.png'%r);g.close()
def ml():
    b=boot('jp','ml','/tmp/lg_mail.ss');g=b.g;F=[];go(b,'SDDDDA..R.R.',None);go(b,'D'*130,None,w=14);go(b,'UUUUUUUUUUUUUU',F,w=30);g.save_state('/tmp/lg_mail3.ss');sheet(F,'/tmp/a2.png');g.close()
def mlg():
    b=boot('jp','mlg','/tmp/lg_mail3.ss');g=b.g;F=[];go(b,'D'*3,None);go(b,'A..RA....A....',None,w=50)
    W='A..A..A..';go(b,W+'R'+W+'D'+W+'L'+W+'D'+W+'R'+W+'D'+W+'L'+W+'D'+W,None,w=30);go(b,'..S..A..A..A...A...B..B...B...B...',F,w=50);sheet(F,'/tmp/a2.png');g.save_state('/tmp/lg_mail4.ss');g.close()
def mlr():
    b=boot('jp','mlr','/tmp/lg_mail4.ss');g=b.g;d=b''.join(g.read(0x2000000+k,0x4000) for k in range(0,0x40000,0x4000));k=0;C=[]
    while True:
        k=d.find(h16(199),k)
        if k<0:break
        w=struct.unpack_from('<9H',d,k-32) if k>=32 else (0,)
        if k%2==0 and len(set(w))==1 and w[0] not in(0,0xffff):C.append(k)
        k+=1
    print([hex(x) for x in C]);st='/tmp/lg_mail5.ss';go(b,'SUA...A.',None);F=[];go(b,'.',F);g.save_state(st)
    go(b,'UUA..A..',F,w=60);sheet(F,'/tmp/a1.png')
    F=[]
    for it in range(199,202):
        g.load_state('/tmp/lg_mail4.ss');g.run(5)
        for c in C:g.w16(0x2000000+c,it)
        go(b,'SUA...A.UUA..A.',None,w=50);go(b,'..',F,w=60);go(b,'A..',F)
    sheet(F,'/tmp/a2.png');g.close()
if __name__=='__main__':globals()[sys.argv[1]](*sys.argv[2:])
