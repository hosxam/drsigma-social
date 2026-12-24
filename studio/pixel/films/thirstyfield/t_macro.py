from macro import *
import time
o=[]
for t,c,k in((0,Cam(480,470,10,620,-12,40),{}),(1,Cam(430,215,20,300,-18,36),dict(weak=.8)),(2,Cam(450,220,20,260,-18,36),dict(bul=1,weak=.8)),(3,Cam(440,500,15,300,8,38),dict(bul=1,leak=.6,weak=.8)),(4,Cam(470,735,10,300,-12,38),dict(bul=1,shut=1,leak=.6))):
    q=time.time();v=scene(t,c,**k);print(time.time()-q)
    if t==1:
        for i in range(8):p=at(2,.1+i*.1);x,y,z=c.p([p[0],p[1],40]);cube(v,x,y,2200/z,i+t,i*.7)
    o.append(v)
cv2.imwrite(HERE+'t2.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
