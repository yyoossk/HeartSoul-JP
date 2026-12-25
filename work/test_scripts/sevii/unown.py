import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
import collections
ch=sys.argv[1]
t=T('/tmp/sev/ev_late.ss'); g=t.g
t.script(t.sf(0x2086)+t.warp(ch,255,11,13)); g.run(400)
c=collections.Counter()
for n in range(12):
    for i in range(400):
        k=['UP','DOWN'][i%2]; g.hold(k); g.run(16); g.hold('none'); g.run(2)
        if t.cb()==sy['BattleMainCB2'] or g.r32(sy['gMain']+4)&~1 not in (sy['CB2_Overworld'],sy['CB2_OverworldBasic']): break
    g.run(200)
    p=g.r32(sy['gEnemyParty']); sp=None
    letter=((((p>>24)&3)<<6)|(((p>>16)&3)<<4)|(((p>>8)&3)<<2)|(p&3))%28
    c['?!ABCDEFGHIJKLMNOPQRSTUVWXYZ'[ (letter+2)%28 ] if False else 'ABCDEFGHIJKLMNOPQRSTUVWXYZ?!'[letter]]+=1
    # にげる
    for i in range(40):
        g.hold(['RIGHT','DOWN','A','B'][i%4]); g.run(4); g.hold('none'); g.run(16)
        if t.ow() and g.r8(sy['sGlobalScriptContextStatus'])==2: break
    g.run(120)
print(ch,dict(c))
