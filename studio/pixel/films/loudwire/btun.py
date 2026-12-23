import tq,sys,time
from tq import *
tq.CX,tq.CY=280.,235.;tq.FOC=300.
t=time.time();Z=np.linspace(-3.6,1.0,44)
o=[rend(P0,camera(P0,z,roll=.10*math.sin(z*2)),w=560,h=470,patch=0)[0] for z in Z]
pickle.dump(o,open(HERE+'a/tun.pkl','wb'),4);print(time.time()-t)
cv2.imwrite(HERE+'t/tun.png',np.concatenate(o[::15],1)[...,::-1])
