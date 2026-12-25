import sys,re,struct
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
lo,hi=int(sys.argv[1],16),int(sys.argv[2],16)
refs=set()
for m in re.finditer(rb'(?s)(....)',R[:0x800000]) if 0 else []: pass
import array
# 4バイトの　ポインタ（ずれた　ばしょも）
b=R[:0x800000]
for i in range(0,len(b)-3):
    v=b[i]|b[i+1]<<8|b[i+2]<<16|b[i+3]<<24
    if 0x08000000+lo<=v<0x08000000+hi: refs.add(v-0x08000000)
for a in sorted(refs):
    t,e,bad=decode(a)
    if bad==0: print(hex(a),t[:160])
