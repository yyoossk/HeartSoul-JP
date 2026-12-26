# ポケットモンスター トライ の ブログ用 HTML（画像入り）を つくる
#   python3 tools_ja/blog/make_blog.py <画像の フォルダ> <ハート＆ソウルの機能の まとめ.html> <バグ報告の 注意.html> <出力.html>
import sys, re, base64, os
IMG, FEAT, BUG, OUT = sys.argv[1:5]
CRC_PATCHED = os.environ.get('CRC_PATCHED', '698EAB31')
VER = os.environ.get('VER', 'v1.1.3')
NAME = 'ポケットモンスター トライ ' + VER

# 色：色ちがいの レックウザ（くろ・きいろ・あか）
DARK = '#1c1c22'; GOLD = '#c9961a'; LGOLD = '#e8c766'; RED = '#b3303a'; BOX = '#fbf6e6'; LINK = '#8a5a00'

def img(name):
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(IMG, name + '.png'), 'rb').read()).decode()
def fig(name, cap, w=656):
    capb = cap.replace('。', '。<br />').rstrip('<br />')
    if capb.endswith('<br />'): capb = capb[:-6]
    return (f'<div style="text-align:center;margin:1.2em 0;">\n<img src="{img(name)}" alt="{cap}" style="width:100%;max-width:{w}px;height:auto;border:0;'
            'image-rendering:-moz-crisp-edges;image-rendering:crisp-edges;image-rendering:pixelated;" />\n'
            f'<div style="font-size:85%;color:#666;margin-top:4px;">{capb}</div>\n</div>\n')
def h2(t): return f'<h2 style="background:{DARK};color:{LGOLD};border-left:6px solid {RED};padding:6px 10px;border-radius:4px;margin:2em 0 0.8em;font-size:1.25em;">{t}</h2>\n'
def h3(t): return f'<h3 style="border-bottom:2px solid {GOLD};padding-bottom:3px;margin:1.6em 0 0.6em;font-size:1.1em;">{t}</h3>\n'
def p(t): return f'<p style="line-height:1.9;">{t}</p>\n'
def ul(items): return '<ul style="line-height:1.9;">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>\n'
def a(url, text=None): return f'<a href="{url}" target="_blank" rel="noopener" style="color:{LINK};font-weight:bold;">{text or url}</a>'

HNS_BLOG = 'https://yyoossk.blogspot.com/2026/11/blog-post_25.html'

# ハート＆ソウルの 機能の まとめ（参考の HTML から そのまま。ソウルフレイムの 画面の 画像は のぞく）
feat = open(FEAT, encoding='utf-8').read()
feat = re.sub(r'<div style="text-align:center;margin:1.2em 0;">\s*<img src="DATAURI"[^>]*/>\s*<div[^>]*>.*?</div>\s*</div>\s*', '', feat, flags=re.S)
feat = feat.replace('#eef3fd', BOX).replace('#a9c0ee', LGOLD).replace('#1a2f6b', DARK)
feat = feat.replace('<h4 style="margin:0.6em 0 0.4em;color:%s;">' % DARK, '<h4 style="margin:0.6em 0 0.4em;color:%s;">' % RED)
# ポケギアの 画像を ⑦の あとに いれる
feat = feat.replace('</ul>\n</div><div style="border-left:5px solid %s;padding:2px 0 2px 12px;margin:1.4em 0;"><h4 style="margin:0.6em 0 0.4em;color:%s;">⑧' % (DARK, RED),
                    '</ul>\n' + fig('pokegear', 'ポケギア', 480) + '</div><div style="border-left:5px solid %s;padding:2px 0 2px 12px;margin:1.4em 0;"><h4 style="margin:0.6em 0 0.4em;color:%s;">⑧' % (DARK, RED))
assert feat.count('DATAURI') == 0

bug = open(BUG, encoding='utf-8').read()
bug = bug.replace('（例：ソウルフレイム v1.1.23.bps）', f'（例：{NAME}.bps）').replace('（例：5DB820F1）', f'（例：{CRC_PATCHED}）')
bug = bug.replace('#1a2f6b', LINK)

