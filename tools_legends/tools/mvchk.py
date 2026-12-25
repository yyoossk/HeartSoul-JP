# 歩き方のデータと、スクリプトの命令（文章の行き先以外）が元のままかを調べる
import sys,struct,re,pickle;sys.path.insert(0,'/home/claude/w/tools')
from lib import M
import sd
R=open('/home/claude/w/out/jp.gba','rb').read()
seen,rf=pickle.load(open('/tmp/scr.pkl','rb'));mv=set()
import re
for m in re.finditer(rb'[\x4f\x50]..(...\x08|...\x09)',M[0x340000:0x560000],re.S):
    p=struct.unpack('<I',m.group(1))[0]&0x1ffffff
    if p<0x340000:continue
    e=M.find(b'\xfe',p,p+400)
    if e>0 and all(c<0xa8 for c in M[p:e]):mv.add((p,e))
bad=[(hex(p),M[p:e+1].hex(),R[p:e+1].hex(),seen.get(p)) for p,e in mv if M[p:e+1]!=R[p:e+1]]
print('movements',len(mv),'bad',len(bad));[print(b) for b in bad[:20]]
n=0
for a in seen:
    try:L=sd.dis(M,a,200)
    except Exception:continue
    ends=[int(l.split()[0][:-1],16) for l in L]
    if '???' in L[-1] or '??' in L[-1]:ends=ends
    b=ends[-1]
    A,B=M[a:b],R[a:b];i=0;d=[i for i in range(len(A)) if A[i]!=B[i]]
    # 4バイトの行き先の中の違いは許す
    for i in d:
        ok=any(0<=i-k and 0x8000000<=struct.unpack_from('<I',A,i-k)[0]<0xa000000 and 0x8000000<=struct.unpack_from('<I',B,i-k)[0]<0xa000000 for k in range(4) if i-k+4<=len(A))
        if not ok:
            n+=1
            if n<15:print('SCR',hex(a),seen[a],hex(a+i),A[max(0,i-4):i+8].hex(),B[max(0,i-4):i+8].hex())
            break
print('scripts bad',n)
