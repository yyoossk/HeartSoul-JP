# ビルドの undefined reference から、ナナシマに要る FRLG のラベルを集めて sevii_common.inc に足す
import re,glob,sys
log=open(sys.argv[1]).read()
und=sorted(set(re.findall(r"undefined reference to `([^']+)'",log)))
defs={}
for f in glob.glob('data/**/*.inc',recursive=True):
    if f.endswith('sevii_common.inc'): continue
    L=open(f,encoding='utf-8').read().split('\n')
    i=0
    while i<len(L):
        m=re.match(r'^([A-Za-z_]\w*)::?\s*(@.*)?$',L[i])
        if m:
            j=i+1
            while j<len(L) and not re.match(r'^[A-Za-z_]\w*::?\s*(@.*)?$',L[j]): j+=1
            defs.setdefault(m.group(1),(f,'\n'.join(L[i:j])))
            i=j
        else: i+=1
out=[];miss=[]
for u in und:
    if u in defs:
        b=defs[u][1]
        out.append(re.sub(r'^(\w+):(?!:)',r'\1::',b,count=1))
    else: miss.append(u)
open('data/scripts/sevii_common.inc','a',encoding='utf-8').write('\n'.join(out)+'\n')
print('added',len(out),'missing',miss)
