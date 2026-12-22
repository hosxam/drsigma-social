import sys;sys.path.insert(0,'/home/claude/px/vid/smokealarm')
from facem import *
a=facei(FACE,red=0,open=(1.2,1.2),pup=(3.,3.),brow=.8);b=facei(FACE,red=1,open=(1.35,1.35),pup=(3.,3.),brow=1,pain=.4,mouth=.5);c=facei(BUST,red=1,open=(1.3,1.3),brow=1,mouth=.5);e=facei(FACE,lamp=1,open=(1.,1.),smile=.4)
cv2.imwrite('/tmp/sm/f.png',np.concatenate([a,b,c,e]+[cv2.imread('/tmp/sm/talk.png')[...,::-1][:,-600:]]+[cv2.imread('/tmp/sm/mid.png')[...,::-1][:,:600]],1)[...,::-1])
