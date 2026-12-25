# タイトル画面のロゴ：HeartSoul-JP のロゴと題字 ＋「レジェンズ」
import numpy as np,struct
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/heartsoul-jp/graphics/title_screen/hns/'
def rgba(n):
    a=Image.open(D+n);x=np.array(a);p=np.array(a.getpalette()+[0]*768,np.uint8)[:768].reshape(-1,3)
    return np.dstack([p[x],np.where(x==x[0,0],0,255).astype(np.uint8)]),x
def legends():
    f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',14,index=0)
    m=Image.new('1',(80,22),0);d=ImageDraw.Draw(m);x=3
    for c in 'レジェンズ':
        d.text((x,-1),c,fill=1,font=f);x+=int(f.getlength(c))-(3 if c in'ェ' else 1)
    m=np.array(m);o=np.zeros(m.shape+(4,),np.uint8)
    ed=np.zeros_like(m)
    for dy in(-1,0,1,2):
        for dx in(-1,0,1):ed|=np.roll(np.roll(m,dy,0),dx,1)
    o[ed]=(64,24,64,255);ys=np.nonzero(m.any(1))[0];t,b=ys[0],ys[-1]
    G=[(255,248,216),(248,224,152),(240,192,104),(232,152,72)]
    for y in range(t,b+1):o[y][m[y]]=G[min(3,(y-t)*4//(b-t+1))]+(255,)
    ys,xs=np.nonzero(o[...,3]);return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
def compose():
    cv=np.zeros((160,240,4),np.uint8)
    def put(a,x,y):
        h,w=a.shape[:2];k=a[...,3]>0;cv[y:y+h,x:x+w][k]=a[k]
    lo,_=rgba('pokemon_logo.png');lo=lo[4:57,5:178]
    v,_=rgba('emerald_version.png');v=np.concatenate([v[:32],v[32:]],1)[2:28,3:125]
    l=legends()
    put(lo,34,0);w=122+4+l.shape[1];x=(240-w)//2;put(v,x,50);put(l,x+126,50+26-l.shape[0]-1)
    return cv
def build(M,base=186):
    cv=compose();c=(cv[...,:3].astype(int)>>3);key=c[...,0]|c[...,1]<<5|c[...,2]<<10
    op=cv[...,3]>0;cols=sorted(set(key[op]));assert len(cols)<=255-base,len(cols)
    ix=np.zeros((160,240),np.uint8)
    for i,k in enumerate(cols):ix[op&(key==k)]=base+i
    tiles={};data=[];mp=bytearray(M[0x109796c:0x109796c+0x800])
    for i in range(1024):struct.pack_into('<H',mp,2*i,0)
    zero=600
    for ty in range(20):
        for tx in range(30):
            t=ix[ty*8:ty*8+8,tx*8:tx*8+8].tobytes()
            if not any(t):n=0
            else:
                if t not in tiles:q=602+len(data);tiles[t]=q if q<768 else q+64;data.append(t)
                n=tiles[t]
            struct.pack_into('<H',mp,2*(ty*32+tx),n)
        for tx in(30,31):struct.pack_into('<H',mp,2*(ty*32+tx),0)
    for ty in range(20,32):
        for tx in range(32):struct.pack_into('<H',mp,2*(ty*32+tx),0)
    # 768-831 番は BG の地図が入る場所（あとから上書きされる）
    b=b''.join(data[:166])+(bytes(64*64) if len(data)>166 else b'')+b''.join(data[166:]);assert 602*64+len(b)<=0x10000
    return cols,b,bytes(mp)
if __name__=='__main__':
    M=open('/home/claude/w/out/m9.gba','rb').read();c,d,m=build(M);print(len(c),len(d)//64)
    a=compose();bg=np.zeros((160,240,3),np.uint8);bg[:]=(30,50,90);k=a[...,3]>0;bg[k]=a[k][:,:3]
    Image.fromarray(bg).crop((0,0,240,90)).resize((960,360),0).save('/home/claude/w/sh/z.png')
