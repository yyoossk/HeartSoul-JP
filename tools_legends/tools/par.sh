s=$1;shift;for k in $@;do python3 tools/$s.py $k & done;wait
python3 - $@ <<'P'
import sys
from PIL import Image
a=[Image.open('/home/claude/w/sh/k%s.png'%k) for k in sys.argv[1:]]
h=sum(x.height for x in a);im=Image.new('RGB',(max(x.width for x in a),h));y=0
for x in a:im.paste(x,(0,y));y+=x.height
im.save('/home/claude/w/sh/q.png')
P
