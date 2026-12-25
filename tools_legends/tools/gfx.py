import os,glob,sys,pickle
A='/home/claude/up/hnsx/';B='/home/claude/heartsoul-jp/'
M=open('/home/claude/w/out/m9.gba','rb').read()
E=open(A+'pokehns.gba','rb').read();J=open(B+'pokehns.gba','rb').read()
ext=('.4bpp','.8bpp','.1bpp','.2bpp','.lz','.smol','.smolTM','.fastSmol','.bin','.gbapal','.pal','.rl','.latfont','.fwjpnfont','.hwjpnfont')
out=[];miss=[]
for r,_,fs in os.walk(A+'graphics'):
    for f in fs:
        if not f.endswith(ext):continue
        p=os.path.join(r,f);q=B+p[len(A):]
        if not os.path.exists(q):continue
        a=open(p,'rb').read();b=open(q,'rb').read()
        if a==b or len(a)<32:continue
        if E.count(a)==0:continue   # not linked
        h=[];o=M.find(a)
        while o>=0:h.append(o);o=M.find(a,o+1)
        (out if h else miss).append((p[len(A):],len(a),len(b),h))
for x in sorted(out):print('OK',x[0],x[1],x[2],[hex(v) for v in x[3]])
for x in sorted(miss):print('--',x[0],x[1],x[2])
pickle.dump(out,open('/home/claude/w/gfx.pkl','wb'))
