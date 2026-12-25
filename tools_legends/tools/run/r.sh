N=$(tail -4000 /tmp/adv_a.log | grep -o "^[0-9]* " | sort -n | tail -1)
/home/claude/w/tools/run/go.sh jp a 590 570 | tail -12
awk -v n=$N '$1>n' /tmp/adv_a.log > /tmp/adv_new.log
echo ----; sed "s/('0x402[ab]', [0-9]*, [0-9]*),\? \?//g; s/('0x40e[79a]', [0-9]*, [0-9]*),\? \?//g;s/('0x4010', [0-9]*, [0-9]*),\? \?//g; s/F \[\] V \[\]//" /tmp/adv_new.log | grep "F \[" | cut -c1-210 | grep "0x40\|F.*0x[0-9a-f][0-9a-f]'\|0x2..'\|0x8..'" | tail -${1:-25}
echo; awk '{print $3}' /tmp/adv_new.log | grep _ | sort | uniq -c | sort -rn | head -25 | tr '\n' ' '
