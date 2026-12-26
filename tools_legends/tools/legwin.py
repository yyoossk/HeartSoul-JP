"""ルギア・ホウオウ・アルセウスに最後まで勝つ／捕まえる: python3 tools/legwin.py ロム 状態 0|1|2 win|catch
よけるアリーナは、ハートを満タンに保って本当に操作して勝つ。そのあとの戦闘は相手のHPを1にして倒すか、マスターボールを投げる"""
import sys
how=sys.argv[4];argv=sys.argv[:]
src=open('/home/claude/w/tools/legend.py').read().split("n=0\nwhile n<900")[0].replace("tag='lg%s%d'%(rom,i)","tag='lw%s%d%s'%(rom,i,how)").replace("b.script(b'\\x16'+V+bytes","b.script(b'\\x44'+struct.pack('<2H',4,9)+b'\\x16'+V+bytes",1)
exec(src)
from catch import aim
import hs2lib as L
g=b.g;seen=0;ar=0;res=0;lastf=None;t0=0
def box():return bytes(g.read(0x20002d8,600))
n=0;idle=0;stage=[];bt=0;log=[]
while n<6000:
    n+=1;z=g.r8(0x201fdb4);p=g.r32(0x300261c);inA=0x2000000<=p<0x2040000
    if inA:
        if not ar:print('アリーナ開始',n,flush=True)
        ar+=1
        if g.r8(p+0x9a):g.w8(p+0x9a,5)
        x=(g.r8(p+5),g.r8(p+0xf0),g.r8(p+0xef),g.r8(p+0xf5) )
        if x!=lastf:log.append((n,)+x);lastf=x
        if n%60==0 and len(I)<120:sh()
        b.press('A',5);continue
    if ar and not res:res=1;print('アリーナ終わり',n,log[-6:],flush=True);sh()
    if z:
        bt+=1
        if bt==1:print('戦闘開始',n,'相手',g.r8(0x2000530+0x54),g.r16(0x2000530+0x58),flush=True)
        m=g.r16(0x20002d8+0x58);g.w16(0x20002d8+0x56,m) if m else 0
        if how=='win' and g.r16(0x2000530+0x56)>1:g.w16(0x2000530+0x56,1)
        if how=='catch' and bt>25 and bt%12==0:aim(b.s);b.run(120);sh()
        elif how=='win':b.press('B' if bt%9==0 else 'A',14)
        else:b.press('A' if bt<20 else 'B',14)
        if bt%8==0 and len(I)<160:sh()
        continue
    if bt and n%4==0 and len(I)<200:sh()
    if not b.busy():
        b.run(60)
        if not b.busy():
            idle+=1
            if bt or idle>25:break
            if not b.move('UP',False):b.press('A',20)
            continue
    b.press('A' if how=='win' or not bt or n%3==0 else 'B',14)
b.run(120);sh();mv=[b.move(d) for d in('DOWN','UP','LEFT','RIGHT')];b.settle();sh();b.snap()
print('ボックス',L.count(b.s),'連れて歩く数',end=' ') if 0 else None
print(i,how,'アリーナ',ar,'戦闘',bt,'終わった' if n<6000 else '!! 終わらない',NM.get(b.where()),b.pos(),'動ける',any(mv),'変数',hex(b.var(v)),'手持ち',[hex(q) for q in b.party()],'busy',b.busy())
c=Image.new('RGB',(10*240,(len(I)+9)//10*160))
for j,q in enumerate(I):c.paste(q,(j%10*240,j//10*160))
c.save('/home/claude/w/sh/%s.png'%tag);g.save_state('/tmp/%s.ss'%tag)
