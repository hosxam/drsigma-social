"""isolated womb, front half taken away, small (after menopause); lining painted by thickness"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller');sys.path.insert(0,'/home/claude/px/mesh')
from pr3 import *
import film3 as F3
AD='/home/claude/px/vid/onedrop/a/';ramp=F3.ramp
UT=hx('1e0618 3c0c28 641a3a 8c2e4a b04a5a cc6a6a e08e80 f0b29c fad2bc ffeadc ffffff')
CUT=hx('2a0a1c 541830 802e44 a84a56 c66a68 dc8e80 ecb09a f8cfb6 ffe6d2 fff6ec')
CAV=hx('14040e 2a0818 460e24 661a30 86303e a44c50')
OV=hx('3a2a2a 645048 8e7666 b29a84 ccb8a0 e2d2bc f0e6d4 faf4e8 ffffff')
LN=hx('5a1030 8c1e3c b8344a da5458 ee7c70 faa68e ffd0b4 fff0dc')
W_,H_=300,520;SC=62.;CX,CY=0.,.35
def build():
    s=S();s.ell((0,1.55,0),(1.42,1.18,1.0),1,0);s.cone((0,1.3,0),(0,-.55,0),1.12,.56,1,0,.5);s.cone((0,-.5,0),(0,-1.5,0),.54,.66,1,0,.35);s.ell((0,-1.72,0),(.70,.36,.62),1,0,.2)
    for sg in(-1,1):
        s.chain([(sg*1.10,2.02,-.05),(sg*1.5,2.20,-.1),(sg*1.95,2.12,-.15),(sg*2.25,1.72,-.2),(sg*2.22,1.32,-.2)],[.26,.15,.14,.17,.22],1,0,.18)
        r=np.random.default_rng(5+sg)
        for i in range(8):a=-1+2*i/7;s.chain([(sg*(2.22+.12*a),1.36,-.2),(sg*(2.20+.30*a),1.08,-.15+.1*(i%2)),(sg*(2.16+.40*a),.86+.08*r.random(),-.1)],[.11,.08,.05],4,0,.06)
        s.ell((sg*1.78,1.18,-.45),(.34,.24,.22),5,0,0,0,(0,0,25*sg));s.chain([(sg*1.1,1.55,-.35),(sg*1.5,1.30,-.42)],[.10,.08],1,0,.1)
    s.box((0,0,2.),(5,5,2.0),.02,1,0,0,1)
    z=0.0
    s.cone((-.62,2.12,z),(0,.35,z),.20,.17,1,0,.0,1);s.cone((.62,2.12,z),(0,.35,z),.20,.17,1,0,.0,1);s.cone((-.62,2.10,z),(.62,2.10,z),.20,.20,1,0,.06,1);s.cone((0,1.95,z),(0,.6,z),.42,.16,1,0,.06,1);s.cone((-.3,1.95,z),(.3,1.95,z),.32,.32,1,0,.05,1)
    s.cone((0,.45,z),(0,-.4,z),.17,.09,1,0,.10,1);s.cone((0,-.4,z),(0,-1.3,z),.09,.13,1,0,.1,1);s.cone((0,-1.3,z),(0,-2.4,z),.12,.14,1,0,.06,1)
    return s
def main():
    o=build().render(W_,H_,CX,CY,SC,6,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.4,7)
    face=(m==1)&(z>-.035)&(o['N'][...,2]>.93);cav=(m==1)&~face&(z<-.0)&(((np.abs(x)<1.0)&(y>.2)&(y<2.45)&(np.abs(x)<.36+.42*np.clip(y-.2,0,2)))|((np.abs(x)<.30)&(y<=.2)))
    cav|=(m==1)&(np.abs(x)<.15)&(y<-1.8)
    m2=m.copy();m2[face&~cav]=2;face&=~cav;m2[cav]=3;o['m']=m2
    e=np.sqrt((x/1.4)**2+((y-1.4)/1.5)**2);a=np.arctan2(y-1.4,x);ti=.075*np.sin(e*30+1.6*np.sin(a*6)+n2*.9)+.03*np.sin(a*34+e*9)+.04*n1
    cx=face&(y<-.75);ti=np.where(cx,.05*np.sin(np.abs(x)*40+n2)+.05+.03*n1,ti)
    im,M=shade(o,{1:(UT,.40,1.04),2:(CUT,0,.80),3:(CAV,.10,.95),4:(UT,.5,1.08),5:(OV,.25,.95)},dz=.8,edge=.25,bump=np.where(cav,.010*n3,0),tint=np.where(face,ti,np.where(cav,.05*n3,.03*np.sin(x*9+n2))))
    out=rgba(im,M);yy,xx=np.mgrid[0:H_,0:W_]
    body=cav&(y>.30);d=cv2.distanceTransform(cav.astype(np.uint8),cv2.DIST_L2,5);d=d+1.0*n3*(d>1);dm=float(d[body].max())
    can=cav&(y<=.30)
    # neck canal: pale ribbed lining
    k=can&(d<3);out[k,:3]=ramp(np.clip(.62+.12*np.sin(yy*1.3)+.06*n1,0,.99),hx('6a2038 a04458 cc7078 eca094 ffd2be'),.8)[k]
    L=[]
    for i in range(14):
        th=lp(3.2,20,i/13);im2=out.copy();th=th*np.clip((y-.18)/.75,.12,1);k=body&(d<th);v=.80-.52*(d/th)+.10*n1-.10*((yy-xx*.2)%7<1.2)*(th>8)+.10*np.sin(a*26+n2);q=ramp(np.clip(1-v,0,.99),LN,.9);im2[k,:3]=q[k];e_=k&(d>th-1.4);im2[e_,:3]=(255,224,196);b=face&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);im2[b,:3]=(96,18,44);L.append(im2)
    px=lambda X,Y:((X-CX)*SC+W_/2,H_/2-(Y-CY)*SC)
    pickle.dump(dict(im=L,cav=cav,body=body,can=can,d=d,fund=px(0,2.2),osi=px(0,-.4),ose=px(0,-2.05),mid=px(0,1.5),cerv=px(0,-1.6)),open(AD+'womb.pkl','wb'));show([L[0],L[6],L[13]],'/home/claude/px/vid/onedrop/t/womb.png',k=1.7,bg=(12,40,36));print(dm,px(0,-2.05))
lp=lambda a,b,k:a+(b-a)*k
if __name__=='__main__':main()
