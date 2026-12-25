import json,sys,glob
r={}
for f in glob.glob(sys.argv[1]):
    for l in open(f):
        x=json.loads(l);r[x['n']]=x
b=[x for x in r.values() if not x.get('end') or x.get('loop',1)==0 or 'err' in x]
print(len(r),'bad',len(b),'battles',sum(x.get('bat',0) for x in r.values()))
json.dump([x['n'] for x in b],open('/tmp/badev.json','w'))
if len(sys.argv)>2:
    for x in b:print(x['n'],x['it'],x.get('how'),x.get('fr'),x.get('loop'),x.get('ptr'),x.get('loc'),x.get('err',''))
