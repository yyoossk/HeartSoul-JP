# story_post2.py : 3ねんごの　カントー　ジムリーダー　さいせん　と　はつでんしょの　はなし（パズルは　テストの　きのうで　とばす）
from story_johto import *
import story_johto as J
import bot as _bot
_bot.Bot.godmode = True  # テストの　きのう：ジムの　れんせんで　まけない（ながれを　みる　ため。ほうこく　する）

START_STATE = None; START_SAV = None
BOOST = 100
TEST_MOVES = J.TEST_MOVES
CAPTURE = 'cap'
ON_BOOT_FLAGS = J.ON_BOOT_FLAGS

def flag_set(b, f):
    # テストの　きのう：しかけ（パズル）を　とばす
    b.set_flag(f); b.log('PUZZLE SKIP', f); return True

def until_unset(b, f, m):
    # m で　はなしを　すすめて　f が　きえるまで
    for i in range(6):
        if not b.flag(f): return True
        b.go_map(m); b.handle_busy()
        for o in b.objects():
            if b.flag(f) == 0: break
        advance(b, 'VAR_KANTO_ROCKET_STORY_STATE', 99, m)
    return not b.flag(f)

def god(b, on):
    # テストの　きのう：ジムの　れんせんで　まけない　ように　みかたの　HP を　もどす（ながれを　みる　ため）
    b.godmode = bool(on); return True

def gym(m, leader, flag, *pre):
    return [('heal', m.replace('_GYM_HNS', '_POKEMON_CENTER_HNS'))] + [('flag_set', f) for f in pre] + [
        ('map', m), ('talk', leader), ('busy',), ('flag', flag)]

STEPS = [('busy',), ('god', 1)]
STEPS += gym('MAP_VERMILION_CITY_GYM_HNS', 'Surge', 'FLAG_DEFEATED_VERMILION_GYM', 'FLAG_FOUND_BOTH_VERMILION_GYM_SWITCHES')  # ゴミばこの　しかけは　とばす
STEPS += gym('MAP_SAFFRON_CITY_GYM_HNS', 'Sabrina', 'FLAG_DEFEATED_SAFFRON_GYM')
STEPS += gym('MAP_CELADON_CITY_GYM_HNS', 'Erika', 'FLAG_DEFEATED_CELADON_GYM')
STEPS += [('map', 'MAP_ROUTE12_HNS')]  # サイクリングロードは　つかわず　12ばんどうろから
STEPS += gym('MAP_FUCHSIA_CITY_GYM_HNS', 'Janine', 'FLAG_DEFEATED_FUCHSIA_GYM')
STEPS += gym('MAP_PEWTER_CITY_GYM_HNS', 'Brock', 'FLAG_DEFEATED_PEWTER_GYM')
STEPS += [
    ('report',),
    # はつでんしょ　→　ハナダジムの　ロケットだん　→　24ばんどうろ　→　ハナダジム　→　はつでんしょ
    ('advance', 'VAR_KANTO_ROCKET_STORY_STATE', 5, 'MAP_ROUTE10_POWER_PLANT_ENTRANCE_HNS', 'MAP_ROUTE10_POWER_PLANT_BACK_ROOM_HNS',
     'MAP_CERULEAN_CITY_GYM_HNS', 'MAP_ROUTE24_HNS', 'MAP_CERULEAN_CITY_HNS'),
    ('map', 'MAP_CERULEAN_CITY_GYM_HNS'),        # ひかった　ところ（プールの　なかほど）を　しらべる
    ('at', 5, 13),
    ('busy',),
    ('advance', 'VAR_KANTO_ROCKET_STORY_STATE', 7, 'MAP_ROUTE10_POWER_PLANT_ENTRANCE_HNS', 'MAP_ROUTE10_POWER_PLANT_BACK_ROOM_HNS',
     'MAP_CERULEAN_CITY_GYM_HNS', 'MAP_ROUTE24_HNS', 'MAP_CERULEAN_CITY_HNS'),
    ('busy',),
    ('advance', 'VAR_CERULEAN_CITY_STATE', 3, 'MAP_ROUTE25_HNS', 'MAP_CERULEAN_CITY_HNS', 'MAP_ROUTE24_HNS', 'MAP_CERULEAN_CITY_GYM_HNS'),  # みさきの　カスミを　つれもどす
]
STEPS += gym('MAP_CERULEAN_CITY_GYM_HNS', 'Misty', 'FLAG_DEFEATED_CERULEAN_GYM')
STEPS += [
    ('report',),
    ('heal', 'MAP_CINNABAR_ISLAND_POKEMON_CENTER_HNS'),
    ('map', 'MAP_SEAFOAM_ISLANDS_GYM_HNS'),         # ふたごじまの　カツラ
    ('talk', 'Blaine'),
    ('busy',),
    ('flag', 'FLAG_DEFEATED_CINNABAR_ISLAND_GYM'),
    ('map', 'MAP_CINNABAR_ISLAND_HNS'),             # グレンの　グリーン（バッジ15こ）
    ('talk', 'CinnabarIsland_EventScript_Blue'),
    ('busy',),
    ('flag', 'FLAG_HIDE_CINNABAR_BLUE'),
]
STEPS += gym('MAP_VIRIDIAN_CITY_GYM_HNS', 'Blue', 'FLAG_DEFEATED_VIRIDIAN_GYM')
STEPS += [('report',)]