H = []
H.append('<div style="max-width:720px;margin:0 auto;">\n')
H.append(f'<div style="text-align:center;margin:1.2em 0;">\n<img src="{img("banner")}" alt="ポケットモンスター トライ" style="width:100%;max-width:720px;height:auto;border:0;" />\n<div style="font-size:85%;color:#666;margin-top:4px;">ポケットモンスター トライ</div>\n</div>\n')
H.append(p('『ポケットモンスター エメラルド』で遊べる「エメラルド ハート＆ソウル」をもとに、<b>ジョウト・カントー・ホウエン・ナナシマ</b>の4つの場所を1つにした新しいパッチ「<b>ポケットモンスター トライ</b>」を作りました。<br />'
  '海外の改造「Pokémon Emerald Extended Cut」を参考に、<b>最初から船でどの地方へも行ける</b>形にしています。<br />'
  'ジョウトとカントーはハート＆ソウルの物語、ホウエンは『エメラルド』の物語、ナナシマは『ファイアレッド』の物語を、好きな順番で遊べます。<br />'
  '第3世代までの<b>386匹すべて</b>を、ゲームの中だけでゲットできます。<br />'
  '<b>連れ歩き</b>、<b>昼と夜</b>、<b>ポケギア</b>、<b>はじめに選べる細かい設定</b>など、エメラルド ハート＆ソウルの機能もそのまま遊べます。<br />'
  'エメラルド ハート＆ソウルの記事は下のリンク<br />' + a(HNS_BLOG)))
H.append(bug)

H.append(h2('ストーリー'))
H.append(h3('第1章　ワカバタウンから'))
H.append(p('ジョウトのワカバタウンに住む主人公は、ウツギ博士から最初のポケモンをもらって旅に出ます。<br />'
  'ジョウトは、ハート＆ソウルと同じ物語です。<br />ロケット団の悪だくみを止め、8つのジムとポケモンリーグに挑みます。<br />'
  'ワカバタウンのそばの<b>港</b>からは、ジョウト・カントー・ホウエン・ナナシマへ船が出ていて、<b>最初からどの地方へも行けます</b>。'))
H.append(h3('第2章　ホウエンへ'))
H.append(p('船でホウエンのミシロタウンへ行くと、『エメラルド』と同じ物語が始まります。<br />オダマキ博士を助けてホウエンのポケモンをもらい、マグマ団・アクア団と、グラードン・カイオーガ・レックウザをめぐる事件に立ち向かいます。<br />'
  '主人公は「<b>ジョウトから来たトレーナー</b>」として迎えられ、トウカジムのセンリは、主人公のお父さんではなく ふつうのジムリーダーです。'))
H.append(h3('第3章　カントーとナナシマ'))
H.append(p('カントーは、ハート＆ソウルのカントーです。<br />8つのジムを回り、シロガネやまでは最後の戦いが待っています。<br />'
  'ナナシマは『ファイアレッド』と同じ物語で、1のしまのニシキを手伝い、ロケット団の残りの団員たちの計画を止めます。<br />'
  'ジョウト・カントー・ホウエン・ナナシマを、<b>好きな順番</b>でめぐり、3つのポケモンリーグを制覇しましょう。'))
H.append(fig('ferry0', 'ワカバタウンの南の森の小道（左）。小道の先の「ワカバの みなと」（右）'))

