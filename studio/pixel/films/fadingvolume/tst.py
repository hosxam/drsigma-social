import sys,time;t=time.time();sys.path.insert(0,'/home/claude/px/vid/fadingvolume')
from scen import *
print('load',time.time()-t)
o=[]
def g(n,f):
    t=time.time();a=f();dt=time.time()-t;print(n,round(dt*1000),end=' ');o.append(a[:520,:300])
g('card',lambda:cardp());im=cardp(.35,1.);g('old',lambda:im)
def st():
    im=cardp(0);stampd(im,40);return im
g('stamp',st);g('back',lambda:back(1));g('turn',lambda:back(1,1,1));g('front',lambda:front(1));g('frontcup',lambda:front(1,'f1',True));g('shelf',lambda:shelf(1));g('shelf2',lambda:shelf(1,1,False))
g('face',lambda:face(1,'b0'));g('g2',lambda:face(1,'g2',SUN));g('mum',lambda:lady(1,'B'));g('hair',lambda:hairs(1));g('hairf',lambda:hairs(1,.7,.3))
g('ear',lambda:ear(1,0,[(.4,1)],0,0,[(250,1,WCUP,0)])[:,130:430].copy());g('ear2',lambda:ear(1,.3,None,.75,0,[(330,.5,WCUP,1.)],[(.5,1)])[:,330:630].copy())
r=[np.concatenate(o[i:i+8],1) for i in(0,8)];cv2.imwrite('/home/claude/px/vid/fadingvolume/p3.png',np.concatenate(r)[...,::-1])
