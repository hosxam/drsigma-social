import sys;sys.path.insert(0,'/home/claude/px/vid/icecreamhip')
from film import *
o=[cv2.resize(frame(float(x)),None,fx=2,fy=2,interpolation=0) for x in sys.argv[2:]];cv2.imwrite('/home/claude/px/vid/icecreamhip/t/'+sys.argv[1],np.concatenate(o,1)[...,::-1])
