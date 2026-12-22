import sys;sys.path.insert(0,'/home/claude/px/vid/stone')
from inner import *
import time
t0=time.time();o=[]
y=YS;g=lambda c,w:np.exp(-((y-c)/w)**2)
o.append(ureter(0,8+15*g(200,60)-3*g(120,40),np.abs(y-200)<62,g(118,34)))
s=ureter(1,np.where(y<300,30,8)-14*g(150,30)+22*g(302,26),y<300,g(150,34));shade_stone(s,CXL[300],300,2,.86);o.append(s)
s=ureter(1,np.where(y<300,40,8)+22*g(302,26),y<300,None,1.,red=.6);shade_stone(s,CXL[300],300,2,.86);o.append(s);print(time.time()-t0);t0=time.time()
o.append(kidney(0,0));o.append(kidney(0,.5));o.append(kidney(0,1.,red=.5));o.append(kidney(0,.9,cloud=1,germs=14,leak=1,red=.7));print((time.time()-t0)/4);o.append(MAP)
z=np.concatenate(o,1)
for i,p in enumerate((.1,.6,.95)):gauge(z,.3,p,226+i*300,66)
cv2.imwrite('/home/claude/px/vid/stone/p7.png',z[...,::-1])
