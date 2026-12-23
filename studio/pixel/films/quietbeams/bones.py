"""left forearm + hand skeleton as distance fields. cm, frame: x = thumb side, y = towards the fingers, z = back of the hand; wrist joint line about y=0. Seen from the back of the hand (PA view) x points right."""
import numpy as np
from scipy.ndimage import gaussian_filter
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
FT={1:[(2.55,3.05,-.9),(3.85,5.6,-1.3),(5.2,8.05,-1.6),(6.15,10.0,-1.8)],2:[(1.35,3.25,0),(2.46,9.55,0),(2.9,12.6,0),(3.15,14.7,-.2),(3.35,16.2,-.3)],3:[(.35,3.35,.1),(0,9.6,.1),(-.36,13.1,0),(-.52,15.6,-.2),(-.72,17.3,-.3)],4:[(-.6,3.2,.05),(-1.95,8.95,.05),(-2.68,12.0,0),(-3.15,14.4,-.2),(-3.7,16.0,-.3)],5:[(-1.35,3.0,-.05),(-3.65,8.1,0),(-4.42,10.5,0),(-4.87,12.0,-.1),(-5.4,13.0,-.2)]}
def longb(X,Y,Z,p,q,r,ra,rb,fl=.85):
    p,q=np.array(p,float),np.array(q,float);d=q-p;L=np.linalg.norm(d);d/=L;a=(X-p[0])*d[0]+(Y-p[1])*d[1]+(Z-p[2])*d[2];s=np.clip(a/L,0,1);R=r*(1-.10*np.sin(np.pi*s))+(ra-r)*np.exp(-(s/.13)**2)+(rb-r)*np.exp(-((1-s)/.13)**2)
    ac=np.clip(a,ra*.7,L-rb*.7);ex=X-p[0]-ac*d[0];ey=Y-p[1]-ac*d[1];ez=(Z-p[2]-ac*d[2])/fl;return np.sqrt(ex*ex+ey*ey+ez*ez)-R
def radius(X,Y,Z):
    y=np.clip(Y,-30,1.2);f=sm(y,-4.6,-.7);c=.95-.02*(y+10)*0+.10*np.sin(np.clip((y+22)/20,0,1)*np.pi)-.34*f;w=.62+.70*f**1.35-.10*np.exp(-((y+22)/3)**2)*0+.18*sm(-y,19,22);h=.52+.38*f**1.2
    p=2.4+.8*f;q=((np.abs(X-c)/w)**p+(np.abs(Z+.05*f)/h)**p+1e-9)**(1/p);d=(q-1)*np.minimum(w,h)*.95
    top=-.10+.36*(X-.55)+.10*(X-.55)**2*np.sign(X-.55)-.16*np.cos(np.clip((X-.55)/1.2,-1,1)*np.pi/2)+.05*np.abs(Z);return np.maximum(d,(Y-top)*.92)-.0
def ulna(X,Y,Z):
    y=np.clip(Y,-30,0);f=sm(y,-2.2,-.9);c=-1.35+.10*np.sin(np.clip((y+22)/20,0,1)*np.pi);w=(.50+.17*f+.35*sm(-y,16,21))*(1-.30*np.clip((y+.95)/.45,0,1)**2);h=.48+.18*f+.3*sm(-y,16,21);q=np.hypot((X-c)/w,Z/h);d=(q-1)*np.minimum(w,h);d=np.maximum(d,(Y+.55-.12*np.cos((X-c)*2.2))*.95);s=np.sqrt(((X+1.86)/.17)**2+((Y+.42)/.36)**2+(Z/.2)**2);return np.minimum(d,(s-1)*.18)
CP=[(1.42,.98,.0,.56,.92,.58,-38),(.22,.62,.02,.66,.60,.62,0),(-1.02,.80,0,.58,.52,.5,20),(-1.35,.78,-.5,.36,.42,.35,0),(2.32,2.12,-.3,.62,.60,.55,-25),(1.38,2.42,0,.46,.54,.52,0),(.28,2.12,.05,.60,1.10,.62,4),(-.92,2.05,0,.66,.90,.58,-18)]
def carpals(X,Y,Z):
    D=[]
    for x,y,z,a,b,c,r in CP:
        r=np.radians(r);u=(X-x)*np.cos(r)+(Y-y)*np.sin(r);v=-(X-x)*np.sin(r)+(Y-y)*np.cos(r);q=((np.abs(u)/(a*1.12))**2.5+(np.abs(v)/(b*1.12))**2.5+(np.abs(Z-z)/c)**2.5+1e-9)**(1/2.5);D.append((q-1)*min(a,b,c))
    pis=D.pop(3);D=np.array(D);s=np.sort(D,0);d=np.maximum(s[0],.075-(s[1]-s[0])*.62);return d,pis
YF=lambda X,Z=0:-2.02+.10*np.sin(X*5.1+.7)+.07*np.sin(X*11.3)+.05*np.sin(X*23+1)+.10*(X-.6)*.6+.03*np.sin(Z*4)
FRA=np.radians(-9.);FRP=(.62,-2.0);FRT=(.20,-.17)
def distal(X,Y,k):
    """inverse of the small shift of the broken end (and the hand with it)"""
    a=FRA*k;x=X-FRP[0]-FRT[0]*k;y=Y-FRP[1]-FRT[1]*k;return FRP[0]+x*np.cos(a)+y*np.sin(a),FRP[1]-x*np.sin(a)+y*np.cos(a)
