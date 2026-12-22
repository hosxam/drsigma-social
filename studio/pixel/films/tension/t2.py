from geo import *
import time
t=time.time();from lib import MAN
fr=[('cage','ribback|ribfront|vert|stern|clav','bone','bone'),('cage','cart|disc','cart','cartilage')]
o=[]
for yaw,deg in((50,120),(62,150)):
    c=dict(w=300,h=520,ext=.52,cen=(-.02,.50,0),yaw=yaw,pitch=0,aon=8)
    A=sprite(MAN,deform=lambda v,n:arm(v,deg) if len(v)==len(SK) else v,**c);B=sprite(fr,**c);k=np.zeros((520,300),bool);k[200:430]=1;im=A['im'].copy();im[k&B['m']]=B['im'][k&B['m']];o+=[A,dict(im=im,m=A['m'])]
print(time.time()-t);show(o,D_+'t.png',k=1.3)
