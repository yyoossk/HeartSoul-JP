# shot.py STORY START END BOOTSAV OUTDIR [LV HP] : ブログ用の　しゃしんを　とる（てじゅんを　すすめながら）
import sys, importlib, shutil, os
sys.path.insert(0, '/home/claude/kjtest')
from bot import Bot
story = importlib.import_module(sys.argv[1])
start, end, boot, D = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
lv = int(sys.argv[6]) if len(sys.argv) > 6 else 0; hpv = int(sys.argv[7]) if len(sys.argv) > 7 else 0
os.makedirs(D, exist_ok=True)
if boot.endswith('.ss'):
    open(f'{D}/cur.sav', 'wb').write(b'\xff' * 131072); st = boot
else:
    shutil.copy(boot, f'{D}/cur.sav'); st = '-'
b = Bot(os.environ['ROMGBA'], f'{D}/cur.sav', st, outdir=D)
n = [0]
orig = Bot.press
def press(self, k, nn=4, after=4):
    orig(self, k, nn, after)
    n[0] += 1
    if n[0] % int(os.environ.get('EVERY', '2')) == 0: self.shot(f's{n[0]:05d}')
Bot.press = press
b.wait(2)
for i in range(400 if st == '-' else 0):
    if b.in_overworld() and not b.busy() and i > 40: break
    orig(b, 'A', 2, 20)
b.wait(60)
def low():
    pass
if lv: b.boost(lv, hpv, hpv)
b.godmode = True
try: b.set_var('VAR_REPEL_STEP_COUNT', 250)
except Exception as e: print('repel', e)
for v, val in getattr(story, 'ON_BOOT_VARS', []): b.set_var(v, val)
for f in getattr(story, 'ON_BOOT_FLAGS', []): b.set_flag(f)
if getattr(story, 'AVOID', None): type(b).AVOID = tuple(story.AVOID)
b.shot('s00000')
for i, s in enumerate(story.STEPS):
    if i < start or i >= end: continue
    b.log('== STEP', i, s)
    op, *a = s
    if op == 'map': ok = b.go_map(*a)
    elif op == 'talk': ok = b.talk(*a)
    elif op == 'xy': ok = b.goto([tuple(a)])
    elif op == 'at': ok = b.talk_at(*a)
    elif op == 'step': ok = all(b.step(d) for d in a[0]); b.handle_busy()
    elif op == 'tile': ok = b.go_tile(b.mapid[a[0]], a[1], a[2])
    elif op == 'heal': ok = b.heal(*a)
    elif op == 'flag': ok = bool(b.flag(a[0]))
    elif op == 'busy': b.handle_busy(); ok = True
    elif op == 'report': ok = True
    elif op == 'avoid': type(b).AVOID = tuple(a); ok = True
    elif op in ('fight', 'unblock', 'clear', 'surf'): ok = True
    elif op == 'grind': ok = True
    else: ok = getattr(story, op)(b, *a)
    low()
    b.shot(f'step{i:03d}')
    b.log('  ->', ok)
b.save(f'{D}/end.ss'); shutil.copy(f'{D}/cur.sav', f'{D}/end.sav')
os._exit(0)
