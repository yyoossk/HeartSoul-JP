#!/bin/bash
# まっさらな Linux（Debian / Ubuntu）から、作業環境を全部そろえて ROM を組む
# 使い方: bash tools_legends/setup.sh 英語版エメラルド.gba 日本版エメラルド.gba HnS_M9_17f_release.bps
#   ROM と元のパッチはリポジトリに入っていないので、自分で用意したものを渡す。
#   できるもの: /home/claude/w/out/jp.gba と /home/claude/w/rel/ のパッチ
set -euo pipefail
[ $# = 3 ] || { sed -n 3,5p "$0"; exit 1; }
US=$(realpath "$1"); JP=$(realpath "$2"); BPS=$(realpath "$3")
SRC=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$SRC/.." && pwd)
W=/home/claude/w; HS=/home/claude/heartsoul-jp; UP=/home/claude/up/hnsx
HS_VER=ce9ad2dc                      # 訳をとる元（ハート＆ソウル日本版 v1.8.12）。変えると出来上がりも変わる
UP_TAG=Release-v2.0.6                # 英語の元ソース
MISAKI=99a3f91abef2f708eeafffc3caa9010d4ad18ee6
WANT=E320A224                        # いまの版の CRC
GCCV=14.2.1-1.1; GCC=/tmp/xpack-arm-none-eabi-gcc-$GCCV
say(){ echo "== $*"; }
crc(){ python3 -c 'import sys,zlib;print("%08X"%zlib.crc32(open(sys.argv[1],"rb").read()))' "$1"; }
need(){ local c; c=$(crc "$1"); [ "$c" = "$2" ] || { echo "$3 が違います（CRC $c、正しくは $2）"; exit 1; }; }

need "$US" 1F1C08FB 英語版エメラルド
need "$JP" 4881F3F8 日本版エメラルド

say "1/7 必要なソフト"
L=(); for p in build-essential cmake git curl libpng-dev zlib1g-dev pkg-config; do dpkg -s $p >/dev/null 2>&1 || L+=($p); done
[ ${#L[@]} = 0 ] || { apt-get update -q; apt-get install -y -q "${L[@]}"; }
python3 -c 'import numpy,PIL' 2>/dev/null || pip install --break-system-packages -q numpy pillow

say "2/7 GBA 用のコンパイラ"
[ -x $GCC/bin/arm-none-eabi-gcc ] || curl -fsSL "https://github.com/xpack-dev-tools/arm-none-eabi-gcc-xpack/releases/download/v$GCCV/xpack-arm-none-eabi-gcc-$GCCV-linux-x64.tar.gz" | tar xz -C /tmp
export PATH=$GCC/bin:$PATH

say "3/7 道具を $W に置く"
mkdir -p $W/{out,jp,rel,sh/adv,dl/k6x8}
cp -r "$SRC"/. $W/
cp "$JP" "$W/jp/Pocket Monsters - Emerald (Japan).gba"
python3 $W/tools/bps.py "$US" "$BPS" $W/out/m9.gba
need $W/out/m9.gba F9BDB7F0 "元のパッチを当てたROM"

say "4/7 小さい字のフォント"
[ -d $W/dl/mk ] || git clone -q https://github.com/Tamakichi/Arduino-misakiUTF16 $W/dl/mk
git -C $W/dl/mk -c advice.detachedHead=false checkout -q $MISAKI
[ -f $W/dl/k6x8/JF-Dot-k6x8.ttf ] || { T=$(mktemp -d); curl -fsSL https://registry.npmjs.org/@fontpkg/jf-dot-k6x8/-/jf-dot-k6x8-1.0.20150527.tgz | tar xz -C $T; find $T -name 'JF-Dot-k6x8.ttf' -exec cp {} $W/dl/k6x8/ \; -quit; rm -r $T; }
[ -f $W/dl/k6x8/JF-Dot-k6x8.ttf ] || { echo "k6x8 フォントが取れませんでした"; exit 1; }

say "5/7 元のソース2つを組む（時間がかかります）"
[ -d $UP ] || git -c advice.detachedHead=false clone -q --depth 1 -b $UP_TAG https://github.com/PokemonHnS-Development/pokehns-expansion $UP
[ -d $HS ] || { git clone -q --no-checkout "$REPO" $HS; git -C $HS -c advice.detachedHead=false checkout -q $HS_VER; }
for d in $UP $HS; do [ -f $d/pokehns.gba ] || make -C $d hns -j"$(nproc)" >/tmp/make_$(basename $d).log 2>&1 || { tail -20 /tmp/make_$(basename $d).log; exit 1; }; done
[ -f $W/en.sym ] || readelf -sW $UP/pokehns.elf | awk '{print $2,$3,$4,$5,$7,$8}' > $W/en.sym
[ -f $W/jp.sym ] || readelf -sW $HS/pokehns.elf | awk '{print $2,$3,$4,$5,$7,$8}' > $W/jp.sym

say "6/7 画面なしで動かす道具（mGBA）"
M=/tmp/mgba
[ -f $M/CMakeLists.txt ] || { mkdir -p $M; find $M -mindepth 1 -delete; } && [ -f $M/CMakeLists.txt ] || git clone -q --depth 1 -b 0.10.3 https://github.com/mgba-emu/mgba $M
[ -f $HS/tools_hns/harness/gbah ] || sh $HS/tools_hns/harness/build.sh $M
[ -x $W/tools/gbah ] || cc -O2 -o $W/tools/gbah $W/tools/gbah.c -I$M/include -I$M/build/include -DM_CORE_GBA -DUSE_PNG -DUSE_ZLIB $M/build/libmgba.a -lpng -lz -lm -lpthread

say "7/7 ROM とパッチ"
cd $W; python3 -W ignore tools/build.py | tail -3
C=$(crc out/jp.gba); echo "できた: $W/out/jp.gba CRC $C"
[ "$C" = $WANT ] && echo "いまの版（$WANT）と同じです" || echo "注意: いまの版（$WANT）と違います。訳や道具を変えていないなら、どこかが違います"
N="rel/ハートアンドソウル レジェンズ M9 日本語版.bps"
python3 $HS/tools_hns/bps.py "jp/Pocket Monsters - Emerald (Japan).gba" out/jp.gba "$N"
python3 tools/bps.py "jp/Pocket Monsters - Emerald (Japan).gba" "$N" /tmp/chk.gba; cmp /tmp/chk.gba out/jp.gba && echo "パッチも正しく当たります: $W/$N"
