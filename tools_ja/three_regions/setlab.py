import sys,re,glob
R='/home/claude/heartsoul-jp/'
lab,text=sys.argv[1],sys.argv[2]
fs=[f for f in glob.glob(R+'data/maps/*/scripts.inc')+glob.glob(R+'data/scripts/*.inc')+glob.glob(R+'data/text/*.inc') if re.search(r'^'+lab+r'::?\s*$',open(f,encoding='utf-8').read(),re.M)]
for p in fs:
    L=open(p,encoding='utf-8').read().split('\n');out=[];i=0
    while i<len(L):
        mm=re.match(r'^(\w+)::?\s*$',L[i]); out.append(L[i]); i+=1
        if mm and mm.group(1)==lab:
            while i<len(L) and L[i].lstrip().startswith('.string'): i+=1
            out.append('\t.string "%s$"'%text)
    open(p,'w',encoding='utf-8').write('\n'.join(out)); print('set',lab,p.split('/')[-2])
