# em_jp.json などの日本語を、英語のままの .string に反映する
import json,re,sys
R='/home/claude/heartsoul-jp/'
j=json.load(open(sys.argv[1]))
t=j['texts'];w=j['where']
byf={}
only=sys.argv[2] if len(sys.argv)>2 else ''
for l,f in w.items():
    if f and only in f: byf.setdefault(f,[]).append(l)
LAB=re.compile(r'^([A-Za-z_]\w*)::?\s*$');ST=re.compile(r'^\s*\.string\s+"(.*)"\s*$')
n=0
for f,labs in byf.items():
    labs=set(labs);L=open(f,encoding='utf-8').read().split('\n');out=[];i=0
    while i<len(L):
        out.append(L[i]);m=LAB.match(L[i]);i+=1
        if m and m.group(1) in labs:
            j0=i;en=''
            while i<len(L) and ST.match(L[i]): en+=ST.match(L[i]).group(1);i+=1
            if i==j0 or not re.search(r'[A-Za-z]{3}',re.sub(r'\{[^}]*\}','',en)):
                out+=L[j0:i];continue
            out.append('\t.string "%s%s"'%(t[m.group(1)].replace('"','\\"'),'$' if en.endswith('$') else ''));n+=1
    open(f,'w',encoding='utf-8').write('\n'.join(out))
print('applied',n)
