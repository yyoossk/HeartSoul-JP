cd /home/claude/w; timeout ${3:-580} python3 tools/adv.py $1 - $2 50000 ${4:-560} > /tmp/adv_out_$2.txt 2>&1; grep "\*\*\|終わり\|Error\|Trace" /tmp/adv_out_$2.txt | cut -c1-230 | tail -4; tail -5 /tmp/adv_out_$2.txt | cut -c1-260; grep -v M30_108 /tmp/adv_$2.log > /dev/null
echo; grep  "Trace\|岩\|進めない\|ワープ不可\|ABAN" /tmp/adv_out_a.txt | cut -c1-140 | tail -8;tail -3  /tmp/adv_out_a.txt | cut -c1-140
