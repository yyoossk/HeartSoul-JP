# 英語版ソース（.inc）のスクリプトをたどって、出てくる文章ラベルを順に集める
import re,glob
LAB=re.compile(r'^([A-Za-z_]\w*)::?\s*(@.*)?$')
class US:
    def __init__(s,files):
        s.lines=[];s.idx={};s.where={}
        for f in files:
            for l in open(f,encoding='utf-8'):
                l=l.split('@')[0].rstrip() if not l.lstrip().startswith('.string') else l.rstrip()
                m=LAB.match(l.strip()) if not l.startswith((' ','\t')) else None
                if m: s.idx[m.group(1)]=len(s.lines); s.where[m.group(1)]=f
                s.lines.append(l.strip())
    def walk(s,start):
        texts=[];seen=set();q=[start]
        while q:
            lab=q.pop(0)
            if lab not in s.idx: continue
            i=s.idx[lab]+1
            while i<len(s.lines):
                if i in seen: break
                seen.add(i); l=s.lines[i]; i+=1
                if not l or LAB.match(l): continue
                parts=l.split(None,1); m=parts[0]; args=[a.strip() for a in parts[1].split(',')] if len(parts)>1 else []
                if m in('end','return','releaseall_end','gotostd','goto_std','endram','returnram','gotonative'): break
                if m.startswith('.'): 
                    if m in('.string','.braille'): break
                    continue
                if m=='goto': q.insert(0,args[0]); break
                if m=='call': q.append(args[0]); continue
                if m.startswith('trainerbattle'):
                    tx={'trainerbattle_single':(1,3),'trainerbattle_rematch':(1,3),'trainerbattle_no_intro':(1,2),
                        'trainerbattle_double':(1,4),'trainerbattle_rematch_double':(1,4)}.get(m)
                    if tx:
                        for k,x in enumerate(args[tx[0]:tx[1]]): texts.append(('tb%d'%k,x))
                        if m=='trainerbattle_single' and len(args)>3 and args[3] not in('FALSE','NULL'): q.append(args[3])
                        if m=='trainerbattle_double' and len(args)>4 and args[4] not in('FALSE','NULL'): q.append(args[4])
                    continue
                if m in('msgbox','message','messageautoscroll','messageinstant','vmessage','giveitem_msg','braillemessage') or m.startswith('msgbox'):
                    texts.append(('t',args[0])); continue
                if m=='loadword' and args and args[0]=='0': texts.append(('t',args[1])); continue
                if m in('goto_if','call_if') or m.startswith('goto_if_') or m.startswith('call_if_') or m=='case':
                    q.append(args[-1]); continue
                for a in args:  # しらない命令：ラベルの引数を文章／スクリプトに分ける
                    if a in s.idx:
                        j=s.idx[a]+1
                        while j<len(s.lines) and not s.lines[j]: j+=1
                        if j<len(s.lines) and s.lines[j].startswith('.string'): texts.append(('t',a))
                        else: q.append(a)
        return texts
