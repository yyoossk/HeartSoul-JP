import bisect
FL=[l.split() for l in open('/tmp/gs/funcs.txt')];FS=[int(x[0],16) for x in FL];NM={int(x[0],16):x[1] for x in FL}
M=open('/home/claude/w/out/m9.gba','rb').read()
def fn(a):
    f=FS[bisect.bisect_right(FS,a)-1];return '%x(%s)+%x'%(f,NM[f],a-f)
def stack(g,n=0x200):
    sp=int(g.cmd('reg',13),16);d=g.read(sp,min(n,0x3008000-sp));o=[]
    lr=int(g.cmd('reg',14),16);o.append('LR '+fn(lr))
    for i in range(0,len(d)-3,4):
        v=int.from_bytes(d[i:i+4],'little')
        if 0x8000200<v<0x8370000 and v&1:
            p=(v&~1)-0x8000000;h1=M[p-3];h2=M[p-1]
            if (h2>>3)==0x1f and (h1>>3)==0x1e or (M[p-1]==0x47):o.append('+%x '%i+fn(v&~1))
    return o
