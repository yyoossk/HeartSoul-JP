"""どうくつの いりぐち を おける ばしょ さがし。
cavespot.py TARGET_LAYOUT  -> 同じタイルセットを使う 他マップの ワープ（どうくつ いりぐち）の まわり と
同じ ならびの ばしょを さがす"""
import json,struct,sys
L={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
def blk(lid):
    l=L[lid];d=open(l['blockdata_filepath'],'rb').read()
    return [struct.unpack_from('<H',d,i)[0] for i in range(0,len(d),2)]
import glob,os
RELAX=os.environ.get("RELAX")
maps=[json.load(open(f)) for f in glob.glob('data/maps/*/map.json')]
def ctx(b,W,H,x,y):
    g=lambda xx,yy: b[yy*W+xx]&0x3ff if 0<=xx<W and 0<=yy<H else None
    # 入口(x,y)= 下段, (x,y-1)=上段
    return (g(x-1,y-1),g(x+1,y-1),g(x-1,y),g(x+1,y)) if RELAX else (g(x-1,y-1),g(x+1,y-1),g(x-1,y),g(x+1,y),g(x-1,y-2),g(x,y-2),g(x+1,y-2))
def examples(prim,sec,only_prim=False):
    ex={}
    for j in maps:
        l=L.get(j['layout'])
        if not l or l['primary_tileset']!=prim or (not only_prim and l['secondary_tileset']!=sec): continue
        if j.get('map_type','') in('MAP_TYPE_INDOOR','MAP_TYPE_UNDERGROUND'): continue
        b=blk(j['layout']);W,H=l['width'],l['height']
        for w in j['warp_events']:
            x,y=w['x'],w['y']
            if not(1<=x<W-1 and 2<=y<H-1): continue
            bot=b[y*W+x]&0x3ff;top=b[(y-1)*W+x]&0x3ff
            ex.setdefault(ctx(b,W,H,x,y),[]).append((j['name'],x,y,top,bot))
    return ex
def search(tid,only_prim=False):
    l=L[tid];b=blk(tid);W,H=l['width'],l['height']
    ex=examples(l['primary_tileset'],l['secondary_tileset'],only_prim)
    res=[]
    for y in range(2,H-1):
        for x in range(1,W-1):
            c=ctx(b,W,H,x,y)
            if c in ex:
                n,ex_x,ex_y,top,bot=ex[c][0]
                if (b[y*W+x]&0x3ff)==bot: continue
                res.append((x,y,top,bot,n,ex_x,ex_y,'0x%x/0x%x'%(b[(y-1)*W+x]&0x3ff,b[y*W+x]&0x3ff)))
    return res
if __name__=='__main__':
    for r in search(sys.argv[1],len(sys.argv)>2): print(r)
