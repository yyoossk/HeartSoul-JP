import json,re,sys
sys.path.insert(0,'/home/claude/heartsoul-jp/tools_ja/three_regions')
import jptext
def run(js,rom):
    d=open(rom,'rb').read()
    J=json.load(open(js)); A=J['addr']; W=J['where']
    files={}
    for l,f in W.items():
        if f: files.setdefault(f,None)
    out=[]
    for f in files:
        labs=[];lab=None
        for line in open(f,encoding='utf-8'):
            m=re.match(r'^(\w+)::?',line)
            if m: lab=m.group(1)
            elif lab and line.strip().startswith('.string') and (not labs or labs[-1]!=lab): labs.append(lab)
        prev=None
        for l in labs:
            if l not in A: prev=None if prev is None else prev; continue
            if prev is not None:
                a=A[prev]-0x08000000; t,ln=jptext.decode(d,a); a+=ln
                k=0; mids=[]
                while a<A[l]-0x08000000 and k<6:
                    t,ln=jptext.decode(d,a)
                    if t is None: break
                    mids.append(t); a+=ln; k+=1
                if a!=A[l]-0x08000000 or mids:
                    out.append((f.split('/')[-2],prev,l,len(mids),mids[:2]))
            prev=l
    return out
o=run(sys.argv[1],sys.argv[2])
print(len(o))
json.dump(o,open(sys.argv[3],'w'),ensure_ascii=False,indent=0)
