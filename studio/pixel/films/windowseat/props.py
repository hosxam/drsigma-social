import sys;sys.path.insert(0,'/home/claude/px/vid/windowseat')
from r3 import *
import col as K
def out(s,w,h,sc,mats,**k):o=s.render(w,h,0,0,sc);im,m=shade(o,mats,**k);return dict(im=im,m=m)
P={}
s=S();s.at(rotm(10,20,-12));s.cone((0,-1.25,0),(0,1.0,0),.30,.30,1);s.cone((0,1.0,0),(0,1.5,0),.37,.36,2);s.cone((0,1.5,0),(0,1.56,0),.30,.28,2);s.cone((0,-.45,.02),(0,.35,.02),.315,.315,3);s.cone((0,.60,0),(0,1.0,0),.305,.305,4)
P['tube']=out(s,130,230,62,{1:(hx('2a0408 4c080e 760e16 9c161e c22a2e de4c48 f07c70 fab0a0 ffe0d6'),.6,1.),2:(K.VEIN,.3,1.),3:(K.CREAM,.1,1.),4:(hx('5a7088 86a0b4 b0c6d4 d4e4ec f0f8fc ffffff'),.5,1.)})
pickle.dump(P,open(AD+'props.pkl','wb'));show([rgba(d['im'],d['m']) for d in P.values()],D+'t/props.png')
