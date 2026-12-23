"""womb and left tube opened from the front, one continuous channel (cm units, same proportions as the mesh)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller');sys.path.insert(0,'/home/claude/px/mesh')
from pr3 import *
import film3 as F3
AD='/home/claude/px/vid/quietcell/a/'
ramp=F3.ramp
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff')
CUT=hx('300a1c 5a1628 86283a ae4448 cc625a e08470 f0a68a fac8aa ffe4cc fff6ea')
CAV=hx('240414 4a0a24 741634 9e2a44 c44858 de6e70 f29a90 fcc4b4 ffe6da fffaf4')
OV=hx('342420 5e443a 8a6a56 b08e72 ccac8c e0c6a6 f0dcc0 faeeda fffaf0 ffffff')
OP=np.array
TP=OP([(2.45,8.95),(3.04,8.97),(3.84,9.37),(4.84,9.97),(6.04,10.27),(7.24,9.97),(8.04,9.07),(8.24,7.87),(7.74,6.87)])
def crv(P,n=60,s=1.6):
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(2)],1),(s,0),mode='nearest')
TC=crv(TP);U=np.linspace(0,1,60)
RO=np.interp(U,[0,.15,.3,.5,.7,.95,1],[.42,.36,.38,.52,.64,.70,.86]);RI=np.interp(U,[0,.15,.3,.5,.7,.95,1],[.10,.11,.14,.26,.36,.42,.62])
CX,CY,SC,W_,H_=.45,7.1,18.,300,520
def px(x,y):return (np.asarray(x)-CX)*SC+W_/2,H_/2-(np.asarray(y)-CY)*SC
def build():
    s=S();s.ell((.45,9.05,0),(2.05,1.55,1.5),1,0);s.cone((.45,8.6,0),(.4,5.6,0),1.55,.98,1,0,.6);s.cone((.4,5.6,0),(.4,4.4,0),.98,1.30,1,0,.5);s.ell((.4,4.05,0),(1.42,.75,1.3),1,0,.3)
    for sg,P in((1,TC),(-1,TC*[-1,1]+[.9,0])):
        for i in range(0,59,2):s.cone((*P[i],0),(*P[min(59,i+2)],0),RO[i],RO[min(59,i+2)],1,0,.12)
    for sg in(1,-1):
        c,t=TC[-1],TC[-1]-TC[-4];t=t/np.linalg.norm(t);n=OP([-t[1],t[0]]);r=np.random.default_rng(4 if sg>0 else 9);F_=lambda q:(q[0] if sg>0 else .9-q[0],q[1])
        for i in range(11):
            q=-1+2*i/10;d=n*q;L=r.uniform(1.0,1.55);z=-.42-.25*(i%2);a=c+d*.72;b=a+d*.55+t*.35*L;e=b+t*.55*L-d*.10*L;s.chain([(*F_(a),z),(*F_(b),z*1.2),(*F_(e),z)],[.27,.21,.12],4,0,.12)
        s.ell((*F_((6.05,7.05)),-1.05),(1.55,.95,.95),5,0,0,0,(0,0,-22*sg));s.chain([(*F_((2.2,7.9)),-.3),(*F_((3.4,7.35)),-.3),(*F_((4.7,7.25)),-.6)],[.24,.2,.24],1,0,.1)
    s.box((3,7,3.0),(9,9,3.0),.02,1,0,0,1)
    # channel
    s.ell((.45,8.75,0),(1.05,.85,.42),1,0,.0,1);s.cone((.45,8.6,0),(.42,5.7,0),.46,.17,1,0,.25,1);s.cone((.42,5.7,0),(.4,3.0,0),.19,.18,1,0,.1,1)
    P=np.concatenate([[[1.0,8.95]],TC]);R=np.r_[.22,RI]
    for i in range(0,60,2):s.cone((*P[i],0),(*P[min(60,i+2)],0),R[i],R[min(60,i+2)],1,0,.06,1)
    P=P*[-1,1]+[.9,0]
    for i in range(0,60,2):s.cone((*P[i],0),(*P[min(60,i+2)],0),R[i],R[min(60,i+2)],1,0,.06,1)
    return s
def main():
    o=build().render(W_,H_,CX,CY,SC,9,.6);P=o['P'];x,y,z=P[...,0],P[...,1],P[...,2];m=o['m'];n1=noise(H_,W_,1.3,3,3.);n2=noise(H_,W_,8,5);n3=noise(H_,W_,2.4,7)
    face=(m==1)&(z>-.035)&(o['N'][...,2]>.93);yy,xx=np.mgrid[0:H_,0:W_].astype(float)
    pp=np.stack(px(TC[:,0],TC[:,1]),1);dt,Tt=F3.polyd(np.where(xx<150,300-xx,xx),yy,pp);dl=np.minimum(dt/SC/np.interp(Tt,U,RO),9)
    inb=(((x-.45)/1.9)**2+((y-8.95)/1.5)**2<1)|((np.abs(x-.42)<1.4)&(y<9))
    cav=(m==1)&~face&(z<0)&((((x-.45)/1.12)**2+((y-8.75)/.92)**2<1.05)|((np.abs(x-.43)<.62)&(y<8.6))|(dt/SC<np.interp(Tt,U,RI)*1.1+.03))
    m2=m.copy();m2[face]=2;m2[cav]=3;o['m']=m2
    e=np.sqrt(((x-.45)/2.0)**2+((y-8.6)/2.1)**2);a=np.arctan2(y-8.6,x-.45);ti=np.where(dt/SC<np.interp(Tt,U,RO)*1.02,.10*np.sin(dt*2.0+n2)+.05*np.sin(Tt*300),.075*np.sin(e*26+1.6*np.sin(a*7)+n2*.9)+.03*np.sin(a*30+e*9))+.04*n1
    # soft pink lining rim next to the channel
    dc=cv2.distanceTransform((~cav).astype(np.uint8),cv2.DIST_L2,3);lin=face&(dc<3.2)
    fold=.13*np.sin(dt*2.3)*(Tt>.25)+.03*np.sin(Tt*260+dt)
    im,M=shade(o,{1:(UT,.40,1.04),2:(CUT,0,.80),3:(CAV,.22,.98),4:(UT,.5,1.08),5:(OV,.2,.95)},dz=.8,edge=.25,bump=np.where(cav,.010*n3+.004*n1,0),tint=np.where(face,ti,np.where(cav,.05*n3+fold*(dt<10)*(np.abs(x-.45)>2.15),.03*np.sin(x*9+n2))))
    im[lin]=ramp(np.clip(.66-.07*dc+.08*n1,0,.99),hx('8a2444 c04c60 e88088 fab0a8 ffd8cc fff2ea'),.8)[lin];k=face&(np.abs(dc-3.8)<.6);im[k]=(96,22,44)
    out=rgba(im,M);pickle.dump(dict(im=out,tube=pp,cav=cav),open(AD+'cutw.pkl','wb'));show([out],'/home/claude/px/vid/quietcell/t/cut.png',k=2.4)
if __name__=='__main__':main()
