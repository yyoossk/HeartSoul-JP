from lb3 import *
n=sys.argv[1]
P2=[give(6,50,None,[53,19,14,89]),give(150,50,None,[94,105,14,240])]
wd=lambda a,l,c,m:sp(0)+b'\xb6'+h16(a)+bytes([l])+h16(0)+h16(c)+bytes([m])+h16(0)+b'\xb7\x27\x02'
if n=='w1':turns('w1',P2,None,['A','A','A','lA','A','A','A','llA','A'],script=wd(143,50,113,50),wait=700)
if n=='w2':turns('w2',P2,None,['llllA','A','ERA','A','rA','A','A','lllllA'],script=wd(25,30,129,20),wait=700,after=IT)
if n in('g0','g1'):turns(n,None,None,['A']*12,st='/tmp/tag%s.ss'%n[1],first=300,wait=400)
