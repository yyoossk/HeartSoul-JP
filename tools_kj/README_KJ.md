# ハート＆ソウル カントー＆ジョウト（逆走パッチ）作業メモ

ブランチ: kanto-johto（HeartSoul-JP の main から）

## 方針（決まったこと）
- 最初のカントー編は、リポジトリに入っている FRLG（ファイアレッド）のカントー（マップ・話・トレーナー）を hns ビルドに入れて使う
- 主人公と話の流れはクリスタル カントー＆ジョウト（サトシMOD）と同じ：サトシ（名前は選べる）・初代御三家・ライバルはシゲル・ムサシとコジロウ
- カントーの殿堂入り → オーキドから船のチケット → 3年後、ワカバタウン（ウツギ博士）からジョウト編。手持ちはそのまま
- ジョウト編のあとのカントーは、ハート＆ソウルの 3年後のカントー（*_hns のマップ）

## ビルド
    tools_kj/build.sh        （生成物を作り直して make hns）
  arm-none-eabi-gcc 14.2.1（xPack）

## しくみ（tools_kj/）
- kanto_maps.py   ……カントー編で使う FRLG マップ（セブンアイランド等を除く 253 マップ）
                     → data/maps/kj_frlg_maps.txt・data/layouts/kj_frlg_layouts.txt
- tools/mapjson   ……hns ビルドでも上の許可リストの FRLG マップ・レイアウトを入れる
- gen_includes.py ……FRLG マップのスクリプトと共通スクリプトの include（data/kj_frlg_scripts.inc）
- gen_trainers.py ……使う FRLG トレーナー（439人）を hns の表のうしろに足す
                     （include/constants/opponents_kj.h・src/data/trainers_kj.party）
                     番号 864 以降のトレーナーフラグは ENGINE_FLAGS のうしろ（KJ_TRAINER_FLAGS_START、TRAINER_FLAG_ID）
- gen_vars.py     ……FRLG の変数を hns の空き変数とジョウト専用の変数（KJ_SHARED_VARS_LIST）に割り当てる。DexNav などが使う空き変数は除き、前の割り当ては変えない
                     ジョウト編に入るとき KJ_SHARED_VARS_LIST を 0 に戻す（まだ）
- gen_flags.py    ……FRLG のフラグ（496）を FLAG_KJ_* にして、拡張フラグ（KJ_FRLG_FLAGS_START〜）に置く
                     （hns の flags_hns.h では FRLG のフラグ名の多くが 0 になっていたため）
- gen_tilesets.py ……使う FRLG タイルセット（51）を src/data/tilesets/kj_frlg.h に（属性は ALIGNED(4)）
- patch_frlg_scripts.py ……FRLG のバッジ 1〜8 → hns のカントーのバッジ 9〜16
- prune_common.py ……共通スクリプトからセブンアイランドの分を除く
- fix_labels.py   ……hns とぶつかるラベルは FRLG 側を 〜_Kj に
- FRLG の人の絵（object_events の IS_FRLG ブロック）は hns でも入れる
- フラグ: FLAG_KJ_JOHTO_STARTED・FLAG_KJ_KANTO_CHAMPION（include/constants/flags_kj.h）
- カントーのライバルの名前: SaveBlock1.kjKantoRivalName（ジョウト編の前は {RIVAL} がこれ）

## 進み具合
- [x] FRLG カントー入りでビルドが通る（ROM 31.0MB 使用）
- [x] ニューゲームがマサラタウンの自分の部屋から始まる。1階・外・オーキドのイベントまで動く
- [x] 会話の日本語化：日本版ファイアレッドから取り出して入れた（2881 文。残りは看板などの共通文・通信クラブ）
      tools_kj/jp/: walk.py（pokefirered と日本版のスクリプトを並べてたどり、会話の番地を求める）→ fill.py → apply_jp.py
- [x] 研究所で御三家を選び、ライバル戦（シゲル）まで動く
- [x] オープニング：名前入力に サトシ（最初から入っている）、つづけて ライバルの名前（シゲル）を入れる
- [x] ムサシとコジロウ：Pokémon Ash Gray 4.5.3 から取り出した絵（歩く絵 2・戦闘の絵）。おつきみやまB2F・ロケット団アジトB4F・ポケモンタワー7F・シルフ11F（tools_kj/add_jj.py、src/data/trainers_kj_extra.party）
- [x] カントーのトレーナーの名前を日本版ファイアレッドの名前に（tools_kj/jp/trainer_names.json）
- [x] ひでんわざをカントーのバッジでも使えるように（src/field_move.c・field_move_scripts_hns.inc。ひでんマシンをもらうと hns のフラグも立てる）
- [x] 殿堂入り → オーキドから ふねのチケット → クチバの港の船員 → 3年後 ワカバの自分の部屋（data/scripts/kj_johto.inc、src/kj.c）
      カントーの殿堂入りは FLAG_KJ_KANTO_CHAMPION（FLAG_SYS_GAME_CLEAR はジョウトの殿堂入り用に残す）
- [x] ジョウト後のカントーのジムリーダーなどを「3年後」に合わせる（tools_kj/three_years.py）
- [x] 通しの確認（ボット：カントー殿堂入り → ジョウト殿堂入り → 3年後のカントーのジム8つ・発電所 → シロガネやま）
      いわ・スイッチのパズル（こおりのぬけみちB1F・カントーとジョウトのチャンピオンロード）はテスト機能でとばした（未確認）
- [x] セリフの見直し（tools_kj/story_texts.py。しんまい・ワカバ出身・ジョウトのガキ扱い、3年前に会った人、ヒビキのママの電話など）
- [x] 野生ポケモン：カントーは第一世代だけ（tools_kj/kanto_wild.py。第二世代以降をおきかえ、昼と夜でかえる）

## テスト
- tools_kj/harness（mGBA のライブラリと組む run.c、g.py・walk.py・intro.sh・m.py）。defs.txt の設定で libmgba.a と組む
