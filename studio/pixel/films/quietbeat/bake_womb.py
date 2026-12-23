"""isolated womb, front half taken away; a big opened ovary on the right with its yellow body; lining painted by thickness"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller');sys.path.insert(0,'/home/claude/px/mesh')
from pr3 import *
import film3 as F3
AD='/home/claude/px/vid/quietbeat/a/';ramp=F3.ramp;lp=lambda a,b,k:a+(b-a)*k
UT=hx('2a0a14 4c1420 782434 9e3a40 c0584e d87a62 eca07e f8c4a0 fee0c4 fff4e4 ffffff')
CUT=hx('3a1014 6a2424 963c34 b85a48 d27c60 e49c7c f2ba9a fad6ba ffecd8 fffaf0')
CAV=hx('1a0610 300a1c 4c1228 6a1e34 8a3040 a84a50')
OV=hx('3c2c34 645058 8e7880 b29ca0 ccbab8 e2d4ce f0e8de faf6ec ffffff')
YB=hx('5a2c04 8c5008 bc7c10 e0a824 f6cc4c ffe688 fff6c8 ffffff')
OCUT=hx('4a2030 7a3c4c a4606a c4868a dcaaa6 eeccc4 f8e4da fff6f0')
W_,H_=300,520;SC=56.;CX,CY=.38,.10
OX,OY=2.16,.98
def build():
    s=S();s.ell((0,1.45,0),(1.50,1.22,1.05),1,0);s.cone((0,1.2,0),(0,-.55,0),1.18,.60,1,0,.5);s.cone((0,-.5,0),(0,-1.5,0),.58,.70,1,0,.35);s.ell((0,-1.72,0),(.74,.36,.66),1,0,.2)
    for sg in(-1,1):
        s.chain([(sg*1.12,2.02,-.05),(sg*1.5,2.32,-.1),(sg*1.95,2.42,-.15),(sg*2.45,2.22,-.2),(sg*2.72,1.80,-.2)],[.28,.17,.15,.18,.23],1,0,.18)
        r=np.random.default_rng(15+sg)
        for i in range(9):a=-1+2*i/8;s.chain([(sg*(2.72+.12*a),1.82,-.2),(sg*(2.74+.28*a),1.56,-.15+.1*(i%2)),(sg*(2.72+.36*a),1.36+.08*r.random(),-.1)],[.11,.085,.055],4,0,.06)
        s.ell((sg*OX,OY,.0),(.66,.46,.42),5,0,0,0,(0,0,18*sg));s.chain([(sg*1.1,1.35,-.2),(sg*1.4,1.12,-.15),(sg*1.66,1.0,-.1)],[.12,.09,.10],1,0,.1)
    s.box((0,0,2.),(5,5,2.0),.02,1,0,0,1)
    z=0.0
    s.cone((-.70,2.02,z),(0,.30,z),.24,.18,1,0,.0,1);s.cone((.70,2.02,z),(0,.30,z),.24,.18,1,0,.0,1);s.cone((-.70,2.0,z),(.70,2.0,z),.24,.24,1,0,.06,1);s.cone((0,1.85,z),(0,.5,z),.50,.20,1,0,.06,1);s.cone((-.34,1.8,z),(.34,1.8,z),.38,.38,1,0,.05,1)
    s.cone((0,.45,z),(0,-.4,z),.19,.10,1,0,.10,1);s.cone((0,-.4,z),(0,-1.3,z),.10,.13,1,0,.1,1);s.cone((0,-1.3,z),(0,-2.4,z),.12,.14,1,0,.06,1)
    return s
def main():
    o=build().render(W_,H_,CX,CY,SC,6,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.4,7);yy,xx=np.mgrid[0:H_,0:W_]
    flat=(z>-.035)&(o['N'][...,2]>.93);face=(m==1)&flat;cav=(m==1)&~face&(z<-.0)&(((np.abs(x)<1.15)&(y>.2)&(y<2.45)&(np.abs(x)<.42+.46*np.clip(y-.2,0,2)))|((np.abs(x)<.32)&(y<=.2)));cav|=(m==1)&(np.abs(x)<.15)&(y<-1.8)
    ocut=(m==5)&flat;m2=m.copy();m2[face&~cav]=2;face&=~cav;m2[cav]=3;m2[ocut]=6;o['m']=m2
    e=np.sqrt((x/1.4)**2+((y-1.4)/1.5)**2);a=np.arctan2(y-1.4,x);ti=.075*np.sin(e*30+1.6*np.sin(a*6)+n2*.9)+.03*np.sin(a*34+e*9)+.04*n1;cx=face&(y<-.75);ti=np.where(cx,.05*np.sin(np.abs(x)*40+n2)+.05+.03*n1,ti)
    # ovary on the right: local coordinates
    def loc(sg):
        c,s_=math.cos(math.radians(18*sg)),math.sin(math.radians(18*sg));dx,dy=x-sg*OX,y-OY;return (dx*c+dy*s_)/.66,(-dx*s_+dy*c)/.46
    ti=np.where(ocut,.06*n1+.05*n2,ti)
    im,M=shade(o,{1:(UT,.40,1.04),2:(CUT,0,.80),3:(CAV,.10,.95),4:(UT,.5,1.08),5:(OV,.25,.95),6:(OCUT,0,.86)},dz=.8,edge=.25,bump=np.where(cav,.010*n3,0),tint=np.where(face|ocut,ti,np.where(cav,.05*n3,.03*np.sin(x*9+n2))))
    out=rgba(im,M)
    r=np.random.default_rng(4);cl_=None
    for sg in(1,-1):
        u,v=loc(sg);k0=ocut&(x*sg>0);rr=np.hypot(u,v);rim=k0&(rr>.86);out[rim,:3]=ramp(np.clip(.78+.1*n1-.2*(rr-.86)/.14,0,.99),OV,.8)[rim]
        for i in range(60):          # small resting follicles
            aa=r.uniform(0,6.28);q=r.uniform(.45,.80);cxx,cyy=q*math.cos(aa),q*math.sin(aa);R=r.uniform(.05,.10);d=np.hypot((u-cxx)*.66,(v-cyy)*.46)/(R*.55)
            if sg>0 and math.hypot(cxx+.12,cyy)<.70:continue
            k=k0&(d<1.25);out[k,:3]=(110,44,66);k=k0&(d<1);out[k,:3]=ramp(np.clip(.85-.35*d,0,.99),hx('8a3c58 c8787e f0b4a2 ffe2cc'),.6)[k]
        if sg>0:                     # the yellow body
            px_,py_=(u+.12)*.66,v*.46;R=np.hypot(px_,py_);th=np.arctan2(py_,px_);rad=.33*(1+.07*np.sin(th*9+1)+.05*np.sin(th*5));k=k0&(R<rad+.03);out[k,:3]=(92,34,20);k=k0&(R<rad);w=.62+.16*np.sin(th*18+R*24)+.07*n1-.35*np.clip((R/rad-.75)/.25,0,1)+.18*(-px_+py_)/.33;out[k,:3]=ramp(np.clip(w,0,.99),YB,.8)[k];k=k0&(R<.115*(1+.2*np.sin(th*6)));out[k,:3]=ramp(np.clip(.45+.1*n1,0,.99),hx('7a2430 a84440 d07858 f0b080'),.8)[k];cl_=k0&(R<rad)
    body=cav&(y>.28);d=cv2.distanceTransform(cav.astype(np.uint8),cv2.DIST_L2,5);d=d+1.1*n3*(d>1);dm=float(d[body].max());can=cav&(y<=.28)
    k=can&(d<3);out[k,:3]=ramp(np.clip(.62+.12*np.sin(yy*1.3)+.06*n1,0,.99),hx('7a2434 b04c54 d88470 f4b496 ffe0c4'),.8)[k]
    # plush lining: tufts that stand on the wall
    LN=hx('6a0e30 981c44 c03858 dc5c6c f08484 fcb0a0 ffd4c0 fff0e0');L=[];ang=np.arctan2(y-1.35,x)
    gy,gx=np.gradient(cv2.GaussianBlur(d.astype(np.float32),(0,0),2));lt=-gx*.5-gy*.6
    tuft=np.sin(ang*52+.9*np.sin(d*.5)+n2*.6);env=np.clip((y-.18)/.75,.10,1)
    for i in range(16):
        q=i/15;base=lp(2.4,24,q);im2=out.copy();th=(base+q*2.2*tuft)*env;k=body&(d<th);f=d/np.maximum(th,1e-3);v=.40+.32*f+.13*tuft*(f>.15)+.35*lt+.06*n1;im2[k,:3]=ramp(np.clip(v,0,.99),LN,.8)[k];e_=k&(d>th-1.5);im2[e_,:3]=(255,232,208);e2=body&~k&(d<th+2);im2[e2,:3]=(30,6,20);k2=k&(tuft<-.88)&(f>.1)&(f<.9);im2[k2,:3]=(122,20,56);b=face&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);im2[b,:3]=(110,22,40);L.append(im2)
    px=lambda X,Y:((X-CX)*SC+W_/2,H_/2-(Y-CY)*SC)
    pickle.dump(dict(im=L,cav=cav,body=body,can=can,d=d.astype(np.float32),env=env.astype(np.float32),cl=cl_,fund=px(0,2.1),ov=px(OX-.08,OY),osi=px(0,.2),ose=px(0,-2.05),mid=px(0,1.4),tubeR=px(1.12,2.02)),open(AD+'womb.pkl','wb'));show([L[0],L[8],L[15]],'/home/claude/px/vid/quietbeat/t/womb.png',k=2,bg=(12,46,60));print(dm,px(OX,OY),px(0,1.4))
if __name__=='__main__':main()
