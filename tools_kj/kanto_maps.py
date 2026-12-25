# FRLG のマップのうち、カントー編（マサラ〜殿堂入り）で使うものを選ぶ
import json, re, sys
# ナナシマも　1しゅうめの　カントーで　いける（v1.2.0〜）。チケットが　ないと　いけない　しま（へそのいわ・たんじょうのしま）と　つうしんの　へやは　いれない
EXCLUDE = re.compile(r'NavelRock|BirthIsland|'
                     r'Colosseum|TradeCenter|RecordCorner|UnionRoom|DesertResort|PokemonTower_DUMMY')
def kanto_maps():
    g = json.load(open('data/maps/map_groups.json'))
    out = []
    for k in g['group_order']:
        if 'Frlg' not in k or k == 'gMapGroup_Link_Frlg': continue
        for m in g[k]:
            if not EXCLUDE.search(m): out.append(m)
    return out
if __name__ == '__main__':
    ms = kanto_maps()
    print(len(ms)); print('\n'.join(ms) if '-v' in sys.argv else '')
