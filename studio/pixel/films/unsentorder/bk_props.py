import sys;sys.path.insert(0,'/home/claude/px/vid/unsentorder')
from r3 import *
import col as K
def out(s,w,h,sc,mats,**k):o=s.render(w,h,0,0,sc);im,m=shade(o,mats,**k);return dict(im=im,m=m)
P={}
s=S();s.at(rotm(12,18,-34));s.cone((0,-1.55,0),(0,.75,0),.085,.075,1);s.cone((0,-1.75,0),(0,-.75,0),.15,.12,3,k=.05);s.cone((-.42,.92,0),(.40,.92,0),.30,.16,2,k=.08);s.cone((0,.72,0),(0,.92,0),.12,.14,1)
P['ham']=out(s,130,190,46,{1:(K.STL,.5,1.),2:(hx('3a0e04 5e1a08 8a2c0c b84412 dc6218 f28228 fca044 ffbc6c ffd69c ffeccc'),.35,1.),3:(K.NAV,.2,1.)})
s=S();s.at(rotm(10,20,16));s.cone((0,-1.15,0),(0,.95,0),.27,.27,1);s.cone((0,.95,0),(0,1.42,0),.34,.33,2);s.cone((0,-.35,.02),(0,.30,.02),.285,.285,3)
P['tube']=out(s,100,170,50,{1:(hx('2a0408 4c080e 760e16 9c161e c22a2e de4c48 f07c70 fab0a0 ffe0d6'),.6,1.),2:(K.LEM,.3,1.),3:(K.COAT,.1,1.)})
pickle.dump(P,open(AD+'props.pkl','wb'));show([rgba(d['im'],d['m']) for d in P.values()],D+'t/props.png')
