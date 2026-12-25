# 画像・色・並びのデータが、文字の置きかえで壊れていないかを全部調べる
import sys,re;sys.path.insert(0,'/home/claude/w/tools')
from lib import *
from tx import *
R=open('out/jp.gba','rb').read();s=syms('en.sym');n=bad=nf=0
for (f,k),(a,z,_) in s.items():
    a&=0x1ffffff
    if a<0x340000 or z<16 or a+z>len(E) or not re.search(r'(?i)gfx|_pal|tilemap|tiles|palette|icon|pic|anim|oam|sprite|cry|wave|map_|layout|border|blockdata|metatile',k) or re.search(r'(?i)text|name|desc|string',k):continue
    b=E[a:a+z]
    if len(set(b))<4:continue
    p=M.find(b)
    if p<0:nf+=1;continue
    n+=1
    if R[p:p+z]!=M[p:p+z]:
        bad+=1;i=next(i for i in range(z) if R[p+i]!=M[p+i]);print(f,k,hex(p),z,'+%x'%i,M[p+i:p+i+12].hex(),R[p+i:p+i+12].hex(),(jdec(R[p+i:p+i+40]+b'\xff',0) or [''])[0][:20])
print('調べた',n,'壊れ',bad,'M9 にない',nf)
