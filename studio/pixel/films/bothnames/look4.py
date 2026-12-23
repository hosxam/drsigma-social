import sys;sys.path.insert(0,'/home/claude/px/vid/bothnames')
from props import *
o=[];im=stadium(1.,1.);arch(im,1,.8);baton(im,95,360,90,13,-70,MAGP);baton(im,205,360,90,13,-110,TEAP,end=.3);o.append(im)
im=lanes(1.);[sperm(im,60+40*i,120+60*i,-1.+.3*i,3+2.2*i,i*2.,i%2) for i in range(5)];put(im,*COR,220,120);put(im,*EGG,190,380);o.append(im);o.append(TUB.copy())
im=lanes(0);[slab(im,150+(i*37%13)-6,470-i*30,'SALMA',tabx=30+(i*53)%100,rot=(i%3-1)*1.2) for i in range(11)];o.append(im)
im=lanes(0);folder(im,90,150,'SALMA','her',tick=1);folder(im,215,170,'OMAR','his');calendar(im,150,370,'12','MONTHS',.0);board(im,1,0,3,0);o.append(im)
cv2.imwrite('/home/claude/px/vid/bothnames/t/p5.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
