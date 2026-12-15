"""テスト用：てもちを レベル100 の さいきょう チーム（6ひき）にする。ひでんわざも もたせる。
python3 superteam_hns.py in.ss out.ss"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from gba import GBA
R = os.path.abspath(HERE + '/../../..')
SYM = {l.split()[-1]: int(l.split()[0], 16) for l in os.popen('/opt/armgcc/bin/arm-none-eabi-nm %s/pokehns.elf' % R) if len(l.split()) >= 3}
def enum(path, prefix):
    v = 0; d = {}
    for m in re.finditer(r'^\s+(%s\w+)(?:\s*=\s*(\d+))?,' % prefix, open(path).read(), re.M):
        if m.group(2): v = int(m.group(2))
        d[m.group(1)] = v; v += 1
    return d
MV = enum(R + '/include/constants/moves.h', 'MOVE_')
SP = {}
for l in open(R + '/include/constants/species.h'):
    m = re.match(r'#define (SPECIES_\w+)\s+(\d+)', l)
    if m: SP[m.group(1)] = int(m.group(2))
TEAM = [('MEWTWO', ['SHADOW_BALL', 'PSYSTRIKE', 'ICE_BEAM', 'RECOVER']),
        ('RAYQUAZA', ['DRAGON_ASCENT', 'EXTREME_SPEED', 'EARTHQUAKE', 'FLY']),
        ('MEW', ['CUT', 'SURF', 'STRENGTH', 'FLASH']),
        ('LUGIA', ['ROCK_SMASH', 'WATERFALL', 'DIVE', 'AEROBLAST']),
        ('HO_OH', ['ROCK_CLIMB', 'SACRED_FIRE', 'WHIRLPOOL', 'BRAVE_BIRD']),
        ('GROUDON', ['PRECIPICE_BLADES', 'THUNDER_PUNCH', 'FIRE_PUNCH', 'SWORDS_DANCE'])]
g = GBA(R + '/pokehns.gba'); g.load_state(sys.argv[1])
g.w8(SYM['gPlayerPartyCount'], 0)
for i in range(600): g.w8(SYM['gPlayerParty'] + i, 0)
g.run(2)
for k, (sp, mv) in enumerate(TEAM):
    g.call(SYM['ScriptGiveMon'] | 1, SP['SPECIES_' + sp], 100, 0); g.run(2)
    for s, m in enumerate(mv):
        g.call(SYM['SetMonMoveSlot'] | 1, SYM['gPlayerParty'] + 100 * k, MV['MOVE_' + m], s); g.run(2)
g.call(SYM['HealPlayerParty'] | 1); g.run(2)
print('party', g.r8(SYM['gPlayerPartyCount']))
g.save_state(sys.argv[2])
