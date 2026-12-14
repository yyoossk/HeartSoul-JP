#!/usr/bin/env python3
"""ホウエンの ロケットだん（Extended Cut と おなじ ばしょ）。なんど うごかしても おなじ けっか。
トウカのもり・カナズミトンネル（デボンの にもつ）・てんきけんきゅうじょ・トクサネ うちゅうセンター の
アクアだん／マグマだん を ロケットだん（したっぱ・アテナ・ランス・ラムダ）に する。"""
import json, re, os
R = os.path.dirname(os.path.abspath(__file__)) + '/../../'
os.chdir(R)

# ── トレーナー ──
SPEC = {'Poochyena': 'Rattata', 'Mightyena': 'Raticate', 'Carvanha': 'Grimer', 'Numel': 'Koffing',
        'Camerupt': 'Weezing', 'Baltoy': 'Ekans', 'Zubat': 'Zubat', 'Golbat': 'Golbat', 'Crobat': 'Crobat'}
GRUNTS = ['GRUNT_PETALBURG_WOODS', 'GRUNT_RUSTURF_TUNNEL'] + ['GRUNT_WEATHER_INST_%d' % i for i in range(1, 6)] + \
         ['GRUNT_SPACE_CENTER_%d' % i for i in range(1, 8)]
BOSS = {
    'SHELLY_WEATHER_INSTITUTE': ('アテナ', 'Ariana Hns', 'Female', {'Carvanha': 'Arbok', 'Mightyena': 'Murkrow'}),
    'TABITHA_MOSSDEEP': ('ランス', 'Proton Hns', 'Male', {'Camerupt': 'Weezing', 'Mightyena': 'Raticate', 'Golbat': 'Golbat'}),
    'MAXIE_MOSSDEEP': ('ラムダ', 'Petrel Hns', 'Male', {'Mightyena': 'Raticate', 'Crobat': 'Crobat', 'Camerupt': 'Weezing'}),
}
p = 'src/data/trainers.party'
s = open(p, encoding='utf-8').read()
def edit(t, fn):
    global s
    m = re.search(r'(=== TRAINER_%s ===\n)(.*?)(?=\n=== |\Z)' % t, s, re.S)
    s = s[:m.start(2)] + fn(m.group(2)) + s[m.end(2):]
def head(b, k, v):
    if re.search(r'^%s: .*$' % k, b, re.M):
        return re.sub(r'^%s: .*$' % k, '%s: %s' % (k, v), b, count=1, flags=re.M)
    return re.sub(r'^(Music: .*)$', r'\1\n%s: %s' % (k, v), b, count=1, flags=re.M)
def mons(b, mp):
    return re.sub(r'^(\w[\w\- .\']*?)(?=( @ [^\n]+)?\nLevel:)', lambda m: mp.get(m.group(1), m.group(1)), b, flags=re.M)
for t in GRUNTS:
    def f(b):
        g = 'Female' if re.search(r'^Gender: Female', b, re.M) else 'Male'
        b = head(b, 'Name', 'したっぱ'); b = head(b, 'Class', 'Team Rocket Hns')
        b = head(b, 'Pic', 'Rocket Grunt F Hns' if g == 'Female' else 'Rocket Grunt M Hns')
        b = head(b, 'Music', 'Rocket')
        return mons(b, SPEC)
    edit(t, f)
for t, (nm, pic, g, mp) in BOSS.items():
    def f(b, nm=nm, pic=pic, g=g, mp=mp):
        b = head(b, 'Name', nm); b = head(b, 'Class', 'Rocket Admin Hns'); b = head(b, 'Pic', pic)
        b = head(b, 'Gender', g); b = head(b, 'Music', 'Rocket'); b = head(b, 'Mugshot', 'Dark Red')
        return mons(b, mp)
    edit(t, f)
open(p, 'w', encoding='utf-8').write(s)

