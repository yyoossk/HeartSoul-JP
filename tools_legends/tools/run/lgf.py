import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
D9='/tmp/'
def key(g,c,n=20):
    if K.get(c):g.hold(K[c]);g.run(4);g.hold('none')
    g.run(n)
def film(tag,script=None,plan='',st='/tmp/rr_field_%s.ss',rom='jp',default='A',mx=300,cap=200,region=(0,0,240,160),step=20,need=2,hold=0,pre=None,mid=None,s2=None,tick=None,save=None):
    b=boot(rom,tag,st%rom if '%' in st else st);g=b.g
    if pre:pre(b)
    if script:b.script(script)
    if s2 is not None:
        g.run(120)
        if mid:mid(b)
        b.script(s2)
    I=[];seen=set();pi=0;last=None;same=0;W_=0;wait=0;p='/tmp/_l%s%s.png'%(tag,rom)
    try:
        for n in range(mx*6):
            g.run(step);g.shot(p);im=Image.open(p).convert('RGB');q=hashlib.md5(im.crop(region).tobytes()).digest()
            same=same+1 if q==last else 0;last=q;wait+=1
            if same>=need-1 or wait>(300//step if hold else 14):
                if im.getcolors(3) and wait<30:continue
                if q not in seen:seen.add(q);I.append(im.copy())
                if hold and same*step<hold and wait*step<300:continue
                c=plan[pi] if pi<len(plan) else default[(pi-len(plan))%len(default)]
                if c=='W':
                    a=im.getpixel((226,150));b_=im.getpixel((20,152));t=im.getpixel((226,118))
                    if min(a)>225 and max(b_)<130 and min(t)>225:pi+=1;same=0;last=None;wait=0;continue
                    c='A';pi-=1;W_+=1
                    if W_>150:break
                pi+=1;wait=0;same=0
                if c=='!' or pi>mx or len(I)>=cap:break
                if tick:tick(b,pi)
                if K.get(c):g.hold(K[c]);g.run(4);g.hold('none')
    except Exception as e:print('!!',tag,repr(e))
    if save:g.save_state(save)
    try:g.close()
    except Exception:pass
    try:os.remove('/tmp/tour_%s_%s.gba'%(tag,rom))
    except OSError:pass
    print(tag,rom,'枚',len(I),'キー',pi,flush=True)
    I=I or [Image.new('RGB',(240,160))]
    o=Image.new('RGB',(8*242,((len(I)+7)//8)*162))
    for i,x in enumerate(I):o.paste(x,(i%8*242,i//8*162))
    o.save('/tmp/h_L%s_%s.png'%(tag,rom))
