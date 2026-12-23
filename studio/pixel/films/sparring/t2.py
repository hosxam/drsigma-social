from scen import *
import time
o=[];T0=time.time()
on=[1]*16
c=Cam(0,0,-.3);im=hall(c,on);lampdraw(im,c,on,0);putall(im,c,1.,reds(1.,24,-.3)+[(npos(i),1,.27,i,1) for i in range(8)]+[(np.array([0,0,2.]),'v',.2,0,1)]);hud(im,9,0,4,6);o.append(im);print(time.time()-T0)
on=[0]*16;c=Cam(0,0,.2,yaw=26,pitch=-4);T0=time.time();im=hall(c,on,HIS_,HISB,.46);print(time.time()-T0);lampdraw(im,c,on,0);putall(im,c,1.,reds(1.,12,.2,his=True)+[(np.array([.2,0,2.]),'v',.2,0,1)],True);hud(im,9,0,8,0);o.append(im)
c=Cam(0,.1,.3,yaw=0,pitch=-14);on=[1]*16;im=hall(c,on);lampdraw(im,c,on,0);ropes(im,c,1.3,2.5,'b');putall(im,c,1.,[(np.array([-.25,-.62,1.9]),1,.28,0,1),(np.array([.3,-.7,1.8]),'v',.2,0,1)]);ropes(im,c,1.3,2.5,'f');o.append(im)
V=lambda im,*a:view(im,*(a or (150,260,1.12)))[0]
o+=[V(fridge(1.,0.,None,.7)),V(fridge(1.,.6,0,0)),V(fridge(1.,1.,0,0)),V(fridge(1,0,0,.9,False))]
o+=[V(wide(1.)[0]),V(sisb(1.)),V(boyb(1.)),V(driproom(1.)),V(giants(1.,0)),V(giants(1.,300)),V(giants(1.,150)),V(bigvirus(1.,1)),V(tabs(1.,.9)),V(cells_(1.,3))]
v=np.zeros((VH,VW,3),np.uint8);calendar(v,1.,2.4,1,1);o.append(v)
while len(o)%6:o.append(o[0]*0)
cv2.imwrite(D_+'st.png',np.concatenate([np.concatenate(o[i:i+6],1) for i in range(0,len(o),6)],0)[...,::-1])
