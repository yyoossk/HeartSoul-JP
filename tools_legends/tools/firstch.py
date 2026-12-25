# 文字列をコピーする処理のうち、最初の1文字だけ命令の中に書かれているものを探す（訳すと1文字目が英語のまま残る）
import struct,sys;sys.path.insert(0,'/home/claude/w/tools')
from tx import dec,jdec
w=lambda a:struct.unpack_from('<I',M,a)[0]
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read();h=lambda a:struct.unpack_from('<H',M,a)[0]
from collections import Counter
for a in range(0,0x360000,2):
    c=[h(a+2*i) for i in range(6)]
    if c[4]&0xf8ff==0x28ff and c[5]==0xd1f9 and c[0]&0xf8ff==0x3001:
        rs=c[0]>>8&7;x=c[4]>>8&7
        if c[1]&0xffc0==0x7000 and c[1]&7==x and c[2]==0x7800|rs<<3|x:
            L=[]
            for q in range(a-0x20,a,2):
                if h(q)&0xff00==0x2000|x<<8:L.append(q)
            for q in range(max(0,a-0x900),a+0x900,2):
                v=h(q)
                if v>>11==0x1c:t=q+4+2*((v&0x7ff)-(0x800 if v&0x400 else 0))
                elif v>>12==0xd and v>>8&15<14:t=q+4+2*((v&255)-(256 if v&128 else 0))
                else:continue
                if a-16<=t<=a:
                    for p in range(q-12,q,2):
                        if h(p)&0xff00==0x2000|x<<8:L.append(p)
            K=[q for q in L if M[q]==J[q] and 0xbb<=M[q]<=0xee]
            if len(sys.argv)<2 and not K:continue
            # コピー元の文字列
            src=set()
            def trace(r,q,add,dep=0):
                for t in range(q-2,q-0x90,-2):
                    v=h(t)
                    if v>>11==9 and v>>8&7==r:
                        z=w((t+4&~3)+4*(v&255))
                        if 0x8000000<=z<0xa000000:src.add(z-0x8000000+add)
                        return
                    if v&0xff00==0x3000|r<<8:add+=v&255
                    elif v&0xff00==0x3800|r<<8:add-=v&255
                    elif v&0xffc7==r and dep<4 and v&0xffc0==0:return trace(v>>3&7,t,add,dep+1)
                    elif v&0xfe07==0x1c00|r and dep<4:return trace(v>>3&7,t,add+(v>>6&7),dep+1)
                    elif v>>8==0x46 and (v&7|(v>>4&8))==r and dep<4:return trace(v>>3&15,t,add,dep+1)
            trace(rs,a,0)
            for q in list(src):
                if M[q:q+20]!=J[q:q+20] or len(sys.argv)>1:print('   ',hex(q),'元',dec(M,q) and dec(M,q)[0][:40],'| 今',jdec(J,q) and jdec(J,q)[0][:40])
            print(hex(a),'r%d'%x,[(hex(q),'%02x→%02x'%(M[q],J[q])) for q in L])
