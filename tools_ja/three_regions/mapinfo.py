import json,struct,sys
L={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
def blk(lid):
    l=L[lid];d=open(l['blockdata_filepath'],'rb').read()
    return l,[struct.unpack_from('<H',d,i)[0] for i in range(0,len(d),2)]
if __name__=='__main__':
  for n in sys.argv[1:]:
    j=json.load(open(f'data/maps/{n}/map.json'));l,b=blk(j['layout'])
    print(n,l['primary_tileset'],l['secondary_tileset'])
    for w in j['warp_events']:
        v=b[w['y']*l['width']+w['x']];print('  warp',w['x'],w['y'],w['dest_map'],'mt=0x%x col=%d elev=%d'%(v&0x3ff,(v>>10)&3,v>>12))
import re as _re
def _attrs(sym):
    H=open('src/data/tilesets/headers.h').read();M=open('src/data/tilesets/metatiles.h').read()
    a=_re.search(r'const struct Tileset %s =\s*\{(.*?)\};'%sym,H,_re.S).group(1)
    an=_re.search(r'\.metatileAttributes = (\w+)',a).group(1)
    p=_re.search(r'%s\[\] = INCBIN_U(16|32)\("([^"]+)"'%an,M)
    d=open(p.group(2),'rb').read();sz=int(p.group(1))//8
    return [int.from_bytes(d[i:i+sz],'little') for i in range(0,len(d),sz)],sz
def behavior(lid,mt):
    l=L[lid];hns=l.get('layout_version') in('hns','frlg');NM=640 if hns else 512
    a,sz=_attrs(l['primary_tileset']) if mt<NM else _attrs(l['secondary_tileset'])
    v=a[mt if mt<NM else mt-NM]
    return v&0x1ff if sz==4 else v&0xff
def show(lid,x0,y0,w,h):
    l,b=blk(lid);W=l['width']
    for y in range(y0,y0+h):
        print('%3d '%y+' '.join('%03x:%x%02x'%(b[y*W+x]&0x3ff,(b[y*W+x]>>10)&3,behavior(lid,b[y*W+x]&0x3ff)&0xff) for x in range(x0,x0+w)))
