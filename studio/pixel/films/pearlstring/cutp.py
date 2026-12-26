"""the opened ovary: painted cut face at any scale, every bubble shaded live. ovary units = pixels at scale 1"""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/pearlstring"]
from kit import *
A_O,B_O,TH=114.,80.,math.radians(-32)
CO_,SI_=math.cos(TH),math.sin(TH);C1=(138.,282.)
TQ=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
STR=hx('24081c 42122c 681f3e 8e3450 b05064 cc747e e49c9c f4c4bc fee6da');MED=hx('24061a 460c26 701a34 9c2e44 bf4a56 da6e70 ee9a92 fccabc')
TUN=hx('4a1c30 7e3c4a ae6464 d49486 ecbea6 fae0c8 fff6e6');SID=hx('30121e 5e2c34 8c5048 b47a62 d4a482 ecc8a4 fae4c8 fff6e6')
AQ=hx('082630 0c3e4a 14606a 2a8a8c 54b0a8 8ed2c4 c4ecdc ecfcf2');GRA=hx('5a2440 924862 c47a86 e8aca4 fad6c4 fff2e4');THE=hx('4a0c20 8a2430 c24a3c ea7c4c fcb070')
PEA=hx('4a3c5c 7e6c88 ae9cae d6c4c6 f0e0d6 fcf4ea ffffff ffffff');GLD=hx('5a2404 96480a d0801a f4b430 ffdc6c fff4b8 ffffff');AMB=hx('5a1c02 a0400a e07a14 ffb02c ffdc74 fff8cc');BLB=hx('0a1450 1a34a0 3a68e0 6ca2fa b0d4ff f4fcff')
_N1,_N2,_N3=[noise(2*H,2*W,s,k) for s,k in((3,21),(7,22),(18,23))]
def cl_(v):return np.clip(v,0,.99)
def R_(v,p,d=.9):return ramp(cl_(v),p,d)
# hilum vessels, in ovary units (x right, y down, unrotated screen axes)
VES=[bez([(-150,62),(-96,34),(-60,40),(-30,6)],40),bez([(-30,6),(6,-20),(34,-6),(70,-34)],30),bez([(-34,8),(-20,40),(20,34),(46,20)],30),bez([(-50,22),(-58,0),(-40,-16),(-26,-34)],24)]
VES=[np.array(v,float) for v in VES]
def sd(dx,dy):
    """signed depth under the surface in ovary units (positive inside)"""
    u,w=dx*CO_+dy*SI_,-dx*SI_+dy*CO_;q=np.sqrt((u/A_O)**2+(w/B_O)**2)+1e-6;g=np.sqrt(u*u/A_O**4+w*w/B_O**4)+1e-9;return (1-q)*q/g
def surf(a):
    """surface point (ovary units) and outward normal at ellipse parameter a"""
    u,w=A_O*math.cos(a),B_O*math.sin(a);nu,nw=math.cos(a)/A_O,math.sin(a)/B_O;L=math.hypot(nu,nw);nu/=L;nw/=L;return (u*CO_-w*SI_,u*SI_+w*CO_),(nu*CO_-nw*SI_,nu*SI_+nw*CO_)
def ringpts(n=24,ins=15.5,a0=0.):
    a=np.linspace(0,2*np.pi,2000);P=[];u,w=(A_O-ins)*np.cos(a),(B_O-ins)*np.sin(a);L=np.r_[0,np.cumsum(np.hypot(np.diff(u),np.diff(w)))];q=(np.arange(n)/n+a0)%1*L[-1];u,w=np.interp(q,L,u),np.interp(q,L,w);return np.stack([u*CO_-w*SI_,u*SI_+w*CO_],1)
