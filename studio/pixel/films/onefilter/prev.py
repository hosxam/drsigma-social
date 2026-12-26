import sys;sys.path[:0]=['/home/claude/px/vid/onefilter','/home/claude/px']
import film as F,cv2,numpy as np
ts=[float(x) for x in sys.argv[2:]];L=[F.frame(t) for t in ts];n=6
while len(L)%n:L.append(L[0]*0)
cv2.imwrite('/home/claude/px/vid/onefilter/t/'+sys.argv[1],np.concatenate([np.concatenate(L[i:i+n],1) for i in range(0,len(L),n)],0)[...,::-1])
