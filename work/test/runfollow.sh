#!/bin/bash
# runfollow.sh ROM state(名前) 方向キー : ダッシュ中の主人公とつれあるきの画面上のずれを1フレームごとに出す
ROM=$1; N=$2; K=${3:-L}
cd /tmp; cp $N.ss rf.ss; cp $N.sav rf.sav
S=0x0203a858
P=$(printf %x $((S+0x00*0x44))); F=$(printf %x $((S+0x02*0x44)))
ops="w1 w8=0201401a=21"
for i in $(seq 1 70); do ops="$ops hB$K:1 r16=$(printf %x $((0x$F+0x20))) r16=$(printf %x $((0x$F+0x24))) r16=$(printf %x $((0x$F+0x22))) r16=$(printf %x $((0x$P+0x20))) r16=$(printf %x $((0x$P+0x22)))"; done
python3 /home/claude/harness/g.py $ROM rf "$ops" | grep -o ': [0-9a-f]*' | tr -d ': ' | paste - - - - - | python3 -c "
import sys
out=[]
for l in sys.stdin:
    v=[int(x,16) for x in l.split()]
    v=[x-65536 if x>32767 else x for x in v]
    out.append(f'{v[0]+v[1]-v[3]},{v[2]-v[4]}')
print(' '.join(out))"