_r=np.random.default_rng(5)
RP=ringpts();RR=10.2*(1+.13*_r.uniform(-1,1,24));RE=_r.uniform(0,6.28,24)
_T={}
def tex(S,cx,cy,bg=None,side=True,vk=1.):
    k=(S,cx,cy,side,bg is not None)
    if k in _T:return _T[k]
    dx,dy=(X_-cx)/S,(Y_-cy)/S;d=sd(dx,dy);ox,oy=int(cx*0+37),int(41)
    n1,n2,n3=_N1[:H,:W],_N2[oy:oy+H,ox:ox+W],_N3[:H,:W];im=(MAL if bg is None else bg).copy()
    s=sd(dx-3.4,dy-6.4)
    if side:
        o=(s>-1.6/S)&(d<=0);im[o]=(26,6,18);o=(s>0)&(d<=0);im[o]=R_(.62-.052*(s*0+np.clip(-d,0,9))+.05*n1-.0010*(dx+dy),SID)[o]
    # dithered shadow on the backdrop
    sh=(sd(dx-9,dy-16)>0)&(s<=-1.6/S)&(d<=0)&(TQ<.55);im[sh]=(im[sh]*.55).astype(np.uint8)
    w=np.arctan2(dy,dx);fl=np.sin((d*1.15+2.6*n3+1.1*n2)*1.0)*.5+.5*np.sin((dx*.55-dy*.35)+3.4*n3+n2)
    v=.50+.085*fl+.045*n1+.0009*(-dx-dy)-.0022*np.clip(d-30,0,60);im2=R_(v,STR);m=R_(v-.02+.05*np.sin(dx*.3+dy*.5+4*n2),MED);kd=(d-34+7*n3)/18>TQ;im2[kd]=m[kd]
    # little cells of the cortex when we are close
    if S>1.6:
        gx,gy=(dx+1.5*n2)*S/6.,(dy+1.5*n3)*S/4.2;c=((np.floor(gy)%2)*.5+gx)%1-.5;e=gy%1-.5;nuc=(c*c/.05+e*e/.07<1)&(d>6)&(n1>-.6);im2[nuc]=(im2[nuc]*.62+np.array([40,6,70])*.30).astype(np.uint8);bd=((np.abs(e)>.42)|(np.abs(c)>.46))&(TQ<.5)&(d>6);im2[bd]=(im2[bd]*.80).astype(np.uint8)
    for i,P in enumerate(VES):
        dd,_=polyd(dx,dy,[tuple(p) for p in P[::3]]) if isinstance(polyd(dx[:2,:2],dy[:2,:2],[(0,0),(1,1)]),tuple) else (polyd(dx,dy,[tuple(p) for p in P[::3]]),0)
        u_=np.clip(((dx-P[0][0])*(P[-1][0]-P[0][0])+(dy-P[0][1])*(P[-1][1]-P[0][1]))/((P[-1]-P[0])@(P[-1]-P[0])),0,1);r=(4.6,3.4,2.9,2.4)[i]*(1-(.25 if i==0 else .72)*u_);kk=dd<r+1.3/S;im2[kk]=(40,4,20);kk=dd<r;im2[kk]=R_(.80-.62*(dd/r)**2+.10*n1,hx('5a0818 901424 c22c34 e4584c f89078 ffd0b8'))[kk]
    t_=d<3.6+.5*n2;im2[t_]=R_(.56+.24*np.sin(d*4.2*max(1,S*.5)+n2*2)+.12*n1+.1*(d<1.2),TUN)[t_];e=np.abs(d-3.8-.5*n2)<.55/S**.5;im2[e]=(120,48,66)
    f=d>0;im[f]=im2[f];e=(np.abs(d)<.9/S);im[e]=(255,240,220);_T[k]=(im,d);return _T[k]
MAL=None
def malachite():
    """dark green stone, banded like a polished slab"""
    n3,n2=_N3[:H,:W],_N2[:H,:W];q=np.hypot((X_-60)/1.3,Y_-30)*.11+5.2*noise(H,W,42,31)+1.0*n3;b=np.sin(q)*.5+.5*np.sin(q*2.3+1);v=.36+.12*b+.03*_N1[:H,:W]-.0005*(Y_-120)+.16*np.exp(-((X_-60)**2+(Y_-60)**2)/2.6e4);return R_(v,hx('02140f 05231a 083527 0d4a36 156248 23805e 3c9c78'))
