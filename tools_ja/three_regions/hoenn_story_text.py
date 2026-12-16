"""3ちほうばん: ホウエンの ぶんしょうを、ハート＆ソウルの しゅじんこう（ジョウトから きた トレーナー）に あわせる。
センリは ジムリーダー（おやでは ない）、オダマキはかせは ウツギはかせから はなしを きいている、
ミシロの いえは オダマキはかせが よういした いえ。なんど うごかしても おなじ。"""
import re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/../..'
NEW = {
 # トウカジム
 'PetalburgCity_Gym_Text_DadYoureHereWithYourPokemon': 'センリ『ん？\\pきみは　ジョウトから　きたという\\nトレーナーの　{PLAYER}{KUN}　だね\\pオダマキはかせから\\nはなしは　きいているよ\\pなるほど‥‥\\nポケモンと　いっしょ　なのか\\pふむ‥‥　ホウエンでも\\nジムに　ちょうせん　するのかい？\\pそれは　たのしみ　だな！',
 'PetalburgCity_Gym_Text_DadOhYoureWallyRight': 'センリ『ん？　きみは‥‥　たしか\\nミツルくんと　いったよね',
 'PetalburgCity_Gym_Text_DadHmISee': 'センリ『‥‥ふむ　なるほど',
 'PetalburgCity_Gym_Text_DadPlayerGoWithWally': 'センリ『{PLAYER}{KUN}！　すまないが\\nミツルくんが　ぶじに\\lポケモンを　つかまえられるか\\lみまもって　あげて　くれないか',
 'PetalburgCity_Gym_Text_WallyThankYouAndDadGivesPokeBall': 'ミツル『わあ‥‥\\nポケモンだぁ‥‥！\\pセンリ『うむ‥‥\\nモンスターボールは　あげるから\\lがんばって　みなさい！\\pミツルは\\nモンスターボールを　もらった！',
 'PetalburgCity_Gym_Text_DadSoDidItWorkOut': 'センリ『うまく　いったかい？',
 'PetalburgCity_Gym_Text_DadGoCollectBadges': 'センリ『さて‥‥\\p{PLAYER}{KUN}！　ホウエンでも\\nつよく　なりたいのなら\\lわたしの　アドバイスを　ききなさい\\pまずは　この　さきにある\\nカナズミシティに　いくんだ\\pそこで　ツツジ　という　ジムリーダーと\\nたたかうと　いい！\\pそうやって　かくちの　ポケモンジムで\\nジムリーダーを　たおして\\lジムバッジを　あつめて　いくんだ\\pもちろん　わたしも　ジムリーダーだ\\nいずれ　{PLAYER}{KUN}と\\lしょうぶ　するだろう\\pだが　それは　ホウエンの　ジムを\\nもっと　まわってからの　はなし　だよ',
 'PetalburgCity_Gym_Text_NormanGoToRustboro': 'センリ『ん？　カナズミの\\nポケモンジムには　いかないのか？\\pホウエンの　ジムを　まわらずに\\nわたしと　たたかっても　つまらないぞ\\p{PLAYER}{KUN}には　もっと　つよくなって\\nわたしの　まえに　あらわれて　ほしいんだ\\pそうだな　ジムバッジを\\n４つ　あつめられたら　そのときは\\l{PLAYER}{KUN}と　しょうぶ　しよう！',
 'PetalburgCity_Gym_Text_NormanGoToDewford': 'センリ『なるほど‥‥\\nカナズミの　ジムリーダーに　かったのか\\pだが　まだまだ　{PLAYER}{KUN}より\\nつよい　トレーナーは　いっぱい　いる\\pうみの　むこう　ムロタウンには\\nトウキ　という　ジムリーダーが　いる\\lかれとも　しょうぶ　してみると　いい',
 'PetalburgCity_Gym_Text_YouHaveGottenStronger': 'センリ『ふむ‥‥\\n{PLAYER}{KUN}は　つよくなって　いるな\\pその　バッジの　かずを　みれば　わかるよ',
 'PetalburgCity_Gym_Text_NormanIntro': 'センリ『そうか‥‥\\nジムバッジを　４つ　あつめたのか\\pでは　やくそく　どおり\\nポケモンしょうぶ　だな‥‥\\p{PLAYER}{KUN}‥‥\\pジョウトから　きた　トレーナーと\\nこうして　しんけん　しょうぶ　できるのが\\lうれしくて　たまらない！\\pだが　しょうぶは　しょうぶ！\\pわたしは　ジムリーダーとして\\nぜんりょくを　つくす！\\l{PLAYER}{KUN}も\\lほんきで　かかってくるんだ！',
 'PetalburgCity_Gym_Text_ReceivedBalanceBadge': '{PLAYER}は　センリから\\nバランスバッジを　もらった！',
 'PetalburgCity_Gym_Text_ExplainBalanceBadgeTakeThis': 'センリ『その　バランスバッジで\\n{PLAYER}{KUN}の　ポケモンの\\lぼうぎょりょくが　たかくなる\\pひでんわざの　なみのり　を\\nおぼえた　ポケモンが　いるなら\\lみずのうえを　すすめるように　なる\\pこれは　わたしからの　おくりもの\\n{PLAYER}{KUN}なら\\lつかいこなせるだろう！',
 'PetalburgCity_Gym_Text_ExplainFacade': 'センリ『わざマシン４２は　からげんき\\pどくや　まひ　やけどに　なると\\nわざの　いりょくが　ばいに　なる！\\pピンチを　チャンスに\\nかえることが　できるかも　しれないな',
 'PetalburgCity_Gym_Text_DadHappyAndSad': 'センリ『ジムリーダーとして\\nいいようが　ないくらい　くやしい‥‥\\pだが　ひとりの　トレーナー　としては\\nきみの　ような　つよい　あいてに\\lであえて　うれしいよ',
 'PetalburgCity_Gym_Text_LetMeBorrowPlayer': 'なあ　センリさん　いいだろう？\\pこの　{PLAYER}{KUN}を\\nちょっと　おかりして　いくよ！',
 'PetalburgCity_Gym_Text_DadGoingToKeepTraining': 'センリ『{PLAYER}{KUN}！　たまには\\nジョウトの　いえにも　かえって\\lげんきな　かおを　みせるんだぞ！\\pわたしは　ここで\\nじぶんを　きたえなおす！\\p{PLAYER}{KUN}に　まけた　ままでは\\nトレーナーとして　くやしすぎる　からな',
 'PetalburgCity_Gym_Text_DadNoAmountOfTrainingIsEnough': 'センリ『{PLAYER}{KUN}！\\nちょうしは　どうだ？\\pポケモンは　おくが　ふかい！\\nわたしは　いくら　しゅぎょう　しても\\lたりなく　おもっている　ところだよ',
 'PetalburgCity_Gym_Text_GymGuidePostVictory': '{PLAYER}は　あの　センリさんさえも\\nのりこえて　しまったのか！？\\pこらァ　びっくり　たまげたッ！！',
 'PetalburgCity_Gym_Text_GeorgePostBattle': 'さすがは　ジョウトから\\nきた　トレーナー‥‥\\pいや！　トレーナーの　さいのうは\\nどりょくで　つちかわれる　もの‥‥\\pきみに　まけたのは　ぼくの　どりょくが\\nたりなかった　から　なんだ‥‥！\\pさあ　つぎは　いちげきの　へや　だ！',
 'PetalburgCity_Gym_Text_BerkeIntro': 'とおくから　きた　トレーナー　だからって\\nてかげんは　しない！\\pきゅうしょに　あたる　こわさ\\nとくと　あじわって　もらうよ！',
 'PetalburgCity_Gym_Text_BerkePostBattle': 'センリさんは　ほんとうに　つよい\\nそんけいに　あたいする　トレーナーだ！\\pそして　きみにも\\nセンリさんと　おなじ\\lかがやきを　かんじる‥‥\\pふたりが　のうりょくを　きそう\\nさいこうの　めいしょうぶを　みせてくれ！',
 'PetalburgCity_Gym_Text_BerkePostBadge': 'センリさんが　ジムリーダーに　なってから\\nトウカの　トレーナーたちも　つよくなった',
 'PetalburgCity_Gym_Text_JodyPostBattle': 'あなたの　ポケモンの　つかいかた‥‥\\nどことなく　センリさんに　にているわ\\pさあ！　この　おくには　ジムリーダー\\nセンリさんが　まっているわ！',
 'PetalburgCity_Gym_Text_NormanPreRematch': 'センリ『{PLAYER}{KUN}‥‥\\nやはり　あらわれたな‥‥\\pきみに　しょうぶを　いどまれて\\nこの　わたしが　ことわる　はずがない\\pわかっているな？\\pジムの　なかでは　どこから　きたかなど\\nかんけいない\\p‥‥トレーナー　どうし\\nぜんりょくで　ぶつかるんだ\\lそうだろ？　{PLAYER}{KUN}！',
 'PetalburgCity_Gym_Text_NormanPostRematch': 'センリ『{PLAYER}{KUN}‥‥\\nきみの　ゆめは　なんだ？\\pわたしの　ゆめは‥‥\\nははは‥‥\\lまだ　ひみつに　しておこう',
 'PetalburgCity_Gym_Text_NormanRematchNeedTwoMons': 'センリ『{PLAYER}{KUN}‥‥\\nやはり　あらわれたな‥‥\\pきみに　しょうぶを　いどまれて\\nこの　わたしが　ことわる　はずがない\\p‥‥うん？　なんだ　{PLAYER}{KUN}\\nきみは　たたかえる　ポケモンを\\l１ひきしか　もっていないのか\\pわるいけれど　２ひき　いじょうの\\nポケモンを　もって　また　きておくれ',
 'PetalburgCity_Gym_Text_GiveEnigmaBerry': 'センリ『やあ　{PLAYER}{KUN}！\\pめずらしい　きのみを　てに　いれたから\\nプレゼント　するよ！',
 # オダマキはかせの いえ・けんきゅうじょ
 'RivalsHouse_1F_Text_OhYoureTheNewNeighbor': 'えーと　どなた　かしら？\\p‥‥　‥‥　‥‥\\n‥‥　‥‥　‥‥\\pそうか　あなたが　ジョウトから　きた\\n{PLAYER}{KUN}　ね！\\pとなりの　いえは　うちの　ひとが\\nあなたの　ために　よういしたの\\pうちにも　あなたと　おなじ　としごろの\\n{STR_VAR_1}が　いるのよ！\\p「あたらしい　おともだちが　できる！」\\nなんて　いって\\lとっても　たのしみに　してたの！',
 'RivalsHouse_1F_Text_ShouldGoHomeEverySoOften': 'ポケモンと　いっしょに\\nぼうけん　するのも　いいけど\\pたまには　ジョウトの　おうちに\\nかえって　げんきな　かおを\\lみせて　あげてね！\\pこころの　なかでは　きっと\\n{PLAYER}{KUN}の　こと\\lしんぱい　してる　はずだから‥‥',
 'RivalsHouse_1F_Text_MayWhoAreYou': 'あら？　あなた‥‥だれ？\\p‥‥　‥‥　‥‥\\n‥‥　‥‥　‥‥\\pあなたが　{PLAYER}{KUN}‥‥\\nそうか　きょう　ジョウトから　きたんだ‥‥\\pあ　あたし　ハルカ！\\nよ　よろしくね\\pあたし‥‥\\nせかいじゅうの　ポケモンと\\lともだちに　なるのが　ゆめ　なの‥‥\\pで　でね\\nおとうさん‥‥　オダマキはかせ　から\\l{PLAYER}{KUN}の　おはなし　きいて\\pあたし　{PLAYER}{KUN}　とも\\nおともだちに　なれたらなあ‥‥\\lなんて　おもってたの‥‥\\pあっ　あたしったら　{PLAYER}{KUN}と\\nはじめて　おはなし　してるのに\\lなに　いってんだろ‥‥\\pてへへ‥‥\\pあっ　いけない！\\pあたし　おとうさんの　おてつだいで\\nやせいの　ポケモン\\lつかまえに　いくところ　だったんだ！\\pでかける　したくを　するから\\n{PLAYER}{KUN}　また　あとでね！',
 'RivalsHouse_1F_Text_BrendanWhoAreYou': 'おまえ‥‥\\pだれ？\\pあっ　おまえが　ジョウトから\\nきた　{PLAYER}か‥‥\\pふうん\\nおんなのこ　だったんだ‥‥\\pとうさん‥‥　オダマキはかせ　から\\nジョウトの　つよい　トレーナーが\\lくるって　きいてたから\\lかってに　おとこ　だと　おもってたよ\\pオレは　ユウキ\\nまあ　おとなりさんに　なったことだし\\lこれから　よろしくな\\pって　わすれてた‥‥\\pオレ　とうさんの　てつだいで\\nやせいの　ポケモン\\lつかまえに　いく　ところ　だったんだ\\pでかける　したくを　するから\\n{PLAYER}　また　こんどな！',
 'RivalsHouse_2F_Text_MayWhoAreYou': None,  # 1F と おなじ もじに する（下で）
 'RivalsHouse_2F_Text_BrendanWhoAreYou': None,
 'LittlerootTown_ProfessorBirchsLab_Text_LikeYouToHavePokemon': 'オダマキ『‥‥さて　{PLAYER}{KUN}！\\pきみのことは　ジョウトの\\nウツギくんから　きかされていたよ！\\pホウエンに　くるのは\\nはじめて　なんだって？\\pそれにしては　さっきの　たたかいぶり\\nなかなか　みごと　だったよ！\\pさすが　ウツギくんが\\nみこんだ　トレーナー　だな！\\pそうそう！　たすけてくれた　おれいに\\nさっきの　ポケモンは　わたしから\\lきみへの　プレゼントに　しよう！\\p{PLAYER}は\\n{STR_VAR_1}を　もらった！',
 'EverGrandeCity_ChampionsRoom_Text_BirchArriveRatePokedex': 'オダマキ『ほれみろ　{RIVAL}！\\p{PLAYER}{KUN}なら　しんぱい　いらんと\\nわたしが　いったとおり　だろう！\\p‥‥　‥‥　‥‥\\n{PLAYER}{KUN}　とうとう　やりとげたな\\pきみが　トウカ　ジムの　センリに\\nかちぬいたと　きいた　ときに\\lもしや‥‥　とは　おもったが\\pまさか　ほんとうに　チャンピオンに\\nなってしまうとは　な！\\p‥‥おお　そうだ！\\pきみの　ポケモンずかんは　どうなった？\\nわたしに　みせて　ごらん！',
 # ハルカ・ユウキ
 'LavaridgeTown_Text_MayExplainGoGogglesChallengeDad': 'ハルカ『その　ゴーゴーゴーグルが　あると\\n１１１ばん　どうろの　さばくにも\\lはいれるように　なるんだよ！\\pそれにしても　{PLAYER}{KUN}\\nポケモンジムに　ちょうせん　だなんて‥‥\\pあたしに　まけたくない　からって\\nがんばって　いるのね！\\pじゃあ　あたし　トウカの\\nセンリさんに　ちょうせん　しようかな？\\p{PLAYER}{KUN}　じゃあ　またね！',
 'LavaridgeTown_Text_BrendanExplainGoGogglesChallengeDad': 'ユウキ『それを　もっていれば\\n１１１ばん　どうろの　さばくに　はいれるよ\\pさばくにしか　いない\\nポケモンも　いるはず　だから\\lよかったら　いけば‥‥？\\pオレは‥‥\\nトウカの　ジムリーダー　センリさんに\\lちょうせん　してみようかな‥‥\\pセンリさん　ものすごく\\nつよいって　うわさ　だからな\\pじゃな！',
 'Route119_Text_MayExplainFly': 'ハルカ『そらをとぶを　つかえば\\nいちど　いった　まちなら　いっしゅんで\\lとんでいく　ことが　できるの！\\pでも　そらをとぶを　つかうには\\nヒワマキの　ジムバッジが　いるのよ\\lこれ　だいじだから　わすれないでね！\\pたまには　そらをとぶで\\nジョウトに　かえるのも　いいんじゃない？\\p{PLAYER}{KUN}の　おかあさん\\nしんぱい　してるかも　しれないし‥‥\\pじゃあ\\nまた　どこかで　あおうね！',
 # ファンクラブ
 'LilycoveCity_PokemonTrainerFanClub_Text_YouveSurpassedYourFather': 'きみは　ついに　あらゆる　めんで\\nセンリさんを　こえたな！\\pこの　わしが　いって　いるんだから\\nまちがいない！',
 'LilycoveCity_PokemonTrainerFanClub_Text_YourFatherNeverGaveUpSoKeepOnBattling': 'センリさんは　ピンチに　なっても\\nあきらめずに　たたかって　いたよ‥‥\\pわしは　しっているよ\\pきみは　いくら　まけても　けっして\\nあきらめない　という　ことを！\\lだから　がんばってくれ！',
 'LilycoveCity_PokemonTrainerFanClub_Text_LongWayToGoComparedToNorman': 'きみより　センリさんの　ほうが\\nもっと　つよくて　かっこよく\\lみごたえの　ある　たたかいを　していたぞ！\\pいくら　きみが　つよいと\\nいわれて　いても\\pセンリさんに　くらべたら\\nまだまだ　だな',
}
def setlab(s, lab, txt):
    m = re.search(r'^(%s::?\s*\n)((?:\s*\.string ".*"\n)+)' % re.escape(lab), s, re.M)
    if not m: return s, False
    return s[:m.start(2)] + '\t.string "%s$"\n' % txt + s[m.end(2):], True
NEW['RivalsHouse_2F_Text_MayWhoAreYou'] = NEW['RivalsHouse_1F_Text_MayWhoAreYou'].replace('あら？　あなた‥‥だれ？', 'えっ‥‥！？\\nあなた　だれ‥‥　なの？')
NEW['RivalsHouse_2F_Text_BrendanWhoAreYou'] = NEW['RivalsHouse_1F_Text_BrendanWhoAreYou']
files = [os.path.join(R, 'data/maps', d, 'scripts.inc') for d in os.listdir(R + '/data/maps') if not d.endswith(('_hns', '_Frlg'))] + [R + '/data/text/berries.inc']
done = set()
for f in files:
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8').read(); ch = False
    for lab, t in NEW.items():
        s, ok = setlab(s, lab, t)
        if ok: done.add(lab); ch = True
    if ch: open(f, 'w', encoding='utf-8').write(s)
print('done', len(done), 'missing', sorted(set(NEW) - done))
