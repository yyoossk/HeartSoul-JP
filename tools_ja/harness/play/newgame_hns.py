# 新しいゲームから ワカバタウンの れんらくせん受付の前（11,23・下向き）まで すすめて ステートを保存
#   python3 newgame_hns.py out.ss
import sys,os,subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.dirname(HERE))
from gba import GBA
ROM=os.path.join(HERE,'../../../pokehns.gba')
g=GBA(ROM); g.run(600)
for i in range(120): g.press('A',4,30)
g.save_state('/tmp/_ng1.ss'); g.close()
steps=["RR A RR A S A A10 A10 A10 A10 A10 A10 A10 A10 A10 A10","RR RR RR S W60 A A A A5 A5 A5 A5 A5 A5 A10 A10 A10 A10",
 "RR W60 A W30 A A A A A5 A5 A5 A5 A5 A10 A10 A10 A10 A10","R16 R16 R16 R16 R16 U16 U16 U16 W60","U16 U16 R16 R16 R16 W120",
 "D16 D16 R16 R16 R16 U16 U16 W150","A A A A A A A A A A A A","u W10 A W60 A A A A W30 B B U16 W120","A W40 L16 W150",
 "L24 W150 A A A A A A","D16 D16 W30 L16 L16 A A A A A A A A A A A A",
 "A A A A A A A A A A A A A A A A A A A A A A A A A A A A A A","L16 D16 D16 D16 D24 W150",
 "D16 D16 D16 D16 D16 D16 D16 D16 D16 D16 L16 L16 L16 L16 L16 L16 L16 L16 L16 D16 W20","D16 D16 D16 D16 D16 d W10"]
src='/tmp/_ng1.ss'
for k,st in enumerate(steps):
    dst='/tmp/_ng%d.ss'%(k+2)
    r=subprocess.run([sys.executable,os.path.join(HERE,'cont_hns.py'),src,st,dst],capture_output=True,text=True); src=dst
print(r.stdout.strip())
import shutil; shutil.copy(src,sys.argv[1])
