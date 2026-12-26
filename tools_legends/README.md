# HnS Legends M9.17f 日本語版の作業環境

HuyMai0509 さんの HnS Legends（ソース非公開）の ROM に、このリポジトリの日本語訳を入れるための道具です。ROM は入っていません。

## 作り方（まっさらな Linux から）
自分で用意するもの（リポジトリには入っていない）：英語版エメラルド（CRC 1F1C08FB）、日本版エメラルド（CRC 4881F3F8）、元のパッチ `HnS_M9_17f_release.bps`

```
git clone -b legends-m9 https://github.com/yyoossk/HeartSoul-JP
bash HeartSoul-JP/tools_legends/setup.sh 英語版.gba 日本版.gba HnS_M9_17f_release.bps
```

コンパイラ・フォント・もとのソース2つ・mGBA の道具をそろえ、`/home/claude/w/out/jp.gba` とパッチができる（今回の版は CRC DDD5991B）。
作業場所は `/home/claude/w` に決まっている（道具の中のパスがこの場所）。
訳や道具を直したあとは、`/home/claude/w` で `python3 tools/build.py` だけでよい。直したファイルは `tools_legends` に写してプッシュする。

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

## 通しプレイで行かなかった場所の確認
- `python3 tools/adv_zone.py jp 状態の名前 出力の名前 秒 マップ名...`：1つずつ入って、人・物・看板・踏む所を全部さわる。しかけで行けない所はテレポートで越える
- `python3 tools/scene.py jp 状態の名前 出力の名前 マップ名の一部...`：踏むと始まる場面を、条件をそろえて本当に踏む
- `python3 tools/legend.py jp 状態の名前 0|1|2`：ルギア・ホウオウ・アルセウスに歩いて近づいて戦う
- `python3 tools/legwin.py jp 状態の名前 0|1|2 win`：よけるアリーナに勝って、そのあとの戦闘も終わらせる。`tools/legcatch.py` は戦闘の始まりから捕まえて、話の終わりまで進める
- `tools/run/`：通しプレイのときの小さな道具（`reg.sh` は、直したあとに毎回まわす確認）
- 状態（セーブステート）はリポジトリに入れていない。`tools/adv.py` で最初から歩かせて作る

## 1文字目だけ英語のまま残る文
短い文は、1文字目だけがプログラムの命令の中に書かれていることがある。`python3 tools/firstch.py` で残りを探せる。直した所は `tools/code.py` の最後。

## フィールド以外の画面を調べる道具
日本語版と元の英語版を同じ操作で動かし、上下に並べた写真を作る。
- `tools/ui.py` 画面を自動で隅々まで操作する／`tools/tour.py`・`tours.py` 決めた手順で画面を開く（図鑑・ポケギア・パソコン・店・戦闘など）
- `tools/batst.py` 戦闘の始まりの状態を作る／`tools/rich.py` 図鑑を全部うめた状態を作る／`tools/title_t.py` 電源を入れてから新しく始めるまで
- `tools/widths.py`・`tools/hudw.py` 説明文・戦闘の文が枠に入るかを調べる／`tools/fs.py` 文字列の場所をさがす
- `tools/uifix.py` この調べで見つけた画面の直し（build.py から呼ばれる）

## 戦闘の文・ブレンダー・ポロック・メール・メガシンカの確認で見つけて直した不具合
- 1文字目が英語のまま残る文を、レジスタの中身を追って探す：`python3 tools/first3.py`（ブレンダーの結果など、`tools/firstch.py` では見つからなかった所）
- 「まとめた番地＋ずれ」で読む文の番地を動かしてしまい、別の文や表を読んでいた所を探す：`python3 tools/reloc.py`（ポロックを使う画面で「はい・いいえ」とポケモンの絵が出なかった）
- 「ポロック」の絵文字が入っていて英語と気づけなかった文を探す：`python3 tools/pbtext.py`。訳は `pbtr.txt`
- 絵の差しかえ：`gfxjp/`（日本版ハート＆ソウルで直した絵を圧縮したもの）
- メールの差出人を「○○より」の順にする処理：`hook/mail.s`
- 画面を写す道具：`tools/run/lbt.py`・`lb3.py`（戦闘の文）、`lm2.py`（ポロック・メール）、`lgf.py`（そのほか）
- コンテストは、レジェンズでは受付が「おこなわれていません」と答えるだけで開かれない
- 会話を1つずつ全部画面に出す：`tools/run/pbshow.py`、賞状：`dp.py`、ダブル・タッグ：`dbl2.py`
- タッグバトルの相手のレベルが出なかった：小さい字を描く処理（TinyA・TinyB）が、描き終わった位置を返していなかった
