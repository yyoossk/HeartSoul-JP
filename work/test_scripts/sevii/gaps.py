import json, re, glob
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
PF='/home/claude/pokefirered'
S={k:int(v['addr'],16) for k,v in json.load(open('/home/claude/fr/jp_strict.json')).items()}
miss=set(m[1] for m in json.load(open('/tmp/aud/textdiff.json'))['miss'])
out={}
for f in glob.glob(PF+'/data/maps/*/text.inc')+glob.glob(PF+'/data/text/*.inc')+glob.glob(PF+'/data/maps/*/scripts.inc'):
    src=open(f).read()
    labs=re.findall(r'(?m)^(\w+)::\n\s*\.string',src)
    for i,l in enumerate(labs):
        if l not in miss or l in out: continue
        p=i-1
        while p>=0 and labs[p] not in S: p-=1
        n=i+1
        while n<len(labs) and labs[n] not in S: n+=1
        eng={labs[j]:' '.join(re.findall(r'\.string\s+"(.*)"', src.split(labs[j]+'::')[1].split('::')[0]))[:70] for j in range(p+1,n)}
        if p<0 or n>=len(labs): out[l]={'eng':eng,'jp':None}; continue
        a=S[labs[p]]; js=[]
        for k in range(40):
            a=decode(a)[1]
            if a==S[labs[n]] or a>S[labs[n]]: break
            js.append((hex(a),decode(a)[0]))
        out[l]={'prev':labs[p],'next':labs[n],'eng':eng,'jp':js,'ok':a==S[labs[n]]}
json.dump(out,open('/tmp/aud/gaps.json','w'),ensure_ascii=False,indent=1)
print(len(miss),len(out))
for k,v in list(out.items()):
    print('==',k, 'ok' if v.get('ok') else 'NG', len(v['eng']), len(v['jp'] or []))
