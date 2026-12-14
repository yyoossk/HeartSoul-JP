"""ならびが ずれていた 文章を なおす（idxalign の けっかから）
fix_align.py idx.json [除外ラベル...]"""
import json,re,sys,os
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
c=json.load(open(sys.argv[1]))['changes']; skip=set(sys.argv[2:])
norm=lambda s: re.sub(r'\$$','',s or '')
byf={}
for k,(rel,e,cur,new) in c.items():
    if k in skip or norm(cur)==norm(new) or re.search(r'[ぁ-ん]',e): continue
    if 'BattleFrontier' in rel: continue
    if '{STR_VAR_1}' in new and '{STR_VAR_1}' not in e: new=new.replace('{STR_VAR_1}','{PLAYER}')
    new=new.replace('リサ','マヨ')
    byf.setdefault(rel,{})[k]=new
n=0
for rel,m in byf.items():
    p=R+rel; L=open(p,encoding='utf-8').read().split('\n'); out=[];i=0
    while i<len(L):
        mm=re.match(r'^(\w+)::?\s*$',L[i]); out.append(L[i]); i+=1
        if mm and mm.group(1) in m and i<len(L) and L[i].lstrip().startswith('.string'):
            while i<len(L) and L[i].lstrip().startswith('.string'): i+=1
            out.append('\t.string "%s$"'%m[mm.group(1)]); n+=1
    open(p,'w',encoding='utf-8').write('\n'.join(out))
print('fixed',n)
