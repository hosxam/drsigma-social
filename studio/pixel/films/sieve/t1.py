from props import *
O='/home/claude/px/vid/sieve/t/'
f=dict(open=(.8,.8),pup=(2.2,2.2),gaze=(.5,-1),brow=.5,pain=.45,mouth=.2,pale=.25)
cv2.imwrite(O+'p1.png',np.concatenate([faceim(1,**f),faceim(1,1.,**dict(f,open=(.35,.35))),handfr(1,1),handfr(1,0),meter(1,.3),cap(1,1,0,-1)[0]],1)[...,::-1])
