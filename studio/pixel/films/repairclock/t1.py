from scen import *
import time
t0=time.time();o=[]
def V(im,cx=150,cy=250,z=1.12):o.append(view(im,cx,cy,z)[0]);return o[-1]
im=trayscene(TAB,3);handcig(im,152,262,40,1.,0,0,0);V(im)
im=trayscene(TAB,3);handcig(im,152,290,16,0,.9,0,0);sparks(im,152,304,.12);D=np.zeros((H,W),np.float32);curl(D,150,296,1.,230,.8);paintsmoke(im,D,1.);V(im)
im=trayscene(TAB,12);smokeclock(im,1.,150,150,66,20,1,20);v=V(im);hud(v,1,'20 MIN',.33,.08)
V(him(SKY,y=390));V(him(NBAL,'head',y=300,worry=.8,mouth=.2,gaze=(2,-2)))
im=chest(0,.2,.5);nic(im,.4,1);whips(im,.4,.1,1);V(im);im=HBI.copy();[gas(im,x,y-2,i%2,.3*i) for i,(x,y) in enumerate(SEAT)];V(im,150,250,1.1)
im=him(BALC,y=390,smile=.7);friend(im,1,0);V(im)
im=NTAB.copy();spr_(im,*CART,130,200);spr_(im,*BLI,170,310,1.,-12);V(im)
im=ARMI.copy();patch(im,142,325,1,0);spr_(im,*GUM,70,150,1.,10);V(im)
v=(V(chest(0,.4))*.4).astype(np.uint8);column(v,40,130,330,70,1.,0);column(v,160,130,330,70,.5,0);o[-1]=v
print(time.time()-t0)
cv2.imwrite(D_+'t/s.png',np.concatenate([np.concatenate(o[:6],1),np.concatenate((o[6:]+[o[0]]*6)[:6],1)],0)[...,::-1])
