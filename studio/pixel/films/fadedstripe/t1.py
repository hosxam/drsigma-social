from poses import *
X2=[8.3,0,0,30.0,-21.6,-18.6,-6.1]
P=dict(curl={**PB,2:(48+X2[5],46+X2[6],14),1:tuple(X2[:3])},spr=SF,op=(X2[3],X2[4]),flex=-10)
I=[]
Rr=[]
for zz in (D_*.5+lat*.8,D_*.2+lat*1-u*.0,D_*.8+lat*.5,lat*.9+u*.4,lat*.8-D_*.3+u*.2,D_*.6+lat*.6+u*.4):
    zz=nrm(zz);up=nrm(D_*.75-u*.45);o=shotd('oa',Rv(up,zz),wr+u*.35,2.9,300,360,6,swk=0.,sub=1,**P);q=paint(o,'oa');q[~o['m']]=(60,80,96);I.append(q[:,::-1])
cv2.imwrite(OUT+'t/h1.png',np.concatenate([np.concatenate(I[:3],1),np.concatenate(I[3:],1)],0)[...,::-1])
