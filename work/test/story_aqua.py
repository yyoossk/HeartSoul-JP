# story_aqua.py : アクア号で　クチバに　ついても　カントーの　バッジが　のこるか
from story_post import *
import story_post as P
SHIP = ('MAP_OLIVINE_CITY_PORT_INSIDE_HNS', 'MAP_SSAQUA_1F_HNS', 'MAP_SSAQUA_ROOM_NW_HNS', 'MAP_SSAQUA_CAPTAINS_ROOM_HNS', 'MAP_SSAQUA_ROOM_SSE_HNS')
STEPS = P.STEPS[:6] + [
    ('advance', 'VAR_SSAQUA_STATE', 2) + SHIP,
    ('talk_obj', 'MAP_SSAQUA_ROOM_NW_HNS', 1),   # ねぼすけの　ふなのり　スタンリー
    ('busy',),
    ('advance', 'VAR_SSAQUA_STATE', 7) + SHIP,
    ('busy',),
    ('map', 'MAP_VERMILION_CITY_HNS'),
    ('flag', 'FLAG_BADGE09_GET'), ('flag', 'FLAG_BADGE16_GET'),
]
