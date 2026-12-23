from cot import *
import time;t=time.time();o=[]
# face
for l,sm,hd in((.3,0,(-58,4,0)),(.0,.7,(-62,10,0))):
    S,I=build(bedpose(0,hd),lid=l,smile=sm,M=ML,T=TB_);cot(S,toy=False);h=I['X'](I['J']('head',[0,7.2,.6]));d,q=shot(S,92,h,300,520,R=rot(-8,14),lid=l,smile=sm);im=tintT(d,.4 if sm==0 else 0);im[d['pid']==255]=(40,90,96);o.append(im)
# foot: standing sole view. lying on back, look from the foot end
RF=rot(-62,16)
P=bedpose(0);P.update(ftR=(wd(.12,.98,.12),wd(-.98,.12,.1)),toeR=4,llR=wd(.98,-.16,.05),ulR=wd(.96,.16,.2))
for press in(0,1):
    S,I=build(P,lid=.5,M=ML,T=TB_,foot_n=2);cot(S,toy=False);b=I['X'](I['J']('toe2-1.R'));h=I['X'](I['J']('foot.R'));c=(b+h)/2
    if press:ahand(S,'R',b+np.array([.30,-.25,.1]),'finger2-3.R',(-.75,.25,-.6),(.45,.85,.1),(-.8,.35,-.5),curl=[25,10,60,70,75])
    d,q=shot(S,110,c,300,520,R=RF,lid=.5);im=tintT(d,.4);im[d['pid']==255]=(40,90,96);o.append(im)
print(time.time()-t);cv2.imwrite('a/t3.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
