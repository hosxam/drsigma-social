from scen import *
import time
t0=time.time();A=front(1.,130);t1=time.time();i=4;put(A,WIDE[i]['im'],WIDE[i]['m'],150,290,.85)
B=front(1.,500);put(B,MID[i]['im'],MID[i]['m'],150,300);cx,cy=CC_M[i];window(B,150+cx-165,300+cy-250,1,inside(1.,i,y=300))
t2=time.time();C_=lining(1.,60.);t3=time.time();flakes(C_,1.,1.2)
D=lining(1.1,400.,ir=.9,gap=230,flame=1.);E=lining(1.2,900.,ir=.6,mut=(1,1,-61),flame=.3);F=lining(1.2,300.,wild=True);invade(F,1.,.7)
G=colmap(1.,.7);I=lamp(front(1,10),.4)
print(t1-t0,t3-t2);cv2.imwrite(HERE+'t/s.png',np.concatenate([np.concatenate([A,B,C_,D],1),np.concatenate([E,F,G,I],1)],0)[...,::-1])
