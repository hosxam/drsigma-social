import sys;sys.path[:0]=['/home/claude/px/vid/tightsleeve','/home/claude/px']
from film import *
im,pt=mb('lift',.62,1.,1.0,17);v,p=view(im,168,250,1.2)
LB(v,9.,0.,20.,'HOW DID HE','HURT HER WRIST?',None,RD,388)
cv2.imwrite(D+'cover.jpg',cv2.resize(v[...,::-1],(1080,1920),interpolation=0),[cv2.IMWRITE_JPEG_QUALITY,93])
