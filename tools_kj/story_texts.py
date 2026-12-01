# story_texts.py : セリフの見直し（2026-12-01）
# サトシ（カントーのチャンピオン、マサラタウン出身、ジョウトではヒビキの家にとめてもらっている）に
# あわない　セリフを　なおす。クリスタル カントー＆ジョウト（サトシMOD）の第49・83・87・88弾を参考にした。
#   * ジョウト：しんまい扱い・ワカバタウン出身扱い・「リーグに挑戦するだと？」など
#   * 3年後のカントー：「ジョウトのガキ」「カントーはどうだい」「みらいのチャンピオン」
#     「カントーのチャンピオンになったのか」（3年前にもうなっている）
#   * 3年前に会っている人（マサキ・フジろうじん・ファンクラブ会長・シルフの警備員・カスミ）
#   * ヒビキのママの電話（ポケギアの「ヒビキのママ」）
# 何度実行しても同じ結果。
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
M = lambda m: f'data/maps/{m}/scripts.inc'

def set_text(path, label, text):
    s = open(path, encoding='utf-8').read()
    pat = re.compile(r'(?m)^(' + re.escape(label) + r'::?\n)((?:\t\.string "[^\n]*"\n)+)')
    m = pat.search(s)
    assert m, (path, label)
    body = ''.join('\t.string "' + line + '"\n' for line in text)
    s = s[:m.start(2)] + body + s[m.end(2):]
    open(path, 'w', encoding='utf-8').write(s)

