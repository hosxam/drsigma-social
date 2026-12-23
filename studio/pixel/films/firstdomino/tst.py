from world import *
import time
S=Sc();desk(S,form('Cardiac arrest',strike=12));lamp(S);clutter(S);room(S,1.);S.card((0,.12,-.66),(.46,.46),'paper',sp(DOC['sit'][0]),fl=NOSH)
o=[]
def go(S,c,**k):
    t=time.time();v=shoot(S,c,**k);print(round(time.time()-t,3));o.append(v);return v
go(S,Cam((.28,.62,1.55),(-.02,.42,-.6),330))
c=Cam((0,.62,.18),(0,0,.0),380);v=go(S,c);hand(v,c(fpt(200,RA+30,(0,.003,.02))),sc=.9)
S2=Sc();desk(S2,refl=1);lamp(S2);room(S2,1.)
dom(S2,(0,0,.30),90,tx=face('heart',0),tb=rot180('heart'));dom(S2,(0,0,-.02),0,tx=face('sep',1.));dom(S2,(.02,0,-.32),0,tx=face('lung',1.))
go(S2,Cam((.10,.34,.80),(0,.08,0),330));go(S2,Cam((.0,.17,.42),(0,.15,0),330))
S3=Sc();desk(S3,refl=1);lamp(S3);room(S3,1.);clutter(S3)
for i in range(11):dom(S3,(.12*math.sin(i*.7),0,-.32+i*.066),0 if i<6 else 0,tx=PIP[i],h=(.028,.055,.009))
go(S3,Cam((.18,.17,.62),(0,.04,.05),330))
cv2.imwrite(ME+'t/w.png',np.concatenate(o,1)[...,::-1])
