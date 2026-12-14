import json,re,sys
sys.path.insert(0,'/home/claude/heartsoul-jp/tools_ja/three_regions')
import jptext
js,rom=sys.argv[1:3]; d=open(rom,'rb').read(); J=json.load(open(js))
for l in sys.argv[3:]:
    a=J['addr'].get(l)
    f=J['where'].get(l)
    s=open(f,encoding='utf-8').read() if f else ''
    m=re.search(r'^'+l+r'::?\s*\n((?:\s*\.string ".*"\n)+)',s,re.M)
    print('==',l,'EN:',(''.join(re.findall(r'"(.*)"',m.group(1))) if m else '')[:120])
    if not a: print('  no addr');continue
    a-=0x08000000
    # 前へ 4 つ
    starts=[a]
    j=a
    for _ in range(4):
        k=j-2
        while k>0 and d[k]!=0xFF and j-k<1500: k-=1
        starts.insert(0,k+1); j=k+1
    b=a
    for _ in range(6):
        t,ln=jptext.decode(d,b)
        if t is None: break
        b+=ln; starts.append(b)
    for p in starts[:-1]:
        t,_=jptext.decode(d,p)
        print('  %s%06x %s'%('*' if p==a else ' ',p,(t or '')[:90]))
