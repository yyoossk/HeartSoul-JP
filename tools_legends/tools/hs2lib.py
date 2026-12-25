B=lambda g:g.r32(0x3003f80)+4
def fill(s,keep=3):
    g=s.g;s.a=a=g.read(B(g),80);n=420-keep
    p='/tmp/fill_%s.bin'%s.n;open(p,'wb').write(a*n+bytes(80*keep));g.cmd('poke','%X'%B(g),p)
def count(s):
    m=s.g.read(B(s.g),80*420);return sum(m[80*i:80*i+80]==s.a for i in range(420))