MAL=malachite()
def grid(x0,x1,y0,y1):return X_[y0:y1,x0:x1],Y_[y0:y1,x0:x1]
def egg(im,x,y,r,t=0.,gl=1.,lay=True):
    """one egg: glow, crown of little cells, clear coat, gold ball"""
    R=int(r*3.6+3);x0,x1,y0,y1=max(0,int(x-R)),min(W,int(x+R+1)),max(0,int(y-R)),min(H,int(y+R+1))
    if x1<=x0 or y1<=y0:return
    xx,yy=grid(x0,x1,y0,y1);d=np.hypot(xx-x,yy-y);s=im[y0:y1,x0:x1];q=TQ[y0:y1,x0:x1]
    if gl>0:k=np.clip(1-d/(r*3.4),0,1)*.85*gl*(.85+.15*math.sin(t*4))>q;s[k]=(s[k]*.5+np.array([255,206,96])*.5).astype(np.uint8)
    if r>=5:
        a=np.arctan2(yy-y,xx-x)
        if lay:
            n=int(r*1.5);w=.5+.5*np.cos(a*n+t*.4);k=d<r*(1.42+.22*w);s[k]=(96,34,40);k=d<r*(1.34+.20*w);s[k]=ramp(cl_(.42+.5*w-.25*((xx-x)+(yy-y))/(2*r)),hx('a85048 dc8a6a f6bc94 ffe4c4 fff8ea'),.8)[k] if 0 else np.where((w>.32)[...,None],np.array([248,190,150]),np.array([176,92,84])).astype(np.uint8)[k]
        k=d<r*1.22;s[k]=(255,250,232);k=d<r*1.04;s[k]=(110,50,10)
    else:k=d<r+1.2;s[k]=(84,30,10)
    v=.62-.42*((xx-x)*.5+(yy-y)*.62)/r-.25*(d/r)**2;g=GLD[np.clip(np.floor(cl_(v)*7+(q-.5)*.8),0,6).astype(int)];k=d<r;s[k]=g[k]
    if r>=5:k=np.hypot(xx-x-r*.25,yy-y-r*.2)<r*.30;s[k]=(188,100,30);k=np.hypot(xx-x-r*.2,yy-y-r*.15)<r*.16;s[k]=(250,200,120)
    k=np.hypot(xx-x+r*.38,yy-y+r*.40)<max(.8,r*.20);s[k]=(255,255,244)
def bub(im,x,y,r,t=0.,ea=1.2,eg=1.,pearl=0.,S=1.,open_=None,dim=0.,al=1.,wob=0.,gl=1.):
    """a bubble (follicle) in screen pixels; open_ = (angle, half width rad) gap in the wall"""
    if r<1.2:
        return
    R=int(r+4);x0,x1,y0,y1=max(0,int(x-R)),min(W,int(x+R+2)),max(0,int(y-R)),min(H,int(y+R+2))
    if x1<=x0 or y1<=y0:return
    xx,yy=grid(x0,x1,y0,y1);dx,dy=xx-x,yy-y;d=np.hypot(dx,dy);a=np.arctan2(dy,dx);s=im[y0:y1,x0:x1];q=TQ[y0:y1,x0:x1]
    if wob:d=d*(1+wob*np.sin(a*3+t*5))
    gap=np.zeros(d.shape,bool)
    if open_:gap=(np.abs((a-open_[0]+np.pi)%(2*np.pi)-np.pi)<open_[1])&(d>r*.62)
    P=lambda v,p:p[np.clip(np.floor(cl_(v)*len(p)+(q-.5)*.85),0,len(p)-1).astype(int)]
    if r<4.6:
        k=d<r+1.1;s[k]=(70,14,40);k=d<r;s[k]=P(.52-.4*(dx+dy)/(2.*r),GRA)[k];k=d<max(1.1,r*.45);s[k]=(255,196,70);return
    u=al>q;k=(d<r+1.3)&~gap&u;s[k]=(44,6,30);th=max(1.3,.09*r);gw=max(2.0,.17*r);lt=(dx*.55+dy*.75)/r
    k=(d<r)&~gap&u;s[k]=P(.55-.30*lt,THE)[k];ri=r-th;be=np.sin(a*max(10,int(r*1.25)))*np.where(((ri-d)/max(1.8,gw/2.)).astype(int)%2==0,1,-1) if r>13 else 0*d
    k=(d<ri)&~gap&u;s[k]=P(.66-.24*lt+.16*be,GRA)[k];rf=ri-gw
    k=(d<rf+1)&u;s[k]=(20,20,44);k=(d<rf)&u;z=d/rf;v=.30+.34*lt*z+.10*(1-z)+.24*np.clip((z-.72)/.28,0,1)*(lt>0)-.10*dim+.02*np.sin(dx*.5+dy*.8);s[k]=P(v,AQ)[k]
    if eg>0 and pearl<.6:
        er=max(2.6,.19*r) if r<20 else .165*r;ex,ey=x+math.cos(ea)*(rf-er*1.35),y+math.sin(ea)*(rf-er*1.35)
        if r>13:k=(np.hypot(xx-ex,yy-ey)<er*2.1)&(d<rf);s[k]=P(.60-.2*lt+.2*np.sin(xx*1.9)*np.sin(yy*1.9),GRA)[k]
        egg(im,ex+.4*math.sin(t*2+ea),ey+.4*math.cos(t*1.7+ea),er,t,(1-dim*.6)*gl,False)
    if pearl>0:
        k=(d<r*lp(.72,1.,min(1,pearl)))&(pearl>q);n=np.sqrt(np.clip(1-(d/r)**2,0,1));v=.18+.62*np.clip(-lt*.72+n*.62,0,1)+.18*np.clip(lt*z*1.2-.55,0,1);c=P(v,PEA).astype(float);hu=np.sin(a+d/r*3.4);c+=np.where((hu>.35)[...,None],np.array([10,-12,2]),0)+np.where((hu<-.45)[...,None],np.array([-16,4,12]),0);s[k]=np.clip(c,0,255).astype(np.uint8)[k];k=np.hypot(dx+r*.34,dy+r*.40)<r*.20;s[k&(pearl>q)]=(255,255,255)
    else:
        k=(np.abs(d-rf*.74)<max(.6,rf*.055))&(a>-2.75)&(a<-1.75);s[k]=(255,255,255)
        if r>16:k=np.hypot(dx-rf*.40,dy-rf*.52)<rf*.07;s[k]=(214,250,240)
