import re,sys
sys.path.insert(0,'/home/claude/w/tools')
from tx import ENC
ENC.setdefault("'",b'\xB4')
def enc(s,eos=True,charset=ENC):
    """source-style string -> bytes"""
    o=bytearray();i=0
    while i<len(s):
        c=s[i]
        if c=='\\':
            k=s[i:i+2];i+=2
            if k=='\\n':o.append(0xFE)
            elif k=='\\l':o.append(0xFA)
            elif k=='\\p':o.append(0xFB)
            elif k=='\\"':o+=charset.get('"',b'\xB2')
            elif k=="\\'":o.append(0xB4)
            else:raise ValueError(k)
            continue
        if c=='{':
            j=s.index('}',i);t=s[i+1:j];i=j+1
            m=re.fullmatch(r'((?:FC|FD|F9|F8|F7)[0-9a-f]+)',t)
            if m:o+=bytes.fromhex(t);continue
            for w in t.split():
                if '{'+w+'}' in charset:o+=charset['{'+w+'}']
                elif re.fullmatch(r'0x[0-9A-Fa-f]+|\d+',w):o.append(int(w,0)&255)
                else:raise KeyError(w)
            continue
        if c=='$':
            break
        if c not in charset:raise KeyError(c)
        o+=charset[c];i+=1
    if eos:o.append(0xFF)
    return bytes(o)
