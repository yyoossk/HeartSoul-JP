# 全マップの人・看板・踏むと動くイベント・入ると動くイベントを順に動かす: ev.py rom 何番目 全部でいくつ 出力 [まとめ番号ファイル]
import sys,struct,json,os,time;sys.path.insert(0,'/home/claude/w/tools')
from lib import M
from walk import W
from boss import give,H
from wb import slot
from sc import run
u=lambda a:struct.unpack_from('<I',M,a)[0];h=lambda a:struct.unpack_from('<H',M,a)[0]
MP=json.load(open('/home/claude/w/maps.json'));G=0x13bbe44
OK=lambda v:0x8000000<=v<0xa000000
FLG=u(0x2ef9a0)-3
def items():
    o=[]
    for k,(g,n) in MP.items():
        if not k.endswith('_hns'):continue
        hd=u((u(G+4*g)&0x1ffffff)+4*n)&0x1ffffff;ev=u(hd+4)
        if OK(ev):
            e=ev&0x1ffffff
            for i in range(M[e]):
                q=(u(e+4)&0x1ffffff)+24*i
                if OK(u(q+16)):o.append((k,g,n,'obj',i,h(q+4),h(q+6),u(q+16),M[q],h(q+20)))
            for i in range(M[e+2]):
                q=(u(e+12)&0x1ffffff)+16*i
                if OK(u(q+12)):o.append((k,g,n,'step',i,h(q),h(q+2),u(q+12),h(q+6),h(q+8)))
            for i in range(M[e+3]):
                q=(u(e+16)&0x1ffffff)+12*i
                if M[q+5]<5 and OK(u(q+8)):o.append((k,g,n,'sign',i,h(q),h(q+2),u(q+8),0,0))
        ms=u(hd+8)
        if OK(ms):
            ms&=0x1ffffff
            while M[ms]:
                if M[ms]==2:
                    p=u(ms+1)&0x1ffffff;i=0
                    while h(p):o.append((k,g,n,'frame',i,0,0,u(p+4),h(p),h(p+2)));p+=8;i+=1
                ms+=5
    return o
class T:
    def __init__(t,rom,tag):
        base='/tmp/ev_%s.ss'%rom
        t.rom='/home/claude/w/out/%s.gba'%rom
        if not os.path.exists(base):
            P=[(249,100),(150,100,None,[94,58,85,105]),(6,100),(143,100)]
            a=run('evb'+rom,b''.join(slot(i,*p) for i,p in enumerate(P))+b'\x02',rom);a.do('A 60 B 60 B 60 120');a.g.save_state(base);a.g.close()
        t.s=W(t.rom,tag,base);t.g=t.s.g;t.base=base
    def script(t,b):
        g=t.g;a=0x203F900
        p='/tmp/evs_%s.bin'%t.s.n;open(p,'wb').write(b);g.cmd('poke','%X'%a,p);t.start(a)
    def start(t,a):
        g=t.g;c=0x3001948
        g.w32(c,0x100);g.w32(c+4,0);g.w32(c+8,a);g.w32(c+0x5c,0x8375c40);g.w32(c+0x60,0x837601c);g.w8(0x3000ab3,1);g.w8(0x3000ab2,0)
    def idle(t):return t.g.r8(0x3000ab2)==2
    def loc(t):
        p=t.g.r32(t.sb);return t.g.r8(p+8),t.g.r8(p+9)
if __name__=='__main__':
    rom,i,n,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    I=items()
    if len(sys.argv)>5:pick=json.load(open(sys.argv[5]))
    else:pick=range(len(I))
    pick=[q for z,q in enumerate(pick) if z%n==i]
    done=set()
    if os.path.exists(out):done={json.loads(l)['n'] for l in open(out)}
    print(len(I),len(pick));t=T(rom,'ev%s%d'%(rom,i));g=t.g
    t.sb=0x3003610
    W_={}
    f=open(out,'a')
    for q in pick:
        if q in done:continue
        k,gr,nn,ty,j,X,Y,sc,a1,a2=I[q];g.load_state(t.base)
        pre=b''
        if ty in('step','frame') and 0x4000<=a1<0x8000:pre=b'\x16'+H(a1)+H(a2)
        if ty=='obj' and a2 and a2<0x4000:pre=b'\x2a'+H(a2)
        if k not in W_:_,w,hh,col=W.grid(None,k);W_[k]=(w,hh,col)
        w,hh,col=W_[k];d=None;px,py=X,Y
        if ty in('obj','sign'):
            for dd,dx,dy in(('UP',0,1),('DOWN',0,-1),('LEFT',1,0),('RIGHT',-1,0)):
                a,b=X+dx,Y+dy
                if 0<=a<w and 0<=b<hh and col[b*w+a]==0:d,px,py=dd,a,b;break
        if ty=='frame':
            fr=[z for z in range(w*hh) if col[z]==0];z=fr[len(fr)//2] if fr else 0;px,py=z%w,z//w
        t.script(pre+b'\x39'+bytes([gr,nn,255])+H(px)+H(py)+b'\x27\x02')
        fm=0;r={'n':q,'it':[k,ty,j,hex(sc)]}
        while fm<600:
            g.run(20);fm+=20
            if fm>=120 and t.idle() and t.loc()==(gr,nn):break
        g.run(30);r['warp']=fm
        try:
            how='auto'
            if ty!='frame':
                how='direct'
                if t.idle():
                    if d:
                        g.hold(d);g.run(3);g.hold('none');g.run(14);g.press('A');g.run(8);g.hold('none')
                        if not t.idle():how='A'
                    if t.idle():t.start(sc)
                else:how='busy'
            r['how']=how;fm=0;calm=0;bat=0;c0=None
            lim=3600;kk=0
            while fm<lim:
                if t.idle() and not g.r8(0x201fdb4):g.run(14)
                else:
                    kk+=1;g.press('B' if (kk%7==0 and g.r8(0x201fdb4)) or (kk>120 and kk%5 and not g.r8(0x201fdb4)) else 'A');g.run(10)
                fm+=14
                if g.r8(0x201fdb4):
                    if not bat:bat=1;lim=22000
                    if g.r16(0x2000530+0x56)>1:g.w16(0x2000530+0x56,1)
                    g.w16(0x20002d8+0x56,g.r16(0x20002d8+0x58))
                v=g.r8(0x200416e)
                if t.idle() and not g.r8(0x201fdb4):
                    calm+=1
                    if calm>=6:break
                else:calm=0
            r.update(fr=fm,bat=bat,end=t.idle(),loc=t.loc(),pos=t.s.pos())
            sb=g.r32(t.sb);r['fl']=g.read(sb+FLG,0x140).hex();r['vr']=g.read(sb+FLG+0x140,0x200).hex();r['pt']=g.r8(0x20002d1) if 0 else 0
            c1=g.r16(0x2039e14);g.run(30);r['loop']=(g.r16(0x2039e14)-c1)&0xffff
            if not r['end'] or not r['loop']:r['ptr']=hex(g.r32(0x3001948+8));os.makedirs('sh/ev',exist_ok=True);g.shot('/home/claude/w/sh/ev/%s_%d.png'%(rom,q))
        except Exception as e:r['err']=repr(e)[:100]
        f.write(json.dumps(r)+'\n');f.flush()
