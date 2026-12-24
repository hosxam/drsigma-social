from dset import *
import dset
dset.AO=3
CR_=camera(0,5,205,(0,.05,0));L=[]
for tw in((0,0),(40,-40),(-140,140)):
    P=runP(1,x=0,z=.25,ry=66,look=14);P.update(twL=float(tw[0]),twR=float(tw[1]));q=shot(nur_(P,1/8,1.8),CR_,(('fskinN',dict(brow=.5,mouth=.3)),),w=300,aon=3);L.append(q['im'][90:360])
cv2.imwrite(D0+'t/tw.png',np.concatenate(L,1)[...,::-1])
