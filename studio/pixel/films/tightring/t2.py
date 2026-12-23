from hands import *
import time;t0=time.time()
LAT,U_,NN=lat,u,n
# right hand (mirrored left), back of the hand to us, fingers down, thumb out towards the middle of his body
PR=dict(curl={2:(30,38,22),3:(38,42,24),4:(44,46,26),5:(50,46,26),1:(-14,-4,-6)},spr={2:4,3:0,4:-3,5:-6,1:26},op=(4,-4),flex=-10)
I=[]
for z in(D_,D_+LAT*.5,D_-LAT*.4,D_+LAT*.9+U_*.2):
  for up in(-U_,):
    R=Rv(up,z);o=shotd(None,R,wr+U_*.35,3.0,300,320,6,sub=1,lx=-1,**PR);q=paint(o,'oa');q[~o['m']]=(60,80,96);I.append(q[:,::-1])
cv2.imwrite('/home/claude/px/vid/tightring/t/t2.png',np.concatenate(I,1)[...,::-1]);print(time.time()-t0)
