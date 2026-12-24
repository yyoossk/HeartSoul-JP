import story_kanto as K
AVOID = getattr(K, 'AVOID', None)
def oak_go(b):
    b.go_map('MAP_PALLET_TOWN')
    for i in range(60):
        if b.mapkey() == b.mapid['MAP_PALLET_TOWN_PROFESSOR_OAKS_LAB']: break
        if b.busy(): b.handle_busy(); continue
        x, y = b.player()[:2]
        if y > 2: b.goto([(12, 2)]) or b.step('U')
        else: b.step('U')
    b.handle_busy()
    return True
STEPS = [('oak_go',)] + K.STEPS[1:4]
