from scen import *
a=table(.5);stone(a,SX,SY-24);a=glass(a,GX,GY,.84,True)
b=table(1.);b=glass(b,GX,GY)
c=him(1,gaze=(0,-3),worry=.5);stone(c,84,352);c=glass(c,214,396)
d=him(1,ty=346);d=glass(d,150,330,.62,True,-14,False)
e=body(0,1,.3);f=body(0,.3,1)
v=view(b,150,250,1.1)[0]
gauge(v,3,0,.8);chip3(v,3,0,90,'milk','NORMAL CALCIUM');chip3(v,3,0,156,'salt','LESS SALT');chip3(v,3,0,222,'water','WATER')
v=np.pad(v,((0,H-VH),(0,W-VW),(0,0)))
cv2.imwrite(HERE+'t/s1.png',np.concatenate([np.concatenate([a,b,c],1),np.concatenate([d,e,v],1)],0)[...,::-1])
