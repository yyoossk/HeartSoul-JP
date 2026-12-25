#!/usr/bin/env python3
"""フラグ・変数の名前から番号を出す（ext も ふくむ）。
つかいかた: python3 ev_hns.py FLAG_RESCUED_BIRCH VAR_LITTLEROOT_TOWN_STATE ...
"""
import os,re,sys,functools
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../include/constants/')
d={}
for f in ['flags_hns.h','vars_hns.h','vars_ext_hns.h','flags_ext_hns.h','vars.h','flags.h']:
    p=R+f
    if not os.path.exists(p): continue
    for m in re.finditer(r'#define (\w+)\s+([^\n/]+)',open(p,encoding='utf-8').read()): d.setdefault(m.group(1),m.group(2).strip())
@functools.lru_cache(None)
def ev(n):
    e=d[n]
    for k in sorted(set(re.findall(r'[A-Z_][A-Z_0-9]+',e)),key=len,reverse=True):
        if k in d and k!=n: e=re.sub(r'\b'+k+r'\b',str(ev(k)),e)
    return eval(e)
if __name__=='__main__':
    for n in sys.argv[1:]:
        try: v=ev(n); print('%s=%d (0x%X)'%(n,v,v))
        except Exception as x: print(n,'?',x)
