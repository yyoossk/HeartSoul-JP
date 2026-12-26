import sys,os,re,json,glob,subprocess,struct
os.chdir('/home/claude/sf')
SEV=json.load(open('/tmp/aud2/sev.json'))
SF=[f'data/maps/{m}/scripts.inc' for m in SEV]+['data/scripts/kj_sevii_tutors.inc','data/scripts/kj_sevii_trainers.inc']
TF=[f'data/maps/{m}/text.inc' for m in SEV if os.path.exists(f'data/maps/{m}/text.inc')]
rd=lambda f:open(f,encoding='utf8').read()
out=[]
def P(*a): out.append(' '.join(map(str,a)))
# A 英語の文字
P('== A ascii text')
for f in SF+TF:
    for i,l in enumerate(rd(f).split('\n'),1):
        m=re.search(r'\.string\s+"(.*)"',l)
        if m:
            s=re.sub(r'\{[^}]*\}','',m.group(1)); s=re.sub(r'\\[nlp]','',s)
            if re.search(r'[A-Za-z]{2,}',s): P(f,i,m.group(1)[:80])
# B warps / connections
P('== B warps')
mj={}
for f in glob.glob('data/maps/*/map.json'):
    d=json.load(open(f)); mj[d['id']]=d
for m in SEV:
    d=json.load(open(f'data/maps/{m}/map.json'))
    for w in d.get('warp_events',[]):
        dm=w['dest_map']
        if dm in ('MAP_DYNAMIC','MAP_NONE'): continue
        if dm not in mj: P(m,'warp to missing',dm); continue
        n=len(mj[dm].get('warp_events',[])); wid=int(str(w['dest_warp_id']),0) if str(w['dest_warp_id']).lstrip('-').isdigit() else w['dest_warp_id']
        if isinstance(wid,int) and wid>=n and wid!=255: P(m,'warp id',wid,'>=',n,dm)
    for c in (d.get('connections') or []):
        if c['map'] not in mj: P(m,'conn missing',c['map'])
        else:
            back=[x for x in (mj[c['map']].get('connections') or []) if x['map']==d['id']]
            if not back: P(m,'conn no back',c['direction'],c['map'])
# E specials
P('== E specials')
NM='/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm'
sy={}
for l in subprocess.run([NM,'-S','pokehns.elf'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==4: sy[p[3]]=int(p[1],16)
sp=set()
for f in SF: sp|=set(re.findall(r'\bspecial(?:var\s+\w+,)?\s+(\w+)',rd(f)))
for s in sorted(sp):
    if s not in sy: P('special missing sym',s)
    elif sy[s]<=8: P('special tiny(stub?)',s,sy[s])
# F/G flags vars shared with HnS
P('== F flags not KJ')
fl={};vr={}
for f in SF+[f'data/maps/{m}/map.json' for m in SEV]:
    for n in re.findall(r'\bFLAG_(?!KJ_|TEMP_|BADGE)\w+',rd(f)): fl.setdefault(n,set()).add(f.split('/')[2])
    for n in re.findall(r'\bVAR_(?!TEMP_|KJ_|0x)\w+',rd(f)): vr.setdefault(n,set()).add(f.split('/')[2])
for n in sorted(fl): P(n,len(fl[n]),sorted(fl[n])[:3])
P('== G vars')
for n in sorted(vr): P(n,len(vr[n]),sorted(vr[n])[:3])
# D trainers
P('== D trainers')
tr=set()
for f in SF: tr|=set(re.findall(r'\b(TRAINER_\w+)',rd(f)))
P('count',len(tr))
open('/tmp/aud2/trainers.txt','w').write('\n'.join(sorted(tr)))
# H items
P('== H items')
it=set()
for f in SF+[f'data/maps/{m}/map.json' for m in SEV]: it|=set(re.findall(r'\b(ITEM_\w+)',rd(f)))
open('/tmp/aud2/items.txt','w').write('\n'.join(sorted(it)))
P('items',len(it))
open('/tmp/aud2/static.txt','w').write('\n'.join(out))
