from kg import *
import time;t=time.time()
C=dict(cen=(-.146,-.417,-.024),ext=.095,aon=6)
o=[side(10,aon=6,pcl=True),side(10,0,0,**C),side(10,8,.0,tw=2.6,r=.0042,**C),side(10,8,.006,kind='fray',k=.6,tw=2.4,r=.0036,**C),side(10,0,.013,kind='torn',k=.2,**C),side(10,0,.013,kind='torn',k=1,**C)]
print(time.time()-t);pics(o,'k1.png',1)