GUIDE = 'よう！　チャンピオン！\\p'
T = {
 # ================= 2かいめの　リーグ・3ねんごの　カントーの　ジム（チャンピオン　サトシを　しっている）
 (M('PokemonLeague_WillsRoom_hns'), 'PokemonLeague_WillsRoom_Text_Before'): ['ポケモンリーグへ　ようこそ\\n{PLAYER}くん\\pきみが　3ねんまえの\\nカントーの　チャンピオンか\\pじこしょうかい　させて\\nもらおう　わたしは　イツキ\\pせかいじゅうで　しゅぎょうを　して\\nエスパーポケモンを\\lきたえて　きた\\pそして　ついに\\nしてんのうに　えらばれた\\pわたしは　まだまだ\\nつよく　なる！\\pまける　わけには\\nいかない！$'],
 (M('PokemonLeague_KarensRoom_hns'), 'PokemonLeague_KarensRoom_Text_Before'): ['わたしは　してんのうの　カリン\\pあなたが　3ねんまえの\\nカントーの　チャンピオン？\\pおもしろい　わね\\pわたしは　あくタイプの\\nポケモンが　すき\\pワイルドで　タフな　ところに\\nひかれるの　それに\\lとても　つよい\\pあなたに　かてる　かしら？\\nせいぜい　たのしませて\\pさあ　はじめましょう$'],
 (M('VermilionCity_Gym_hns'), 'VermilionCity_Gym_Text_GymGuyAdvice'): ['よう！　チャンピオン！\\n3ねんぶりだな！\\pマチスには　あだなが\\nあるんだ\\pイナズマアメリカン\\nって　よばれてる！\\pでんきポケモンの\\nエキスパートだ\\pひこうや　みずタイプの\\nポケモンは　でんきタイプに\\lよわいぞ\\pまひにも　きをつけろ\\pマチスは　とても\\nようじんぶかい\\pかぎを　かけて　とじこもって\\nいるから　たどりつくのは\\lかんたんじゃ　ないぞ$'],
 (M('PewterCity_Gym_hns'), 'PewterCity_Gym_Text_CamperJerry_Seen'): [
  'おまえが　3ねんまえの\\nカントーの　チャンピオンか！\\p',
  'この　ジムの　いわタイプは\\nあの　ころより　かたいぞ\\p',
  'しょうぶは　ながびくかもな\\nかくごは　いいか？$'],
 (M('CeruleanCity_Gym_hns'), 'CeruleanGym_Text_SwimmerfBrianaSeen'): [
  'あなたが　うわさの\\nチャンピオンね\\p',
  'わたしの　ゆうがな　およぎに\\nみとれないでね$'],
 (M('CeruleanCity_Gym_hns'), 'CeruleanGym_Text_SwimmerfDianaSeen'): [
  'るすに　してて　ごめんね\\p',
  'チャンピオンが　くるなんて\\nきいて　ないわよ！\\p',
  'さあ　はじめましょう！$'],
 (M('CeruleanCity_Gym_hns'), 'CeruleanGym_Text_SwimmermParkerSeen'): [
  'ぶくぶく‥\\p',
  'チャンピオン！　おれが\\nさいしょの　あいてだ！\\lかかって　こい！$'],
 (M('VermilionCity_Gym_hns'), 'VermilionGym_Text_GentlemanGregorySeen'): [
  'カントーの　チャンピオンが\\nマチスさんに　さいせん　か？\\p',
  'そうは　させんぞ！$'],
 (M('VermilionCity_Gym_hns'), 'VermilionGym_Text_GuitaristVincentSeen'): [
  'マチスさんは　でんきポケモンの\\nおれの　さいのうを\\lみとめて　くれた\\p',
  'チャンピオンでも\\nおれに　かてると　おもうか？$'],
 (M('VermilionCity_Gym_hns'), 'VermilionGym_Text_JugglerHortonSeen'): [
  '3ねんまえの　チャンピオン　だな！\\p',
  'きみを　たおして　やる！\\nしびれる　かくごを　しろ！$'],
 (M('CeladonCity_Gym_hns'), 'CeladonCity_Gym_Text_LassMichelleSeen'): [
  'あなたが　エリカさんの\\nはなしに　でてくる\\lチャンピオン？\\p',
  'おんなのこ　だけの　ジムって\\nめずらしい　でしょ？$'],
 (M('CeladonCity_Gym_hns'), 'CeladonCity_Gym_Text_PicnickerTanyaSeen'): [
  'チャンピオンと　しょうぶ？\\nちょっと　こわいけど　いいわ！$'],
 (M('CeladonCity_Gym_hns'), 'CeladonCity_Gym_Text_BeautyJuliaSeen'): [
  'あら　チャンピオンさん\\p',
  'みていたのは　おはな？\\nそれとも　わたし？$'],
 (M('CeladonCity_Gym_hns'), 'CeladonCity_Gym_Text_TwinsJoAndZoe1Seen'): [
  'チャンピオンさんにも\\nエリカさんに　おそわった\\lわざを　みせて　あげる！$'],
 (M('CeladonCity_Gym_hns'), 'CeladonCity_Gym_Text_TwinsJoAndZoe2Seen'): [
  'チャンピオンさんでも\\nエリカさんは　わたしたちが\\lまもるの！$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_CamperBarry_Before'): [
  'わははは！\\p',
  'そうとも！\\nおれが　アンズだ！\\p',
  'チャンピオンも　だまされたな！$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_LassAlice_Before'): [
  'ふふふ！\\p',
  'わたしが　ジムリーダーの\\nアンズ！\\p',
  'なーんてね！　チャンピオンでも\\nひっかかった！$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_LassLinda_Before'): [
  'だまされたわね！\\nチャンピオンさん！　あはは！$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_PicnickerCindy_Before'): [
  'わたしが　アンズ！\\p',
  'どうして　ほんものだと\\nわかったの？\\p',
  'さすが　チャンピオン‥\\nしょうぶよ！$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_Janine_DisappointYou'): ['ふふふふ‥\\pがっかり　させて\\nごめんね‥\\pなーんて　うそ！\\pわたしが　ほんもの！\\pセキチクジムの　アンズとは\\nわたしの　こと！\\pちちうえを　たおした\\nカントーの　チャンピオン‥\\pあなたの　ことは\\nずっと　きいてたわ！$'],
 (M('SaffronCity_Gym_hns'), 'SaffronCity_Gym_Text_MediumDorisSeen'): [
  'ふふふふ‥　はっきり\\nみえるわ\\p',
  'チャンピオンの　あなたの\\nこころが　みえる！$'],
 (M('SaffronCity_Gym_hns'), 'SaffronCity_Gym_Text_MediumRebeccaSeen'): [
  'あなたが　3ねんまえに\\nたおした　ものたちの\\lちからが　わたしに　あつまる！$'],
 (M('SaffronCity_Gym_hns'), 'SaffronCity_Gym_Text_PsychicFranklinSeen'): [
  '3ねんまえ　ナツメさんを\\nたおした　チャンピオンか‥\\p',
  'ちょうのうりょくとは\\nこころの　ちからだ$'],
 (M('SaffronCity_Gym_hns'), 'SaffronCity_Gym_Text_PsychicJaredSeen'): [
  'やあ　チャンピオン\\p',
  'となりの　かくとうどうじょうは\\nむかし　この　まちの\\lジム　だったんだ$'],
 # ================= ジョウト
 (M('CherrygroveCity_hns'), 'CherrygroveCity_Text_GuideGentIntro'): [
  'おや　みない　かおじゃな\\nジョウトは　はじめてかい？\\p',
  'なあに　どれほど　つよくても\\nはじめての　まちは\\lわからんことだらけじゃ\\p',
  'よかったら　すこし\\nあんない　して　あげよう$'],
 (M('Gate_EcruteakCity_Route38_hns'), 'Route38_Text_EcruteakGateOfficer'): [
  'どこから　きたって？\\p',
  'カントーの　マサラタウン？\\p',
  'オーキドはかせが\\nすんでる　ところだね？\\p',
  'とおくから　よく\\nきたね$'],
 (M('VioletCity_Gym_hns'), 'VioletGym_Text_BirdKeeperAbe_After'): [
  'カントーの　チャンピオンに\\nかなう　わけが　ないか‥$'],
 (M('EcruteakCity_PokemonCenter_hns'), 'EcruteakCity_PokemonCenter1F_Text_Bill1'): [
  'わい　マサキや\\p',
  '‥あれ？　あんた\\n{PLAYER}やないか！\\lひさしぶりやなあ！\\p',
  'ジョウトに　きとったんか\\nええ　ときに　きたな$'],
 (M('BlackthornCity_Gym_hns'), 'BlackthornGym_Text_CooltrainermPaulAfterBattleText'): [
  'きみが　カントーの\\nチャンピオン！？\\p',
  'どうりで　つよい\\nわけだ！$'],
 (M('BlackthornCity_Gym_hns'), 'BlackthornGym_Text_ClairText_GoToDragonsDen'): [
  'みとめないわ\\p',
  'まけたけど‥　たとえ\\nカントーの　チャンピオン\\lでも　わたしは　まだ\\lあなたを　みとめない\\p',
  'そうだ　ドラゴンつかいの\\nしれんを　うけなさい\\p',
  'この　ジムの　うらに\\nりゅうのあなと　いう\\lばしょが　あるわ\\p',
  'その　まんなかに　ちいさな\\nほこらが　あるから\\lそこへ　いきなさい\\p',
  'あまい　かんがえを　すてたと\\nしめせたら　バッジに　ふさわしい\\lトレーナーと　みとめて\\lあげるわ！$'],
 (M('Route27_hns'), 'Route27_Text_FisherMessage'): [
  'いま　なにを　したか\\nわかってるかい？\\p',
  'きみは　ジョウトと\\nカントーの　さかいを\\lこえたんだ\\p',
  'きみの　ふるさと　カントーは\\nもう　すぐ　そこだよ\\p',
  'ポケギアの　マップで\\nたしかめて　ごらん$'],
 (M('IndigoPlateau_PokemonCenter_hns'), 'IndigoPlateau_Text_RivalEntrance1'): [
  'まて\\p',
  'カントーの　チャンピオンが\\nジョウトの　ポケモンリーグに\\lちょうせん　する　だと？\\p',
  '‥ちょうしに　のるな\\p',
  'きたえ　ぬいた　おれの\\nポケモンで　たたきのめす\\p',
  '{PLAYER}！\\nしょうぶだ！$'],
 (M('VictoryRoadKanto_1F_hns'), 'VictoryRoad_Text_RivalBefore'): [
  'まて\\p',
  '‥チャンピオンさまが\\nまた　ポケモンリーグに\\lもどって　くる　だと？\\p',
  '‥わらわせるな\\p',
  'いい　きに　なるなよ\\nおれは　まえとは　ちがう\\p',
  'さいこうで　さいきょうの\\nポケモンが　いっしょだ\\p',
  'おれは　むてきだ！\\p',
  '{PLAYER}！\\nしょうぶだ！$'],
 (M('NewSinjoh_House1_hns'), 'NewSinjoh_House1_Text_Looking4Celebi'): [
  'やあ　トレーナー！\\p',
  'カントーから\\nはるばる　きたのかい？\\p',
  'あちこち　たびを　して　きた\\nきみに　たのみが　あるんだ\\lぼくの　せかいで　いちばん\\lすきな　ポケモンは\\lまぼろしの　セレビィ　なんだ\\p',
  'もし　もって　いたら\\nみせて　くれないか？$'],
 # ---- ポケモンリーグ（カントーリーグの　さいせん）
 (M('PokemonLeague_ChampionsRoom_hns'), 'PokemonLeague_ChampionsRoom_Text_RematchBattleIntro'): [
  'ワタル『よく　もどった！\\p',
  'きみは　ジョウトでも\\nじつりょくを　しめした\\p',
  'だが　ここからは\\nカントーリーグだ！\\p',
  '3ねんまえ　きみが\\nかちとった　カントーの\\lチャンピオンの　ざ‥\\p',
  'いまは　わたしが\\nまもって　いる\\p',
  'かつて　ない　つよい\\nチームで　あいてを　しよう\\p',
  'カントーの　チャンピオンに\\nかえりざく　かくごは\\lできて　いるか？\\p',
  'ジョウトを　せいした\\nちからを　みせて　くれ\\lチャンピオン！$'],
 (M('PokemonLeague_ChampionsRoom_hns'), 'PokemonLeague_ChampionsRoom_Text_RematchMaryInterview'): [
  'クルミ『カントーの\\nチャンピオンに　かえりざいた\\l{PLAYER}くんに\\lインタビュー　しましょう！$'],
 (M('PokemonLeague_ChampionsRoom_hns'), 'PokemonLeague_ChampionsRoom_Text_RematchOakCongratulations'): [
  'オーキド『おお　{PLAYER}！\\p',
  '3ねんまえ　マサラから\\nたびだって　から\\lずっと　みまもって　きたぞ\\p',
  'ずいぶん　たくましく\\nなったのう\\p',
  'ジョウトに　つづき\\nカントーの　チャンピオンにも\\lかえりざくとは\\lたいした　ものじゃ\\p',
  'じぶんを　こえたな！\\p',
  'ポケモンが　きみを　ふかく\\nしんじて　いるのは\\lあきらかじゃ\\p',
  'その　しんらいこそ\\nせいこうの　どだいじゃった\\p',
  'じゃが　わすれるな\\nトレーナーの　たびに\\lおわりは　ない\\p',
  'しょうり　おめでとう\\n{PLAYER}！$'],
 # ================= 3ねんごの　カントー
 (M('Gate_SaffronCity_Route5_hns'), 'Route5_Text_SaffronGateOfficer'): [
  'ジョウトから　かえって\\nきたんだろ？\\p',
  'ジョウトの　たびは\\nどうだった？\\lまた　カントーで　がんばれよ！$'],
 (M('SaffronCity_hns'), 'SaffronCity_Text_PokefanM'): [
  'ジョウトから　かえって\\nきたのかい？\\p',
  'リニアが　うごいて　いれば\\nすぐ　いききできるんだけどね$'],
 (M('SaffronCity_hns'), 'SaffronCity_Text_PokefanM_ReturnedPart'): [
  'ジョウトから　かえって\\nきたのかい？\\p',
  'リニアに　のれば\\nすぐ　いききできるよ$'],
 (M('VermilionCity_PortInside_hns'), 'VermilionPort_Text_SuperNerd'): [
  'ジョウトから　かえって\\nきたの？\\p',
  'あっちには　めずらしい\\nポケモンが　たくさん\\lいるんだって？$'],
 (M('VermilionCity_PortOutside_hns'), 'VermilionCity_PortOutside_Text_Fisher'): [
  'ジョウトから　かえって\\nきたのか？\\lあっちの　つりは\\lどうだい‥\\p',
  'ジョウトには　あかい\\nギャラドスが　いるのか！？$'],
 (M('PewterCity_hns'), 'PewterCity_Text_Gramps'): [
  'おお　ジョウトから\\nかえって　きたのかい？\\p',
  'なつかしいのう　わしも　わかい\\nころ　ジョウトへ　しゅぎょうに\\lいったもんじゃ\\p',
  'おまえさんを　みていると\\nわかい　ころの　わしを\\lおもいだすわい\\p',
  'ほれ　ジョウトで　ひろった\\nこの　どうぐを　やろう$'],
 (M('Route17_hns'), 'Route17_Text_BikerRileySeen'): ['おい　おまえ！\\nカントーの　チャンピオン\\lだってな？$'],
 (M('Route17_hns'), 'Route17_Text_BikerRileyAfterBattle'): ['ちょうしに　のるなよ\\nチャンピオン！$'],
 (M('Route17_hns'), 'Route17_Text_RileyRegister'): ['さすが　チャンピオンだ\\nわるくないな！$'],
 (M('Route17_hns'), 'Route17_Text_RileyRematchIntro'): ['チャンピオンが　かてるのは\\nいちどだけだ！$'],
 ('data/text/match_call_hns.inc', 'MatchCall_HNS_Riley_General2'): [
  'よう　{PLAYER}！\\p',
  'チャンピオンって　やつも\\nわるくないな\\lみなおしたぜ\\p',
  'でも　ちょうしに\\nのるなよ！$'],
 (M('Route8_hns'), 'Route8_Text_BikerHarrisAfter'): ['チャンピオン　だろうと\\nまけは　まけか‥$'],
 (M('PewterCity_Gym_hns'), 'PewterCity_Gym_Text_CamperJerry_AfterBattle'): [
  'おい　{PLAYER}！\\nタケシさんは　つよいぞ\\l3ねんまえと　おなじだと\\lおもったら　いたい\\lめに　あうぞ$'],
 (M('PewterCity_Gym_hns'), 'PewterCity_Gym_Text_Guide'): [
  GUIDE,
  'ひさしぶりだな　3ねんぶりの\\nジムめぐりか？\\p',
  'ジョウトの　ジムリーダー　と\\nおなじく　カントーの　リーダーも\\lつよく　なってるぞ$'],
 (M('PewterCity_Gym_hns'), 'PewterCity_Gym_Text_Guide_Win'): [
  GUIDE,
  'この　ジムは　らくしょう\\nだったな\\p',
  'きみの　たたかいぶりには\\nほんとうに　しげき　されたよ$'],
 (M('CeladonCity_GameCorner_hns'), 'CeladonGameCorner_Text_GymGuide'): [
  GUIDE,
  'きみも　スロットかい？\\p',
  'けいひんの　ポケモンが\\nほしくて　コインを\\lためてるんだ\\p',
  'でも　まだ　たりなくて‥$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_Guide'): [
  GUIDE,
  'おっと！　まわりを\\nよく　みて　みろ\\p',
  'トレーナーが　みんな　リーダーの\\nアンズに　そっくりだ\\p',
  'どれが　ほんものの\\nアンズ　だろうな？$'],
 (M('FuchsiaCity_Gym_hns'), 'FuchsiaCity_Gym_Text_GuideWin'): [
  'すごい　しょうぶ　だったな\\nさすが　チャンピオン！$'],
 (M('ViridianCity_Gym_hns'), 'ViridianCity_Gym_Text_Guide'): [
  GUIDE,
  'ちょうしは　どうだ？\\nのってる　みたいだな\\p',
  'ここの　ジムリーダーは\\n3ねんまえ　きみと\\lチャンピオンの　ざを\\lかけて　たたかった　おとこだ\\p',
  'あまく　ないぞ\\nぜんりょくで　いけ！$'],
 (M('CeruleanCity_hns'), 'CeruleanCity_Text_ThisIsCeruleanCave'): [
  'ここは　ハナダのどうくつ\\p',
  'なかには　おそろしく\\nつよい　ポケモンが\\lすんで　いるの\\p',
  '‥あら？　あなた　3ねんまえの\\nカントーの　チャンピオン！？\\p',
  'ごめんなさい　いまは\\nいまの　カントーの　チャンピオンに\\lかった　トレーナーしか\\lとおせない　きまりなの$'],
 (M('CeruleanCity_House1_hns'), 'CeruleanHouse1_Text_PokefanM'): [
  'カントーの　ジムリーダーと\\nまた　たたかって　いるのかい？$'],
 (M('Route25_hns'), 'Route25_Text_MistyDate'): [
  'カスミ『もう！　なんで　いま\\nでてきて　じゃまするのよ？\\p',
  'あなたみたいな　ひとなんて\\nいうか　しってる？\\p',
  'おじゃまむし！\\nそうよ　おじゃまむし！\\p‥\\p',
  '‥あら？　あなた\\n{PLAYER}じゃない！\\p',
  'ジョウトの　バッジも\\n8つ　あるのね\\lさすがだわ\\p',
  'いいわ　ハナダジムに\\nきなさい\\p',
  '3ねんぶりに　あいてを\\nしてあげる！$'],
 (M('VermilionCity_hns'), 'VermilionCity_Text_BadgeGuy_AllBadges'): [
  'おお！\\p',
  'カントーの　ジムバッジを\\nぜんぶ　もってるじゃないか！\\p',
  'さすが　チャンピオン\\nごほうびを　やろう$'],
 (M('VermilionCity_FanClub_hns'), 'PokemonFanClub_Text_Chairman_Intro'): [
  'おお　{PLAYER}！\\nひさしぶりじゃな！\\p',
  '3ねんまえ　わしの　ポケモンの\\nはなしを　きいて　くれた\\lことは　わすれんぞ\\p',
  'そだてた　ポケモンは\\nあれから　さらに　ふえた！\\p',
  'わしの　ポケモンの　はなしを\\nまた　ききに　きたのかね？$'],
 (M('VermilionCity_FanClub_hns'), 'PokemonFanClub_Text_Teacher'): [
  'わたしの　かわいい\\nナゾノクサを　みて！\\p',
  'あたまの　はっぱが\\nかわいいでしょ！$'],
 (M('VermilionCity_FanClub_hns'), 'PokemonFanClub_Text_Bayleef'): ['ナゾノクサ『ナゾー！$'],
 (M('SaffronCity_SilphCo_hns'), 'SilphCo_Text_Officer'): [
  'うえの　かいは　しゃいん　いがい\\nはいれません\\p',
  '‥あっ！　きみは　3ねんまえ\\nシルフを　ロケットだんから\\lすくって　くれた‥！\\p',
  'ほんの　おれいです\\nちょっとした　おみやげを\\lどうぞ$'],
 (M('LavenderTown_SoulHouse_hns'), 'MrFuji_Text_Main'): [
  'フジ『おお　{PLAYER}くん\\nひさしぶりじゃな\\p',
  '3ねんまえ　ポケモンタワーで\\nわしを　たすけて　くれた\\lことは　わすれんよ\\p',
  'ふむ‥　いまも　ポケモンを\\nやさしく　あいじょうを\\lこめて　そだてて　いる\\lようじゃな\\p',
  'ここには　ポケモンを\\nあいする　ひとが　なくなった\\lポケモンを　とむらいに\\lくるのじゃ\\p',
  'なくなった　ポケモンの\\nたましいを　なぐさめて\\lあげて　おくれ\\p',
  'きっと　よろこぶ\\nじゃろう$'],
 # ---- 3ねんまえに　もう　チャンピオン（さいせん）
 (M('CeruleanCity_Gym_hns'), 'CeruleanGym_Text_MistyRematch'): None,
 (M('SaffronCity_FightingDojoVIP_hns'), 'SaffronCity_FightingDojoVIP_Text_Misty_Rematch'): None,
 (M('VermilionCity_Gym_hns'), 'VermilionGym_Text_SurgeRematch'): None,
 (M('SaffronCity_FightingDojoVIP_hns'), 'SaffronCity_FightingDojoVIP_Text_Surge_Rematch'): None,
 (M('SeafoamIslands_Gym_hns'), 'SeafoamIslands_Gym_Text_BlaineRematch'): None,
 (M('SaffronCity_FightingDojoVIP_hns'), 'SaffronCity_FightingDojoVIP_Text_Blaine_Rematch'): None,
 (M('SaffronCity_FightingDojoVIP_hns'), 'SaffronCity_FightingDojoVIP_Text_Brock_Rematch'): [
  'タケシ『やあ　{PLAYER}！\\p',
  'ジョウトでも　チャンピオンに\\nなったって　きいたよ\\p',
  'すごいな！\\p',
  'もっと　つよく　なったんだろうな\\p',
  'もう　いちど\\nしょうぶ　しないか？$'],
 # ================= ヒビキの　ママ
 ('data/scripts/mom_savings.inc', 'Mom_Text_GiftCall_Item'): [
  'ヒビキのママ『もしもし\\n{PLAYER}くん　げんき？\\p',
  '{PLAYER}くんの　ちょきんで\\nいいもの　かっちゃった！\\p',
  'パソコンに　おくっておいたわ\\nがんばってね！$'],
 ('data/scripts/mom_savings.inc', 'Mom_Text_GiftCall_Berry'): [
  'ヒビキのママ『もしもし\\n{PLAYER}くん　げんき？\\p',
  'おみせで　いい　きのみを\\nみつけたの！\\p',
  'パソコンに　おくっておいたわ\\nがんばってね！$'],
 ('data/scripts/mom_savings.inc', 'Mom_Text_GiftCall_Decoration'): [
  'ヒビキのママ『もしもし\\n{PLAYER}くん　げんき？\\p',
  '{PLAYER}くんが　つかってる\\nへやに　かわいい\\lにんぎょうを　かったわよ！\\p',
  'かえったら　もようがえを\\nみてね　がんばってね！$'],
 ('data/scripts/players_house.inc', 'PlayersHouse_1F_Text_YouShouldRestABit_PokecenterChallenge'): [
  'ヒビキのママ『ごめんね　いまは\\nポケセン　ちょうせんちゅう　でしょ！$'],
}
MISTY = ['カスミ『さすが　カントーの\\nチャンピオンね！\\p',
         'ジョウトでも　チャンピオンに\\nなるなんて　たいした\\lものだわ　{PLAYER}\\p',
         'でも　ひかないわよ\\p',
         'もう　いちど\\nしょうぶ　する？$']