D0={}
def parts(X,Y,Z,frac=0.,gap=0.,hand=True):
    """list of (name, sdf)"""
    o=[]
    if frac>0 or gap>0:
        x,y=distal(X,Y,frac);pr=np.maximum(radius(X,Y,Z),Y-YF(X,Z)+gap/2);di=np.maximum(radius(x,y,Z),YF(x,Z)-y+gap/2);o.append(('radius',np.minimum(pr,di)));D0['d']=np.where(pr<di,radius(X,Y,Z),radius(x,y,Z))
    else:x,y=X,Y;D0.pop('d',None);o.append(('radius',radius(X,Y,Z)))
    o.append(('ulna',ulna(X,Y,Z)));c,p=carpals(x,y,Z);o+=[('carp',c),('pis',p)]
    if hand:
        for f in range(1,6):
            P=FT[f];n=len(P)-1
            for j in range(n):
                mc=j==0;k=.045;a,b=np.array(P[j],float),np.array(P[j+1],float);r=(.36 if mc else .33-.05*(j-1)) if f>1 else (.44,.36,.28)[j];e=(b-a)
                o.append((f'f{f}{j}',longb(x,y,Z,a+e*k,b-e*k,r,r*(1.55 if mc else 1.42),r*(1.5 if mc else 1.18))))
    return o
HXB=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
XP=HXB('03060e 060d1a 0a1728 10243a 18344e 244a66 356482 4c809c 6a9db4 8cb8c8 b0d0d8 d0e4e6 eaf4f2 ffffff')
def rampx(v,di=.75):h,w=v.shape;return XP[np.clip(np.floor(np.clip(v,0,.999)*len(XP)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*di),0,len(XP)-1).astype(int)].astype(np.uint8)
def soft(X,Y):
    """skin outline of forearm and hand, 2D sdf"""
    y=np.clip(Y,-30,3);w=np.interp(y,[-22,-15,-8,-3,0,3],[4.4,3.9,3.1,2.55,2.6,3.2]);c=np.interp(y,[-22,-8,0,3],[.4,.2,-.05,.1]);d=np.where(Y<3.2,np.abs(X-c)-w,9.)
    pal=np.sqrt(((X+.25)/3.95)**2+((Y-6.0)/4.6)**2)-1;d=np.minimum(d,pal*3.6);k=.6
    for f in range(1,6):
        P=FT[f]
        for a,b in zip(P[:-1],P[1:]):
            a,b=np.array(a[:2]),np.array(b[:2]);e=b-a;t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/(e@e),0,1);q=np.hypot(X-a[0]-t*e[0],Y-a[1]-t*e[1])-(1.02 if f==1 else .92);h=np.clip(.5+.5*(d-q)/k,0,1);d=d*(1-h)+q*h-k*h*(1-h)
    return d
def xray(ppm,cx,cy,frac=0.,gap=0.,dens=1.,w=300,h=520,cast=0.,seed=3):
    x=(np.arange(w)+.5-w/2)/ppm+cx;y=-(np.arange(h)+.5-h/2)/ppm+cy;dz=.075;z=np.arange(-2.2,1.0,dz);X,Y=np.meshgrid(x,y);T=np.zeros((h,w));r=np.random.default_rng(seed)
    n=lambda a,b:(lambda q:q/q.std())(gaussian_filter(r.standard_normal((h,w)),(a*ppm,b*ppm)));st=.5*np.maximum(0,n(.22,.035))+.35*np.maximum(0,n(.035,.13))+.5*np.maximum(0,n(.05,.05));cort=.075+.10*dens;sp=.10+.34*dens
    fine=sm(Y,-6,-2.5)
    jz=(np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]-.5)*dz
    for zz in z:
        for nm,d in parts(X,Y,zz+jz,frac,gap):
            if d.min()>0:continue
            i=d<0;c=np.where(nm in('carp','pis'),cort*.55,cort*(1+.9*(1-fine)*(nm in('radius','ulna'))));dc=D0['d'] if nm=='radius' and 'd' in D0 else d;sh=i&(dc>-c);T+=sh*1.0*dz+(i&~sh)*sp*(.35+.75*st*(1 if nm not in('radius','ulna') else .35+.65*fine))*dz*(1 if nm not in('radius','ulna') else .30+.70*fine)
    X2,Y2=distal(X,Y,frac);w_=sm(Y,-5,.5);s=soft(X*(1-w_)+X2*w_,Y*(1-w_)+Y2*w_);S_=np.sqrt(np.clip(-s,0,2.2)/2.2)
    v=1-np.exp(-(T*1.05));v=.055+.13*S_+.80*v+.012*n(.02,.02)*(s<0)
    if cast:
        q=np.abs(X-.05)-3.25-.25*sm(-Y,2,10)-.5*sm(Y,2,5)*1.;k=(q<0)&(Y<4.4+.12*np.sin(X*2.2));e=np.clip(1+q/.42,0,1);b=.10+.16*e**1.5+.05*(np.abs(((Y+X*.35)*.62)%1-.5)<.05)+.03*n(.05,.12);v=np.where(k,v*.86+b,v)
    return dict(v=v,im=rampx(v),bone=T,skin=s<0,ppm=ppm,c=(cx,cy))
if __name__=='__main__':
    import cv2,time;t=time.time();o=[xray(24,.6,1.0),xray(46,.4,-.8,dens=.35),xray(46,.4,-.8,1.,.05,.35)];print(time.time()-t);cv2.imwrite('/home/claude/px/vid/quietbeams/t/x.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
