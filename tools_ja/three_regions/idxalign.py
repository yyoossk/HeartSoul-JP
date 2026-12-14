import json,re,sys,glob,os
sys.path.insert(0,'/home/claude/heartsoul-jp/tools_ja/three_regions')
import jptext
js,rom,out=sys.argv[1:4]; d=open(rom,'rb').read(); J=json.load(open(js))
R='/home/claude/heartsoul-jp/'
def parse(path):
    dd={};order=[];cur=None
    for line in open(path,encoding='utf-8'):
        m=re.match(r'^(\w+)::?\s*$',line)
        if m: cur=m.group(1); continue
        m=re.match(r'\s*\.string "(.*)"',line)
        if m and cur:
            if cur not in dd: order.append(cur)
            dd[cur]=dd.get(cur,'')+m.group(1)
        elif line.strip() and not line.startswith('\t.string'): cur=None
    return dd,order
files=sorted({f for f in J['where'].values() if f and '/data/maps/' in f})
res={'eq':[],'ne':[]}; changes={}
for f in files:
    rel=re.sub(r'^.*?/(data/maps/.*)$',r'\1',f)
    en='/home/claude/hs_en/'+rel
    if not os.path.exists(en) or not os.path.exists(R+rel): continue
    E_,order=parse(en); C,_=parse(R+rel)
    pass
    ad=[(J['addr'][l]-0x08000000,i) for i,l in enumerate(order) if l in J['addr']]
    if len(ad)<2: continue
    (lo,i0),(hi,i1)=min(ad),max(ad)
    if i0!=min(i for _,i in ad) or i1!=max(i for _,i in ad): res['ne'].append((rel,'order'));continue
    seq=[];a=lo
    while a<=hi:
        t,ln=jptext.decode(d,a)
        if t is None: break
        seq.append(t); a+=ln
    n=i1-i0+1
    if len(seq)==n:
        res['eq'].append(rel)
        for k in range(n):
            l=order[i0+k]
            if C.get(l)!=seq[k]: changes[l]=(rel,E_[l],C.get(l),seq[k])
    else: res['ne'].append((rel,n,len(seq)))
print(len(res['eq']),len(res['ne']),len(changes))
json.dump({'changes':changes,'ne':res['ne']},open(out,'w'),ensure_ascii=False,indent=0)
