from sect import *
import time
o=[]
im,ins,g=base(0);flow(im,g,1.);soil(im,g,1.);riders(im,g,3,0,'w',1);riders(im,g,3,0,'b',3);riders(im,g,3,0,'b',2);germs(im,g,1.,7);stitch(im,g);v,_=view(im,150,260,1.1);hud(v,5,1,.3);o.append(v)
t0=time.time();im,ins,g=base(0,1.);print(time.time()-t0);pus(im,ins,1.,200);germs(im,g,1.,NB,.3);soil(im,g,1.);stitch(im,g);v,_=view(im,150,260,1.1);hud(v,5,1,1.);o.append(v);print(time.time()-t0)
im,ins,g=base(1,light=1.);soil(im,g,1.,o=1);germs(im,g,1.,12);v,_=view(im,150,260,1.1);o.append(v)
im,ins,g=base(1,0,.5,light=1.);soil(im,g,1.,o=1);v,_=view(im,150,260,1.1);o.append(v)
im,ins,g=base(1,0,1.,light=1.);v,_=view(im,150,260,1.1);o.append(v)
cv2.imwrite('/home/claude/px/vid/sealedsoil/t.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.45,fy=1.45,interpolation=0))
