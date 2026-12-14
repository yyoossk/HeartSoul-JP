# ステートから キー操作を すすめて 画面写真を ならべる
#   python3 cont.py in.ss "A U16 D16 d W60 S RR" out.ss|-
#   大文字の方向+フレーム＝おしっぱなしで歩く / 小文字＝1回おす / A B S(START) SE RR LL / Wn＝まつ
import sys,struct,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(HERE))
from gba import GBA
from PIL import Image
g=GBA(os.path.join(HERE,'../../../pokehns.gba')); g.load_state(sys.argv[1])
def loc():
    p=g.r32(0x030041dc); b=g.read(p,12)
    o=g.read(0x02002710,0x24); x,y=struct.unpack_from('<hh',o,0x10)
    return b[4],b[5],(x-7,y-7)
shots=[]
for i,st in enumerate(sys.argv[2].split()):
    k=st.rstrip('0123456789'); n=int(st[len(k):] or 1)
    if k in ('u','d','l','r'):
        g.press({'u':'UP','d':'DOWN','l':'LEFT','r':'RIGHT'}[k],4,20)
    elif k in ('U','D','L','R'):
        g.hold({'U':'UP','D':'DOWN','L':'LEFT','R':'RIGHT'}[k]); g.run(n); g.hold('none'); g.run(8)
    elif k=='W': g.run(n)
    else:
        key={'A':'A','B':'B','S':'START','SE':'SELECT','RR':'R','LL':'L'}[k]
        for _ in range(n): g.press(key,4,24)
    f='/tmp/s/c%02d.png'%i; g.shot(f); shots.append(f)
print('loc',loc())
if sys.argv[3]!='-': g.save_state(sys.argv[3])
shots=shots[-16:]
im=Image.new('RGB',(240*4,160*((len(shots)+3)//4)))
for i,f in enumerate(shots): im.paste(Image.open(f),(240*(i%4),160*(i//4)))
im.save('/tmp/s/cont.png')
