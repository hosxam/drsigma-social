"""small drawing helpers shared with an earlier film (arrow, tick, ring, cord)"""
from kit import *
X,Y=X_,Y_;RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(20,12,26);TEAL=(60,214,190);GOL=(255,196,84);HOT=(255,86,96)
def arr(v,x,y,dx,dy,s=1.,c=GOL):
    n=math.hypot(dx,dy);u=np.array([dx,dy])/n;w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=[p,p-u*9*s+w*8*s,p-u*9*s+w*3.2*s,p-u*24*s+w*3.2*s,p-u*24*s-w*3.2*s,p-u*9*s-w*3.2*s,p-u*9*s-w*8*s];q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,True,OL,4);cv2.fillPoly(v,q,c)
def tick(v,x,y,q,c=TEAL,s=1.):
    if q<=0:return
    P=[(int(x),int(y+6*s)),(int(x+6*s),int(y+13*s)),(int(x+18*s),int(y-3*s))]
    for w,cc in((9,OL),(5,c)):
        cv2.line(v,P[0],P[1],cc,w)
        if q>.5:cv2.line(v,P[1],P[2],cc,w)
def ring(v,p,r,t,c=GOL,ry=None):
    r=r+2.5*math.sin(t*11);x,y=int(p[0]),int(p[1]);ax=(int(r),int((ry or r)+2.5*math.sin(t*11)));cv2.ellipse(v,(x,y),ax,0,0,360,OL,5);cv2.ellipse(v,(x,y),ax,0,0,360,c,2)
_CB=hx('4a2438 7a4a62 a87488 cca0a4 e6c6bc f6e2d2 fffaf0');_CD=hx('2c1c3c 4c3a62 706088 948aa8 b4b0c4 d4d2de f0f0f6')
def spline(P,n=60):
    P=np.array(P,float);Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]);o=[]
    for i in range(1,len(Q)-2):
        u=np.linspace(0,1,n,endpoint=False)[:,None];a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o+[P[-1:]])
def rope(im,P,r,ph,pinch=None,dusk=0.,a=0.,b=1.,shift=0.,no=None):
    """P dense points; pinch=(x,y,half length,amount) flattens it there; a..b part of the length"""
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=s[-1];S=np.arange(a*L,b*L,.5);x=np.interp(S,s,P[:,0]);y=np.interp(S,s,P[:,1]);dx=np.gradient(x);dy=np.gradient(y);n=np.hypot(dx,dy)+1e-9;nx,ny=-dy/n,dx/n;R=np.full(len(S),float(r))
    if pinch:R*=1-pinch[3]*np.exp(-(((x-pinch[0])**2+(y-pinch[1])**2)/pinch[2]**2))
    m=int(math.ceil((r+1.8)*2.4));w=np.linspace(-1,1,2*m+1);RR=(R+1.7)[:,None];off=w[None]*RR;u=off/R[:,None];px=np.rint(x[:,None]+nx[:,None]*off).astype(int);py=np.rint(y[:,None]+ny[:,None]*off).astype(int)
    k=(px>=0)&(px<W)&(py>=0)&(py<H)
    if no is not None:k&=~no[np.clip(py,0,H-1),np.clip(px,0,W-1)]
    uc=np.clip(u,-1,1);th=np.arcsin(uc);zz=np.sqrt(1-uc**2);S2=(S+shift)[:,None];K=1/(r*1.05);phi=S2*K+th
    lit=(nx[:,None]*uc*-.55+ny[:,None]*uc*-.62+zz*.62);v=.30+.62*np.clip(lit,-.3,1)+.10*np.sin(phi*1.)
    pal=_CB if dusk<.5 else _CD;d=RIM[py%H,px%W];c=pal[np.clip((v*len(pal)+(d-.5)*.8).astype(int),0,len(pal)-1)].astype(float)
    ve=np.cos(phi)>.80;c[ve]=(np.array([214,52,64] if dusk<.5 else [110,58,110])*(.55+.6*np.clip(v,0,1))[...,None])[ve];ar_=np.cos(phi-2.3)>.93;c[ar_]=(np.array([70,84,184] if dusk<.5 else [52,60,130])*(.55+.6*np.clip(v,0,1))[...,None])[ar_]
    if r>7:                                               # the window: red beads running through
        g=np.abs(uc)<.46;c[g]=np.array([86,12,30] if dusk<.5 else [50,20,56]);c[(np.abs(uc)>.38)&g]=(44,6,22);sp=max(6.,r*1.25);q=((S2-ph*r/7.)%sp)-sp/2;bd=(q**2+(off)**2)<(max(1.7,.37*r))**2*np.minimum(1,(R/r)[:,None]**2);c[bd]=np.array([232,52,56] if dusk<.5 else [128,50,104]);hl=((q+.12*r)**2+(off+.10*r)**2)<(.14*r)**2;c[hl&bd]=np.array([255,170,150] if dusk<.5 else [190,130,180])
    c[np.abs(u)>1]=(30,8,28);im[py[k],px[k]]=np.clip(c,0,255).astype(np.uint8)[k]
def warp(im,a,m,A):aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0);im[(cv2.dilate(mm,np.ones((3,3)))>0)&(mm==0)]=OL;cv2.copyTo(aa,mm,im);return mm>0