H.append(h2('このパッチの特徴'))
H.append(h3('1. オープニングとタイトル画面'))
H.append(p('オープニングは、ハート＆ソウルと同じです。<br />タイトル画面は、<b>色ちがいのレックウザ</b>と「ポケットモンスター トライ」のロゴの、新しい絵にしました。<br />「PUSH START BUTTON」は点滅します。<br />曲は、ハート＆ソウルのタイトルの曲です。'))
H.append(fig('title', 'タイトル画面', 480))
H.append(h3('2. 「さいしょから」はハート＆ソウルと同じ'))
H.append(p('「さいしょから はじめる」を選ぶと、ハート＆ソウルと同じく、<b>ちょうせんの設定</b>（ゲームモード・ランダマイザー・ナズロック・難しさなど）を決めてから、ワカバタウンで旅が始まります。<br />主人公は、男の子・女の子から選べます。'))
H.append(h3('3. 最初から船でどの地方へも'))
H.append(p('<b>ワカバタウンの南の森の小道</b>を下へ進むと、「<b>ワカバの みなと</b>」があります。<br />'
  'みなとの船乗り（<b>れんらくせん</b>の受付）に話しかけて、地方と港をえらぶと、ジョウト・カントー・ホウエン・ナナシマの港へ行けます。<br />'
  'れんらくせんに乗れるのは、ポケモンじいさんのおつかいをすませて、ウツギ博士の研究所に戻ったあとからです（それまでは点検中で乗れません）。<br />'
  'れんらくせんの受付は、ほかにも次の場所にいます。どの港からでも、ほかの地方の港へ行けます。'))
H.append(ul(['ジョウト：ワカバの みなと（ワカバタウンの南）・アサギシティの港の中',
  'カントー：マサラタウンの南の受付（港はなく、おきに来るれんらくせんに乗ります）・クチバシティの港の中',
  'ホウエン：ミシロの みなと（ミシロタウンの南）・カイナシティの港・ミナモシティの港',
  'ナナシマ：1〜7のしまの港']))
H.append(ul(['カントーへの船は、ハナダの話でロケット団から取り返した「きかいのぶひん」を発電所に返して直すまでは<b>マサラタウン行きだけ</b>です（受付の人も「マサラ いきだけ」と教えてくれます）。直したあとは、マサラタウンとクチバシティから選べます',
  'ジョウトのアサギシティへの船は、ウツギ博士から<b>ふねのチケット</b>をもらってから選べます',
  '今いる港は、行き先に出ません']))
H.append(fig('ferry1', 'ワカバの みなとの船乗り（左）。「どの ちほうへ いきますか？」（右）'))
H.append(p('Extended Cut と同じ場所では、どうくつやゲートをはさんで<b>道でもつながっています</b>。'))
H.append(ul(['ホウエンへの船は、オダマキ博士からポケモンずかんをもらうまでは<b>ミシロ行きだけ</b>です',
  '海を渡って先にほかの町へ行っても、ホウエンの物語の場面は順番どおりに起きます',
  'ジョウト・カントー・ホウエン・ナナシマの順番は自由です']))
H.append(fig('ferry2', 'ずかんを もらうまでは ミシロ行きだけ（左）。ミシロの みなと（右）'))
H.append(h3('4. ホウエン編は『エメラルド』の物語'))
H.append(p('ホウエンのマップ・人・トレーナー・イベントは『エメラルド』のままで、会話も<b>日本版『エメラルド』の文</b>にしました。'))
H.append(ul(['ホウエンの殿堂入りのあとは、『エメラルド』と同じように、ミシロタウンの自分の部屋から続きが始まります',
  'バトルフロンティアなど、殿堂入りのあとのホウエンも遊べます',
  'ポケギアには、センリ（ジムリーダー）やハルカ・ユウキ（おとなりさん）も登録できます',
  'ホウエンのトレーナーも、勝ったあとにポケギアに電話番号を登録できます。電話がかかってきたり、こちらからかけたりでき、再戦もできます',
  'ジムバッジは、ジョウト・カントー・ホウエンのどの地方のバッジでも、ひでんわざが使えるようになります（ホウエンは『エメラルド』、カントーは『ファイアレッド』と同じバッジ）']))
H.append(h3('5. カントーとナナシマ'))
H.append(p('カントーはハート＆ソウルのカントー、ナナシマは『ファイアレッド』のナナシマです。<br />会話は<b>日本版『ファイアレッド』の文</b>にしました。'))
H.append(ul(['2のしまからは、サントアンヌ号へ行く道もあります',
  'クチバシティでは、ダイゴからラティアスかラティオスをもらえます']))
