"""assign.py em|fr MAP back 'E12=J12 E13=J13'"""
import sys,re
import region
which,mapn,back,pairs=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
J,E_,order,seq=region.get(which,mapn,back)
m={}
for p in pairs.split():
    e,j=p.split('=');l=order[int(e[1:])];t=seq[int(j[1:])][1]
    if '{STR_VAR_1}' in t and '{STR_VAR_1}' not in E_[l]: t=t.replace('{STR_VAR_1}','{PLAYER}')
    m[l]=t.replace('リサ','マヨ')
p=region.R+'data/maps/%s/scripts.inc'%mapn
L=open(p,encoding='utf-8').read().split('\n');out=[];i=0;n=0
while i<len(L):
    mm=re.match(r'^(\w+)::?\s*$',L[i]); out.append(L[i]); i+=1
    if mm and mm.group(1) in m and i<len(L) and L[i].lstrip().startswith('.string'):
        while i<len(L) and L[i].lstrip().startswith('.string'): i+=1
        out.append('\t.string "%s$"'%m[mm.group(1)]); n+=1
open(p,'w',encoding='utf-8').write('\n'.join(out)); print(mapn,'set',n)
