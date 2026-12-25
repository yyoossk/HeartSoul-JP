#!/bin/sh
# od.sh start end
/tmp/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-objdump -D -b binary -marm -Mforce-thumb --adjust-vma=0x8000000 --start-address=$(($1+0x8000000)) --stop-address=$(($2+0x8000000)) ${3:-out/m9.gba} | tail -n +8 | awk -F'\t' '{print $1 $3" "$4}'
