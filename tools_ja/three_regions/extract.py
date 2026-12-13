import json,struct,re,sys,glob,os
import walk_jp,walk_us,jptext
PH=re.compile(r'\{(PLAYER|RIVAL|STR_VAR_\d|KUN)\}')
def sim(e,j):
    if e is None or j is None: return -5
    if not re.search(r'[A-Za-z]{3}',e): return -5   # 英語でない（もう訳してある）
    sc=0
    sc+= 2 if sorted(PH.findall(e))==sorted(PH.findall(j)) else -3
    sc-= abs(e.count('\\p')-j.count('\\p'))*1.0
    le=len(e);lj=len(j)
    r=lj/max(le,1)
    sc+= 2 if 0.3<=r<=1.1 else (-1 if 0.15<=r<=1.6 else -4)
    return sc
def align(E,J):
    n,m=len(E),len(J);G=-1.5
    D=[[0]*(m+1) for _ in range(n+1)];B=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): D[i][0]=D[i-1][0]+G;B[i][0]=1
    for j in range(1,m+1): D[0][j]=D[0][j-1]+G;B[0][j]=2
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=[(D[i-1][j-1]+sim(E[i-1],J[j-1]),0),(D[i-1][j]+G,1),(D[i][j-1]+G,2)]
            D[i][j],B[i][j]=max(c)
    i,j=n,m;out=[]
    while i>0 and j>0:
        if B[i][j]==0:
            if sim(E[i-1],J[j-1])>=2: out.append((i-1,j-1))
            i-=1;j-=1
        elif B[i][j]==1: i-=1
        else: j-=1
    return out[::-1]
