# 画面の見た目の直し（フィールド以外を調べて見つけたもの）。tools/code.py から呼ぶ
import struct,subprocess,os,re
HS='/home/claude/heartsoul-jp/'
def misaki():
    t=open('/home/claude/w/dl/mk/src/misakiUTF16FontData.h',encoding='utf8').read()
    f=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{2})\b',t.split('uint8_t fdata[]')[-1].split('uint16_t ftable[]')[0])]
    ft=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{4})',t.split('uint16_t ftable[]')[-1])]
    return lambda c:f[ft.index(ord(c))*7:ft.index(ord(c))*7+7]
def smol(b):
    open('/tmp/_s.4bpp','wb').write(b);subprocess.run([HS+'tools/compresSmol/compresSmol','-w','/tmp/_s.4bpp','/tmp/_s.smol'],check=True,stdout=subprocess.DEVNULL)
    return open('/tmp/_s.smol','rb').read()
def dex(b):
    """図鑑の一覧の「みつけた・つかまえた」は数字の上に重なるので、短い「みた・とった」にかきかえる（64x32 のスプライト2枚）"""
    b=bytearray(b);g=misaki()
    def px(t,x,y,c):
        o=t*32+(y//8*8+x//8)*32+y%8*4+x%8//2;b[o]=b[o]&(0x0f if x&1 else 0xf0)|(c<<4 if x&1 else c)
    for t,w in((64,'みた'),(96,'とった')):
        ys=[(y,x) for y in range(32) for x in range(64) if b[t*32+(y//8*8+x//8)*32+y%8*4+x%8//2]>>(4*(x&1))&15==15]
        top=min(ys)[0];left=min(x for _,x in ys);assert len(ys)>20
        b[t*32:t*32+1024]=bytes(1024);P=set()
        for i,c in enumerate(w):
            for y,r in enumerate(g(c)):
                for x in range(8):
                    if r>>(7-x)&1:P.add((left+i*8+x,top+y))
        for x,y in P:
            for q in((x+1,y),(x,y+1),(x+1,y+1)):
                if q not in P:px(t,*q,4)
        for x,y in P:px(t,x,y,15)
    return bytes(b)
def apply(M,R,alloc,p16,tiny,TX):
    d=dex(open(HS+'graphics/pokedex/hgss/tileset_interface_DECA_hns.4bpp','rb').read())
    v=struct.pack('<I',0x8000000+alloc(smol(d),4))
    for a in(0x1277d88,0x1277d90):R[a:a+4]=v
    # せってい：わくの番号のうしろに出ていた「ラ」、リボンの一覧の性別がないポケモンの「う」
    assert R[0x1d29fc]==0x77;R[0x1d29fc]=0xF6
    assert R[0xdfa374:0xdfa376]==b'\x77\xff';R[0xdfa374]=0xF6
    # せってい：「すばやく にげる」の選ぶ文字
    for i,b in enumerate((b'\x15\x0c\xff',b'\xc6\xcc\xbb\xff',b'\xbc\xbb\xff',b'\xbc\xff')):R[0xd1ce34+4*i:0xd1ce38+4*i]=struct.pack('<I',0x8000000+alloc(b,4))
    # わざマシンの「ひでん」の文字に重なる HM の絵を出さない
    assert M[0x1af50e:0x1af512]==R[0x1af50e:0x1af512];R[0x1af50e:0x1af512]=b'\xc0\x46'*2
    # 戦闘中のバッグ：状態を治す道具の札が、わざの「へんか」と同じ字になっていた
    R[0x1d8af4:0x1d8af8]=struct.pack('<I',0x8000000+alloc(tiny.enc('じょうたい')+b'\0',1))
    # ずかん：小数点が「。」になる・「kg。」が枠からはみ出す・まだ捕まえていないときの「？？？．？」
    assert M[0x304f32:0x304f34]==b'\xad\x22' and M[0x25ecee:0x25ecf0]==b'\x2e\x3a';R[0x304f32]=0xB8;R[0x25ecee:0x25ecf0]=b'\x24\x32'
    R[0xdd2460:0xdd2468]=bytes.fromhex('acacacb8ac00e1ff');R[0xdd2474:0xdd247d]=bytes.fromhex('acacacb8ac00dfdbff')
    # きのみの大きさなど「1.2」の小数点
    for a in(0xad1858,0xad1860,0xad1888,0xad18f4,0xad1978):assert M[a:a+3]==b'\xfd\x02\xad';R[a+2]=0xB8
    # ずかんの「つよさ」：＋ が ん になる、たまごの絵が出ない
    assert M[0x1278194:0x1278196]==b'\x2e\xff';R[0x1278194]=0xF6
    for a in(0x12782b8,0x12782bc,0x12782c0,0x12782c4):R[a:a+4]=(TX(('すぐ','はやい','ふつう','おそい')[(a-0x12782b8)//4])+b'\xff'*4)[:4]
    for a,v in((0x32d588,76),(0x32deac,85),(0x32dbc8,67)):assert M[a]==v and M[a+1]==0x22;R[a]=70
    # パソコンのボックス：性別がないポケモンの「ラ」
    assert M[0x27f928:0x27f92a]==b'\x74\x31';R[0x27f928]=0xF3
    # クルトの店：きのみの名前から「のみ」だけを取る（英語は " BERRY" の6文字）
    for a in(0x2bf14c,0x2bfb68):assert M[a:a+2]==b'\x06\x3b';R[a]=2
    # 「Lv。50」「No。12」などの「。」を「.」に。1つだけの「.」も同じ
    import re as _re
    for p in(b'\xc6\xea\xad',b'\xc6\xd0\xad',b'\xc8\xe3\xad'):
        for m in _re.finditer(_re.escape(p),bytes(R[0x400000:0x1200000])):
            a=0x400000+m.start()+2
            if a!=0x9ca413:R[a]=0xB8
    R[0x1278190]=0xB8
    for a in(0xcc8af5,0xcc8af8,0xcc8afb):assert R[a]==0xAD;R[a]=0xB8
    for a in(0xad1874,0xad1880):assert R[a:a+2]==b'\xa2\xad';R[a+1]=0xB8
    # コードの中に直接書かれた「.」＋終わり（きのみブレンダーの小数点など）
    n=0
    for a in range(0x100000-0x20000,0x340000,2):
        if R[a]==0xAD and R[a+1]>>3==4 and R[a+3]>>3==14:
            r=R[a+1]&7
            if R[a+2]&7!=r:continue
            if R[a+4]==82 and R[a+5]==0x30+r:R[a]=0xB8;R[a+4]=71;n+=1
            elif a==0xf165c:R[a]=0xB8;n+=1
    assert n>=5,n
    # パソコンの「ボックスをとじる」：てもちの窓に1文字目がかくれるので「とじる」に
    from PIL import Image
    im=Image.open(HS+'graphics/pokemon_storage/menu.png').copy();px=im.load()
    for y in range(36,46):
        for x in range(100,128):
            if px[x,y] in(0xe,9):px[x,y]=8
    for y in range(60,69):
        for x in range(0,12):
            if px[x,y] in(0xe,9):px[x,y]=8
        for x in range(45,84):
            if px[x,y]==9:px[x,y]=8
    b=bytearray()
    for ty in range(im.height//8):
        for tx in range(im.width//8):
            for y in range(8):
                for x in range(0,8,2):b.append(px[tx*8+x,ty*8+y]|px[tx*8+x+1,ty*8+y]<<4)
    ref=open(HS+'graphics/pokemon_storage/menu.4bpp','rb').read();b=b[:len(ref)]
    assert sum(x!=y for x,y in zip(b,ref))<400
    v=struct.pack('<I',0x8000000+alloc(smol(bytes(b)),4));L=[a for a in range(0,0x1f80000,4) if M[a:a+4]==b'\x4c\xc0\xde\x08'];assert L
    for a in L:R[a:a+4]=v
    # 名前を入れる画面の上の「MOVE」
    assert M[0xd1c32a:0xd1c32e]==b'\xc7\xc9\xd0\xbf';R[0xd1c32a:0xd1c32e]=TX('いどう')[:3]+b'\0'
    # 「Go! ○○！」がコードの中に直接書かれている
    assert M[0x1f1c20:0x1f1c28]==bytes.fromhex('c1e3ab00fd03abff');R[0x1f1c20:0x1f1c28]=bytes.fromhex('250950abfd03abff')
    # 言葉の当てはめちがい：わざ「ねむる・デコレーション」、どうぐ「メトロノーム」、ナズロックの選ぶ文字（重なっていた）
    def pt(a,en,t):
        o=struct.unpack_from('<I',M,a)[0]-0x8000000;assert M[o:M.find(b'\xff',o)]==en,hex(a)
        R[a:a+4]=struct.pack('<I',0x8000000+alloc(TX(t),4))
    E=lambda w:bytes(0 if c==' ' else 0xbb+ord(c)-65 for c in w)
    pt(0x9b68f4+68*156,E('REST'),'ねむる');pt(0x9b68f4+68*705,E('DECORATE'),'デコレーション');pt(0x94ad28,E('METRONOME'),'メトロノーム')
    pt(0xad7b80,E('EASY'),'かんたん');pt(0xad7b88,E('HARD'),'ハード')
    # きのみタグ：味の丸の位置を日本語の味の名前に合わせる
    for a,o,n in((0xfb0ce,64,72),(0xfb104,104,104),(0xfb13a,144,136),(0xfb170,184,168),(0xfb1a8,224,200)):assert M[a:a+2]==bytes((o,0x22));R[a]=n
    # ポロックケースの「FEEL」
    im=Image.open(HS+'graphics/pokeblock/menu.png').copy();px=im.load();g=misaki()
    for y in range(28,38):
        for x in range(15,41):
            if px[x,y] in(9,0xb):px[x,y]=3
    P={(16+8*i+x,29+y) for i,c in enumerate('なめらか') for y,r in enumerate(g(c)) for x in range(8) if r>>(7-x)&1}
    for x,y in P:
        for q in((x+1,y),(x,y+1),(x+1,y+1)):
            if q not in P:px[q]=0xb
    for q in P:px[q]=9
    b=bytearray(px[tx*8+x,ty*8+y]|px[tx*8+x+1,ty*8+y]<<4 for ty in range(im.height//8) for tx in range(im.width//8) for y in range(8) for x in range(0,8,2))
    ref=open(HS+'graphics/pokeblock/menu.4bpp','rb').read();b=b[:len(ref)];assert sum(x!=y for x,y in zip(b,ref))<200
    assert M[0x26232c:0x262330]==struct.pack('<I',0x8dd6160);R[0x26232c:0x262330]=struct.pack('<I',0x8000000+alloc(smol(bytes(b)),4))
