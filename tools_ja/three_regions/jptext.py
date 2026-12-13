import re
from collections import defaultdict
CM='/home/claude/heartsoul-jp/charmap.txt'
_b=defaultdict(list); FD={}; FC={}
for l in open(CM,encoding='utf-8'):
    l=l.strip()
    m=re.match(r"^'(.+?)'\s*=\s*([0-9A-F]{2})\s*(@.*)?$",l)
    if m: _b[int(m.group(2),16)].append(m.group(1)); continue
    m=re.match(r"^(\w+)\s*=\s*FD ([0-9A-F]{2})\s*(@.*)?$",l)
    if m and not m.group(1).startswith('B_'): FD.setdefault(int(m.group(2),16),m.group(1))
    m=re.match(r"^(\w+)\s*=\s*FC ([0-9A-F]{2})\s*(@.*)?$",l)
    if m: FC.setdefault(int(m.group(2),16),m.group(1))
CH={k:v[-1] for k,v in _b.items()}
CH[0xB0]='‥'; CH[0x00]='　'
FCARGS={1:1,2:1,3:1,4:3,5:1,6:1,8:1,0xB:2,0xC:1,0xD:1,0xE:1,0x10:2,0x11:1,0x12:1,0x13:1,0x14:1}
def decode(d,o,maxlen=4000):
    s=[];i=o
    if not (0<=o<len(d)): return None,0
    while i<o+maxlen and i<len(d):
        b=d[i];i+=1
        if i>=len(d)-4: return None,0
        if b==0xFF: return ''.join(s),i-o
        if b==0xFE: s.append('\\n')
        elif b==0xFB: s.append('\\p')
        elif b==0xFA: s.append('\\l')
        elif b==0xFD: s.append('{%s}'%FD.get(d[i],'0x%02X'%d[i])); i+=1
        elif b==0xFC:
            c=d[i];i+=1;n=FCARGS.get(c,0)
            args=' '.join('%d'%x for x in d[i:i+n]); i+=n
            s.append('{%s%s}'%(FC.get(c,'FC_%02X'%c),(' '+args) if args else ''))
        elif b in CH: s.append(CH[b])
        else: return None,0
    return None,0
