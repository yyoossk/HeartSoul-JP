import sys
from PIL import Image
def load(p): return Image.open(p).convert('RGB')
def pair(a,b,out):
    A=load(a).resize((480,320),Image.NEAREST); B=load(b).resize((480,320),Image.NEAREST)
    im=Image.new('RGB',(976,320),(255,255,255)); im.paste(A,(0,0)); im.paste(B,(496,0)); im.save(out)
def single(a,out):
    load(a).resize((480,320),Image.NEAREST).save(out)
if __name__=='__main__':
    if len(sys.argv)==4: pair(*sys.argv[1:])
    else: single(*sys.argv[1:])
