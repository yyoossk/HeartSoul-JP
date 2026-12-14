import json,re,sys
sys.path.insert(0,'/home/claude/heartsoul-jp/tools_ja/three_regions')
import jptext
R='/home/claude/heartsoul-jp/'
ROMS={'em':('em_jp.json','../roms/em/Pocket Monsters - Emerald (Japan).gba'),'fr':('fr_jp.json','../roms/fr/Pocket Monsters - FireRed (Japan) (Rev 1).gba')}
def parse(path):
    d={};order=[];cur=None
    for line in open(path,encoding='utf-8'):
        m=re.match(r'^(\w+)::?\s*$',line)
        if m: cur=m.group(1); continue
        m=re.match(r'\s*\.string "(.*)"',line)
        if m and cur:
            if cur not in d: order.append(cur)
            d[cur]=d.get(cur,'')+m.group(1)
        elif line.strip() and not line.startswith('\t.string'): cur=None
    return d,order
def get(which,mapn,back=1,extra=600):
    js,rom=ROMS[which]; d=open(rom,'rb').read(); J=json.load(open(js))
    E_,order=parse('/home/claude/hs_en/data/maps/%s/scripts.inc'%mapn)
    ad=[J['addr'][l]-0x08000000 for l in order if l in J['addr']]
    lo,hi=min(ad),max(ad); a=lo
    for _ in range(back):
        k=a-2
        while k>0 and d[k]!=0xFF and a-k<1500: k-=1
        a=k+1
    t0,_=jptext.decode(d,a)
    if t0 is None: a=lo
    seq=[]
    while a<=hi+extra:
        t,ln=jptext.decode(d,a)
        if t is None: break
        seq.append((a,t)); a+=ln
    return J,E_,order,seq
if __name__=='__main__':
    which,mapn=sys.argv[1:3]; back=int(sys.argv[3]) if len(sys.argv)>3 else 1
    J,E_,order,seq=get(which,mapn,back)
    for i,l in enumerate(order):
        print('E%-3d %s | %s'%(i,l.split('_Text_')[-1][:26],E_[l][:80].replace('\\n',' ').replace('\\l',' ').replace('\\p',' / ')))
    print('---')
    for i,(a,t) in enumerate(seq):
        cur=[l.split('_Text_')[-1][:18] for l in order if J['addr'].get(l)==a+0x08000000]
        print('J%-3d %s %s'%(i,(cur[0] if cur else '-')[:18].ljust(18),t[:70].replace('\\n','').replace('\\l','').replace('\\p','/')))
