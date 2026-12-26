# 記事の画像と見出し画像を作る（ゲームの画面は整数倍だけで拡大し、縦横の比を変えない）
from PIL import Image,ImageDraw,ImageFont
B='/tmp/blog/'
def c(p,i):
    I=Image.open(p).convert('RGB');x,y=i%8*242,i//8*162;return I.crop((x,y,x+240,y+160))
S=dict(title=c(B+'e.png',7),start9=c(B+'start.png',8),start0=c(B+'start.png',0),field=c(B+'f.png',7),town=c(B+'f.png',9),
 bat=c(B+'bat.png',3),bat2=c(B+'bat.png',42),bat3=c(B+'bat.png',20),mega0=c('/tmp/h_Lmtmega_jp.png',1),mega1=c('/tmp/h_Lmtmega_jp.png',4),
 ring=c('/tmp/h_Lmtdep_jp.png',4),nobu=c(B+'boss.png',25),ar0=c(B+'arena.png',16),ar1=c(B+'arena.png',19),sol=c(B+'arena.png',27),
 ho=c('/tmp/h_Lmtarho_jp.png',0),hole=c(B+'hole.png',0),tag=c(B+'misc.png',3),nav=c(B+'e.png',30),ln=c('/tmp/h_Fln_jp.png',8),
 set1=c(B+'pg.png',1),set2=c(B+'pg.png',4),lug=c('/tmp/h_Lmtlug_jp.png',2))
def up(k,n):return S[k].resize((240*n,160*n),Image.NEAREST)
def pair(o,a,b):
    I=Image.new('RGB',(976,320),(255,255,255));I.paste(up(a,2),(0,0));I.paste(up(b,2),(496,0));I.save(o+'.png')
pair('p_start','start9','start0');pair('p_bat','bat','bat3');pair('p_field','field','town');pair('p_mega','mega0','mega1')
pair('p_nobu','ar0','ar1');pair('p_nobu2','ho','sol');pair('p_set','set1','set2');pair('p_nav','nav','ln');pair('p_hole','hole','tag')
pair('p_ring','ring','nobu');up('title',2).save('p_title.png')
W,H=2016,1204
g=Image.new('RGB',(1,H));st=[(0,(255,176,72)),(.16,(232,112,64)),(.42,(140,70,120)),(1,(44,26,66))]
for y in range(H):
    t=y/(H-1)
    for (a,p),(b,q) in zip(st,st[1:]):
        if a<=t<=b:
            u=(t-a)/(b-a);g.putpixel((0,y),tuple(round(m+(n-m)*u) for m,n in zip(p,q)));break
I=g.resize((W,H));d=ImageDraw.Draw(I)
F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=0)
d.text((36,14),'ポケットモンスター ハート＆ソウル レジェンズ',font=F(78),fill=(255,226,120),stroke_width=7,stroke_fill=(62,28,70))
d.text((40,122),'マップの上で そのまま戦う・メガシンカ・ヌシポケモン・ウルトラスペース',font=F(46),fill=(255,255,255),stroke_width=5,stroke_fill=(62,28,70))
y=216
def fr(x,y,w,h,col):d.rectangle((x-8,y-8,x+w+7,y+h+7),fill=col)
fr(24,y,1440,960,(255,206,84));I.paste(up('title',6),(24,y))
fr(1504,y,480,960,(150,84,190))
for i,k in enumerate(('bat3','ar0','mega1')):I.paste(up(k,2),(1504,y+320*i))
I.save('banner.png');print(I.size)
