def p16(o,old,new):
    assert bytes(R[o:o+len(old)//2])==bytes.fromhex(old),(hex(o),bytes(R[o:o+len(old)//2]).hex())
    R[o:o+len(new)//2]=bytes.fromhex(new)
# GetStringWidth isJapanese=1
p16(0x2cd7f0,'0023002400259846'+'0093','002400250094012398 46'.replace(' ',''))
# AddTextPrinter japanese=1
p16(0x314ca8,'4022','6022') if bytes(R[0x314ca8:0x314caa]).hex()=='4022' else print('ATP',bytes(R[0x314ca0:0x314cb4]).hex())
# spacer
for o,r in((0x2cb828,0x23),(0x1b7d44,0x22),(0x1bfe60,0x20),(0x1c48fa,0x21),(0x25ef1a,0x22),(0x25ef28,0x23),(0x2846b8,0x22),(0x314b08,0x23),(0x304f02,0x22),(0xbe0c4,0x21),(0x30e4a2,0x21),(0x30e530,0x21)):
    p16(o,'77%02x'%r,'f6%02x'%r)
# fonts
jb=byname(syms('jp.sym'))
for n,o in(('gFontNormalJapaneseGlyphs',0x105a784),('gFontSmallJapaneseGlyphs',0x1066984),('gFontShortJapaneseGlyphs',0x107af84),('gFontShortJapaneseGlyphWidths',0x107ad84)):
    a,z,_=jb[n];R[o:o+z]=J[a-0x8000000:a-0x8000000+z]
# ---- naming screen
import hook
def sj(n):
    a,z,_=jb[n];return J[a-0x8000000:a-0x8000000+z]
kb=sj('sKeyboardChars');open('hook/chars.inc','w').write('static const u8 sKb[]={%s};'%','.join(map(str,kb)))
wt=[struct.unpack_from('<I',M,0xce0e34+8*i)[0] for i in range(13)]
open('hook/wfn.inc','w').write('\n'.join('#define F%d %#x'%(i,v) for i,v in enumerate(wt)))
base=(FREE[0]+15)&~15
import tiny;open('hook/tiny.inc','w').write(tiny.tables(M))
open('hook/msg.inc','w').write('\n'.join('static const u8 %s[]={%s};'%(n,','.join(map(str,enc(t)))) for n,t in(('sIllEnd','{FD02}の　イリュージョンが\\nとけた！'),('sBlade','{FD02}は　ブレード\\nフォルムに　チェンジ！'),('sShield','{FD02}は　シールド\\nフォルムに　チェンジ！'))))
hb,hs=hook.build(base+0x8000000)
FREE[0]=base;alloc(hb,16)
xp=alloc(sj('sPageColumnXPos'),4)
R[0xd1bc94:0xd1bc97]=b'\x10\x10\x10'
p16(0x1d13a4,'d200','1201')
R[0x1d13e4:0x1d13e8]=struct.pack('<I',xp+0x8000000-0x40)
R[0x1d1ca8:0x1d1cac]=struct.pack('<I',hs['KbHook']|1)
def bl(src,dst):
    o=(dst-(src+4))>>1;return struct.pack('<HH',0xF000|(o>>11&0x7ff),0xF800|(o&0x7ff))
assert R[0x1d1b5e:0x1d1b60]==b'\x08\x47'
p16(0x1d1b88,'db005b189e5c','000000000000')
R[0x1d1b88:0x1d1b8c]=bl(0x1d1b88,0x1d1b5e);R[0x1d1b8c:0x1d1b8e]=b'\xc0\x46'
# nickname 5
tt=enc('{FD02}の　ニックネームは？')
i=R.find(tt)
print('nick title',hex(i))
if i>0:
    for r in refs(bytes(R),0x8000000+i):
        print('tmpl',hex(r),bytes(R[r-8:r]).hex())
        if R[r-7]==12:R[r-7]=5
# ---- graphics
SK=('rectangle_cursor','bag.gbapal','press_start','fonts/normal','fonts/small','fonts/short')
G='/home/claude/heartsoul-jp/';ngf=0
for n,la,lb,h in pickle.load(open('gfx.pkl','rb')):
    if any(k in n for k in SK):continue
    if 'battle_interface/hns/' in n:pass
    elif 'battle_interface/status' in n:continue
    b=open(G+n,'rb').read()
    for o in h:
        if len(b)<=la:R[o:o+la]=b+bytes(la-len(b))
        else:
            q=alloc(b,4);rs=[r for r in refs(M,o+0x8000000)]
            if not rs:print('noref',n)
            for r in rs:R[r:r+4]=struct.pack('<I',q+0x8000000)
        ngf+=1
print('gfx',ngf)
# ---- challenge menu: choices start at x=88 (kana are wider)
p16(0x1010fc,'5e3d','6e3d');p16(0x101108,'6830','5830')
for o in(0x1011c8,0x10129e,0x1012e4):p16(o,'6821','5821')
# ---- start menu clock window: 8 tiles wide
assert R[0xe2748f]==6;R[0xe2748f]=8
# ---- folded first characters of strings reached through a base pointer
fx={int(k,16):v for k,v in json.load(open('fold2.json')).items()}
fx.update({0x188852:0xca7d54,0x1a67ee:0xcca988,0x2e6b28:0x115b914,0x2e6c54:0x115b914,0x638ec:0xa5c5fc,0x63932:0xa5c604,0x639a0:0xa5c60c,0x2ef506:0x115c220,0x2ff962:0x117ae4c})
fx[0x2dd3e6]=M.index(enc('NAME: ',eos=False))
for o,a in fx.items():
    assert M[o]==M[a],hex(o);R[o]=R[a]
R[0xcd066]=0xFF   # plural "s"
# ---- keyboard text of the third page
eb=byname(syms('en.sym'))
ea=eb['sNamingScreenKeyboardText'][0]&0x1ffffff;ja=jb['sNamingScreenKeyboardText'][0]&0x1ffffff
for i in range(12):
    pe=struct.unpack_from('<I',E,ea+4*i)[0]&0x1ffffff;pj=struct.unpack_from('<I',J,ja+4*i)[0]&0x1ffffff
    be=E[pe:E.index(b'\xff',pe)+1];bj=J[pj:J.index(b'\xff',pj)+1]
    hits=[];p=M.find(be)
    while p>=0:
        rr=[r for r in refs(M,p+0x8000000) if 0x300000<r]
        hits+=rr;p=M.find(be,p+1)
    if not hits:print('kbtext miss',i);continue
    q=alloc(bj,1)
    for r in hits:R[r:r+4]=struct.pack('<I',q+0x8000000)

# ---- narrow digits: width table + glyph drawing
for i in range(13):
    if wt[i]:R[0xce0e34+8*i:0xce0e38+8*i]=struct.pack('<I',hs['W%d'%i]|1)
import subprocess
X=hook.X
subprocess.check_call([X+'as','-mcpu=arm7tdmi','-o','hook/near.o','hook/near.s']);subprocess.check_call([X+'objcopy','-O','binary','hook/near.o','hook/near.bin'])
nb=open('hook/near.bin','rb').read()
# room for it: original text of a sentence that has been moved elsewhere
near=next((a+3)&~3 for a,l in moved if l>=len(nb)+8 and 0x380000<a<0x600000)
R[near:near+len(nb)]=nb
for o in(0x2d044c,0x2d0534,0x2d0548,0x2d055c,0x2d059a,0x2d05d8,0x2d05ec,0x2d0600,0x2d063e):
    p16(o,'2323e35c9b06','2323e35c9b06')
    assert R[o+7] in(0xd4,0xd5),hex(o)
    R[o:o+4]=bl(o,near);R[o+4:o+6]=b'\xc0\x46'
    R[o+4:o+6]=b'\x00\x2b'   # cmp r3,#0
# ---- Lv sign
p16(0x717c4,'3423','f523')
for o in(0xaf06fc,0xdd256c):
    assert R[o]==0x34;R[o]=0xF5
for o in(0x11c056,0x24e2fc,0x284a64):
    assert R[o]==0xCC;R[o]=0x0B   # 0xFF34 -> 0xFFF5

# ---- 小さい字（バトルの表示）
def ven(o,t):
    assert o%4==0
    R[o:o+16]=bytes.fromhex('7847c046')+struct.pack('<3I',0xE59FC000,0xE12FFF1C,t|1)
def endof(o):pass
for o,n in((0x319604,'TinyA'),(0x14e444,'TinyB'),(0x207dcc,'TinyDec'),(0x2081e0,'TinyEnc'),(0x14e138,'TinyEnc'),(0x20e028,'FitText')):ven(o,hs[n])
TL=0x2081f0;ven(TL,hs['TinyLen'])
TB=0x208210
for o in(0x14e4e6,0x151878,0x151890,0x151a3e,0x15203c,0x1e7a4a,0x207e64,0x207ffa,0x208010,0x23fdb6,0x23fe04,0x23fe38,0x240210,0x2402a8,0x303fec,0x309f8e,0x309fa6,0x30a06a,0x30a15a,0x30a2da,0x30a2f0,0x30a3ce,0x30a400,0x30a464,0x30a4ce,0x30a4e8,0x30a518,0x30a536,0x30a560,0x30a586,0x30a68e,0x30bab8,0x30bb28):
    assert bytes(R[o:o+4])==bl(o,0x21e0),hex(o)
    R[o:o+4]=bl(o,TL)
import re as _re
FD=set()
for l in open('hud.txt',encoding='utf8').read().split('\n'):
    if not l:continue
    a,s=l.split('|',1);a=int(a,16);e=M.find(b'\0',a);b=tiny.enc(s) if a not in tiny.WORDS else bytes([tiny.ESC,tiny.WID[tiny.WORDS[a]]]);assert len(b)<=e-a,l
    # 途中から参照される文字列は後ろをそのまま残す
    ins=[v for v in range(a+1,e) if refs(M,0x8000000+v)] if e-a>5 else []
    ins=[v for v in ins if v in(0x127c764,0x127c7cc,0x127c91c)]
    if ins:
        k=ins[0]-a;q=(tiny.enc(s.split('  B:')[0]) if 'B:' in s else b)
        if 'B:' in s:q=q.ljust(k,b' ');R[a:a+k]=q[:k];assert len(q)==k,l
        else:v=alloc(b+b'\0',1);[R.__setitem__(slice(r,r+4),struct.pack('<I',v+0x8000000)) for r in refs(M,0x8000000+a)]
        continue
    if a==0x127c91c:R[a:a+5]=(b+b'\0').ljust(5,b'\0')[:5];continue
    R[a:e]=b.ljust(e-a,b'\0')
    # 先頭の文字がコードに埋めこまれている所
    for r in refs(M,0x8000000+a):
        if r>=0x340000:continue
        lo=max(0,r-0x420)&~1
        for i in md.disasm(M[lo:r+4],lo):pass
        for p in range(max(0,(r-1024))&~1,r,2):
            h=struct.unpack_from('<H',M,p)[0]
            if h>>11==9 and ((p+4)&~3)+(h&255)*4==r:
                for q in range(p-16,p+18,2):
                    g=struct.unpack_from('<H',M,q)[0]
                    if g>>11 in(4,6) and g&255==M[a] and b[0]!=M[a]:
                        nx=[struct.unpack_from('<H',M,q+2*z)[0] for z in range(1,8)]
                        if any(x>>11==0xe for x in nx) or abs(q-p)<=4:
                            if q not in FD:print('  fold',hex(q),hex(p),M[a:e],s)
                            FD.add(q);R[q]=b[0]
print('hud folds',len(FD))

# 2行に分ける位置を文字の幅で決める・2行目を下げる
TS=0x208200;ven(TS,hs['TinySplit'])
q=0x30a210
for h in(0x46a2,0x1c08):R[q:q+2]=struct.pack('<H',h);q+=2
R[q:q+4]=bl(q,TS);q+=4
for h in(0x4684,0x4688,0x1c21,0x3179,0xE000|(((0x30a256-(q+4+4))>>1)&0x7ff)):R[q:q+2]=struct.pack('<H',h);q+=2
q=0x208522;T2=0x208220;ven(T2,hs['Tiny2'])
for h in(0x1c28,0x3654,0x1c31):R[q:q+2]=struct.pack('<H',h);q+=2
R[q:q+4]=bl(q,T2);q+=4
R[q:q+2]=struct.pack('<H',0xE000|(((0x208580-(q+4))>>1)&0x7ff))
p16(0x309fde,'0921','0b21')
p16(0x309fc2,'0d33','0f33')
p16(0x30a30a,'0d33','0f33')
# 矢印（かなと同じ番号）
R[0x117ed1c:0x117ed23]=bytes.fromhex('fc136efc167cff')
for a,b in((0xaf0728,'fc167cfc15ff'),(0xaf072c,'fc1679fc15ff'),(0xaf0730,'fc167afc15ff')):
    assert M[a+1]==0xFF;b='fc16%02xfc15ff'%M[a]
    v=alloc(bytes.fromhex(b),1);rr=[r for r in refs(M,0x8000000+a) if r<0x332000];print('arrow',hex(a),[hex(x) for x in rr])
    for r in rr:R[r:r+4]=struct.pack('<I',v+0x8000000)
for a in(0xdf72c8,0x117f330):R[a]=0xF6

# タイプの札を上下に1ドットずつ広げる
p16(0x207e6c,'2100','611e');p16(0x207e70,'0723','0923')

# 先頭の文字がコードに埋めこまれている所（残り）
import json as _j
EVO=[(0x1277eef,'f5ff')]
nf=0
R[19365616:19365619]=bytes.fromhex('f5ffff')
_ms=_j.load(open('m9s2.json'))
_all=[(int(h,16),v[2]) for h,v in _ms.items()]+[(19365616,refs(M,0x8000000+19365616))]
for a,rf in _all:
    if a in(0xcc8bc8,0x1179024):continue
    for r in rf:
        if r>=0x332000 or r%4:continue
        v=struct.unpack_from('<I',R,r)[0]-0x8000000
        if not 0<=v<len(R) or R[v]==M[a]:continue
        for p in range(max(0,r-1024)&~1,r,2):
            x=struct.unpack_from('<H',M,p)[0]
            if x>>11==9 and ((p+4)&~3)+(x&255)*4==r:
                for q in range(p-24,p+26,2):
                    g=struct.unpack_from('<H',R,q)[0]
                    if g>>11 in(4,6) and g&255==M[a] and M[q]==R[q]:
                        rr=g>>8&7;nx=[struct.unpack_from('<H',R,q+2*z)[0] for z in range(1,14)]
                        if any((y>>11==0xe or y>>9==0x2a) and y&7==rr for y in nx):
                            nf+=1;R[q]=R[v]
                            if g>>11==6:print('  adds',hex(q),hex(a))
print('fold3',nf)
# タッグバトルの文（2行に分ける・表示の長さ）
TG=0x208280;ven(TG,hs['TagSplit'])
assert bytes(M[0x152bd8:0x152bdc]).hex()=='3a2c47d9'
R[0x152bd8:0x152bdc]=bytes.fromhex('281c6946');R[0x152bdc:0x152be0]=bl(0x152bdc,TG);R[0x152be0:0x152be2]=struct.pack('<H',0xE000|(((0x152c38-0x152be4)>>1)&0x7ff))
for o in(0x152c40,0x152c4a):
    assert bytes(R[o:o+4])==bl(o,0x21e0);R[o:o+4]=bl(o,TL)
_v=alloc(tiny.enc('バッグ')+b'\0',1);R[0x152818:0x15281c]=struct.pack('<I',_v+0x8000000);assert R[0x1527a8]==0xd8;R[0x1527a8]=0xd6
# 砂の上から横向きの階段をななめに走ると止まる（足あとの向きの表に、ななめの向きがない）
for t_,n_ in((0xbf9fa0,3),(0xbfa160,1)):
    e_=struct.unpack_from('<5I',M,t_);v_=alloc(struct.pack('<9I',*e_,e_[3],e_[4],e_[3],e_[4]),4)
    q_=[a for a in range(0xbfa000,0xbfb000,4) if struct.unpack_from('<I',M,a)[0]==0x8000000+t_ and struct.unpack_from('<I',M,a+12)[0]==0x8178329]
    assert len(q_)==n_,(hex(t_),q_)
    for a in q_:R[a:a+4]=struct.pack('<I',v_+0x8000000)
# 名前の中の空白が「ぐ」になる（英語版の 0x39 は改行しない空白）
assert bytes(M[0x321870:0x321872])==b'\x39\x33';R[0x321870:0x321872]=b'\xc0\x46'
TC=0x208230;ven(TC,hs["TinyCtr"])
for o in(0x240162,0x23ff58):assert bytes(R[o:o+4])==bl(o,0x319604);R[o:o+4]=bl(o,TC)
for o in(0x1a12e6,0x25eed6,0x318468,0x18b528,0x11aecc):
    if R[o]==0xAD:R[o]=0xB8
    else:print("dot",hex(o),bytes(R[o:o+2]).hex())
_t=enc('どんな　ちょうせんを　する')[:-1];_i=R.find(_t);_e=R.find(b'\xff',_i)
_b=bytes(R[_i:_e]);print('ask',hex(_i),_b.hex(),[hex(x) for x in refs(bytes(R),0x8000000+_i)])
_v=alloc(_b.replace(b'\xac\xfb',b'\xac'+b'\0'*9+b'\xfb',1)+b'\xff',1)
for r in refs(bytes(R),0x8000000+_i):R[r:r+4]=struct.pack('<I',_v+0x8000000)

# ---- タイトル画面のロゴ
import title
_c,_d,_m=title.build(M)
assert len(_d)%4==0
for lit,src in((0x2d20b0,0x1135b6c),(0x2d21fc,0x1140aec)):
    v=alloc(M[src:src+602*64]+_d,4)
    for r in refs(M,0x8000000+src):R[r:r+4]=struct.pack('<I',v+0x8000000)
R[0x2d2b50:0x2d2b54]=struct.pack('<I',0x80000000|(602*64+len(_d))//2)
v=alloc(_m,4)
for r in refs(M,0x910796c-0x70000):R[r:r+4]=struct.pack('<I',v+0x8000000)
for pb in(0x113576c,0x113596c):
    for i,k in enumerate(_c):struct.pack_into('<H',R,pb+2*(186+i),k)

# にげる・バッグの見出し・ずかんの進化の字の位置
p16(0x1e802a,'d820','d220')
assert bytes(R[0x1d8cd4:0x1d8cd8])==b'BAG\0';R[0x1d8cd4:0x1d8cd7]=tiny.enc('バッグ')
p16(0x32a794,'00210020','0920c046');R[0x32a798:0x32a79c]=bytes.fromhex('c046c046')
TN=0x208240;ven(TN,hs['NameMax'])
assert bytes(R[0x30a3be:0x30a3c2]).hex()=='2c3b0293'
R[0x30a3be:0x30a3c2]=bl(0x30a3be,TN)
V1=0x208250;ven(V1,hs['FoeStatus']);V2=0x208260;ven(V2,hs['MyStatus']);V3=0x208270;ven(V3,hs['FitLen'])
assert R[0x30a374+1]==0x4a
R[0x30a374:0x30a376]=b'\x20\x1c';R[0x30a376:0x30a37a]=bl(0x30a376,V1);R[0x30a37a:0x30a37c]=struct.pack('<H',0xE000|(((0x30a1ec-0x30a37e)>>1)&0x7ff))
assert bytes(R[0x1e7a9c:0x1e7aa0]).hex()=='00d0cde3';R[0x1e7a9e:0x1e7aa0]=b'\xc0\x46'
assert bytes(R[0x1e7ae0:0x1e7ae4])==bl(0x1e7ae0,0x319604);R[0x1e7ae0:0x1e7ae4]=bl(0x1e7ae0,V2)
ven(0x20e0b4,hs['FitLen'])

# ==== 元パッチのバグの修正 ====
# 1d8004 の本体（BName に置きかえて使わなくなる）を中継の置き場にする
_sl=[0x1d8014+16*i for i in range(12)]+[0x207ddc+16*i for i in range(6)]
def rebl(sites,old,name):
    t=_sl.pop(0);assert t+16<=0x1d80dc or 0x207ddc<=t<=0x207e3c;ven(t,hs[name])
    for o in sites:
        assert bytes(R[o:o+4])==bl(o,old),hex(o);R[o:o+4]=bl(o,t)
ven(0x1d8004,hs['BName'])
rebl((0x13013a,0x130168,0x130358),0x123a64,'SheetLoad')
rebl((0x1f4e9e,0x1f5aa6,0x1f5ba2,0x1f5cac,0x1f5e98,0x1f5f8a),0x1e8b58,'DeductPP')
rebl((0x1f1584,0x1f2cc6),0x1e8de4,'Revert')
rebl((0x1e6b56,0x1e6cea,0x1e6d0c),0x26883c,'MonDataD')
rebl((0x1e6cf4,0x1e6cfe),0x1de200,'GenderD')
rebl((0x1e7778,0x1e7786),0x1df4e4,'TypeD')
rebl((0x139046,0x139c98,0x1470d8),0x146f6c,'MonGfx')
rebl((0x1f12c4,0x1f069a),0x26883c,'SendSp')
rebl((0x1f3398,),0x1dde60,'MapBackBlack')
rebl((0x1f99d2,0x1f9cc8,0x1fa2f6),0x1dde60,'MapBack')
rebl((0x1da57a,),0x196698,'MapPal')
rebl((0x1da5a4,),0x244fa4,'MapPalEnd')
rebl((0x1e94dc,),0x240800,'PickOpen')

# 複数の英語の s を付けない（ボールなど）
p16(0x1aa436,'e7230b7018334b70481c','ff230b7018334b70081c')
R[0x1aa43c:0x1aa43e]=b'\xc0\x46';R[0x1aa43a:0x1aa43c]=b'\xc0\x46'

# 「ふらふら」の札がレベルの字に重ならないようにする
assert bytes(R[0x30a430:0x30a432])==b'\xd3\x20';R[0x30a430]=0xD3-11

# 会話入力の「あいうえおモード」を五十音で引けるようにする
import kana
kana.build(M,R,alloc,enc,byname(syms('en.sym')),E)

# 1文字目だけ命令の中に書かれている文（fold.py が見つけられなかった所）。調べ方：tools/firstch.py
for o,old,t in((0x203668,0xd3,0xd90aa4),(0x203400,0xc3,0xd90a8c),(0x188848,0xd1,0xca7d4c),(0x2e473a,0xc7,0x1152848),(0x2e4752,0xc7,0x1152848),(0x2e47b0,0xc7,0x1152848),(0x2e47c2,0xc7,0x1152848),
    (0x1a6bba,0xcf,0x94f94b),(0x1e1920,0xc9,0x92b0c4),(0x1e1520,0xbb,0xd875d0),(0xf845c,0xbd,0xad0b3c),(0xf885e,0xbd,0xad0b3c)):
    assert R[o]==old==M[t] and R[o+1]>>3 in(4,6) and R[t]!=M[t],hex(o);R[o]=R[t]
R[0xd90b7c]=0xEF   # 伝説のポケモンに負けたあとの選ぶ画面の矢印（0x7C は日本語の字では「ワ」）

import uifix
uifix.apply(M,R,alloc,p16,tiny,enc)
