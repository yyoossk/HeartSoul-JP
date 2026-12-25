# script disassembler
import re,sys,struct
U='/home/claude/up/hnsx/'
tab=[]
for l in open(U+'data/script_cmd_table.inc'):
    m=re.search(r'script_cmd_table_entry\s+(\w+)\s*,?\s*(\w+)',l)
    if m and 'SCR_OP' in l:tab.append(m.group(1).replace('SCR_OP_','').lower())
SZ={}
cur=None
src=open(U+'asm/macros/event.inc').read()
for m in re.finditer(r'\.macro (\w+)([^\n]*)\n(.*?)\.endm',src,re.S):
    b=m.group(3);o=re.search(r'\.byte SCR_OP_(\w+)',b)
    if not o:continue
    a=[]
    for x in re.finditer(r'\.(byte|2byte|4byte)\s+([^\n]+)',b):
        n=len(x.group(2).split(','));a+=[{'byte':1,'2byte':2,'4byte':4}[x.group(1)]]*n
    SZ.setdefault(o.group(1).lower(),a[1:])
SZ.update({'loadword':[1,4],'compare_var_to_value':[2,2],'goto_if':[1,4],'call_if':[1,4],'callstd':[1],'gotostd':[1],'gotostd_if':[1,1],'callstd_if':[1,1],'trainerbattle':None})
def dis(M,a,n=80,stop=True):
    out=[]
    for _ in range(n):
        op=M[a]
        if op>=len(tab):out.append('%x: ?? %02x'%(a,op));break
        nm=tab[op];s=SZ.get(nm)
        if s is None:out.append('%x: %s ???'%(a,nm));break
        p=a+1;v=[]
        for k in s:v.append('%x'%int.from_bytes(M[p:p+k],'little'));p+=k
        out.append('%x: %s %s'%(a,nm,' '.join(v)));a=p
        if stop and nm in('end','return','goto'):break
    return out
if __name__=='__main__':
    M=open('/home/claude/w/out/%s.gba'%sys.argv[1],'rb').read()
    for x in sys.argv[2:]:
        x,_,n=x.partition(':');print('\n'.join(dis(M,int(x,16)&0x1ffffff,int(n or 80),not n)));print()
