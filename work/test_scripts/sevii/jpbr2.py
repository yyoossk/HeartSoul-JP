import struct,itertools
R=open('/home/claude/fr/frj.gba','rb').read()
strs=[]
for start in (0x16c8ab,0x16d8ee):
    a=start;L=[]
    while True:
        op=R[a]
        if op in (0x16,0x04): a+=5
        elif op==0x78:
            p=struct.unpack_from('<I',R,a+1)[0]&0x1ffffff; a+=5
            s=[];q=p
            while R[q]!=0xff: s.append(R[q]);q+=1
            L.append(s)
        else: break
    strs.append(L)
V={'1':'あ','12':'い','14':'う','124':'え','24':'お'}
cons={'6':'か','56':'さ','35':'た','3':'な','36':'は','356':'ま','5':'ら'}
rows={'か':'かきくけこ','さ':'さしすせそ','た':'たちつてと','な':'なにぬねの','は':'はひふへほ','ま':'まみむめも','ら':'らりるれろ','あ':'あいうえお'}
T={}
for v,(vk) in V.items():
    T[frozenset(v)]='あいうえお'['あいうえお'.index(V[v])] if False else V[v]
order='あいうえお'
for c,r in cons.items():
    for v,vk in V.items():
        T[frozenset(c+v)]=rows[r][order.index(vk)]
T.update({frozenset('34'):'や',frozenset('346'):'ゆ',frozenset('345'):'よ',frozenset('3'):'わ',frozenset('35'):'を',frozenset('356'):'ん',frozenset('25'):'ー',frozenset('2'):'っ',frozenset('5'):'゛',frozenset('6'):'゜',frozenset(''):'　',frozenset('256'):'。',frozenset('23'):'、'})
best=[]
for perm in itertools.permutations('123456'):
    sc=0
    for L in strs:
        for s in L:
            for b in s:
                d=frozenset(perm[i] for i in range(6) if b>>i&1)
                sc+= d in T
    best.append((sc,perm))
best.sort(reverse=True); print(best[:5], sum(len(s) for L in strs for s in L))
perm=best[0][1]
for L in strs:
    for s in L:
        print(''.join(T.get(frozenset(perm[i] for i in range(6) if b>>i&1),'?') for b in s))
    print()
