import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
for f in('bladder','colon','sbowel','pelvis','skinm'):
    for n,m in O._load(f):
        b=np.asarray(m.vertices);print(f,n[-34:],len(b),b.min(0).round(3),b.max(0).round(3),m.is_watertight)
W,H=560,760;S=H/.40;c=(.0,.10,.0)   # y -.10...30 ; image x = -z
px=lambda q:np.stack([W/2-(q[:,2]-c[2])*S,H/2-(q[:,1]-c[1])*S],1)
o=[]
for x0 in(-.012,0.,.008):
    im=np.zeros((H,W,3),np.uint8)
    for f,col in(('skinm',(90,70,60)),('pelvis',(200,200,180)),('sbowel',(230,130,120)),('colon',(170,100,200)),('bladder',(240,220,80))):
        for n,m in O._load(f):
            s=m.section([1,0,0],[x0,0,0])
            if s is None:continue
            for p in s.discrete:cv2.polylines(im,[px(p).round().astype(np.int32)],False,col,1)
    o.append(im)
cv2.imwrite('/home/claude/px/vid/lowpuddle/t/ex1.png',np.hstack(o)[...,::-1])
