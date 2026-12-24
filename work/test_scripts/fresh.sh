#!/bin/bash
# 新しいビルドで ニューゲーム→ポケギア もらう まで の state を つくりなおす
cd /tmp/t7 && timeout 900 python3 ng2.py > ng2.log 2>&1
cd /tmp/t8 && rm -rf a && timeout 600 python3 pg.py /tmp/t8/a > pg.log 2>&1
echo done
