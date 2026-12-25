from scen import *
import time
o=[]
def S(im):o.append(im if im.shape[0]==VH else vw(im,im.shape[1]/2,im.shape[0]/2,1.1)[0])
T=Tb();T.base();[T.tab(n,x,z) for n,x,z in(('b',-.75,-.55),('y',.55,-.75),('w',-.35,.45),('p',.75,.40))];T.rods([rod((.0,.07,.0),(.0,.60,.03),.07)]);S(T.v)
S(face(1.,mouth=.9,open=(.8,.8)));im=face(2.,smile=1.6,open=(.9,.9));x,y=mouthxy(2.);big(im,HND,x+6,y+18,.8,0,at=HND['cc']);S(im);S(woman(1.));S(chest(1.,1.)[0]);r=draw((0,.6,1.7,0,-30,250),[germ(x,z) for x in np.arange(-1,1,.2) for z in np.arange(-1.5,1,.25)])[0];S(lungclose(1.,r));S(copying(1.,180)[0]);S(lock(1.,(150,232),0,0));S(lock(1.,(150,205),.3,1.,.4));S(months(9.,6,0,1,3))
t=time.time();v,z,C=draw((0,.3,1.85,0,-14,250),[germ(.5,.0,kind=1)]);rain(v,z,C,3.,'b',0,9,shield=[(.5,0,.15)]);gauge(v,1,.5,.1);print(time.time()-t);S(v)
t=time.time();T.base();print('table',time.time()-t);o.append(o[0]*0)
cv2.imwrite(HERE+'t/s.png',np.vstack([np.hstack(o[:6]),np.hstack(o[6:])])[...,::-1])
