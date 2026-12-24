import sys;sys.path.insert(0,'/home/claude/px/vid/warmpatch')
import time;t0=time.time()
from scene import *
print('load',time.time()-t0)
R=[]
def T(n,f):
    t=time.time();r=f();im=r[0] if isinstance(r,tuple) else r;print(n,round(time.time()-t,3));R.append(im)
def a():
    im=mac(1.,0.);lens(im,0);[rod(im,60+i*30,EDGE[60+i*30]-22+6*(i%2),.2*i,1.,1.,0,seed=i) for i in range(5)];return im
T('mac',a)
T('blink',lambda:mac(1.2,.1,lid=130,wet=8))
def c():
    im=mac(1.2,1.,lid=-90,pad=0,still=1.);motes(im,1.,16,0,0);rod(im,150,300,.6,1,1.2);rod(im,170,270,2.,1,1.2,.8);return warm(im,1.) if im.shape[0]==VH else im
T('patch',c)
def d():
    im=mac(1.2,1.,lid=-90,pad=0,still=1.,oy=60);drop(im,150,60,9);splash(im,150,125,.15);return im
T('drop',d)
T('ball0',lambda:ball(1.,2));T('ball9',lambda:ball(1.,10));T('ballb',lambda:ball(1.,3,1.,(60,-120),1.,1.,1.,150))
T('bed',lambda:bed(1.));T('lamp',lambda:lamp(1.,1.));T('dish',lambda:sample(1.,.6));T('fin',lambda:finger(1.,1.));T('fin2',lambda:finger(1.,.4))
print(bedeye())
cv2.imwrite('/home/claude/px/vid/warmpatch/t/s.png',np.concatenate([np.concatenate(R[:6],1),np.concatenate(R[6:12],1)],0)[...,::-1])
