import sys;sys.path.insert(0,'/home/claude/px/vid/pylori')
import film as F,numpy as np,cv2
o=[cv2.resize(F.frame(float(t)),None,fx=2.6,fy=2.6,interpolation=0) for t in sys.argv[2:]];cv2.imwrite(sys.argv[1],np.concatenate(o,1)[...,::-1])
