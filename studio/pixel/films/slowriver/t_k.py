import sys;sys.path.insert(0,'/home/claude/px/mesh')
import os;os.chdir('/home/claude/px/mesh')
from kid import *
from kid2 import kidney2
o=[]
im,s,d=kidney('k1.glb',300,420,False);im[~s]=(10,34,32);o.append(im)
im,s,d=kidney('kr.glb',300,420,True);im[~s]=(10,34,32);o.append(im)
r=kidney2(1.15);im=r[0].copy();im[~r[1]]=(10,34,32);o.append(np.pad(im,((0,420-im.shape[0]),(0,0),(0,0)))if im.shape[0]<=420 else im[:420])
cv2.imwrite('/home/claude/px/vid/slowriver/t/k.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
