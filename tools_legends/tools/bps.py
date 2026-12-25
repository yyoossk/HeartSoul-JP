import sys,zlib
src=open(sys.argv[1],'rb').read();d=open(sys.argv[2],'rb').read();p=4
def v():
    global p
    r=0;s=1
    while 1:
        x=d[p];p+=1
        r+=(x&127)*s
        if x&128:return r
        s<<=7;r+=s
ss=v();ts=v();m=v();p+=m
o=bytearray(ts);O=0;S=0;T=0
while p<len(d)-12:
    a=v();n=(a>>2)+1;a&=3
    if a==0:o[O:O+n]=src[O:O+n]
    elif a==1:o[O:O+n]=d[p:p+n];p+=n
    else:
        x=v();x=-(x>>1) if x&1 else x>>1
        if a==2:S+=x;o[O:O+n]=src[S:S+n];S+=n
        else:
            T+=x
            if T+n<=O:o[O:O+n]=o[T:T+n]
            else:
                for i in range(n):o[O+i]=o[T+i]
            T+=n
    O+=n
print('src %08X out %08X want %s'%(zlib.crc32(src),zlib.crc32(o),d[-8:-4][::-1].hex()))
open(sys.argv[3],'wb').write(o)
