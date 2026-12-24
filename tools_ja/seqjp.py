# 3ちほうばん: 英語のままの文章を、日本版エメラルドの ROM から ならび順で とりだす
import re,sys,json,glob
sys.path.insert(0,'/home/claude/jpx')
from jptext import CH,decode
inv={}
for k,v in CH.items(): inv.setdefault(v,k)
inv['　']=0
D=open('/home/claude/roms/em/Pocket Monsters - Emerald (Japan).gba','rb').read()
R='/home/claude/heartsoul-jp/'
LABRE=re.compile(r'^(\w+)::?\s*$')
def blocks(text):
    """label -> (is_text, joined string) in order; non-text labels mark gaps"""
    out=[];cur=None;buf=[];kind=None
    for line in text.split('\n'):
        m=LABRE.match(line)
        if m:
            if cur: out.append((cur,kind,''.join(buf)))
            cur=m.group(1);buf=[];kind=None;continue
        st=re.match(r'\s*\.string\s+"(.*)"\s*$',line)
        if st and cur:
            if kind is None: kind='text'
            buf.append(st.group(1))
        elif line.strip() and not line.strip().startswith('@') and cur and not line.strip().startswith('.if') and not line.strip().startswith('.else') and not line.strip().startswith('.endif'):
            if kind is None: kind='code'
    if cur: out.append((cur,kind,''.join(buf)))
    return out
def isen(t):
    u=re.sub(r'\{[^}]*\}|\\[npl]|\$','',t)
    return bool(re.search(r'[A-Za-z]{3,}',u)) and not re.search(r'[\u3041-\u30ff]',u)
def ph(t): return sorted(re.findall(r'\{(STR_VAR_\d|PLAYER|RIVAL)\}',t))
def nxt(p):
    j=p
    while D[j]!=0xFF: j+=1
    j+=1
    while D[j]==0: j+=1
    return j
def prv(p):
    j=p-1
    while D[j]==0: j-=1
    if D[j]!=0xFF: return None
    j-=1
    while D[j]!=0xFF: j-=1
    return j+1
def find(t):
    t=re.sub(r'\$$','',t)
    pat=t[:14]
    try: b=bytes(inv[c] for c in pat)
    except KeyError: return None
    hits=[];i=D.find(b)
    while i>=0 and len(hits)<3:
        if D[i-1]==0xFF or D[i-1]==0: hits.append(i)
        i=D.find(b,i+1)
    return hits[0] if len(hits)==1 else None
def run(ourf,pef):
    ours={l:t for l,k,t in blocks(open(ourf).read()) if k=='text'}
    seq=[l for l,k,t in blocks(open(pef).read()) if k=='text']
    res={};
    # anchors
    anc={}
    for i,l in enumerate(seq):
        t=ours.get(l)
        if t and not isen(t):
            a=find(t)
            if a is not None: anc[i]=a
    keys=sorted(anc)
    for i,l in enumerate(seq):
        if l not in ours or not isen(ours[l]): continue
        pa=[a for a in keys if a<i]; na=[a for a in keys if a>i]
        if not pa or not na: continue
        a,b=pa[-1],na[0]
        p=anc[a]; ok=True; addr={}
        for k in range(a+1,b+1):
            p=nxt(p); addr[k]=p
        if addr[b]!=anc[b]: continue
        s2,_=decode(D,addr[i])
        if s2 is None or ph(s2)!=ph(ours[l]): continue
        res[l]=s2
    return res
if __name__=='__main__':
    allres={}
    for ourf,pef in [x.split('=') for x in sys.argv[2:]]:
        r=run(R+ourf,'/home/claude/jpx/pe/'+pef)
        print(ourf,len(r),flush=True)
        allres[R+ourf]=r
    json.dump(allres,open(sys.argv[1],'w'),ensure_ascii=False,indent=0)
