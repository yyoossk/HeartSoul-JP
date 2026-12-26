"""POKéBLOCK の1文字絵（55 56 57 58 59）が入っていて、これまで英語と気づけなかった文をさがす"""
import sys,re,struct,pickle,json
sys.path.insert(0,'/home/claude/w/tools')
from tx import *
ENG.update({0x57:'{BL1}',0x58:'{BL2}',0x59:'{BL3}'})
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
def left():
    S={}
    for m in re.finditer(b'\x55\x56\x57\x58\x59',M):
        a=m.start()
        while M[a-1]!=0xff and m.start()-a<900:a-=1
        while M[a]==0:a+=1
        if a in S:continue
        d=dec(M,a)
        if not d:continue
        p=struct.pack('<I',0x8000000+a);k=M.find(p);r=[]
        while k>=0:r.append(k);k=M.find(p,k+1)
        if J[a:a+d[1]]==M[a:a+d[1]] and (not r or any(J[x:x+4]==M[x:x+4] for x in r)):S[a]=(d[0].replace('{PO}{KE}{BL1}{BL2}{BL3}','<PB>'),d[1],r)
    return S
if __name__=='__main__':
    P=pickle.load(open('/home/claude/w/srcpairs.pkl','rb'));L=left();o=open('/tmp/pb.txt','w')
    print(sum(b'UVWXY' in k for k in P))
    for a,(t,l,r) in L.items():
        c=P.get(M[a:a+l]);j=jdec(c.most_common(1)[0][0],0)[0] if c else None
        o.write('%x|%s|%s|%s\n'%(a,'o' if r else '-',t,j))
    o.close();print(len(L),sum(1 for a in L if M[a:a+L[a][1]] in P))
