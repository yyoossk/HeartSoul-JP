import re
cm={}
jp=False
for l in open('/home/claude/src/HeartSoul-JP/charmap.txt',encoding='utf-8'):
    if l.startswith('@ Hiragana'): jp=True
    if not jp: continue
    m=re.match(r"^'(.+?)'\s*=\s*([0-9A-Fa-f]{2})\s*$",l)
    if m:
        ch=m.group(1); b=int(m.group(2),16)
        if b not in cm or ch in ('　',): cm.setdefault(b,ch)
cm[0]='　'; cm[0xFE]='\\n'; cm[0xFA]='\\l'; cm[0xFB]='\\p'
enc={}
for b,ch in cm.items(): enc.setdefault(ch,b)
def decode(R,off):
    out=[];i=off
    while R[i]!=0xFF:
        b=R[i]
        if b==0xFD: out.append('{%02X}'%R[i+1]); i+=2; continue
        if b==0xFC: out.append('{FC %02X}'%R[i+1]); i+=2; continue
        out.append(cm.get(b,'[%02X]'%b)); i+=1
    return ''.join(out),i+1
def encode(s): return bytes(enc[c] for c in s)
