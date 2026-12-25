# カントー＆ジョウト：カントーの　やせいは　だい1せだい　だけ（だい2せだい　は　ジョウト　だけ）
#   カントーの　あたりの　ひょうに　いる　だい2せだい　いこうの　ポケモンを　だい1せだいに　おきかえる。
#   おきかえ　さきは　ひる　と　よる　で　かえる（ひるの　ひょう＝ひる、よるの　ひょう＝よる）。
#   じかんで　わかれて　いない　ひょうは、ひる　と　よるで　ちがう　ときだけ　よるの　ひょう（_Night）を　つくる。
#   なんど　うごかしても　おなじ　けっか（もう　おきかえた　ひょうは　かわらない）。
import json, re, glob, copy

JSON = 'src/data/wild_encounters.json'

# だい2せだい　いこう　→　（ひる、よる）の　だい1せだい
REPL = {
    'SENTRET': ('RATTATA', 'RATTATA'), 'FURRET': ('RATICATE', 'RATICATE'),
    'HOOTHOOT': ('PIDGEY', 'ODDISH'), 'NOCTOWL': ('PIDGEOTTO', 'GOLBAT'),
    'LEDYBA': ('CATERPIE', 'VENONAT'), 'LEDIAN': ('BUTTERFREE', 'VENOMOTH'),
    'SPINARAK': ('WEEDLE', 'VENONAT'), 'ARIADOS': ('BEEDRILL', 'VENOMOTH'),
    'PINECO': ('METAPOD', 'KAKUNA'), 'FORRETRESS': ('PINSIR', 'VENOMOTH'),
    'CHINCHOU': ('TENTACOOL', 'SHELLDER'), 'LANTURN': ('TENTACRUEL', 'CLOYSTER'),
    'HOPPIP': ('BELLSPROUT', 'ODDISH'), 'SKIPLOOM': ('WEEPINBELL', 'GLOOM'), 'SUNKERN': ('BELLSPROUT', 'ODDISH'),
    'WOOPER': ('PSYDUCK', 'POLIWAG'), 'QUAGSIRE': ('GOLDUCK', 'POLIWHIRL'),
    'SNUBBULL': ('JIGGLYPUFF', 'CLEFAIRY'), 'GRANBULL': ('WIGGLYTUFF', 'CLEFABLE'),
    'SMOOCHUM': ('JYNX', 'JYNX'), 'WOBBUFFET': ('MR_MIME', 'DROWZEE'),
    'DONPHAN': ('RHYHORN', 'SANDSLASH'), 'HOUNDOUR': ('GROWLITHE', 'MEOWTH'),
    'MURKROW': ('SPEAROW', 'ZUBAT'), 'MISDREAVUS': ('GASTLY', 'HAUNTER'),
    'SLUGMA': ('PONYTA', 'VULPIX'), 'MAGCARGO': ('RAPIDASH', 'NINETALES'), 'MAGBY': ('MAGMAR', 'MAGMAR'),
    'SHUCKLE': ('GEODUDE', 'GEODUDE'), 'PILOSWINE': ('DEWGONG', 'DEWGONG'), 'STEELIX': ('ONIX', 'ONIX'),
    'CROBAT': ('GOLBAT', 'GOLBAT'), 'AMBIPOM': ('PRIMEAPE', 'PRIMEAPE'), 'HERACROSS': ('PINSIR', 'PINSIR'),
    'DELIBIRD': ('SEEL', 'JYNX'), 'SLOWKING': ('SLOWBRO', 'SLOWBRO'),
    'MAGNEZONE': ('MAGNETON', 'MAGNETON'), 'ANNIHILAPE': ('PRIMEAPE', 'PRIMEAPE'),
    # ナナシマ（v1.2.0〜）
    'AIPOM': ('MANKEY', 'MEOWTH'), 'DUNSPARCE': ('DIGLETT', 'DIGLETT'), 'LARVITAR': ('ONIX', 'ONIX'),
    'MANTINE': ('TENTACRUEL', 'TENTACRUEL'), 'MAREEP': ('PIKACHU', 'VOLTORB'), 'MARILL': ('PSYDUCK', 'POLIWAG'),
    'NATU': ('SPEAROW', 'DROWZEE'), 'PHANPY': ('RHYHORN', 'SANDSHREW'), 'QWILFISH': ('TENTACOOL', 'TENTACOOL'),
    'REMORAID': ('HORSEA', 'HORSEA'), 'SKARMORY': ('FEAROW', 'FEAROW'), 'SMEARGLE': ('DITTO', 'DITTO'),
    'SNEASEL': ('SEEL', 'JYNX'), 'STANTLER': ('TAUROS', 'PONYTA'), 'SWINUB': ('SEEL', 'SEEL'),
    'TEDDIURSA': ('SANDSHREW', 'MEOWTH'), 'YANMA': ('SCYTHER', 'VENONAT'),
    'UNOWN': ('UNOWN', 'UNOWN'),   # アスカナいせきは　アンノーンの　いせき　なので　そのまま
    # ホウエン
    'LUVDISC': ('GOLDEEN', 'STARYU'), 'CORPHISH': ('KRABBY', 'KRABBY'), 'BARBOACH': ('GOLDEEN', 'POLIWAG'),
    'WHISCASH': ('SEAKING', 'POLIWHIRL'), 'CARVANHA': ('GOLDEEN', 'TENTACOOL'), 'CLAMPERL': ('SHELLDER', 'SHELLDER'),
    'WAILMER': ('TENTACOOL', 'SEEL'), 'RELICANTH': ('SEADRA', 'SEADRA'), 'FEEBAS': ('MAGIKARP', 'MAGIKARP'),
    'LOTAD': ('PSYDUCK', 'POLIWAG'), 'LOMBRE': ('GOLDUCK', 'POLIWHIRL'), 'SURSKIT': ('PSYDUCK', 'PSYDUCK'),
    'SPHEAL': ('SEEL', 'SEEL'), 'WINGULL': ('TENTACOOL', 'TENTACOOL'),
    'SEEDOT': ('EXEGGCUTE', 'EXEGGCUTE'), 'SHROOMISH': ('PARAS', 'PARAS'), 'ABSOL': ('PRIMEAPE', 'PERSIAN'),
    'TORKOAL': ('PONYTA', 'VULPIX'), 'NUMEL': ('PONYTA', 'VULPIX'), 'CAMERUPT': ('RAPIDASH', 'NINETALES'),
    'TROPIUS': ('DODRIO', 'EXEGGUTOR'), 'CHIMECHO': ('DROWZEE', 'DROWZEE'), 'TRAPINCH': ('SANDSHREW', 'DIGLETT'),
    'VIBRAVA': ('SANDSLASH', 'DUGTRIO'), 'NOSEPASS': ('GEODUDE', 'GEODUDE'), 'SPINDA': ('JIGGLYPUFF', 'JIGGLYPUFF'),
    'PLUSLE': ('PIKACHU', 'VOLTORB'), 'MINUN': ('PIKACHU', 'VOLTORB'), 'ELECTRIKE': ('PIKACHU', 'VOLTORB'),
    'RALTS': ('ABRA', 'ABRA'), 'ARON': ('GEODUDE', 'ONIX'), 'SABLEYE': ('GASTLY', 'GASTLY'),
    'MAWILE': ('SANDSHREW', 'CLEFAIRY'), 'SLAKOTH': ('MANKEY', 'MEOWTH'), 'GULPIN': ('GRIMER', 'GRIMER'),
    'KECLEON': ('DITTO', 'DITTO'), 'SWABLU': ('PIDGEY', 'ODDISH'), 'POOCHYENA': ('RATTATA', 'MEOWTH'),
    'ZIGZAGOON': ('RATTATA', 'RATTATA'), 'TAILLOW': ('SPEAROW', 'SPEAROW'), 'MAKUHITA': ('MACHOP', 'MACHOP'),
    'BELDUM': ('MAGNEMITE', 'MAGNEMITE'), 'WHISMUR': ('JIGGLYPUFF', 'JIGGLYPUFF'),
    'MEDITITE': ('MANKEY', 'DROWZEE'), 'MEDICHAM': ('PRIMEAPE', 'HYPNO'), 'ZANGOOSE': ('RATICATE', 'PERSIAN'),
    'SEVIPER': ('ARBOK', 'ARBOK'), 'DUSKULL': ('GASTLY', 'GASTLY'), 'SHUPPET': ('GASTLY', 'GASTLY'),
    'VOLBEAT': ('CATERPIE', 'VENONAT'), 'ILLUMISE': ('WEEDLE', 'VENONAT'), 'ROSELIA': ('BELLSPROUT', 'ODDISH'),
    'SPOINK': ('ABRA', 'DROWZEE'), 'SKITTY': ('JIGGLYPUFF', 'MEOWTH'), 'NINCADA': ('PARAS', 'PARAS'),
    'SOLROCK': ('GRAVELER', 'GRAVELER'), 'LUNATONE': ('GRAVELER', 'CLEFAIRY'), 'WURMPLE': ('CATERPIE', 'WEEDLE'),
    'SNORUNT': ('SEEL', 'SEEL'), 'CACNEA': ('SANDSHREW', 'ODDISH'), 'BAGON': ('RHYHORN', 'RHYHORN'),
    'CASTFORM': ('DITTO', 'DITTO'), 'BALTOY': ('SANDSHREW', 'DIGLETT'),
}

