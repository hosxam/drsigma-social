import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from ride import *
O='/home/claude/px/vid/shirtbutton/'
im=LONG.copy();heartbeat(im,0.);g=(im@np.array([.3,.59,.11]))
m=FS['m'];pickle.dump(dict(im=im,m=m,road=ROAD,grn=lpix(np.array([(.07,.10,.03),(.0,.45,.02),(.03,.60,-.03)])),knee=lpix(np.array([.14,-.42,-.06])),hc=lpix(np.array([.0,.49,.03]))),open(O+'a/body.pkl','wb'));print(im.shape,ROAD[0],ROAD[-1],lpix(np.array([.14,-.42,-.06])),lpix(np.array([.07,.10,.03])))
cv2.imwrite(O+'t/body.png',im[...,::-1])
