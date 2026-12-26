from vr import *
P=dict(L=P_['lung'],R=P_['liver']);r=[]
for i in(0,5,12):
    o=[]
    for y,p in((-90,0),(-65,4),(-45,6),(-25,4),(0,0),(90,0)):
        d=vent(i,200,200,.15,(0,.815,-.008),y,p,4,pal=dict(L='artery',R='nerve'))
        a=d['im'];a[~d['m']]=(16,16,30);o.append(a)
    r.append(np.concatenate(o,1))
cv2.imwrite(ME+'t/v.png',cv2.resize(np.concatenate(r,0),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
