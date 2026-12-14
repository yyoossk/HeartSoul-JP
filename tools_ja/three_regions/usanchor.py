# 米国版 ROM で 英語の 文章の 位置を さがし、まえの 目印（日本版の 位置が わかっている 文章）から
# おなじ 数だけ すすめて 日本版の 文章を とる
import re,json,sys,struct,glob,jptext
PE='pe/'
cm={}
for l in open(PE+'charmap.txt',encoding='utf-8'):
    l=l.split('@')[0].strip()
    m=re.match(r"^'(.+?)'\s*=\s*([0-9A-F ]+)$",l)
    if m: cm.setdefault(m.group(1).replace("\\'","'").replace('\\"','"'),bytes(int(x,16) for x in m.group(2).split())); continue
    m=re.match(r"^(\w+)\s*=\s*([0-9A-F ]+)$",l)
    if m: cm.setdefault('{'+m.group(1)+'}',bytes(int(x,16) for x in m.group(2).split()))
def enc(s):
    o=b'';i=0
    while i<len(s):
        if s[i]=='{':
            j=s.index('}',i); tok=s[i:j+1]; parts=tok[1:-1].split()
            if tok in cm: o+=cm[tok]
            elif '{'+parts[0]+'}' in cm: o+=cm['{'+parts[0]+'}']+bytes(int(x,0) if x[0].isdigit() else 0 for x in parts[1:])
            else: return None
            i=j+1; continue
        if s[i]=='\\':
            c=s[i+1]; o+={'n':b'\xfe','p':b'\xfb','l':b'\xfa'}.get(c,b''); i+=2; continue
        if s[i]=='$': o+=b'\xff'; i+=1; continue
        if s[i] in cm: o+=cm[s[i]]; i+=1; continue
        return None
    return o
# 英語（pret）の 文章 ラベル→文字列
EN={}
for f in glob.glob(PE+'data/**/*.inc',recursive=True):
    lab=None
    for l in open(f,encoding='utf-8'):
        m=re.match(r'^(\w+)::?',l)
        if m: lab=m.group(1)
        elif lab and l.strip().startswith('.string'):
            mm=re.search(r'"(.*)"',l)
            if mm: EN[lab]=EN.get(lab,'')+mm.group(1)
us=open('/home/claude/ec/us/Pokemon - Emerald Version (USA, Europe).gba','rb').read()
jp=open('../roms/em/Pocket Monsters - Emerald (Japan).gba','rb').read()
def usaddrs(lab):
    if lab not in EN: return []
    b=enc(EN[lab])
    if not b: return []
    r=[];i=us.find(b)
    while i>=0 and len(r)<6: r.append(i); i=us.find(b,i+1)
    return r
def usaddr(lab):
    r=usaddrs(lab)
    return r[0] if len(r)==1 else None
ex=json.load(open('em_jp.json')); A={k:v-0x08000000 for k,v in ex['addr'].items()}
# 目印：日本版の 位置と 米国版の 位置が どちらも わかる ラベル
anch=[]
for k,a in A.items():
    u=usaddr(k)
    if u is not None: anch.append((u,a,k))
anch.sort()
print('anchors',len(anch))
targets=json.load(open(sys.argv[1]))
out={};bad=[]
import bisect
us_keys=[a[0] for a in anch]
def nxt(buf,o):
    e=buf.index(b'\xff',o); return e+1
for lab in targets:
  cands=usaddrs(lab)
  if not cands: bad.append((lab,'nous'));continue
  done=False
  for u in cands:
    i=bisect.bisect_right(us_keys,u)-1
    if i<0: continue
    au,aj,ak=anch[i]
    if u-au>6000: continue
    k=0;o=au
    while o<u: o=nxt(us,o);k+=1
    if o!=u: continue
    o=aj
    for _ in range(k): o=nxt(jp,o)
    t,_=jptext.decode(jp,o)
    if t is None: continue
    out[lab]=t; done=True; break
  if not done: bad.append((lab,'fail'))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print('got',len(out),'bad',bad)
