# 小さい字（バトルの表示）: 1バイト=1文字、かなは8ドット幅
import re,struct
ASC=b"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.+-/!x ?':,%()"
free=[b for b in range(1,256) if b not in ASC and b not in(10,13) and not(0x61<=b<=0x7a and 0)]
free=[b for b in free if b>=0x5b]+[b for b in free if b<0x5b]
JP={}
import tx
SYM=[(0xAD,'。'),(0xAE,'ー'),(0xAF,'・'),(0xB1,'『'),(0xB2,'』'),(0xB3,'「'),(0xB4,'」'),(0xB5,'♂'),(0xB6,'♀'),(0xB7,'円')]
kana="あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんぁぃぅぇぉゃゅょがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽっ"
kata=''.join(chr(ord(c)+0x60) for c in kana)
CODE=[(i+1,c) for i,c in enumerate(kana)]+[(0x51+i,c) for i,c in enumerate(kata)]+SYM
assert len(kana)==80
E_={c:free[i] for i,(k,c) in enumerate(CODE)}
def enc(s):
    o=bytearray()
    for c in s:
        if c in E_:o.append(E_[c])
        else:
            assert ord(c)<128 and ord(c) in ASC,(c,s);o.append(ord(c))
    return bytes(o)
WORDS={0x127c864:'ﾉｰﾏﾙ',0x127c868:'かくとう',0x127c86c:'ひこう',0x127c870:'じめん',0x127c874:'いわ',0x127c878:'むし',0x127c87c:'ｺﾞｰｽﾄ',0x127c880:'はがね',0x127c884:'ほのお',0x127c888:'みず',0x127c88c:'くさ',0x127c890:'でんき',0x127c894:'ｴｽﾊﾟｰ',0x127c898:'こおり',0x127c89c:'ﾄﾞﾗｺﾞﾝ',0x127c8a0:'あく',0x127c8a4:'ﾌｪｱﾘｰ',
0x127c1bc:'どく',0x127c1c0:'まひ',0x127c1c4:'やけど',0x127c1c8:'ねむり',0x127c1cc:'こおり',0x127c1d0:'しもやけ',0x127c4ac:'けいけん',
0x127c1a0:'こうげき',0x127c1a4:'ぼうぎょ',0x127c1a8:'すばやさ',0x127c1ac:'とくこう',0x127c1b0:'とくぼう',0x127c1b4:'めいちゅう',0x127c1b8:'かいひ'}
PR=()
ESC=0x0F
def k6(c):
    # かな1文字（k6x8、5ドット幅）→ 7段のビット（左が下位）
    from PIL import Image,ImageDraw,ImageFont
    fo=ImageFont.truetype('/home/claude/w/dl/k6x8/JF-Dot-k6x8.ttf',8)
    im=Image.new('1',(8,10),0);ImageDraw.Draw(im).text((0,0),c,fill=1,font=fo)
    r=[sum(1<<x for x in range(8) if im.getpixel((x,y))) for y in range(10)]
    while r and not r[-1] and len(r)>7:r.pop()
    while len(r)>7:assert not r[0];r.pop(0)
    o=0
    for v in r:o|=v
    l=(o&-o).bit_length()-1
    return [v>>l for v in r],(o>>l).bit_length()
