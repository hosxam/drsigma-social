from body import *
import time;t=time.time()
W=man();ST=dict(shL=(4,0,-13),shR=(4,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(6,0,0))
D=[]
for P,y in((ST,50),(dict(ST,waist=(14,0,0),neck=(16,0,0),shL=(-46,0,-8),shR=(-46,0,8),elL=(-40,0,0),elR=(-40,0,0)),62),(dict(ST,waist=(4,0,6),neck=(12,0,12),shR=(-62,0,34),elR=(-112,0,30)),40)):
    D.append(face(sprite(W,cen=(0,.0,.05),ext=1.95,yaw=y,pitch=4,w=270,h=480,aol=.1,aon=12,deform=poser(P)),P));print(time.time()-t)
show(D,HERE+'t1.png')
D=[face(sprite(W,cen=(0,.75,.02),ext=.34,yaw=y,pitch=0,w=300,h=400,aol=.03,aon=12,deform=poser({})),{}) for y in(0,45)]+[face(sprite(man(gear_='g'),cen=(.03,.735,.05),ext=.17,yaw=62,pitch=0,w=300,h=400,aol=.02,aon=12,deform=poser({})),{})]
show(D,HERE+'t2.png');print(time.time()-t)
