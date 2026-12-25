import json,sys
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
F=json.load(open('/tmp/aud/fuzzy.json'))
pre=sys.argv[1]
ks=[k for k in F if k.startswith(pre)]
adr=[int(F[k][0][1],16) for k in ks if F[k][0][0]>=float(sys.argv[2] if len(sys.argv)>2 else 0.4)]
lo,hi=min(adr)-0x180,max(adr)+0x300
# 文の　はじまりを　さがす（0xFF の　つぎ）
a=lo
while R[a-1]!=0xFF: a+=1
while a<hi:
    t,e,bad=decode(a)
    if bad==0: print(hex(a),t[:200])
    a=e