def words(f,ft):
    U=[0];B=[0]*7;r={}
    for w in sorted(set(WORDS.values())):
        rows=[0]*7;x=0
        for c in w if w[0]>='ｦ' else ():
            i=ft.index(ord(c));g=[v>>4 for v in f[i*7:i*7+7]]
            if c=='ﾙ':g=[0b1010,0b1010,0b1010,0b1010,0b1010,0b1011,0b1010]
            o=0
            for v in g:o|=v
            l=next(k for k in range(4) if o&(8>>k));e=max(k for k in range(4) if o&(8>>k))
            if c in 'ﾞﾟ' and x:x-=1
            for y in range(7):
                for k in range(l,e+1):
                    if g[y]&(8>>k):rows[y]|=1<<(x+k-l)
            x+=e-l+(1 if c in 'ﾞﾟ' or (c=='ｰ' and w=='ｺﾞｰｽﾄ') else 2)
        if w[0]<'ｦ':
            for c in w:
                g,n=k6(c)
                for y in range(7):rows[y]|=g[y]<<x
                x+=n+1
        P=x if w[-1] in 'ﾞﾟ' else x-1
        if w in PR:print(w,P)
        U.append((P+3)//4);B+=rows;r[w]=len(U)-1;assert P<=32
    return U,B,r
def tables(M):
    t=open('/home/claude/w/dl/mk/src/misakiUTF16FontData.h',encoding='utf8').read()
    f=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{2})\b',t.split('uint8_t fdata[]')[-1].split('uint16_t ftable[]')[0])]
    ft=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{4})',t.split('uint16_t ftable[]')[-1])]
    assert len(f)>=7*len(ft),(len(f),len(ft))
    g2b=[0]*256;b2g=[0xFF]*256;gl=bytearray(256*8)
    for k,c in CODE:
        g2b[k]=E_[c];b2g[E_[c]]=k
        i=ft.index(ord(c));gl[E_[c]*8:E_[c]*8+7]=bytes(f[i*7:i*7+7])
    gl[E_['れ']*8:E_['れ']*8+7]=bytes((0x20,0xE8,0x34,0x24,0x68,0xA9,0x26)) # わ と見分けにくいので右をはねる
    for i in range(10):g2b[0xA1+i]=0x30+i
    for i in range(26):g2b[0xBB+i]=0x41+i;g2b[0xD5+i]=0x41+i
    for k,c in((0,' '),(0xAB,'!'),(0xAC,'?'),(0xB0,'.'),(0xB8,'.'),(0xB9,'x'),(0xBA,'/'),(0xF0,':'),(0xF6,' '),(0xFA,' '),(0xFB,' '),(0xFE,' ')):g2b[k]=ord(c)
    a=list(g2b)
    for k,c in((0x2E,'+'),(0x5B,'%'),(0x5C,'('),(0x5D,')'),(0xAD,'.'),(0xAE,'-'),(0xB3,"'"),(0xB4,"'"),(0xB8,',')):a[k]=ord(c)
    for k in range(1,0xA1):
        if k not in(0x2E,0x5B,0x5C,0x5D):a[k]=0
    for i in range(10):b2g[0x30+i]=0xA1+i
    for i in range(26):b2g[0x41+i]=0xBB+i;b2g[0x61+i]=b2g[0x61+i] if b2g[0x61+i]!=0xFF else 0xD5+i
    for c,k in((' ',0),('!',0xAB),('?',0xAC),('.',0xB8),(',',0),("'",0xB4),('-',0xAE),('/',0xBA),(':',0xF0)):b2g[ord(c)]=k
    # ASCII 3x5
    p,q=struct.unpack_from('<2I',M,0x3196b4);p&=0x1ffffff;q&=0x1ffffff
    sm=[0]*256;i=0
    while M[q+i]:sm[M[q+i]]=struct.unpack_from('<H',M,p+2*i)[0];i+=1
    fc=M[struct.unpack_from('<I',M,0x2082e8)[0]&0x1ffffff:][:32]
    sp,sq=struct.unpack_from('<2I',M,0x14e4c4);sp&=0x1ffffff;sq&=0x1ffffff
    s2=[0]*256;i=0;x=[65]
    while M[sq+i]:x.append(M[sq+i]);i+=1
    for i,c in enumerate(x):
        s2[c]=struct.unpack_from('<H',M,sp+2*i)[0]
    U,B,r=words(f,ft);global WID;WID=r;print({w:U[i] for w,i in r.items()})
    print('fclen',list(fc),'same',[chr(c) for c in range(128) if sm[c]!=s2[c]])
    for c in range(128):
        if not sm[c]:sm[c]=s2[c]
    d=lambda n,v,ty='u8':'static const %s %s[]={%s};\n'%(ty,n,','.join(map(str,v)))
    return d('tG2B',g2b)+d('tG2A',a)+d('tB2G',b2g)+d('tGl',gl)+d('tGlw',[int(c in E_.values()) for c in range(256)])+d('tSm',sm,'u16')+d('tFc',fc)+d('tWu',U)+d('tWb',B,'u32')
if __name__=='__main__':
    import sys;M=open('/home/claude/w/out/m9.gba','rb').read();tables(M);print(len(free),len(CODE))
    from capstone import *