def bead(im,x,y,r,p,hexa=False,a=0.):
    x0,x1,y0,y1=max(0,int(x-r-2)),min(W,int(x+r+3)),max(0,int(y-r-2)),min(H,int(y+r+3))
    if x1<=x0 or y1<=y0:return
    xx,yy=grid(x0,x1,y0,y1);dx,dy=xx-x,yy-y;s=im[y0:y1,x0:x1]
    if hexa:d=np.max([np.abs(dx*math.cos(a+i*math.pi/3)+dy*math.sin(a+i*math.pi/3)) for i in range(3)],0)*1.05
    else:d=np.hypot(dx,dy)
    s[d<r+1.2]=p[0]//2;k=d<r;v=.60-.45*(dx*.5+dy*.7)/r-.2*(d/r)**2;s[k]=p[np.clip(np.floor(cl_(v)*len(p)+(TQ[y0:y1,x0:x1]-.5)*.8),0,len(p)-1).astype(int)][k];s[np.hypot(dx+r*.35,dy+r*.4)<max(.75,r*.24)]=(255,255,250)
if __name__=='__main__':
    import time
    im,d=tex(1.,*C1);im=im.copy();t=time.time()
    for i,(p,r) in enumerate(zip(RP,RR)):bub(im,C1[0]+p[0],C1[1]+p[1],r,0,RE[i])
    print('24 bub',time.time()-t);b=tex(1.,*C1)[0].copy()
    for i,(p,r) in enumerate(zip(RP,RR)):bub(b,C1[0]+p[0],C1[1]+p[1],r,0,RE[i],pearl=1.)
    s,n=surf(-1.);bub(b,C1[0]+s[0]-n[0]*18,C1[1]+s[1]-n[1]*18,36,0,1.9)
    t=time.time();c=tex(2.7,175,330)[0].copy();print('tex',time.time()-t)
    for i,(p,r) in enumerate(zip(RP,RR)):bub(c,175+2.7*p[0],330+2.7*p[1],r*2.7,0,RE[i])
    for i in range(20):bead(c,20+i*13,300+20*math.sin(i),5+i%3,AMB);bead(c,20+i*13,340+20*math.sin(i),6,BLB,True,i)
    cv2.imwrite('/home/claude/px/vid/pearlstring/t/c.png',cv2.resize(np.concatenate([im,b,c],1),None,fx=2,fy=2,interpolation=0)[...,::-1])