KANTO_SEC = {'PALLET_TOWN', 'VIRIDIAN_CITY', 'PEWTER_CITY', 'CERULEAN_CITY', 'VERMILION_CITY', 'LAVENDER_TOWN',
             'CELADON_CITY', 'SAFFRON_CITY', 'FUCHSIA_CITY', 'CINNABAR_ISLAND', 'MT_MOON', 'ROCK_TUNNEL',
             'DIGLETTS_CAVE', 'CERULEAN_CAVE', 'SEAFOAM_ISLANDS', 'VICTORY_ROAD_HNS', 'VIRIDIAN_FOREST',
             'POWER_PLANT', 'POKEMON_TOWER', 'POKEMON_MANSION', 'KANTO_SAFARI_ZONE', 'KANTO_VICTORY_ROAD',
             'S_S_ANNE', 'ROUTE_28'} | {f'ROUTE_{i}' for i in range(1, 26)}  # シロガネやまは　ジョウト

def species_dex():
    src = open('include/constants/species.h').read()
    num = {m.group(1): int(m.group(2)) for m in re.finditer(r'#define (SPECIES_\w+)\s+(\d+)\b', src)}
    def dex(s):
        while s not in num or num[s] > 1025:  # すがた（フォルム）は　もとの　ポケモンで
            if '_' not in s[8:]: return None
            s = s.rsplit('_', 1)[0]
        return num[s]
    return dex

