from scen import *
import time
t0=time.time();im=backdrop(520,300,1.,0,((120,1),));s=bowel(im,260,36,1.,[(150,30)]);P=path([(150,260-36-15-45),(146,130),(156,60),(150,0)]);wire(im,P,1.,0,9,.5);a=im;print(time.time()-t0)
im=backdrop(520,300,1.,1,((120,1),));bowel(im,260,36,1.,[(150,30)],hot=1.);wire(im,P,1.,1.,9);b=im
im=backdrop(520,300,1.,0,((120,1),));bowel(im,200,36,1.,[],'loose',30);bowel(im,400,36,1.,[],'hard');c=im
im=backdrop(520,300,1.,0,((120,1),));brain(im,'big',150,140,1.,0,.8);brain(im,'small',80,350,1.,1.);d=im
e=np.pad(bigdial(1.,6.),((0,40),(0,30),(0,0)));cv2.imwrite(HERE+'t/t1.png',cv2.resize(np.concatenate([a,b,c,d,e],1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
