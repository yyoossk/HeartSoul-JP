# HnS Legends M9.17f 日本語版の作業環境

HuyMai0509 さんの HnS Legends（ソース非公開）の ROM に、このリポジトリの日本語訳を入れるための道具です。ROM は入っていません。

## 用意するもの
- 作業場所は `/home/claude/w`（道具の中のパスがこの場所になっています）。このフォルダの中身をそのまま置く
- `out/m9.gba`：英語版エメラルド（CRC 1F1C08FB）に M9.17f の BPS を当てたもの（CRC F9BDB7F0）
- `jp/`：日本版エメラルド（CRC 4881F3F8）
- `en.sym` / `jp.sym`：pokehns-expansion v2.0.6 と、このリポジトリの ELF の `readelf -sW` の出力
- arm-none-eabi-gcc 14.2.1（場所は `tools/hook.py`）
- 小さい字のかな：`dl/mk` に https://github.com/Tamakichi/Arduino-misakiUTF16（美咲フォント）
- 札のひらがな：`dl/k6x8/JF-Dot-k6x8.ttf`（npm の `@fontpkg/jf-dot-k6x8`、k6x8 フォント）

## 作り方
`python3 tools/build.py` で `out/jp.gba` ができる（今回の版は CRC 061A4A69）。
パッチは `python3 tools_hns/bps.py 日本版ROM out/jp.gba 出力.bps`。

## 訳のファイル
- `tr/a.txt` `b.txt` `mv.txt` `extra.json`：Legends で新しく増えた文
- `tr_addr.txt`：番地を指定して書きかえる文
- `hud.txt`：マップ上のバトルの小さい字
- `hook/hook.c`：名前入力・字の幅・小さい字のかなを描く処理
- `tools/code.py`：プログラムの書きかえ
- `tools/title.py`：タイトル画面のロゴ

## 確認
`tools/t*.py` が画面の確認用（mGBA のハーネスは `tools_hns/harness`）。

## 元パッチのバグの修正（hook/hook.c の後半、tools/code.py の後半）
- ギルガルド：攻撃わざでブレード、キングシールドでシールドに変わる（控え・戦闘後はシールド）
- ゾロアーク：イリュージョン（最後のてもちの姿・名前・性別・タイプ、攻撃を受けると解ける）
- サファリなどの処理落ち：画像を置く場所がないときは、ほどく前にやめる
- ボス戦の確かめ：`tools/bw.py 番号 jp win|catch`、処理落ち：`tools/lag.py jp マップ名`
- 負けて戻るときの1コマの乱れ：マップを組み直す間は色を送らない（MapBack ほか）。確かめ：`tools/flash.py win|lose|run|boss jp`
- 条件つきのボス（ソルガレオ・ルナアーラ・ラティアス・ミュウ）の確かめ：`tools/bw2.py 2|9|18|19 jp win|catch`
- 全イベントのテスト：`tools/ev.py ロム 何番目 全部でいくつ 出力 [番号の一覧]`（人・看板・踏む・入るの約4160個を実際に動かす）、`tools/evcmp.py` で元パッチとフラグ・変数・場所を比べる
- 文章の検査：`tools/txtchk.py`→`tools/txtchk2.py`（英語の残り・幅・変数）、`tools/engleft.py`、`tools/mvchk.py`（歩き方のデータを壊していないか）
- ダブルバトル：`tools/t_double.py jp`

## 最初から順番に歩く通しプレイ（tools/adv.py）
- `python3 tools/adv.py jp 最初の.ss 名前 目標の数 秒`。`-` を渡すと前回の続きから。話に関係する人・踏む所・入る所を自動で選んで歩く。
- `adv_plan.py`（場所を指定して歩く）、`adv_holes.py`（岩を穴に落とす）、`adv_soak.py`（同じ場所を何度も歩く）、`adv_rep.py`（止まる場面の再現）
- 最初から、ジョウトのバッジ8個・殿堂入り・カントーのバッジ8個・シロガネやまのレッドまで歩いて通した。
- 手持ちは強いポケモンにして、相手の HP は1にしている（難しさは確かめていない）。

## 通しプレイで見つけて直した不具合（tools/code.py）
- 砂の上から横向きの階段をななめにのぼると止まる：足あとの表にななめの向きを足した（元パッチの不具合）
- タッグバトルの名前と文が出ない：字を変えるもう1つの処理（0x14e138）も日本語用にし、文を2行に分ける
- 「ロケットだん　かんぶ」などの空白が「ぐ」になる：0x39 を書かないようにした
- 会話入力の画面：カーソルの枠を元の絵に戻し、ことばを五十音で並べ直した（tools/kana.py）
