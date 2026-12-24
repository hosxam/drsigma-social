from ppl import *
t=time.time();o=[]
for P in(STNB,SITB):o.append(spr(HIM,at(P),beard=True,SM=-.7,aon=5,**CAM))
o.append(spr(HIM,me.gr(dict(ST,hipL=(0,0,-3),hipR=(0,0,3))),aon=5,yaw=180,pitch=2,w=300,h=520,ext=2.05,cen=(0,-.02,0)))
print(time.time()-t);cv2.imwrite(OUT+'t/t1.png',np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([110,120,70])) for x in o],1)[...,::-1])
