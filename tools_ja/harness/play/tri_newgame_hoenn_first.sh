#!/bin/sh
# トライ: あたらしい ゲーム → ウツギから ポケモン → さいきょうの てもち → おつかい → ワカバの みなと → ミシロ → 101ばんどうろで はかせを たすける
# つかいかた: sh tri_newgame_hoenn_first.sh （ステートは /tmp/s/n*.ss）
set -e
cd "$(dirname "$0")"
mkdir -p /tmp/s
DAY="py sb3=g.r32(0x03000178);py g.w8(sb3+18,(g.r8(sb3+18)&0x3F)|0x80)"
F="py g.press('A',4,40);a 2;wait 40;py g.press('DOWN',10,60);a 1;wait 40;a 3;wait 300;py print('arrive',curmap(),ppos())"
python3 newgame_hns.py /tmp/s/n0.ss
python3 scen_hns.py /tmp/s/n0.ss /tmp/n1.png "$DAY;goto 10 10;walk UP 2;wait 60;goto 6 7;a 30;a 25;goto 9 5;key UP;a 7;b 3;a 10" /tmp/s/n1.ss
python3 superteam_hns.py /tmp/s/n1.ss /tmp/s/n2.ss
python3 scen_hns.py /tmp/s/n2.ss /tmp/n3.png "goto 6 4;key UP;a 12;goto 6 12;ev;exit DOWN;edge UP;edge LEFT;goto 44 16;goto 30 14;goto 22 14;goto 8 18;goto 1 17;exit LEFT;ev;edge UP;ev;goto 35 5;walk UP 1;wait 60;ev;a 30" /tmp/s/n3.ss
python3 scen_hns.py /tmp/s/n3.ss /tmp/n4.png "goto 5 8;exit DOWN;edge DOWN;ev;edge RIGHT;goto 8 18;goto 22 14;goto 30 14;goto 44 16;goto 46 25;edge RIGHT;ev;goto 10 10;walk UP 1;wait 90;ev;a 6" /tmp/s/n4.ss
python3 scen_hns.py /tmp/s/n4.ss /tmp/n5.png "goto 6 12;ev;exit DOWN;edge DOWN;goto 14 7;py g.press('DOWN',4,20);$F;goto 11 0;walk UP 2;edge UP;a 3;goto 7 15;key UP;a 4;wait 40;a 3;bat;wait 200;a 40" /tmp/s/n5.ss
