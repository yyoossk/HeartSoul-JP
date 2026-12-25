import re,struct
CM='/home/claude/heartsoul-jp/charmap.txt'
def load(jp):
    enc={}
    for l in open(CM,encoding='utf-8'):
        l=l.split('@')[0] if not l.startswith("'@") else l
        m=re.match(r"\s*(?:'(\\?.)'|(\w+))\s*=\s*([0-9A-F ]+)",l)
        if m:enc[m.group(1) if m.group(1) is not None else '{'+m.group(2)+'}']=bytes.fromhex(m.group(3))
    return enc
ENC=load(1)
ENG={0:' ',0xAB:'!',0xAC:'?',0xAD:'.',0xAE:'-',0xAF:'·',0xB0:'…',0xB1:'“',0xB2:'”',0xB3:'‘',0xB4:"'",0xB5:'♂',0xB6:'♀',0xB7:'¥',0xB8:',',0xB9:'×',0xBA:'/',0xF0:':',0x1B:'é',0x2D:'&',0x2E:'+',0x35:'=',0x5B:'%',0x5C:'(',0x5D:')',0x36:';',0x34:'{LV}',0x53:'{PK}',0x54:'{MN}',0x55:'{PO}',0x56:'{KE}',0x85:'<',0x86:'>',0xEF:'▶',0x79:'{UP}',0x7A:'{DN}',0x7B:'{LT}',0x7C:'{RT}',0x7D:'{NB}',0x51:'¿',0x52:'¡',0xFE:'\\n',0xFA:'\\l',0xFB:'\\p',0x2C:'{E}',0x06:'É',0x5A:'Í',0x6F:'í',0x68:'â',0xF1:'Ä',0xF2:'Ö',0xF3:'Ü',0xF4:'ä',0xF5:'ö',0xF6:'ü',0x84:'{SUPER_E}',0xA0:'{SUPER_RE}'}
for k in range(26):ENG[0xBB+k]=chr(65+k);ENG[0xD5+k]=chr(97+k)
for k in range(10):ENG[0xA1+k]=str(k)
# control code arg lengths
FC={0:0,1:1,2:1,3:1,4:3,5:1,6:1,7:0,8:1,9:0,0xA:0,0xB:2,0xC:1,0xD:1,0xE:1,0xF:0,0x10:2,0x11:1,0x12:1,0x13:1,0x14:1,0x15:0,0x16:0,0x17:0,0x18:0,0x19:1,0x1A:1,0x1B:1}
def dec(d,p,mx=4000):
    """returns (text,len incl FF) or None"""
    o=[];s=p;e=min(len(d),p+mx)
    while p<e:
        c=d[p]
        if c==0xFF:return ''.join(o),p+1-s
        if c==0xFC:
            k=d[p+1]
            n=FC.get(k)
            if n is None:return None
            o.append('{FC'+d[p+1:p+2+n].hex()+'}');p+=2+n;continue
        if c==0xFD:o.append('{FD%02x}'%d[p+1]);p+=2;continue
        if c in(0xF9,0xF8,0xF7):o.append('{%02X%02x}'%(c,d[p+1]));p+=2;continue
        x=ENG.get(c)
        if x is None:return None
        o.append(x);p+=1
    return None
JD={}
for k,v in ENC.items():
    if len(v)==1 and len(k)==1:JD.setdefault(v[0],k)
for k,v in ENC.items():
    if len(v)==1 and len(k)==1 and ('ぁ'<=k<='ん' or 'ァ'<=k<='ヴ'):JD[v[0]]=k
JD.update({0xFE:'\\n',0xFA:'\\l',0xFB:'\\p',0:'　',0xAD:'。',0xAE:'ー',0xB0:'‥',0xAB:'！',0xAC:'？'})
def jdec(d,p,mx=4000):
    o=[];s=p
    while p<min(len(d),s+mx):
        c=d[p]
        if c==0xFF:return ''.join(o),p+1-s
        if c==0xFC:
            n=FC.get(d[p+1],0);o.append('{FC'+d[p+1:p+2+n].hex()+'}');p+=2+n;continue
        if c in(0xFD,0xF9,0xF8,0xF7):o.append('{%02X%02x}'%(c,d[p+1]));p+=2;continue
        o.append(JD.get(c,'{x%02x}'%c));p+=1
    return None