H.append(h3('6. 主人公に合わせたセリフ'))
H.append(p('主人公はジョウトのワカバタウンから来たトレーナーなので、それに合わないセリフを直しました。'))
H.append(ul(['ホウエンで、主人公をセンリの子どもや、ミシロに引っこしてきた子としてあつかうセリフ',
  'ナナシマで、主人公をマサラタウンの子や、サカキを倒したトレーナーとしてあつかうセリフ',
  '4のしまのシゲルも、ジョウトから来たトレーナーとして話しかけてきます',
  'カントーの主人公（シロガネやまで待つトレーナー）は<b>サトシ</b>、ライバル（トキワシティのジムリーダー）は<b>シゲル</b>という名前です']))
H.append(h3('7. どこから回っても進めるように、強さを自動で合わせる'))
H.append(p('自由な順番で回れるように、<b>やせいのポケモンとトレーナーのレベル</b>を、今の進み具合に合わせるようにしました。<br />'
  '進み具合は、3つの地方で集めた<b>バッジの数（24こ）</b>と<b>殿堂入りの回数</b>で決まります。'))
H.append(ul(['今の進み具合より強すぎる場所やトレーナーだけ、全体を同じだけ下げます。<br />もともと弱い場所は、もとのままです',
  'ジムリーダー・四天王・チャンピオンは、進み具合より弱すぎるときは強くなります',
  'レベルを下げて進化に足りなくなったポケモンは、進化前にもどります（わざもそのレベルのもの）',
  'もらえるおこづかいも、下げたあとのレベルで決まります',
  '殿堂入りを2回すると、レベルを下げなくなります',
  '殿堂入りのあとに戦う、とても強い相手（シロガネやまなど）は下げません',
  'もとの順番で遊んだときは、ほぼもとのレベルのままです',
  '「せってい」のレベルキャップも、3つの地方のバッジと殿堂入りを数えます']))
H.append(fig('level', 'バッジ0こで戦ったニビジムのタケシ（左）。バッジ0このときのカントーの1ばんどうろ（右）'))
H.append(h3('8. ミュウも ゲームの中で手に入る'))
H.append(p('もとは配信でしか手に入らない「<b>ふるびたかいず</b>」を、カントーの殿堂入りのあと、アサギシティのクルミちゃんファンの女の人がくれるようにしました（「オーロラチケット」をくれる人）。<br />'
  'アサギかクチバの港から船で「さいはてのことう」へ行くと、ミュウに会えます。'))
H.append(fig('map1', 'アサギシティの女の人から（左）。ふるびたかいずをもらえる（右）'))
H.append(fig('map2', '港の船で「さいはてのことう」へ（左）。ミュウ（右）'))
H.append(h3('9. ハート＆ソウルの機能と追加機能（まとめ）'))
H.append(p('もとになった「エメラルド ハート＆ソウル」の機能と、ハート＆ソウルに<b>オリジナルで追加した機能</b>は、このパッチでも そのまま使えます。<br />ここに まとめて紹介します。<br />エメラルド ハート＆ソウルの記事は下のリンク<br />' + a(HNS_BLOG)))
H.append(feat)

