from heartgeo import *
import cv2
d=sprite(LAY,300,520,ext=.155,cen=(.012,.532,.0),yaw=YAW,pitch=PIT,aon=12,deform=warp)
a=d['im'].copy();a[~d['m']]=(13,17,25)
b=cv2.resize(a,None,fx=3,fy=3,interpolation=0)
for i in range(0,300,20):cv2.line(b,(i*3,0),(i*3,1560),(255,255,255) if i%100==0 else (90,90,90),1);cv2.putText(b,str(i),(i*3,10),0,.35,(255,255,0))
for i in range(0,520,20):cv2.line(b,(0,i*3),(900,i*3),(255,255,255) if i%100==0 else (90,90,90),1);cv2.putText(b,str(i),(0,i*3+10),0,.35,(255,255,0))
cv2.imwrite(D_+'w/t2.png',b[...,::-1])
