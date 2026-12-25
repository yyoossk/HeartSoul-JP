import json
SRC='/home/claude/sf'
SEV=[l.strip() for l in open(SRC+'/data/maps/kj_frlg_maps.txt').read().split('\n')[253:] if l.strip()]
FILES=[f'{SRC}/data/maps/{n}/scripts.inc' for n in SEV]+[SRC+'/data/scripts/kj_sevii_tutors.inc',SRC+'/data/scripts/kj_sevii_trainers.inc',SRC+'/data/scripts/trainer_tower.inc']