H.append(h2('ゲットできるポケモン'))
H.append(p('全国図鑑の <b>No.1〜386（第1〜第3世代）のポケモンは、すべてゲットできます</b>。<br />野生・もらう・こうかん・イベント・進化・タマゴをあわせて、<b>ほかのゲームと通信交換しなくても</b>図鑑を完成させられます。'))
H.append(ul(['ジョウト・カントー・ホウエン・ナナシマの、どの野生のポケモンにも会えます',
  '<b>伝説・幻のポケモン</b>の入手方法：<br />'
  '・<b>ミュウ</b>：カントーの殿堂入りのあと、アサギシティの女の人から「ふるびたかいず」をもらい、港から船で「さいはてのことう」へ（Lv50）<br />'
  '・<b>デオキシス</b>：同じ女の人から「オーロラチケット」をもらい、港から船で「たんじょうのしま」へ<br />'
  '・<b>セレビィ</b>：ヒワダタウンでもらう「GSボール」を、ウバメのもりの ほこらへ<br />'
  '・<b>ジラーチ</b>：オツキミやまの外の白い岩で、夜に出てくる<br />'
  '・<b>ラティアス・ラティオス</b>：1匹はクチバシティでダイゴからもらい、もう1匹はホウエンを飛び回っている<br />'
  '・<b>ライコウ・エンテイ</b>：ジョウトを飛び回っている<br />'
  '・<b>ルギア・ホウオウ</b>：ハート＆ソウルと同じく、うずまきじま・スズのとう<br />'
  '・<b>グラードン・カイオーガ・レックウザ・レジロック・レジアイス・レジスチル</b>：ホウエンでは『エメラルド』と同じ場所で会える（ハート＆ソウルにある場所でも会える）',
  '倒してしまっても（捕まえていなければ）、殿堂入りのあとに また現れます。<br />ジョウト・カントーはカントーの殿堂入りで（ルギア・ホウオウは、はじめてのジョウトの殿堂入りでも）、ホウエンはホウエンの殿堂入りで また現れます',
  '<b>御三家（9匹）</b>もすべてゲットできます：<br />'
  '・<b>ジョウト</b>（チコリータ・ヒノアラシ・ワニノコ）：ワカバタウンのウツギ博士から1匹えらぶ。27ばんどうろの草むらにも出る（チコリータは朝・昼・夜、ヒノアラシは朝・昼、ワニノコは夜）。ホウエン図鑑を完成させると、ミシロタウンのオダマキ博士からも1匹もらえる<br />'
  '・<b>カントー</b>（フシギダネ・ヒトカゲ・ゼニガメ）：マサラタウンのオーキド博士から1匹えらぶ（ことわっても、また話しかければもらえる）。26ばんどうろの草むらにも出る（フシギダネは朝・昼・夜、ヒトカゲは朝・昼、ゼニガメは夜）<br />'
  '・<b>ホウエン</b>（キモリ・アチャモ・ミズゴロウ）：101ばんどうろでオダマキ博士から1匹えらぶ。ヤマブキシティのシルフカンパニーでダイゴからも1匹もらえる。さいはてのことうの入り口の草むらにも、朝・昼に3匹とも出る',
  '<b>ポリゴン</b>は、コガネシティのゲームコーナーの景品です',
  '<b>アンノーン</b>は、アルフの遺跡で出てきます',
  'フーディン・ゲンガー・カイリキー・ハッサンなどの<b>こうかんで進化するポケモン</b>は、レベルや道具でも進化します（たとえばユンゲラーはLv42、ポリゴンは「アップグレード」を使う）。<br />1人でも図鑑を完成させられます']))

