# ナナシマの　イベントを　ぜんぶ　よんで　とまる・おちる　を　さがす
import sys,os,json,re,struct
sys.path.insert(0,'/tmp/sev'); from lib import *
part,np_,state=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
OUT=f'/tmp/sev/ev_{state}'; os.makedirs(OUT,exist_ok=True)
LID={m.group(1):int(m.group(2)) for m in re.finditer(r'#define (LOCALID_\w+)\s+(\d+)',open(SRC+'/include/constants/map_event_ids.h').read())}
sev=[l.strip() for l in open(SRC+'/data/maps/kj_frlg_maps.txt').read().split('\n')[253:] if l.strip()]
jobs=[]
for n in sev:
    j=json.load(open(f'{SRC}/data/maps/{n}/map.json'))
    w=(j.get('warp_events') or [{'x':5,'y':5}])[0]
    for i,o in enumerate(j.get('object_events') or []):
        if o.get('script','0x0')!='0x0': jobs.append((j['id'],w['x'],w['y'],o['script'],LID.get(o.get('local_id'),i+1),o['x'],o['y']))
    for c in j.get('coord_events') or []:
        if c.get('script','0x0')!='0x0': jobs.append((j['id'],c['x'],c['y'],c['script'],0,c['x'],c['y']))
    for b in j.get('bg_events') or []:
        if b.get('script') and b.get('script')!='0x0': jobs.append((j['id'],w['x'],w['y'],b['script'],0,b['x'],b['y']))
seen=set(); J=[]
for x in jobs:
    if (x[0],x[3]) in seen: continue
    seen.add((x[0],x[3])); J.append(x)
ONLY=os.environ.get('ONLY')
if ONLY: J=[x for x in J if x[3] in set(open(ONLY).read().split())]
J=J[part::np_]
ST=f'/tmp/sev/ev_{state}.ss'
STATUS=sy['sGlobalScriptContextStatus']
def busy(t): return t.g.r8(STATUS)!=2 or not t.ow()
log=open(f'{OUT}/log{part}.txt','w')
t=T(ST); g=t.g
for k,(mid,x,y,lab,lid,ox,oy) in enumerate(J):
    if lab not in sy: log.write(f'NOSYM {mid} {lab}\n'); continue
    g.load_state(ST)
    t.script(t.warp(mid,255,x,y)); g.run(420)
    if t.loc()!=mid: log.write(f'NOWARP {mid} {lab} {t.loc()}\n'); continue
    g.w16(sy['gSpecialVar_LastTalked'],lid)
    g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy[lab])
    res='TIMEOUT'; f=0; idle=0
    for f in range(0,9000,20):
        if busy(t):
            if t.cb()==sy['BattleMainCB2']:
                k=['B','LEFT','UP','A','A','A'][(f//20)%6]
            else:
                k='B' if (f//20)%3==2 else 'A'
            g.hold(k); g.run(4); g.hold('none'); g.run(16)
        else:
            g.run(20)
        pc=int(g.cmd('reg',15),16)
        if not (pc<0x4000 or 0x02000000<=pc<0x04000000 or 0x08000000<=pc<0x0A000000):
            res='CRASH %08X'%pc; break
        if not busy(t):
            idle+=1
            if idle>=4: res='OK'; break
        else: idle=0
    if res!='OK': g.shot(f'{OUT}/{lab}.png')
    log.write(f'{res} {f} {mid} {lab} -> {t.loc()}\n'); log.flush()
log.write('END\n'); log.close()
