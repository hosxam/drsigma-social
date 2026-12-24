import sys;sys.path.insert(0,'/home/claude/px/vid/loudfilm')
import time
from scen import *
F=[];t1=time.time()
def T(n):
    global t1;print(n,round(time.time()-t1,3));t1=time.time()
for _ in(0,1):im=cells_(1.,340,False)[0][:,:300].copy();hairs(im,.3,1.,340,1,0);hairs(im,.3,1.,340,1,1);mucus(im,.3,1.,340,20);cocc(im,100,266,6,0,.4);cocc(im,200,270,6,1,1.4);T('c1')
F.append(im)
im=cells_(2.4,400,False)[0][:,:300].copy();hairs(im,.3,2.4,400,1,0);myco(im,150,402,40,.15,.3);hairs(im,.3,2.4,400,1,1,bald=((110,190),));mucus(im,.3,2.4,400,20);F.append(im);T('c2')
im=cells_(1.,340,True)[0][:,:300].copy();hairs(im,.3,1.,340,.3,0);[myco(im,30+i*34,341,13+i%3,.2*math.sin(i*3),i) for i in range(8)];hairs(im,.3,1.,340,.3,1);F.append(im);T('c3')
im=GBG.copy();walled(im,0,(1,2,3));h=hammer(im,-.35);tag(im,205,330,'AMOXICILLIN');F.append(im);T('w')
im=GBG.copy();walled(im,2.2,(1.95,2,3));hammer(im,-.75);F.append(im)
im=GBG.copy();myco(im,140,440,72,0,1,cut=True);F.append(im);T('cut')
im=protein(1,11.3,0);macro(im,230,120,14,.3);F.append(im);T('rib')
im=walkcor(.5);meter(im,1,.15);F.append(im)
im=bus(.3,250)[:,130:430];F.append(im);T('w')
F=[np.pad(f,((0,0),(0,4),(0,0))) for f in F];cv2.imwrite(DD+'t/p.png',cv2.resize(np.concatenate([np.concatenate(F[:5],1),np.concatenate(F[5:]+[F[0]*0],1)],0)[...,::-1],None,fx=1.25,fy=1.25,interpolation=0))
