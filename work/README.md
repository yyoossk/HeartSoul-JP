# ソウルフレイム 作業用の環境

ROM を組むソース以外の、テスト・リリース・ブログ用 HTML を作る道具一式。
ROM・セーブデータ・ステートセーブは入れていない（元の ROM と、遊んだ人から届いたセーブは配れないため）。

道具の中のパスは、作業していたときの場所のまま書いてある（`/home/claude/...`、`/tmp/...`）。
別の場所で使うときは、下の「置き場所」に合わせて置くか、パスを書きかえる。

## 置き場所

| このフォルダ | 作業していた場所 | 中身 |
| --- | --- | --- |
| `harness/` | `/home/claude/harness` | mGBA を使って画面なしで ROM を動かすプログラム（`srv.c` など） |
| `test/` | `/home/claude/kjtest` | `bot.py`（歩く・話す・戦う）、`play.py`（`story_*.py` の手順を順に進める）、`savchk.py`、`rs.py`（イベントの命令を RAM に置いて動かす。ポケモンや道具を渡す・野生と戦う）など |
| `test_scripts/` | `/tmp/t7`、`/tmp/t8` | 新しいゲームを始める（`ng2.py`）、ワープして確かめる（`warp.py`・`heal.py` など）、画面写真をならべる（`shots.sh`）など |
| `release/` | `/tmp/rel/tool` | `bps.py`（BPS パッチを作る・当てる） |
| `blog/` | `/tmp/blog` | `make.py`（ブログ用 HTML を作る）と、HTML に入れる画像 |

## harness の組み方

mGBA（コミット `431935616c0e216d650b25b2ea0c0acccd359038`）を静的ライブラリで組んで、`srv.c` をつなぐ。

```
git clone https://github.com/mgba-emu/mgba /home/claude/mgba
cd /home/claude/mgba && git checkout 431935616c0e216d650b25b2ea0c0acccd359038
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED=OFF -DBUILD_STATIC=ON -DBUILD_QT=OFF -DBUILD_SDL=OFF -DUSE_FFMPEG=OFF -DUSE_PNG=OFF -DUSE_ZLIB=OFF -DUSE_LIBZIP=OFF -DUSE_SQLITE3=OFF -DUSE_LUA=OFF
ninja -C build
cd /home/claude/harness
gcc -O2 $(cat defs.txt) -o srv srv.c -I/home/claude/mgba/include -I/home/claude/mgba/build/include /home/claude/mgba/build/libmgba.a -lm -lz -lpthread
```

## ROM の組み方

```
PATH=/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin:$PATH make hns -j8
cp pokehns.gba /tmp/reg/rom.gba; cp pokehns.elf /tmp/reg/rom.elf
```

テストの道具は `/tmp/reg/rom.gba` と `/tmp/reg/rom.elf`（番地を読むため）を使う。
`bot.py` を使うときは、かならず `ROMELF=/tmp/reg/rom.elf` をつける（つけないと古い ELF の番地を読む）。

## テストの流れ

1. 新しいゲームを始めた状態を作る：`test_scripts/fresh.sh`（`ng2.py` → `pg.py`）。ROM を組みなおすたびに作りなおす（ステートセーブは組みなおすと使えない）
2. 手順を進める：`cd test; ROMELF=/tmp/reg/rom.elf PLAYDIR=/tmp/xxx python3 play.py story_rnd`
   （3つめの引数にセーブを渡すと、そのセーブから始める：`python3 play.py story_rndj 0 セーブ.sav`）
3. 画面を見る：`test_scripts/shots.sh 名前 ステート "S,D,A,w120,..."`（キーを押しながら画面写真を撮り、1枚にならべる）

## リリースの流れ

1. パッチを作る：`python3 release/bps.py make 元のROM.gba soulflame_vX.gba "ソウルフレイム vX.bps"`
2. 当てて確かめる：`python3 release/bps.py apply 元のROM.gba "ソウルフレイム vX.bps" check.gba` → CRC32 がおなじか見る
3. zip は、ファイル名が日本語でも壊れないよう UTF-8 の旗（0x800）を立てて作る。中は `ソウルフレイム vX/ソウルフレイム vX.bps`
4. ブログ用 HTML：`blog/make.py` の `VER=` と `CRC=` を変え、更新履歴に足して `python3 make.py`（`out/ソウルフレイム.html` ができる）
