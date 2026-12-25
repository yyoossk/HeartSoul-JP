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
def tables(M):
    t=open('/home/claude/w/dl/mk/src/misakiUTF16FontData.h',encoding='utf8').read()
    f=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{2})\b',t.split('uint8_t fdata[]')[-1].split('uint16_t ftable[]')[0])]
    ft=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{4})',t.split('uint16_t ftable[]')[-1])]
    assert len(f)>=7*len(ft),(len(f),len(ft))
    g2b=[0]*256;b2g=[0xFF]*256;gl=bytearray(256*8)
    for k,c in CODE:
        g2b[k]=E_[c];b2g[E_[c]]=k
        i=ft.index(ord(c));gl[E_[c]*8:E_[c]*8+7]=bytes(f[i*7:i*7+7])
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
    print('fclen',list(fc),'same',[chr(c) for c in range(128) if sm[c]!=s2[c]])
    for c in range(128):
        if not sm[c]:sm[c]=s2[c]
    d=lambda n,v,ty='u8':'static const %s %s[]={%s};\n'%(ty,n,','.join(map(str,v)))
    return d('tG2B',g2b)+d('tG2A',a)+d('tB2G',b2g)+d('tGl',gl)+d('tGlw',[int(c in E_.values()) for c in range(256)])+d('tSm',sm,'u16')+d('tFc',fc)
if __name__=='__main__':
    import sys;M=open('/home/claude/w/out/m9.gba','rb').read();tables(M);print(len(free),len(CODE))
    from capstone import *
