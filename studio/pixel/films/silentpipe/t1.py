from bk_man import *
o=[]
for sh,el in(((-34,30,-14),(-92,46,90)),((-28,35,-10),(-92,56,75)),((-24,40,-6),(-100,60,60)),((-24,40,-6),(-95,50,100)),((-20,30,0),(-100,60,90)),((-24,30,-20),(-85,40,75))):
    o.append(spr(MAN,dict(PAIN,shR=sh,elR=el),SM=-.7,mouth=.1,aon=4,**PV))
cv2.imwrite(OUT+'t/v.png',np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([90,150,160])) for x in o],1)[...,::-1])