# ── マップの みため ──
GFX = {'OBJ_EVENT_GFX_AQUA_MEMBER_M': 'OBJ_EVENT_GFX_ROCKET_M_HNS', 'OBJ_EVENT_GFX_AQUA_MEMBER_F': 'OBJ_EVENT_GFX_ROCKET_F_HNS',
       'OBJ_EVENT_GFX_MAGMA_MEMBER_M': 'OBJ_EVENT_GFX_ROCKET_M_HNS', 'OBJ_EVENT_GFX_MAGMA_MEMBER_F': 'OBJ_EVENT_GFX_ROCKET_F_HNS'}
SPECIAL = {'LOCALID_WEATHER_INSTITUTE_2F_SHELLY': 'OBJ_EVENT_GFX_ARIANA_HNS', 'LOCALID_SPACE_CENTER_TABITHA': 'OBJ_EVENT_GFX_PROTON_HNS',
           'LOCALID_SPACE_CENTER_MAXIE': 'OBJ_EVENT_GFX_PETREL_HNS'}
MAPS = ['PetalburgWoods', 'RusturfTunnel', 'RustboroCity', 'Route116', 'Route119_WeatherInstitute_1F',
        'Route119_WeatherInstitute_2F', 'MossdeepCity_SpaceCenter_1F', 'MossdeepCity_SpaceCenter_2F']
for m in MAPS:
    p = 'data/maps/%s/map.json' % m; j = json.load(open(p)); ch = False
    for o in j.get('object_events', []):
        g = SPECIAL.get(o.get('local_id')) or GFX.get(o.get('graphics_id'))
        if g and o['graphics_id'] != g: o['graphics_id'] = g; ch = True
    if ch: json.dump(j, open(p, 'w'), indent=2, ensure_ascii=False); open(p, 'a').write('\n')

# ── 文章 ──
def setlab(path, lab, text=None, sub=None):
    t = open(path, encoding='utf-8').read()
    m = re.search(r'^(%s::?\s*\n)((?:\s*\.string ".*"\n)+)' % lab, t, re.M)
    cur = ''.join(re.findall(r'"(.*)"', m.group(2)))
    if sub:
        for a, b in sub: cur = cur.replace(a, b)
        new = cur
    else:
        new = text + '$'
    t = t[:m.start(2)] + '\t.string "%s"\n' % new + t[m.end(2):]
    open(path, 'w', encoding='utf-8').write(t)
TEAM = [('アクアだん', 'ロケットだん'), ('マグマだん', 'ロケットだん')]
def mp(m): return 'data/maps/%s/scripts.inc' % m
for lab in ['PetalburgWoods_Text_' + x for x in ('NotSoFastHandOverThosePapers', 'YoureGoingToRegretThis', 'AquaHasEyesOnRustboro')]:
    try: setlab(mp('PetalburgWoods'), lab, sub=TEAM)
    except AttributeError: pass
# ラベル名が わからない ときは ふくまれる 文章で さがす
def sub_all(m, pairs, only=None):
    p = mp(m); t = open(p, encoding='utf-8').read()
    def rep(mm):
        body = mm.group(2)
        if only and not any(o in body for o in only): return mm.group(0)
        for a, b in pairs: body = body.replace(a, b)
        return mm.group(1) + body
    t = re.sub(r'^(\w+::?\s*\n)((?:\s*\.string ".*"\n)+)', rep, t, flags=re.M)
    open(p, 'w', encoding='utf-8').write(t)
sub_all('PetalburgWoods', TEAM)
sub_all('RustboroCity', TEAM, only=['デボンのにもつ'])
sub_all('Route119_WeatherInstitute_1F', TEAM)
sub_all('Route119_WeatherInstitute_2F', TEAM)
sub_all('MossdeepCity', [('マグマだんに　ねらわれてる', 'ロケットだんに　ねらわれてる')])
sub_all('MossdeepCity_SpaceCenter_1F', TEAM + [('リーダー', 'かんぶ'), ('もっと　りくちを！', 'うちゅうも　われらの　もの！')])
sub_all('MossdeepCity_SpaceCenter_2F', TEAM + [('リーダー', 'かんぶ')])
W2 = mp('Route119_WeatherInstitute_2F')
setlab(W2, 'Route119_WeatherInstitute_2F_Text_ShellyIntro',
       'あら　ぼうや‥‥\\pわたしたち　ロケットだんの\\nじゃまを　しようと　いうの？\\pこわいものしらず　なのか\\nただの　おろかもの　なのか‥‥\\pいいわ　すこし　おしおき\\nして　あげる！')
