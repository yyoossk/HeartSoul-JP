#!/bin/bash
# shots.sh NAME STATE KEYS
cd /tmp/t8; rm -rf $1; timeout 300 python3 pg2.py $2 /tmp/t8/$1 "$3" >/dev/null 2>&1
cd $1; python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('*k*'));ims=[Image.open(f) for f in fs]
o=Image.new('RGB',(240*4,160*((len(ims)+3)//4)))
for n,i in enumerate(ims):o.paste(i,((n%4)*240,(n//4)*160))
o.save('/tmp/t8/$1.png')"
