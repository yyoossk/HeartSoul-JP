import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
shots=[]
for mp,lab,n in (('MAP_MT_EMBER_RUBY_PATH_B5F','MtEmber_RubyPath_B5F_EventScript_BrailleMessage',3),('MAP_SIX_ISLAND_DOTTED_HOLE_SAPPHIRE_ROOM','SixIsland_DottedHole_SapphireRoom_EventScript_BrailleMessage',2),('MAP_MT_EMBER_RUBY_PATH_B4F','MtEmber_RubyPath_B4F_EventScript_BrailleABC',1),('MAP_SIX_ISLAND_RUIN_VALLEY','SixIsland_RuinValley_EventScript_DottedHoleDoor',0)):
    t=T(); g=t.g
    t.script(t.warp(mp,0)); g.run(300)
    g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy[lab]); g.run(90)
    for i in range(max(n,1)+ (3 if n==0 else 0)):
        if n==0: g.press('A'); g.run(60)
        g.shot('/tmp/aud2/_b.png'); shots.append(Image.open('/tmp/aud2/_b.png').copy())
        if n: g.press('A'); g.run(60)
W=Image.new('RGB',(240*4,160*((len(shots)+3)//4)))
for i,s in enumerate(shots): W.paste(s,(240*(i%4),160*(i//4)))
W.save('/tmp/aud2/braille.png'); print(len(shots))