H.append(h2('遊び方（パッチの当て方）'))
H.append(h3('1. パッチをダウンロードする'))
H.append(ul([a('https://github.com/yyoossk/pkm-jp-full-color-patch/releases/tag/v3.0', 'GitHub'), a('https://drive.google.com/drive/folders/13Zafg1rnYMfOmXtTmUk_IYRQLW5Jj7ZR', 'Google ドライブ')]))
H.append(p(f'「{NAME}.zip」を展開すると、次のようにパッチが入っています。'))
H.append(f'<pre style="font-size:13px;line-height:1.7;background:{BOX};border:1px solid {LGOLD};border-radius:4px;padding:8px 10px;white-space:pre-wrap;">{NAME}/\n└ {NAME}.bps</pre>\n')
H.append(h3('2. ゲームをバックアップ（吸い出し）する'))
H.append(p('手持ちの『ポケットモンスター エメラルド』のカートリッジから、ROMをパソコンに吸い出します。<br />ゲームのバックアップ方法は下のリンク<br />' + a('https://yyoossk.blogspot.com/2017/11/blog-post_13.html')))
H.append(h3('3. ROMをCRC32で確かめる'))
H.append(p('吸い出したROMのCRC32を調べて、下の表と見くらべてください。<br />調べ方はこちら：' + a('https://yyoossk.blogspot.com/2026/10/crcrom-checker.html', 'CRC32の確認方法（ROM Checker）')))
TH = f'<tr style="background:{DARK};color:{LGOLD};">'
TD = '<td style="padding:6px 4px;border:1px solid #ccc;">'
H.append(f'<table style="border-collapse:collapse;margin:0.5em 0 1em;font-size:95%;">{TH}<th style="padding:6px 4px;border:1px solid #ccc;">ソフト</th><th style="padding:6px 4px;border:1px solid #ccc;">元のROMのCRC32</th></tr><tr>{TD}ポケットモンスター エメラルド</td>{TD}<code>4881F3F8</code></td></tr></table>\n')
H.append(p('ファイルサイズは 16,777,216 バイト（16MB）です。<br />パッチを当てると 33,554,432 バイト（32MB）になります。'))
H.append(h3('4. UniPatcher でパッチを当てる'))
H.append(p('パッチを当てるには、<b>UniPatcher</b>（Windows・Android で使えます）を使ってください。<br />ダウンロードと使い方はこちら：' + a('https://yyoossk.blogspot.com/2026/11/pcunipatcher.html', 'パッチを当てる＆パッチを作成できるソフト「UniPatcher」')))
H.append(p('このパッチは <b>.bps</b> 形式です。<br />パッチを当てた後のROMが16MBより大きい（32MB）ため、.ips 形式では作れません。<br /><b>WinIPS では当てられない</b>ので、UniPatcher を使ってください。'))
H.append('<ol style="line-height:1.9;"><li>吸い出したROMをコピーしておく（元のROMは残しておくと安心です）</li><li>UniPatcher を起動して、吸い出したROMとパッチ（.bps）を選び、パッチを当てる</li><li>UniPatcher に出るCRC32が、下の「パッチ後のROMの確認用の値」と同じか確かめる</li></ol>\n')
H.append(h3('5. 当てた後のROMを確かめて遊ぶ'))
H.append(p('当てた後のROMのCRC32が、下の「パッチ後のROMの確認用の値」と同じなら成功です。<br />ゲームボーイアドバンスのエミュレーターや、フラッシュカートリッジで遊べます。<br />セーブの種類は <b>128KB のフラッシュ</b>です（エミュレーターはふつう自動で選びます）。<br />昼と夜のために、本体（エミュレーター）の<b>時計</b>を使います。<br />'
  'ROMは<b>32MB</b>なので、<b>32MBのROMに対応したエミュレーター</b>（mGBA、Pizza Boy GBA、Lemuroid、RetroArch の mGBA コア、Delta など）で遊んでください。<br />16MBまでしか対応していないエミュレーターでは、起動してすぐ、またはゲームの途中で変な音が出てフリーズします。<br />'
  'Android の My Boy! はおすすめしません。<br />パッチもROMも正しくても、ゲームの途中でフリーズしたり、タイトル画面に戻されたりすることがあります。<br />Pizza Boy GBA・Lemuroid（どちらも Google Play で無料）、または RetroArch の mGBA コアで遊んでください。'))