SURGE = ['マチス『ユー　ジョウトでも\\nチャンピオンか！\\p',
         'たいした　もんだ　ボーイ！\\nだが　ミーも　まだまだだ！\\p',
         'もう　いっちょ\\nやるか？$']
BLAINE = ['カツラ『おおっ！\\p',
          'カントーの　チャンピオンが\\nジョウトでも　チャンピオンに\\lなったのか！\\p',
          'もえるのう！\\p',
          'うでは　ちょういっきゅうじゃ\\p',
          'わしは　いつでも\\nしょうぶ　だいかんげいじゃ\\p',
          'もう　いちど\\nしょうぶ　するか？$']
for k in T:
    if T[k] is None:
        T[k] = MISTY if 'Misty' in k[1] else SURGE if 'Surge' in k[1] else BLAINE

def script_fixes():
    # クチバの　バッジおじさん：3ねんまえに　カントーの　バッジを　そろえて　いる
    p = M('VermilionCity_hns'); s = open(p, encoding='utf-8').read()
    old = '\tgoto_if_set FLAG_GOT_VERMILION_HP_UP, VermilionCity_EventScript_BadgeGuyAfter\n'
    new = old + '\tgoto_if_set FLAG_KJ_KANTO_CHAMPION, VermilionCity_EventScript_BadgeGuyAll @ カントーの　バッジは　3ねんまえに　そろって　いる\n'
    if new not in s:
        assert old in s; s = s.replace(old, new, 1); open(p, 'w', encoding='utf-8').write(s)
    # ファンクラブ：カントーには　だい1せだい　だけ（ベイリーフ　→　ナゾノクサ）
    p = M('VermilionCity_FanClub_hns'); s = open(p, encoding='utf-8').read()
    s2 = s.replace('playmoncry SPECIES_BAYLEEF', 'playmoncry SPECIES_ODDISH')
    if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    p = 'data/maps/VermilionCity_FanClub_hns/map.json'; s = open(p, encoding='utf-8').read()
    s2 = s.replace('OBJ_EVENT_GFX_MON_BASE+SPECIES_BAYLEEF', 'OBJ_EVENT_GFX_MON_BASE+SPECIES_ODDISH')
    if s2 != s: open(p, 'w', encoding='utf-8').write(s2)
    # なまえ　チェッカー（カントーの　ずかん　など）：ジョウトに　いっても　カントーの　ライバルの　なまえ
    p = 'data/text/fame_checker_frlg.inc'; s = open(p, encoding='utf-8').read()
    for lab in ('gFameCheckerFlavorTextOriginObjectName_Bill0', 'PokemonJournal_Text_SpecialFeatureProfOak'):
        m = re.search(r'(?m)^' + lab + r'::?\n((?:\t\.string "[^\n]*"\n)+)', s)
        assert m, lab
        s = s[:m.start(1)] + m.group(1).replace('{RIVAL}', '{KANTO_RIVAL}') + s[m.end(1):]
    open(p, 'w', encoding='utf-8').write(s)

def main():
    for (p, lab), text in T.items():
        set_text(p, lab, text)
    script_fixes()

if __name__ == '__main__':
    main()
