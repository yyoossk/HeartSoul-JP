import re,json,sys
LAB=re.compile(r'^([A-Za-z_]\w*)::?\s*$');ST=re.compile(r'^\s*\.string\s+"(.*)"\s*$')
def apply(path,texts,skip_if=True):
    L=open(path,encoding='utf-8').read().split('\n');out=[];i=0;n=0
    while i<len(L):
        out.append(L[i]);m=LAB.match(L[i]);i+=1
        if m and m.group(1) in texts:
            j0=i;en=''
            while i<len(L) and ST.match(L[i]): en+=ST.match(L[i]).group(1);i+=1
            if i==j0: continue
            # skip if label is inside .if region (previous non-empty line is .if/.else) or followed by .if
            prevs=[x for x in out[:-1] if x.strip()][-1:] 
            if skip_if and prevs and prevs[0].strip().startswith(('.if','.else')):
                out+=L[j0:i];continue
            t=texts[m.group(1)].replace('"','\\"')
            out.append('\t.string "%s%s"'%(t,'$' if en.endswith('$') else ''));n+=1
    open(path,'w',encoding='utf-8').write('\n'.join(out))
    return n
