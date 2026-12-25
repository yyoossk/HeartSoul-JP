cd /home/claude/w
for x in win lose run boss; do echo "== $x"; timeout 300 python3 tools/flash.py $x jp 2>&1 | tail -3|cut -c1-300; done
for i in 3 9 20; do for r in win; do echo "== bw $i $r";timeout 200 python3 tools/bw.py $i jp $r 2>&1 | tail -2|cut -c1-300; done; done
python3 tools/lag.py 2>&1 | tail -4|cut -c1-300
echo FIN
