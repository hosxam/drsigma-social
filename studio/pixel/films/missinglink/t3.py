from mlv import *
import time
o=[];t0=time.time()
im=floorv(1.);drain(im,1.,1.);o.append(im)
im=floorv(1.);plug(im,1.,.6);drain(im,1.,.5);o.append(im)
im=floorv(1.);plug(im,1.);nett(im,.6);crew(im,1.,[.3,2.6,5.0]);o.append(im)
im=floorv(1.);plug(im,1.,1,.45);mark(im,1.,3);crew(im,1.,[],skip=3,hold=(2,5),drop=.6,dim=.4);o.append(im)
im=lining(1.,1.2);o.append(im);o.append(muscle(1.,1.,.8))
print((time.time()-t0)/6);cv2.imwrite('/home/claude/px/vid/missinglink/w/t11.png',cv2.resize(np.concatenate([np.concatenate(o[:3],1),np.concatenate(o[3:],1)],0)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
