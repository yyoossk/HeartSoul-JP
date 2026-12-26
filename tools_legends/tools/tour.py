"""決めた手順で画面を順番に開いて、日本語版と元の英語版を並べた写真を作る
使い方: python3 tools/tour.py 名前...   → /tmp/tour_<名前>_N.png（上が日本語版、下が元）"""
import sys,os,struct,hashlib,shutil;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from PIL import Image
K={'A':'A','B':'B','U':'UP','D':'DOWN','L':'LEFT','R':'RIGHT','S':'START','E':'SELECT','l':'L','r':'R','.':None}
def h16(v):return struct.pack('<H',v)
def sv(v,x):return b'\x16'+h16(v)+h16(x)
def sp(n):return b'\x25'+h16(n)
def boot(rom,tag,st):
    p='/tmp/tour_%s_%s.gba'%(tag,rom);shutil.copy('/home/claude/w/out/%s.gba'%rom,p)
    from walk import W
    b=Bot.__new__(Bot);b.rom,b.tag=rom,'tour%s%s'%(tag,rom)
    b.s=W(p,b.tag,None);b.g=b.s.g;b.fr=0;b.log=open('/dev/null','w');b.g.load_state(st);b.g.run(10);return b
def stable(g,mx=420,mn=8):
    p=None;k=0
    for i in range(mx//10):
        g.run(10);q=hashlib.md5(g.read(0x6000000,0x10000)+g.read(0x5000000,0x400)+g.read(0x7000000,0x400)).digest()
        k=k+1 if q==p else 0;p=q
        if k>=2 and i>=mn//10:return
def tour(name,st,script,keys,pre=None,cap=True,mx=300):
    """keys: 文字の並び。'(' から ')' までは写真を撮らない"""
    out=[];I=[]
    for rom in('jp','m9'):
        b=boot(rom,name,st%rom if '%' in st else st);g=b.g;L=[]
        if pre:pre(b)
        if script:b.script(script)
        def shot():
            p='/tmp/_t_%s.png'%name;g.shot(p);L.append(Image.open(p).convert('RGB').copy())
        try:
            if 1:stable(g,600,120);shot()
            q=False
            for c in keys:
                if c=='(':q=True;continue
                if c==')':q=False;shot();continue
                if K[c]:g.hold(K[c]);g.run(4);g.hold('none')
                stable(g,mx if not q else 60)
                if not q:shot()
        except Exception as e:print('!!',name,rom,e)
        I.append(L)
        try:g.close()
        except Exception:pass
        os.remove('/tmp/tour_%s_%s.gba'%(name,rom))
    n=max(map(len,I));per=40;F=[]
    for s in range(0,n,per):
        m=min(per,n-s);im=Image.new('RGB',(8*242,((m+7)//8)*324))
        for i in range(m):
            for r in(0,1):
                if s+i<len(I[r]):im.paste(I[r][s+i],(i%8*242,i//8*324+160*r))
        f='/tmp/tour_%s_%d.png'%(name,s//per);im.save(f);F.append(f)
    print(name,n,F,flush=True)
