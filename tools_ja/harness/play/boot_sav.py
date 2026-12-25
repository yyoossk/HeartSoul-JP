#!/usr/bin/env python3
"""ユーザーの .sav から「つづきから」で はじめて ステートを つくる。
つかいかた: python3 boot_sav.py ROM.gba user.sav out.ss
"""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from gba import GBA
rom,sav,out=sys.argv[1:4]
g=GBA(rom,sav); g.run(600)
for i in range(14): g.press('A',4,60)
g.run(300); g.shot(out+'.png'); g.save_state(out); g.close()