H.append(p('Android 用のエミュレーターは、以下のものがおすすめです。<br />' + a('https://yyoossk.blogspot.com/2026/12/mgba.html')))
H.append(f'<div style="border:2px solid {GOLD};border-radius:6px;padding:10px 14px;margin:1.2em 0;background:{BOX};"><div style="font-weight:bold;font-size:1.1em;color:{RED};">セーブデータについて</div><ul style="line-height:1.9;margin:6px 0 0;"><li>元の『エメラルド』・「エメラルド ハート＆ソウル」・ほかのパッチのセーブデータは使えません。<br />「さいしょから はじめる」で始めてください。</li><li>元の『エメラルド』のセーブデータが入っているときは、念のためコピーして残しておいてください。</li></ul></div>\n')
H.append(h2('パッチ後のROMの確認用の値'))
H.append(f'<table style="border-collapse:collapse;margin:0.5em 0 1em;font-size:95%;">{TH}<th style="padding:6px 4px;border:1px solid #ccc;">パッチ</th><th style="padding:6px 4px;border:1px solid #ccc;">パッチ後のROMのCRC32</th></tr><tr>{TD}{NAME}.bps</td>{TD}<code>{CRC_PATCHED}</code></td></tr></table>\n')
H.append(h2('更新履歴'))
H.append(ul(['<b>v1.1.3</b>（2026年12月26日）<br />'
  '・不具合修正：コンテストで、わざの種類（かっこいい など）・アピール・ぼうがい・エキサイト・つぎの番・結果の見出しが英語のままでした<br />'
  '・不具合修正：コンテストで、名前が長いとポケモンの名前とトレーナーの名前が重なり、結果の画面では名前の最後がかくれていました<br />'
  '・不具合修正：きのみブレンダーの結果で、名前の最後がきのみの名前にかくれていたのと、「レベル」「なめらかさ」と数字がくっついていたのを直しました<br />'
  '・不具合修正：ポロックをあげる画面の「コンディション」と五角形のまわりのことばが英語のままでした。レベル100の最後の「0」と、ポロックケースの「なめらか」の数字が切れていました<br />'
  '・不具合修正：スロットの下の操作の説明が英語のままでした',
  '<b>v1.1.2</b>（2026年12月26日）<br />'
  '・不具合修正：小数点や「No.」「Lv.」「IDNo.」の「.」が「。」になっていました（きのみブレンダー・バトル施設の記録・でんどういり・トレーナーカード・きのみタグ など）<br />'
  '・不具合修正：きのみタグで、味をかこむ赤い丸が文字からずれていました<br />'
  '・不具合修正：わざを思い出させる画面で、わざの説明の最後が切れていました（17個）<br />'
  '・不具合修正：パソコンで「どうぐを　バッグに　いれますか？」の最後と「とじる」の1文字目が切れていました<br />'
  '・不具合修正：ポロックケースに英語の「FEEL」が残っていました（「なめらか」にしました）<br />'
  '・不具合修正：トレーナーカードの「バッジ」の字がくずれていたのと、ずかんの大きさくらべで主人公の名前がくっついていたのを直しました<br />'
  '・不具合修正：ポケギアのタイプ表と、せっていの説明で、ボタンの絵が見えにくかったのを直しました',
  '<b>v1.1.1</b>（2026年12月26日）<br />'
  '・不具合修正：かんたん かいわ（会話入力）の画面で、えらんでいる所を示すわくが正しく出ませんでした<br />'
  '・不具合修正：かんたん かいわの「あいうえお モード」の文字の並びを五十音順にしました<br />'
  '・不具合修正：砂の上から横向きの階段をのぼると、足あとが原因でゲームが止まることがありました（横向きの階段で回転するワープなども、同じように直しました）',
  '<b>v1.1.0</b>（2026年12月25日）<br />・ホウエンのトレーナーも、勝ったあとにポケギアに電話番号を登録できるようにしました（電話・再戦もできます）<br />'
  '・不具合修正：ホウエンのジムバッジでは、ひでんわざ（いあいぎり など）が使えず、レポートの「バッジ」の数も 00 のままでした（カントーのバッジも同じでした）<br />'
  '・不具合修正：ホウエンとナナシマの家に入るとき、扉が開きませんでした<br />'
  '・不具合修正：ホウエンのトレーナーに電話番号を登録しても、ポケギアに入りませんでした',
  '<b>v1.0.0</b>（2026年12月24日）：公開']))
H.append(h2('クレジット・注意事項'))
H.append(ul(['<b>Pokémon Heart &amp; Soul</b>：Lil Dill さんと PokemonHnS-Development のみなさん（<a href="https://github.com/PokemonHnS-Development/pokemonHnS" style="color:%s;">GitHub</a>）' % LINK,
  '<b>Pokémon Emerald Extended Cut</b>（地方のつなぎ方・物語の参考）',
  '<b>Modern Emerald</b>：resetes12 さん', '<b>pokeemerald-expansion</b>：RHH（Rom Hacking Hideout）のみなさん',
  '<b>pret</b> の pokeemerald・pokefirered（エメラルド・ファイアレッドの解析）',
  'このパッチは、ROMのデータを含んでいません。<br />遊ぶには、自分で持っているソフトから吸い出したROMが必要です。',
  'ポケットモンスター・ポケモンは、任天堂・クリーチャーズ・ゲームフリークの登録商標です。<br />このパッチは個人が作った非公式のもので、各社とは関係ありません。']))
H.append('</div>\n')
open(OUT, 'w', encoding='utf-8').write(''.join(H))
print('ok', os.path.getsize(OUT))
