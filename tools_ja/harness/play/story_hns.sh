#!/bin/sh
# 3ちほうばん: ホウエンの はじまり（101ばんどうろ → けんきゅうじょ）まで すすめた セーブを つくる
set -e
cd "$(dirname "$0")"
python3 newgame_hns.py /tmp/s/wakaba.ss | tail -1
python3 superteam_hns.py /tmp/s/wakaba.ss /tmp/s/super.ss
python3 scen_hns.py /tmp/s/super.ss /tmp/s/st_r101.png "warp MAP_ROUTE101 10 14;walk down 6;a 16;wait 60;a 10;walk left 2;walk up 1;walk left 1;a 4;walk right 1;a 4;bat;a 14;b 1;a 1;a 20" /tmp/s/lab.ss
