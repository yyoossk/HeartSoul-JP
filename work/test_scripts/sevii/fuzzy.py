import json,re,struct,collections
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
S={int(v['addr'],16) for v in json.load(open('/home/claude/fr/jp_strict.json')).values()}
# loadword 0, ptr（0x0F 0x00）と　message（0x67） giveitem_msg など　の　ポインタ
cand={}
for m in re.finditer(rb'(?s)(\x0f\x00|\x67)(....)',R):
    p=struct.unpack('<I',m.group(2))[0]
    if 0x08000000<=p<0x08800000:
        a=p-0x08000000
        if a in cand or a in S: continue
        t,e,bad=decode(a)
        if bad==0 and 3<len(t)<1500: cand[a]=t
print('こうほ',len(cand))
miss=json.load(open('/tmp/aud/textdiff.json'))['miss']
cur={}
import sys; sys.path.insert(0,'/tmp/aud'); from files import *
for f in FILES:
    s=open(f).read()
    for m in re.finditer(r'(?m)^(\w+)::?\n((?:\s*\.string\s+".*"\n)+)',s): cur[m.group(1)]=''.join(re.findall(r'\.string\s+"(.*)"',m.group(2)))
def grams(t):
    t=re.sub(r'\\[nlp]|[　$…！？]','',t); return collections.Counter(t[i:i+2] for i in range(len(t)-1))
res={}
for f,k,_ in miss:
    g=grams(cur[k]); best=[]
    for a,t in cand.items():
        h=grams(t); ov=sum((g&h).values()); sc=ov/ (max(1,sum(g.values()))**0.5*max(1,sum(h.values()))**0.5)
        best.append((sc,a,t))
    best.sort(reverse=True); res[k]=[(round(s,2),hex(a),t) for s,a,t in best[:3]]
json.dump(res,open('/tmp/aud/fuzzy.json','w'),ensure_ascii=False,indent=1)
for k,v in res.items(): print(k[-40:],v[0][0],v[0][2][:50].replace('\\n','/'))
