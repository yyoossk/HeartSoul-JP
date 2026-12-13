import re,struct
def cmdtable(repo):
    tab=open(repo+'/data/script_cmd_table.inc').read()
    ops=re.findall(r'script_cmd_table_entry\s+(SCR_OP_\w+)',tab)
    ev=open(repo+'/asm/macros/event.inc').read()
    size={}
    for m in re.finditer(r'\.macro\s+(\w+)[^\n]*\n(.*?)\.endm',ev,re.S):
        body=m.group(2).strip().split('\n')
        first=body[0].strip() if body else ''
        mm=re.match(r'\.byte\s+(SCR_OP_\w+)',first)
        if not mm: continue
        op=mm.group(1)
        if op in size: continue
        n=1;var=False
        for l in body[1:]:
            l=l.split('@')[0].strip()
            if l.startswith('.if') or l.startswith('.else') or l.startswith('.rept'): var=True
            if re.match(r'\.byte\b',l): n+=len(l[5:].split(','))
            elif re.match(r'\.2byte\b',l): n+=2*len(l[6:].split(','))
            elif re.match(r'\.4byte\b',l): n+=4*len(l[6:].split(','))
        size[op]=None if var else n
    return [(o,size.get(o)) for o in ops]
