import sys;sys.path.insert(0,'/home/claude/px/vid/warmpatch')
from folk import *
R=[]
for o in((1.,1.),(.5,1.),(0.,0.)):
    a=MC.face(open=o,red=.8,wet=.3,spot=1.,pain=.3).copy();a[~MC.m]=0;tears(a,MC,.4,1.);R.append(a)
im=him(.4,open=(.6,1),red=.9,wet=.3,pain=.5);pathand(im,176,170);glove(im,252,128,3);R.append(im)
cv2.imwrite('/home/claude/px/vid/warmpatch/t/c.png',cv2.resize(np.concatenate(R,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
