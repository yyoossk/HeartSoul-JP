# 日本版 ROM のスクリプトをたどって、出てくる文章を順に集める（バニラの命令表）
import struct,scr
FIX={'SCR_OP_SETVAR':5,'SCR_OP_COPYVAR':5,'SCR_OP_SPECIAL':3,'SCR_OP_SPECIALVAR':5,'SCR_OP_WAITSTATE':1,
 'SCR_OP_APPLYMOVEMENT':7,'SCR_OP_APPLYMOVEMENTAT':9,'SCR_OP_WAITMOVEMENT':3,'SCR_OP_WAITMOVEMENTAT':5,
 'SCR_OP_REMOVEOBJECT':3,'SCR_OP_REMOVEOBJECTAT':5,'SCR_OP_ADDOBJECT':3,'SCR_OP_ADDOBJECTAT':5}
# trainerbattle の種類ごとの (文章ポインタ数, スクリプトポインタの位置)
TB={0:(2,None),1:(2,2),2:(2,2),3:(1,None),4:(3,None),5:(2,None),6:(3,3),7:(3,None),8:(3,3),9:(2,None),10:(2,None),11:(2,None),12:(2,None)}
class JP:
    def __init__(s,rom,repo):
        s.d=open(rom,'rb').read()
        if repo.endswith('pf'):
            base=[(o,FIX.get(o,n)) for o,n in scr.cmdtable(repo[:-2]+'pe')]
            over={199:('FR_TEXTCOLOR',2),200:('FR_LOADHELP',5),201:('FR_UNLOADHELP',1),202:('FR_SIGNMSG',1),203:('FR_NORMALMSG',1),
                  204:('FR_COMPARESTAT',6),205:('X',3),206:('X',3),208:('FR_SETWORLDMAPFLAG',3),211:('FR_BRAILLEW',5),212:('FR_ITEMPLURAL',6),213:('SCR_OP_NOP',1)}
            s.t=[over.get(i,x) for i,x in enumerate(base[:214])]
        else:
            s.t=[(o,FIX.get(o,n)) for o,n in scr.cmdtable(repo)]
        s.op={o:i for i,(o,n) in enumerate(s.t)}
    def u32(s,a): return struct.unpack_from('<I',s.d,a-0x08000000)[0]
    def ok(s,a): return 0x08000000<=a<0x08000000+len(s.d)
    def walk(s,start):
        d=s.d;texts=[];seen=set();q=[start]
        while q:
            a=q.pop(0)
            while s.ok(a) and a not in seen:
                seen.add(a);o=a-0x08000000;c=d[o]
                if c>=len(s.t): break
                name,n=s.t[c]
                if name=='SCR_OP_TRAINERBATTLE':
                    ty=d[o+1];nt,sp=TB.get(ty,(2,None))
                    p=[struct.unpack_from('<I',d,o+6+4*k)[0] for k in range(nt+(1 if sp is not None else 0))]
                    texts+=[('tb%d'%k,x) for k,x in enumerate(p[:nt])]
                    if sp is not None: q.append(p[sp])
                    a+=6+4*len(p); continue
                if n is None: break
                if name in('SCR_OP_END','SCR_OP_RETURN','SCR_OP_GOTO_STD','SCR_OP_RETURNRAM','SCR_OP_ENDRAM','SCR_OP_GOTOPOSTBATTLESCRIPT','SCR_OP_GOTOBEATENSCRIPT','SCR_OP_GOTONATIVE'): break
                if name=='SCR_OP_GOTO': q.insert(0,s.u32(a+1)); break
                if name=='SCR_OP_CALL': q.append(s.u32(a+1))
                if name in('SCR_OP_GOTO_IF','SCR_OP_CALL_IF'): q.append(s.u32(a+2))
                if name=='SCR_OP_LOAD_WORD' and d[o+1]==0: texts.append(('t',s.u32(a+2)))
                if name in('SCR_OP_MESSAGE','SCR_OP_VMESSAGE','SCR_OP_MESSAGEAUTOSCROLL','SCR_OP_MESSAGEINSTANT','SCR_OP_BRAILLEMESSAGE'): texts.append(('t',s.u32(a+1)))
                a+=n
        return texts
