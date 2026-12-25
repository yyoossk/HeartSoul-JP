# できた ROM の全スクリプトから文章をたどり、英語の残り・幅のはみ出し・記号の食いちがいを調べる
import sys,struct,json,re,collections;sys.path.insert(0,'/home/claude/w/tools')
from lib import M
from tx import *
import tx
from ev import items,OK
import sd
R=open('/home/claude/w/out/jp.gba','rb').read()
u=lambda D,a:struct.unpack_from('<I',D,a)[0]
# スクリプトを全部たどる
st=[(x[7]&0x1ffffff,x[0]) for x in items()];seen={};refs_={}
g=json.load(open('/home/claude/w/maps.json'))
while st:
    a,k=st.pop()
    if a in seen or a>=0x1fffff0:continue
    seen[a]=k
    try:L=sd.dis(M,a,200)
    except Exception:continue
    for l in L:
        q=l.split();ad=int(q[0][:-1],16);op=q[1]
        n=[int(x,16) for x in q[2:] if re.fullmatch('[0-9a-f]+',x)]
        for v in n:
            if 0x8000000<=v<0xa000000:
                if op in('goto','call','goto_if','call_if','goto_if_unset'):st.append((v&0x1ffffff,k))
                else:refs_.setdefault(v&0x1ffffff,(k,ad,op))
print('scripts',len(seen),'data refs',len(refs_))
pickle=__import__('pickle');pickle.dump((seen,refs_),open('/tmp/scr.pkl','wb'))
