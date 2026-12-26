"""画面を自動で隅々まで操作して調べる（フィールド以外）
使い方: python3 tools/ui.py 出力の名前 始まりの状態.ss 秒数 [1画面の種類ごとの上限]
日本語版と元の英語版を同じ操作で動かし、新しい画面が出るたびに写真を2枚1組で残す。動きがちがう所・止まった所は !! で出す"""
import sys,os,time,hashlib,struct,random,json
sys.path.insert(0,'/home/claude/w/tools');sys.path.insert(0,'/home/claude/heartsoul-jp/tools_hns/harness')
from gba import GBA
from PIL import Image
KEYS=['A','DOWN','RIGHT','UP','LEFT','B','R','L','SELECT','START']
CB=0x30036a4;FIELD=0x81db0d1
class U:
    def __init__(u,tag,st,secs,cap=60,keys=KEYS,stm=None,ban=(),field=False):
        u.field=field
        u.d='/tmp/ui_'+tag;os.makedirs(u.d,exist_ok=True)
        for f in os.listdir(u.d):os.remove(u.d+'/'+f)
        import shutil;shutil.copy('/home/claude/w/out/jp.gba',u.d+'/r.gba')
        u.tag=tag;u.J=GBA(u.d+'/r.gba',exe='/home/claude/w/tools/gbah');u.M=GBA('/home/claude/w/out/m9.gba',exe='/home/claude/w/tools/gbah')
        u.t0=time.time();u.secs=secs;u.cap=cap;u.seen={};u.n=0;u.keys=keys;u.cnt={};u.Q=[];u.log=open('/tmp/ui_%s.txt'%tag,'w');u.bad=0;u.ban=set(ban)
        for g,s in((u.J,st),(u.M,stm or st)):g.load_state(s);g.run(30)
        u.root=(u.J.r32(CB),)
        u.add([],None)
    def say(u,*a):
        s=' '.join(map(str,a));u.log.write(s+'\n');u.log.flush()
    def h(u,g):
        v=g.read(0x6000000,0x10000);return hashlib.md5(v+g.read(0x5000000,0x200)).hexdigest()
    def stable(u,g,mx=240):
        """落ち着くまで待つ（フェードや字送りの終わり）"""
        p=None;k=0
        for i in range(mx//12):
            g.run(12);q=hashlib.md5(g.read(0x6000000,0x10000)+g.read(0x5000000,0x200)).digest()
            if q==p:
                k+=1
                if k>=2:return i
            else:k=0
            p=q
        return -1
    def add(u,path,why):
        g=u.J;cb=g.r32(CB);x=u.h(g)
        if x in u.seen:return False
        u.seen[x]=1;c=u.cnt.get(cb,0);u.cnt[cb]=c+1
        if c>=u.cap:return False
        k=u.n;u.n+=1
        g.save_state(u.d+'/%d.j'%k);u.M.save_state(u.d+'/%d.m'%k)
        a,b=u.d+'/a.png',u.d+'/b.png';g.shot(a);u.M.shot(b)
        im=Image.new('RGB',(240,320));im.paste(Image.open(a).convert('RGB'),(0,0));im.paste(Image.open(b).convert('RGB'),(0,160));im.save(u.d+'/%04d.png'%k)
        u.say(k,'%x'%cb,'%x'%u.M.r32(CB),'>'.join(path))
        u.Q.append([c,k,path,cb]);return True
    def press(u,g,key):
        g.hold(key);g.run(4);g.hold('none')
    def go(u):
        while u.Q and time.time()-u.t0<u.secs:
            u.Q.sort(key=lambda q:(q[0]+2*len(q[2]),q[1]));c,k,path,cb=u.Q.pop(0)
            for key in u.keys:
                if key in u.ban:continue
                for g,e in((u.J,'j'),(u.M,'m')):
                    g.load_state(u.d+'/%d.%s'%(k,e));u.press(g,key)
                try:a=u.stable(u.J);b=u.stable(u.M)
                except Exception as e:
                    u.say('!! 落ちた',k,key,e);return
                cj,cm=u.J.r32(CB),u.M.r32(CB)
                if cj!=cm and a>=0 and b>=0:
                    u.J.run(200);u.M.run(200);cj,cm=u.J.r32(CB),u.M.r32(CB)
                    if cj!=cm:u.bad+=1;u.say('!! 画面の種類がちがう',k,key,'%x %x'%(cj,cm));u.J.shot(u.d+'/bad%d_j.png'%u.bad);u.M.shot(u.d+'/bad%d_m.png'%u.bad)
                if cj==FIELD and not u.field:continue   # フィールドにもどった
                u.add(path+[key],None)
            os.remove(u.d+'/%d.j'%k);os.remove(u.d+'/%d.m'%k)
        u.say('終わり',u.n,'のこり',len(u.Q),{('%x'%k):v for k,v in u.cnt.items()},int(time.time()-u.t0))
def sheets(tag,per=48,cols=8,scale=1,only=None):
    d='/tmp/ui_'+tag;L=sorted(f for f in os.listdir(d) if f[:4].isdigit() and f.endswith('.png'));r=[]
    for n in range(0,len(L),per):
        q=L[n:n+per];c=Image.new('RGB',(cols*242,((len(q)+cols-1)//cols)*324),'white')
        for i,f in enumerate(q):c.paste(Image.open(d+'/'+f),(i%cols*242,i//cols*324))
        p='/tmp/uis_%s_%d.png'%(tag,n//per);c.save(p);r.append(p)
    return r
if __name__=='__main__':
    U(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 60).go();print(sheets(sys.argv[1]))
