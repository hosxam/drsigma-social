from who import *
o=[]
cam=lambda p,c=(0,.12,.1),y=-9,pi=24:camera(y,pi,p,c)
for i,P,lid,cry in((0,SITC,0,0),(0,sick(0),0,.25),(0,sick(1),.6,.4),(3,sick(1),1.,.4),(0,dict(SITC,neck=(0,34,0)),0,.2)):
    c=cam(330,(0,.25,.1),-9,14);d=shot(desk(i,bk=False)+chair('ylw')+child2(i,P,lid,cry),c,w=300,h=330,i=i,f=dict(lid=lid,cry=cry*.0,red=.3),aon=8);a=d['im'].copy();a[~d['m']]=(24,32,64)
    if i==0:
        q=proj(c,tubew(P),300,330)
        cv2.polylines(a,[q[:,:2].astype(np.int32)],False,(90,240,255),2)
    o.append(a);print(i,time.time()-t0,P,flush=True)
cv2.imwrite(ME+'t/k.png',np.concatenate(o,1)[...,::-1])
