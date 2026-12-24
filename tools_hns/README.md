# 作業用の道具（エメラルド ハート＆ソウル）

作業場所が作り直されても、ここから同じ作業を続けられるようにするための道具。

## 準備（1回だけ）
```
# ROM を組む道具（コンパイラー）
cd /tmp && curl -sSL -o xp.tgz https://github.com/xpack-dev-tools/arm-none-eabi-gcc-xpack/releases/download/v14.2.1-1.1/xpack-arm-none-eabi-gcc-14.2.1-1.1-linux-x64.tar.gz && tar xzf xp.tgz && rm xp.tgz
export PATH=/tmp/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin:$PATH
# テスト用の道具（mGBA を取ってきて gbah を作る）
sh tools_hns/harness/build.sh /tmp/mgba
```

## 組む
```
make hns -j$(nproc)    # → pokehns.gba
```

## リリース用のパッチ
```
python3 tools_hns/bps.py "Pocket Monsters - Emerald (Japan).gba" pokehns.gba "エメラルド ハート＆ソウル vX.Y.Z.bps"
```
作ったあとに当て直して、今の ROM とまったく同じになるかを自分で確かめる。

## テスト
`tools_hns/harness/gba.py` の `GBA` で ROM を動かす（キー入力・画面写真・メモリの読み書き・関数を呼ぶ）。
