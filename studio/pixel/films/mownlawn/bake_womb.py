"""womb, its neck and the vaginal canal, opened from the front, on its own (no body around it); the canal runs out of the frame"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mownlawn')
from pr3 import *
import film3 as F3
AD='/home/claude/px/vid/mownlawn/a/';ramp=F3.ramp;lp=lambda a,b,k:a+(b-a)*k
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff');CUT=hx('300a1c 5a1628 86283a ae4448 cc625a e08470 f0a68a fac8aa ffe4cc fff6ea')
CAV=hx('240414 4a0a24 741634 9e2a44 c44858 de6e70 f29a90 fcc4b4 ffe6da fffaf4');VG=hx('4a1038 7c1e54 ae3c72 d8648e f08ca6 fcb0bc ffd0d0 ffe8e4 fffaf6');OV=hx('3a2a2a 645048 8e7666 b29a84 ccb8a0 e2d2bc f0e6d4 faf4e8 ffffff')
W_,H_=300,520;SC=50.;CX,CY=0.,-1.35
s=S();s.ell((0,1.75,0),(1.36,1.14,1.0),1,0);s.cone((0,1.5,0),(0,-.25,0),1.08,.58,1,0,.5);s.cone((0,-.2,0),(0,-1.0,0),.56,.62,1,0,.3)
s.cone((0,-1.15,0),(0,-7.5,0),1.18,1.10,1,0,.35)
for sg in(-1,1):
    s.chain([(sg*1.05,2.22,-.05),(sg*1.5,2.42,-.1),(sg*2.0,2.34,-.15),(sg*2.35,1.92,-.2),(sg*2.36,1.5,-.2)],[.26,.15,.14,.17,.22],1,0,.18)
    r=np.random.default_rng(5+sg)
    for i in range(8):a=-1+2*i/7;s.chain([(sg*(2.34+.12*a),1.54,-.2),(sg*(2.32+.30*a),1.26,-.15+.1*(i%2)),(sg*(2.28+.40*a),1.04+.08*r.random(),-.1)],[.11,.08,.05],4,0,.06)
    s.ell((sg*1.86,1.36,-.45),(.36,.25,.22),5,0,0,0,(0,0,25*sg));s.chain([(sg*1.1,1.75,-.35),(sg*1.55,1.48,-.42)],[.10,.08],1,0,.1)
s.box((0,-2,2.),(6,9,2.0),.02,1,0,0,1)
s.cone((-.55,2.28,0),(0,.6,0),.18,.15,1,0,0,1);s.cone((.55,2.28,0),(0,.6,0),.18,.15,1,0,0,1);s.cone((-.55,2.26,0),(.55,2.26,0),.17,.17,1,0,.06,1);s.cone((0,2.1,0),(0,.8,0),.36,.14,1,0,.06,1)
s.cone((0,.8,0),(0,-.6,0),.14,.09,1,0,.1,1);s.cone((0,-.6,0),(0,-1.7,0),.09,.13,1,0,.05,1)
# the canal: wraps round the neck of the womb, then runs down
for sg in(-1,1):s.cone((sg*.86,-.98,0),(sg*.60,-1.95,0),.13,.26,1,0,.05,1)
s.cone((0,-2.2,0),(0,-7.8,0),.62,.58,1,0,.12,1)
o=s.render(W_,H_,CX,CY,SC,7,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.4,7)
face=(m==1)&(z>-.035)&(o['N'][...,2]>.93);cav=(m==1)&~face&(z<0)&(y>-1.0)&(np.abs(x)<.95)&(y<2.6)&(np.abs(x)<.34+.42*np.clip(y-.5,0,2));cav|=(m==1)&~face&(np.abs(x)<.2)&(y<=.5)&(y>-1.46);vg=(m==1)&~face&~cav&(y<=-.6)&(z<0)&(np.abs(x)<1.0)
m2=m.copy();m2[face]=2;m2[cav]=3;m2[vg]=6;o['m']=m2;e=np.sqrt((x/1.4)**2+((y-1.6)/1.5)**2);a=np.arctan2(y-1.6,x)
ti=np.where(y>-.9,.075*np.sin(e*28+1.6*np.sin(a*6)+n2*.9)+.03*np.sin(a*34+e*9),.06*np.sin(np.abs(x)*34+n2*.6)+.03)+.04*n1
rug=np.sin(y*15+2.2*np.cos(x*2.2)+n2*.7)     # cross folds of the canal lining
dc=cv2.distanceTransform((~(vg|cav)).astype(np.uint8),cv2.DIST_L2,3);lin=face&(dc<3.4)
im,M=shade(o,{1:(UT,.40,1.04),2:(CUT,0,.82),3:(CAV,.12,.95),4:(UT,.5,1.08),5:(OV,.25,.95),6:(VG,.22,.90)},dz=.8,edge=.25,bump=np.where(vg,.030*rug+.006*n3,np.where(cav,.010*n3,0)),tint=np.where(face,ti,np.where(vg,.10*rug+.05,np.where(cav,.05*n3,.03*np.sin(x*9+n2)))))
im[lin]=ramp(np.clip(.70-.06*dc+.08*n1,0,.99),hx('8a2458 c04c78 e8889c fab0b8 ffd8d4 fff2ee'),.8)[lin];k=face&(np.abs(dc-4)<.6);im[k]=(96,22,50)
px=lambda X,Y:((X-CX)*SC+W_/2,H_/2-(Y-CY)*SC);pickle.dump(dict(im=rgba(im,M),vg=vg,wall=px(.70,-3.6),mid=px(0,-3.6),top=px(0,2.2)),open(AD+'womb.pkl','wb'));show([rgba(im,M)],D+'t/womb.png',k=1.7,bg=(40,26,70))
