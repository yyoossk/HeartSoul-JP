"""踏むと始まる場面を、変数をそろえてから本当に踏んで確かめる
使い方: python3 tools/scene.py ロム 状態の名前 出力の名前 マップ名の一部...   → sh/scene_<出力>_<番号>.png"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from PIL import Image
import shutil
rom,src,tag=sys.argv[1:4]
for e in('ss','pkl'):shutil.copy('/tmp/adv_%s_last.%s'%(src,e),'/tmp/adv_%s_last.%s'%(tag,e))
b=Bot(rom,None,tag);n=0
for k in list(MP):
    if not any(x in k for x in sys.argv[4:]) or not k.endswith('_hns'):continue
    try:m=getmap(MP[k])
    except Exception:continue
    seen=set()
    for s in m.step:
        if s['s']<0x8000000 or s['v']<0x4000 or (s['v'],s['c'],s['s']) in seen:continue
        seen.add((s['v'],s['c'],s['s']))
        b.load('last');b.settle(20000,'A');b.snap()
        X,Y=s['x'],s['y'];P=None
        for d,(dx,dy) in DV.items():
            x,y=X-dx,Y-dy
            if 0<=x<m.w and 0<=y<m.h and not m.g[y*m.w+x]>>10&3 and (x,y) not in m.wt and not any((t['x'],t['y'])==(x,y) for t in m.step):P=(d,x,y);break
        if not P:print('立てない',k,X,Y);continue
        d,x,y=P;V=struct.pack('<2H',s['v'],s['c'])
        b.script(b'\x16'+V+bytes([0x39,*MP[k],0xff])+struct.pack('<2h',x,y)+b'\x27\x02');b.run(260);b.settle()
        b.script(b'\x16'+V+b'\x02');b.run(10)
        I=[];ok=False;b.g.hold(d);b.run(14);b.g.hold('none')
        for i in range(260):
            b.run(20);p='/tmp/_sc_%s.png'%tag
            if i%6==2 and len(I)<48:b.g.shot(p);I.append(Image.open(p).convert('RGB').copy())
            if not b.busy():
                b.run(60)
                if not b.busy():ok=True;break
            if b.g.r8(0x201fdb4) and 'win' in tag:b.settle()
            else:b.press('A',10)
        bad=b.g.read(0x6010000,0x6000).count(bytes.fromhex('fbffffba')*8)>8
        c=Image.new('RGB',(8*240,max(1,(len(I)+7)//8)*160))
        for i,q in enumerate(I):c.paste(q,(i%8*240,i//8*160))
        c.save('/home/claude/w/sh/scene_%s_%d.png'%(tag,n))
        print(n,k,(X,Y),hex(s['v']),s['c'],hex(s['s']),'枚',len(I),'終わった' if ok else '!! 終わらない','!! 絵' if bad else '',NM.get(b.where()),b.pos(),flush=True);n+=1
