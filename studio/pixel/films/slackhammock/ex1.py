import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
OUT='/home/claude/px/vid/slackhammock/';t0=time.time()
def half(v,n):return v
r='_R$|sacrum|coccyx'
V=dict(w=300,h=520,ext=.297,cen=(0,.018,-.022),aon=8)
A=sprite([('pelvis',r,'bone','bone'),('uterus','.','uterus','lobe'),('bladder','.','pancreas','smooth'),('colon','rectum','colon','haustra')],yaw=-90,pitch=0,**V)
B=sprite([('pelvis',r,'bone','bone'),('uterus','.','uterus','lobe'),('bladder','.','pancreas','smooth'),('colon','rectum|sigmoid','colon','haustra'),('sbowel','.','gut','tube')],yaw=-90,pitch=0,**V)
C=sprite([('pelvis',r,'bone','bone'),('uterus','.','uterus','lobe'),('bladder','.','pancreas','smooth'),('colon','rectum','colon','haustra')],yaw=-62,pitch=16,**V)
print(time.time()-t0);show([A,B,C],OUT+'t/ex1.png',k=2)
for f,rx,x in(('pelvis','pubis_compact.*_R',-.004),('pelvis','sacrum',.003),('pelvis','coccyx',.003),('bladder','base1',-.005),('uterus','anterior',-.012),('colon','rectum',-.002)):
    for n,m in O._load(f):
        if re.search(rx,n):
            s=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0]);print(n,None if s is None else [np.round([d[:,2].min(),d[:,2].max(),d[:,1].min(),d[:,1].max()],3).tolist() for d in s.discrete][:4])