setlab(W2, 'Route119_WeatherInstitute_2F_Text_ShellyDefeat', '‥‥やるじゃない\\nにくらしい　こね！')
setlab(W2, 'Route119_WeatherInstitute_2F_Text_ShellyPostBattle',
       'どうして　あなたは　わたしたち\\nロケットだんの　まわりを\\lチョロチョロ　かぎまわって　いるのかしら')
setlab(W2, 'Route119_WeatherInstitute_2F_Text_TeamMagmaJustPassedBy',
       'アテナさま！　たいへんです！\\pほんぶから　すぐに　もどれと\\nれんらくが　はいりました！')
setlab(W2, 'Route119_WeatherInstitute_2F_Text_WeHaveToHurryToMtPyre',
       'なんですって！\\pしかたないわね‥‥\\nここは　ひきあげるわよ！\\pぼうや　つぎは　こうは\\nいかないから　おぼえて　おきなさい！')
S1 = mp('MossdeepCity_SpaceCenter_1F')
setlab(S1, 'MossdeepCity_SpaceCenter_1F_Text_AquaShouldBeatMagma',
       'ロケットだん　なんて\\nだれかが　やっつけて　くれれば\\lいいのにね‥‥')
S2 = mp('MossdeepCity_SpaceCenter_2F')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_WellTakeCareOfYou',
       'ランス『ふん‥‥　せっかく\\nねんりょうを　いただきに　きたのに\\lジャマが　はいりましたね\\pあなたも　わたしたちの　ジャマを　するなら\\nいっしょに　かたづけて　あげましょう')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_MaxieDontInterfere',
       'ラムダ『えーい　そこをどけ！\\nおれたちの　ジャマを　するんじゃねえ！')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_StevenWhyStealRocketFuel',
       'ダイゴ『ロケットだん‥‥\\nロケットの　ねんりょうなんか　ぬすんで\\lいったい　なにをする　つもりなんだ！')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_MaxieUseFuelToEruptVolcano',
       'ラムダ『ヒャッヒャッヒャ！\\nなにを　いってやがる\\pおれたちゃ　ロケットだん　だぜ？\\nロケットに　きょうみが　あるのは\\lあたりまえ　だろうが！\\pランス『ねんりょうは　うりさばいても\\nいいですし‥‥\\lわれわれ　じしんが　うちゅうへ\\lいくのも　わるくない\\pラムダ『うちゅうに　いる　めずらしい\\nポケモンを　つかまえて　うれば\\lボロもうけ　だぜ！\\pまずは　うちゅう！\\nそして　せかいを　この　てに！\\pダイゴ『‥‥なんて　ことを')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_JustWantToExpandLand', 'ラムダ『ちっ‥‥\\nこんな　ガキに‥‥')
setlab(S2, 'MossdeepCity_SpaceCenter_Text_TabithaDefeat', 'ランス『‥‥ひえきった　はいぼく　ですね')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_MaxieWeFailedIsAquaAlsoMisguided',
       'ラムダ『くそっ‥‥\\nまた　ガキに　じゃま　されるとは\\lおもわなかったぜ‥‥\\pランス『‥‥ひきあげますよ\\nここで　つかまる　わけには\\lいきません')
setlab(S2, 'MossdeepCity_SpaceCenter_2F_Text_MaxieWeWillGiveUp',
       'ラムダ『おぼえてろよ！\\nロケットだんは　なんどでも\\lよみがえるんだからな！')
print('ok')
