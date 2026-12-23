"""midline section of the head (floorhole's checked section: real brain, skull, saddle) at three zooms"""
import sys;sys.path.insert(0,'/home/claude/px/vid/floorhole')
import sect as SE,pickle,numpy as np,cv2,time
from comp import comp
D='/home/claude/px/vid/doorframe/a/'
for n,(S,zc,yc,w,h,b) in dict(far=(1480.,.020,.8000,300,520,False),mid=(3400.,.022,.8120,300,520,False),near=(7000.,.0265,.8130,300,520,False)).items():
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    t=time.time();L=SE.build(S,zc-w/2/S,yc+h/2/S,w,h,body=b);pickle.dump(L,open(D+'sag_%s.pkl'%n,'wb'));im,f,q=comp(L,0,0);im=im.copy();im[f]=(20,70,130);cv2.imwrite(D+'../sag_%s.png'%n,cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0));print(n,time.time()-t,flush=True)
