"""preview.py LAYOUT out.png x0 y0 w h  [x,y,mt ...]  : 一時的に メタタイルを おきかえて 描く"""
import sys,struct,json,shutil,os,tempfile
sys.path.insert(0,os.path.dirname(__file__))
import render_map as R
lid,out,x0,y0,w,h=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7])
L=[l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if l.get('id')==lid][0]
p=L['blockdata_filepath'];orig=open(p,'rb').read();b=bytearray(orig)
for e in sys.argv[7:]:
    x,y,mt=[int(v,0) for v in e.split(',')]
    o=(y*L['width']+x)*2;v=struct.unpack_from('<H',b,o)[0]
    struct.pack_into('<H',b,o,(v&~0x3ff)|mt)
R.render(lid,(x0,y0,w,h),False,bytes(b)).resize((w*32,h*32)).save(out)
