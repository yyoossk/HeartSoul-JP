import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from PIL import Image
b=Bot('jp',None,'tx1');I=[]
def base():
    b.g.load_state('/tmp/adv_a_last.ss');b.settle(20000,'A');b.snap()
MSG=b'\x0f\x00\xd2\x6c\x41\x08\x09\x04\x02'
def show(n,sc,mp=None,gen=None,v3=None):
    base();g=b.g;s1=b.sb();s2=g.r32(0x300360c);o=(g.r8(s1+8),g.r8(s1+9),g.r8(s2+8))
    if v3 is not None:b.script(b'\x16\x03\x40'+struct.pack('<H',v3)+b'\x02');b.run(5)
    if mp:g.w8(s1+8,mp[0]);g.w8(s1+9,mp[1])
    if gen is not None:g.w8(s2+8,gen)
    b.script(sc);b.run(4);g.w8(s1+8,o[0]);g.w8(s1+9,o[1]);g.w8(s2+8,o[2]);b.run(120)
    g.shot('/tmp/_tx1.png');I.append(Image.open('/tmp/_tx1.png').convert('RGB').crop((0,104,240,160)));print(n,g.read(0x2021cd0 if 0 else struct.unpack('<I',open('/home/claude/w/out/m9.gba','rb').read()[0x2e47e8:0x2e47ec])[0]-0x0,8).hex())
S=b'\x25\x4d\x00'+MSG
show('ママ 男の家',S,(32,0),0,0);show('ママ 女の家',S,(32,2),1,0);show('ママ 変数3',S,None,None,3);show('ママ 変数4',S,None,None,4);show('ママ 変数0',S,None,None,0);show('本物のテレビ',b'\x05\xde\x0e\x42\x08',None,None,0)
for k in range(5,17):show('ファンクラブ%d'%k,b'\x16\x04\x80'+struct.pack('<H',k)+b'\x25\xa8\x00'+MSG)
c=Image.new('RGB',(3*480,((len(I)+2)//3)*112))
for i,q in enumerate(I):c.paste(q.resize((480,112),0),(i%3*480,i//3*112))
c.save('/tmp/tx1.png')
