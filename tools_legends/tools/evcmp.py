import json,sys
a={};b={}
for f,d in((sys.argv[1],a),(sys.argv[2],b)):
    import glob
    for g in glob.glob(f):
        for l in open(g):x=json.loads(l);d[x['n']]=x
ok=lambda x:x.get('end') and x.get('loop')
print(len(a),len(b),'JP bad',sum(not ok(x) for x in a.values()),'M9 bad',sum(not ok(x) for x in b.values()))
for n in sorted(a):
    if n not in b:continue
    A,B=a[n],b[n];w=[]
    if bool(ok(A))!=bool(ok(B)):w.append(('END',A['end'],A.get('loop'),A.get('ptr'),B['end'],B.get('loop'),B.get('ptr')))
    if ok(A) and ok(B):
        if A['loc']!=B['loc']:w.append(('LOC',A['loc'],B['loc']))
        fa,fb=bytes.fromhex(A['fl']),bytes.fromhex(B['fl']);d=[hex(i*8+k) for i in range(len(fa)) for k in range(8) if (fa[i]^fb[i])>>k&1]
        va,vb=bytes.fromhex(A['vr']),bytes.fromhex(B['vr']);e=[(hex(0x4000+i//2),va[i]+256*va[i+1],vb[i]+256*vb[i+1]) for i in range(0,len(va),2) if va[i:i+2]!=vb[i:i+2]]
        if d:w.append(('FLAG',d[:8]))
        if e:w.append(('VAR',e[:6]))
    if w:print(n,A['it'],w)
