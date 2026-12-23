from scen import *
import time
T0=time.time();L=[]
def go(f):t=time.time();r=f();L.append(r[0] if isinstance(r,tuple) else r);print(round((time.time()-t)*1000))
go(lambda:inside(1.,.15,.95,0,[(AMB,-5,None,14)],lit=(1,0)));go(lambda:inside(1.,1.,0,1.,(),[('cube',-5,None,10)],lit=(0,1),shk=1));go(lambda:inside(1.,.4,1.,1,[(GRNP,-5,None,14)],[('cube',.8,None,10)],lit=(1,1)))
go(lambda:cells_(1.,1.,1.1));go(lambda:dam(1.,1.,22,None,215));go(lambda:dam(1.3,1.,15,(1.,15),215));go(lambda:dam(1.3,.1,22,None,340))
go(lambda:hall(1.));go(lambda:hall(1.,.3,on=False));go(lambda:shelf(1.,3.,1.));go(lambda:drip(2.,1.,1.5))
cv2.imwrite('/home/claude/px/vid/wrongcalm/tmp/s2.png',np.concatenate([np.concatenate(L[:6],1),np.concatenate(L[6:]+[L[0]*0],1)])[...,::-1])
