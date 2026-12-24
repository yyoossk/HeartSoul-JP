# story_post.py : ジョウトの　でんどういり　→　3ねんごの　カントー　→　シロガネやま
from story_johto import *  # advance・talk_obj・retry_advance・skip_boulders　など
import story_johto as J

ROM = '/tmp/play/rom.gba'
START_STATE = '/tmp/johto_clear.ss'; START_SAV = '/tmp/johto_clear.sav'
BOOST = 100
TEST_MOVES = J.TEST_MOVES
CAPTURE = 'cap'
ON_BOOT_FLAGS = J.ON_BOOT_FLAGS

STEPS = [
    ('busy',),
    ('advance', 'VAR_NEWBARKTOWN_LABSTATE', 10, 'MAP_NEW_BARK_TOWN_HNS'),   # ウツギから　でんわ
    ('map', 'MAP_NEW_BARK_TOWN_LAB_HNS'),            # ふねの　チケット
    ('talk', 'Elm'),
    ('busy',),
    ('map', 'MAP_OLIVINE_CITY_PORT_INSIDE_HNS'),     # アサギの　みなと：アクアごう
    ('advance', 'VAR_SSAQUA_STATE', 7, 'MAP_OLIVINE_CITY_PORT_INSIDE_HNS', 'MAP_SSAQUA_1F_HNS', 'MAP_SSAQUA_ROOM_NW_HNS',
     'MAP_SSAQUA_CAPTAINS_ROOM_HNS', 'MAP_SSAQUA_ROOM_SSE_HNS'),
    ('busy',),
    ('map', 'MAP_VERMILION_CITY_HNS'),
    ('heal', 'MAP_VERMILION_CITY_POKEMON_CENTER_HNS'),
    ('report',),
    ('map', 'MAP_VERMILION_CITY_HNS'),               # カビゴン：ポケモンのふえで　おこす
    ('fight', 1),                                    # にげずに　たたかう
    ('at', 60, 13),                                  # カビゴンの　ひだりがわ（みえない　あたり）
    ('busy',),
    ('fight', 0),
    ('flag', 'FLAG_HIDE_VERMILION_SNORLAX'),
    ('map', 'MAP_PALLET_TOWN_LAB_HNS'),              # オーキド：シロガネやまへ　いける　ように
    ('talk', 'Oak'),
    ('busy',),
    ('flag', 'FLAG_INDIGOJUNCTION_HIDE_SILVER_GUARD'),
    ('map', 'MAP_ROUTE28_HNS'),
    ('map', 'MAP_MT_SILVER_POKEMON_CENTER_HNS'),
    ('heal', 'MAP_MT_SILVER_POKEMON_CENTER_HNS'),
    ('report',),
    ('map', 'MAP_MT_SILVER_SUMMIT_DAY_HNS'),
    ('talk', 'MtSilver_SummitDay_EventScript_Red'),
    ('busy',),
    ('flag', 'FLAG_DEFEATED_RED'),
]
