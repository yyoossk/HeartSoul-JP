from lbt import *
two=lambda *f:(lambda b:[x(b) for x in f])
IT=bag((28,9),(32,3),(33,3),(43,3),(48,3),(49,3),(121,3),(127,3),(128,3),(1,9),(4,3))
me=[give(150,60,None,[14,97,106,294]),give(6,60,None,[53,19,14,89])]
D={
 'heal':([give(150,60,None,[156,14,97,45])],(143,45),['llA','A','rA','A','lllA','rA','A','rA','A'],dict(after=IT)),
 'heal2':([give(94,60,None,[156,92,95,86]),give(6,50)],(113,60),['llA','A','A','rA','A','rRA','A','rA','A','rA','A'],dict(after=IT)),

 'it1':(me,(129,5),['rA','A','rRA','A','rRRA','A','rDA','A','rDRA','A'],dict(after=two(IT,hp(50,8)))),
 'it2':(me,(129,5),['rDRRA','A','rDDA','A','rDDRA','A','rDDRRA','A','A'],dict(after=two(IT,hp(50,0x10)))),
 'ball':(me,(129,5),['llllA','A','A','B','B','B'],dict(after=IT)),
 'ballm':(me,(150,70),['llllA','A','llllA','A','llllA'],dict(after=IT)),
 'run':(me,(150,70),['lllllA','lllllA','lllllA'],dict()),
 'sw':(me,(143,50),['ERA','EA','EB','lA'],dict()),
 'tr':(None,None,['A','A','A','A','A','A','A','A','A','A','A','A'],dict(st='/tmp/bs_tr_%s.ss',first=60)),
 'mega':(None,None,['S','A','A','A','A','A'],dict(st='/tmp/bs_mega_%s.ss',first=60)),
 'megb':(None,None,['A','A','S'],dict(st='/tmp/bs_mega_%s.ss',first=60)),
 'evo':(None,None,['A','A','A','A','A','A','A','B'],dict(st='/tmp/bs_evo_%s.ss',first=60,wait=700)),
 'low':(None,None,['A','A','A','A','A','A','A','A'],dict(st='/tmp/bs_weak_%s.ss',first=60)),
 'dbl':(None,None,['A','A','A','A','A','A','A','A','A','A'],dict(st='/tmp/bs_dbl_%s.ss',first=60)),
}
if __name__=='__main__':
    for t in sys.argv[1:]:
        t,_,r=t.partition(':');a,b_,c,d=D[t];turns(t,a,b_,c,rom=r or 'jp',**d)
