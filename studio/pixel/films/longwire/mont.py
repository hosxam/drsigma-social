import cv2,numpy as np
T='/home/claude/px/vid/longwire/t/'
a=[cv2.imread(T+n+'.png') for n in('hook','box','node0','node7','node1')]
h=max(x.shape[0] for x in a);cv2.imwrite(T+'m1.png',np.concatenate([np.pad(x,((0,h-x.shape[0]),(0,4),(0,0))) for x in a],1))
m=cv2.imread(T+'map.png');t=cv2.imread(T+'tor.png');cv2.imwrite(T+'m2.png',np.concatenate([m,np.pad(t,((0,1100-572),(0,0),(0,0)))],1))
