# ぶんしょう（ラベル）や スクリプトを その場で だして 画面を とる
#   python3 msgshow.py <state.ss> <out.png> ラベル,ラベル,...
import os
_D=os.path.dirname(os.path.abspath(__file__))
import sys,struct
OUT=sys.argv[2]; NAMES=sys.argv[3].split(',')
sys.argv=['x',sys.argv[1],OUT,'pos','/tmp/msgshow.ss']
src=open(os.path.join(_D,'scen_hns.py')).read().replace("HERE = os.path.dirname(os.path.abspath(__file__))","HERE = _D")
i=src.index('im = Image.new')
exec(src[:i].replace("for c in sys.argv[3].split(';'):","for c in []:"))
idle()
def run(script):
    g.call(SYM['ScriptContext_SetupScript']|1, script); g.run(60); shot()
    for k in range(10):
        if not busy(): break
        g.press('A',4,50); shot()
    idle()
def msg(sym):
    buf=SYM['gBlockSendBuffer']; b=bytes([0x69,0x0F,0])+struct.pack('<I',SYM[sym])+bytes([0x09,4,0x6B,0x02])
    for j,x in enumerate(b): g.w8(buf+j,x)
    run(buf)
for s in NAMES:
    run(SYM[s]) if 'EventScript' in s else msg(s)
from PIL import Image
im=Image.new('RGB',(240*6,160*((len(shots)+5)//6)))
for j,f in enumerate(shots): im.paste(Image.open(f),(240*(j%6),160*(j//6)))
im.save(OUT)