def kanto_map_ids():
    sec, byname = {}, {}
    for f in glob.glob('data/maps/*/map.json'):
        m = json.load(open(f)); sec[m['id']] = m.get('region_map_section') or ''; byname[f.split('/')[-2]] = m['id']
    frlg = {byname[n] for n in open('data/maps/kj_frlg_maps.txt').read().split() if n in byname}
    hns = {i for i, s in sec.items() if i.endswith('_HNS') and s[7:] in KANTO_SEC}
    return frlg | hns

def main():
    dex = species_dex()
    for k, v in REPL.items():
        assert k == 'UNOWN' or all((dex('SPECIES_' + x) or 999) <= 151 for x in v), k
    kanto = kanto_map_ids()
    text = open(JSON).read()
    data = json.loads(text)
    enc = data['wild_encounter_groups'][0]['encounters']
    labels = {e['base_label'] for e in enc}
    out, changed, missing = [], 0, set()
    for e in enc:
        out.append(e)
        if e['map'] not in kanto: continue
        lab = e['base_label']
        timed = any(lab.endswith('_' + t) for t in ('Morning', 'Day', 'Evening', 'Night'))
        night = lab.endswith('_Night') or lab.endswith('_Evening')
        nightcopy = copy.deepcopy(e); need_night = False
        for t, tbl in e.items():
            if not isinstance(tbl, dict) or 'mons' not in tbl: continue
            for i, m in enumerate(tbl['mons']):
                sp = m['species']
                if sp == 'SPECIES_NONE' or (dex(sp) or 999) <= 151: continue
                base = sp[8:]
                while base not in REPL and '_' in base: base = base.rsplit('_', 1)[0]
                if base not in REPL: missing.add(sp); continue
                d, n = REPL[base]
                m['species'] = 'SPECIES_' + (n if night else d); changed += 1
                if not timed:
                    nightcopy[t]['mons'][i]['species'] = 'SPECIES_' + n
                    need_night |= d != n
        if not timed and need_night and lab + '_Night' not in labels:
            nightcopy['base_label'] = lab + '_Night'; out.append(nightcopy); labels.add(nightcopy['base_label'])
    assert not missing, sorted(missing)
    data['wild_encounter_groups'][0]['encounters'] = out
    new = json.dumps(data, indent=2, ensure_ascii=False) + '\n'
    if new != text:
        open(JSON, 'w').write(new)
    print('kanto_wild:', changed, 'slots')

if __name__ == '__main__':
    main()
