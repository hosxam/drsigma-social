import cv2,numpy as np,sys
D='/home/claude/px/vid/stillflicker/t/';r=[cv2.imread(D+f) for f in sys.argv[2:]];h=max(len(a) for a in r);cv2.imwrite(D+sys.argv[1],np.concatenate([np.pad(a,((0,h-len(a)),(0,4),(0,0))) for a in r],1))
