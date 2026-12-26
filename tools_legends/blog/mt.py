"""画面をあつめる: 名前ごとに 状態・スクリプト・押す物"""
from lgf import *
def W(m,x,y):
    import json;g,n=json.load(open('/home/claude/w/maps.json'))[m];return b'\x39'+bytes([g,n,255])+h16(x)+h16(y)+b'\x27\x02'
DAY='/tmp/rd_rj.ss';RICH='/tmp/rr_field_jp.ss'
E='B'
J={
 'elm':dict(st='/home/claude/w/st16.ss',plan='UUUU'),
 'lab':dict(st=RICH,script=W('NewBarkTown_Lab_hns',6,9),plan='.....'),
 'boss3':dict(st=RICH,script=W('LakeOfRage_hns',32,29),plan='....UAAAAAAAA',mx=30),
 'ar9':dict(st='/tmp/x9.ss',plan='..L..R..B..'*3,mx=33,hold=0),
 'ar2':dict(st='/tmp/x2.ss',plan='..L..R..B..'*3,mx=33),
 'arho':dict(st='/tmp/hc_aim.ss',plan='.....A.....',mx=12),
 'lug':dict(st='/tmp/bs0.ss',plan='.A......A....',mx=14),
 'ho':dict(st='/tmp/bs1.ss',plan='.A......A....',mx=14),
 'arc':dict(st='/tmp/bs2.ss',plan='.A......A....',mx=14),
 'mega':dict(st='/home/claude/w/meg3.ss',plan='.SA......lA....',mx=16),
 'ring':dict(st=DAY,plan='.R.R.LA.BE.RA',mx=14),
 'dep':dict(st=RICH,script=W('GoldenrodCity_DepartmentStore_5F_hns',13,6),plan='...UAAAAAAA',mx=14),
 'day':dict(st=DAY,plan='DDLLUURR',mx=8),
 'forest':dict(st=DAY,script=W('IlexForest_hns',30,38),plan='.....RRLL',mx=10),
}
if __name__=='__main__':
    for t in sys.argv[1:]:film('mt'+t,**J[t])
