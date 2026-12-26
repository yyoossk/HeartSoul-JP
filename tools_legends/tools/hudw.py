"""マップ上の戦闘の2行の文（1行14文字）に入らない文をさがす"""
import re,sys
def split(s):
    u=lambda t:sum(1 if ord(c)<128 or c in ' ！？‥。：' else 2 for c in t)
    w=u(s)
    if w<=28:return [s]
    best=None
    for i,c in enumerate(s):
        if c in ' ' and i:
            a,b=s[:i],s[i+1:];x,y=u(a),u(b)
            d=99+x if x>28 else 50+y if y>28 else abs(x-y)
            if best is None or d<best[0]:best=(d,a,b)
    if best is None:return [s]
    return [best[1],best[2]] if best[0]<50 else [best[1],best[2],'!']
n=0
for f in('a','b'):
    for l in open('/home/claude/w/tr/%s.txt'%f,encoding='utf8'):
        k,t=l.rstrip('\n').split('|',1)
        if f=='a' :continue
        for part in re.split(r'\\p|\\l\\p',t):
            p=re.sub(r'\\n|\\l',' ',part).replace('　',' ')
            p=p.replace('<1>','キャタピー').replace('<2>','サイコキネシス').replace('<3>','サイコキネシス')
            r=split(p)
            if len(r)>2:n+=1;print(k,part,'=>',r[:2])
print(n)
