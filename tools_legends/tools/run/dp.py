from lgf import *
F=[]
for r in('jp','m9'):
    b=boot(r,'dp','/tmp/rr_field_%s.ss'%r);g=b.g;b.script(sp(268)+b'\x27\x02');g.run(400);g.shot('/tmp/_dp.png');F.append(Image.open('/tmp/_dp.png').convert('RGB').copy())
    # もう一方の分かれ道も見る：図鑑がそろっているかを調べる所の結果を逆にした ROM
    g.close()
    p='/home/claude/w/out/%s.gba'%r
    import lgf,shutil
    d=bytearray(open(p,'rb').read());assert d[0x126ee0:0x126ee2]!=b'\xc0\x46';d[0x126ee1]^=1   # beq→bne
    q='/tmp/tour_dq_%s.gba'%r;open(q,'wb').write(d)
    from walk import W
    b=Bot.__new__(Bot);b.rom,b.tag=r,'tourdq'+r;b.s=W(q,b.tag,None);b.g=b.s.g;b.fr=0;b.log=open('/dev/null','w');g=b.g;g.load_state('/tmp/rr_field_%s.ss'%r);g.run(10)
    b.script(sp(268)+b'\x27\x02');g.run(400);g.shot('/tmp/_dp.png');F.append(Image.open('/tmp/_dp.png').convert('RGB').copy());g.close();os.remove(q)
o=Image.new('RGB',(4*482,320))
for i,x in enumerate(F):o.paste(x.resize((480,320),0),(i*482,0))
o.save('/tmp/dp.png')