US_TEXT={}
ADDR={}
R='/home/claude/heartsoul-jp/'
def run(rom,pret,table,mapfilter,out):
    jp=walk_jp.JP(rom,pret); d=jp.d
    G=json.load(open(pret+'/data/maps/map_groups.json'))
    files=glob.glob(R+'data/maps/*/scripts.inc')+glob.glob(R+'data/maps/*/text.inc')+glob.glob(R+'data/scripts/*.inc')+glob.glob(R+'data/text/*.inc')
    us=walk_us.US(files)
    lab=None
    for f in files:
        for l in open(f,encoding='utf-8'):
            m=re.match(r'^(\w+)::?',l)
            if m: lab=m.group(1)
            elif lab and l.strip().startswith('.string'):
                mm=re.search(r'"(.*)"',l)
                if mm: US_TEXT[lab]=US_TEXT.get(lab,'')+mm.group(1)
    res={};st={'pairs':0,'ok':0,'bad':0,'maps':0,'nomap':0}
    bad=[]
    def pair(ul,ja,mapn):
        if not ul or ul in('0','NULL') or ja==0: return
        a=us.walk(ul); b=jp.walk(ja); st['pairs']+=1
        if not a and not b: return
        jt=[jptext.decode(d,p-0x08000000)[0] for k,p in b]
        et=[US_TEXT.get(l) for k,l in a]
        for i,j in align(et,jt):
            l=a[i][1]
            if l not in res and jt[j] is not None: res[l]=jt[j]; ADDR[l]=b[j][1]; st['ok']+=1
        if len(a)!=len(b): st['bad']+=1; bad.append((mapn,ul,len(a),len(b)))
    for gi,g in enumerate(G['group_order']):
        gp=struct.unpack_from('<I',d,table+4*gi)[0]-0x08000000
        for mi,mn in enumerate(G[g]):
            if not mapfilter(mn): continue
            src=mn if os.path.exists(R+'data/maps/'+mn) else mn+'_Frlg'
            if not os.path.exists(R+'data/maps/%s/map.json'%src): st['nomap']+=1; continue
            mj=json.load(open(R+'data/maps/%s/map.json'%src)); st['maps']+=1
            h=struct.unpack_from('<I',d,gp+4*mi)[0]-0x08000000
            ev,ms=struct.unpack_from('<II',d,h+4)
            e=ev-0x08000000
            no,nw,nc,nb=d[e:e+4]; po,pw,pc,pb=struct.unpack_from('<IIII',d,e+4)
            objs=[x for x in mj.get('object_events',[])]
            for k in range(min(no,len(objs))):
                pair(objs[k].get('script'),struct.unpack_from('<I',d,po-0x08000000+24*k+0x10)[0],src)
            cos=mj.get('coord_events',[])
            for k in range(min(nc,len(cos))):
                if cos[k].get('type')=='trigger': pair(cos[k].get('script'),struct.unpack_from('<I',d,pc-0x08000000+16*k+0xC)[0],src)
            bgs=mj.get('bg_events',[])
            for k in range(min(nb,len(bgs))):
                if bgs[k].get('type')=='sign' and d[pb-0x08000000+12*k+5]<5:
                    pair(bgs[k].get('script'),struct.unpack_from('<I',d,pb-0x08000000+12*k+8)[0],src)
            # map scripts
            lab=src+'_MapScripts'
            if lab in us.idx and ms:
                ul=[];i=us.idx[lab]+1
                while i<len(us.lines) and us.lines[i].startswith('map_script'):
                    p=[x.strip() for x in us.lines[i].split(None,1)[1].split(',')]; ul.append(p); i+=1
                o=ms-0x08000000;jl=[]
                while d[o]!=0: jl.append((d[o],struct.unpack_from('<I',d,o+1)[0])); o+=5
                for (ty,lb),(jt,jpp) in zip(ul,jl):
                    if 'TABLE' in ty:
                        ut=[];i=us.idx.get(lb,-9)+1
                        while 0<i<len(us.lines) and us.lines[i].startswith('map_script_2'):
                            ut.append(us.lines[i].split(',')[-1].strip()); i+=1
                        o2=jpp-0x08000000;jt2=[]
                        while struct.unpack_from('<H',d,o2)[0]!=0: jt2.append(struct.unpack_from('<I',d,o2+4)[0]); o2+=8
                        for a,b in zip(ut,jt2): pair(a,b,src)
                    else: pair(lb,jpp,src)
    # ならび順で うめる：同じファイルの ラベル順 ＝ ROM の 文章の 並び順
    order={}
    for f in files:
        lab=None;labs=[]
        for l in open(f,encoding='utf-8'):
            m=re.match(r'^(\w+)::?',l)
            if m: lab=m.group(1)
            elif lab and l.strip().startswith('.string') and (not labs or labs[-1]!=lab): labs.append(lab)
        order[f]=labs
    filled=0
    for _ in range(4):
     for f,labs in order.items():
      for i,l in enumerate(labs):
        if l not in ADDR: continue
        a=ADDR[l]-0x08000000
        for k in range(i+1,len(labs)):
            n=labs[k]
            t,ln=jptext.decode(d,a)
            if t is None: break
            a+=ln
            if n in ADDR: break
            t2,_=jptext.decode(d,a)
            if n not in res and t2 is not None and sim(US_TEXT.get(n),t2)>=2:
                res[n]=t2; ADDR[n]=a+0x08000000; filled+=1; us.where.setdefault(n,f)
            elif n not in res: break
      for i in range(len(labs)-1,-1,-1):   # うしろ向き
        l=labs[i]
        if l not in ADDR or i==0: continue
        n=labs[i-1]
        if n in res: continue
        a=ADDR[l]-0x08000000
        # ひとつ前の文章：a-2 から さかのぼって FF をさがす
        j=a-2
        while j>0 and d[j]!=0xFF and a-j<1500: j-=1
        t2,ln=jptext.decode(d,j+1)
        if t2 is not None and j+1+ln==a and sim(US_TEXT.get(n),t2)>=2:
            res[n]=t2; ADDR[n]=j+1+0x08000000; filled+=1; us.where.setdefault(n,f)
    print('filled by order',filled)
    json.dump({'texts':res,'where':{l:us.where.get(l) for l in res}},open(out,'w'),ensure_ascii=False,indent=0)
    print(st,'texts',len(res))
    json.dump(bad,open(out+'.bad.json','w'))
if __name__=='__main__':
    if sys.argv[1]=='em':
        run('../roms/em/Pocket Monsters - Emerald (Japan).gba','pe',0x45e998,lambda m:True,'em_jp.json')
    if sys.argv[1]=='fr':
        sev=re.compile(r'(One|Two|Three|Four|Five|Six|Seven)Island|NavelRock|BirthIsland|TrainerTower|AlteringCave|PatternBush|DottedHole|LostCave|TanobyRuins|TanobyChambers|BerryForest|IcefallCave|MtEmber|RuinValley|SevaultCanyon|KindleRoad|TreasureBeach|CapeBrink|BondBridge|WaterLabyrinth|ResortGorgeous|WaterPath|GreenPath|OutcastIsland|MemorialPillar|ThreeIslandPort|Seagallop|RocketWarehouse|Route2[0-9]?$')
        run('../roms/fr/Pocket Monsters - FireRed (Japan) (Rev 1).gba','pf',0x311f70,lambda m: bool(sev.search(m)) and not m.startswith('Route2'),'fr_jp.json')
