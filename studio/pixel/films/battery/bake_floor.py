from rend import *
from trimesh.creation import box,cylinder,icosphere,torus
T=trimesh.transformations
def tr(m,R=None,p=(0,0,0),s=1.):
    m=m.copy();V=np.asarray(m.vertices)*s
    if R is not None:V=V@np.asarray(R).T
    return trimesh.Trimesh(V+np.array(p),m.faces,process=False)
def rbox(a,r=.12,n=5):
    """rounded cube-ish box, half sizes a"""
    m=box(extents=(2,2,2))
    for _ in range(4):m=m.subdivide()
    v=np.asarray(m.vertices);a=np.array(a,float);q=v*a;c=np.clip(q,-(a-r),a-r);d=q-c;l=np.linalg.norm(d,axis=1,keepdims=True);q=np.where(l>1e-9,c+d/np.maximum(l,1e-9)*np.minimum(l,1e9)*0+np.where(l>1e-9,d/np.maximum(l,1e-9)*r,0)+c*0,q);return trimesh.Trimesh(q,m.faces,process=False)
# world: x right, y up, z toward viewer ; floor y=0
WOOD=hx('2a1410 44241a 623824 82502e a26a3a be864a d4a260 e8c080 f6dca4')
RED_=hx('30060e 5c0c18 8c1622 b8242c dc3c38 f06450 fc9478 ffc4a8 ffe8d8');YEL_=hx('4a2606 7c460a ac6a10 d8941c f4ba34 fcd662 ffea9a fff8d0')
BLU_=hx('0a1638 122a60 1c448c 2c66b8 468cdc 70b0f0 a4d2fc d8effe');GRN_=hx('08261e 0e4432 16684a 249066 42b482 74d2a2 aceac6 e0fbec');ORG=hx('401404 742a08 a8460e d86a1c f4903a fcb468 ffd8a0 fff0d8')
WHT=hx('3a3444 5c566a 827e90 a8a6b4 ccccd4 e6e6ea fafafa');DK=hx('0c0a14 181622 262434 383648 504e62 706e84 9c9ab0')
# canvas 300x520 ; ext in units, 1 unit = battery radius*?
R=nview(0,38);EXT=15.6;C0=np.array([0,0,0.])
P=[]
fl=box(extents=(60,.02,60));P.append((tr(fl,p=(0,-.01,0)),WOOD,.10))
def cube(x,z,yaw,pal_,s=1.05,y=None):
    P.append((tr(rbox((s,s,s),.14),ry(yaw),(x,(s if y is None else y),z)),pal_,.35))
    return len(P)-1
CB={}
CB[cube(-2.9,-4.6,18,BLU_)]=(18,0);CB[cube(-.55,-5.2,-8,YEL_)]=(-8,1);CB[cube(-1.75,-4.9,34,RED_,1.05,3.15)]=(34,2)
# ring stacker
Rx=rx(90)
P.append((tr(cylinder(radius=1.75,height=.35,sections=48),Rx,(3.0,.18,-4.4)),WHT,.25))
for i,(r,p) in enumerate(((1.35,GRN_),(1.12,ORG),(.90,BLU_),(.68,RED_))):P.append((tr(torus(r*.72,.36,major_sections=48,minor_sections=20),Rx,(3.0,.66+i*.66,-4.4)),p,.5))
P.append((tr(icosphere(4,.46),None,(3.0,3.55,-4.4)),YEL_,.6))
# ball
BALL=len(P);P.append((tr(icosphere(5,1.35),None,(-3.6,1.35,2.9)),RED_,.6))
# toy torch (open battery lid) lying down
P.append((tr(rbox((1.75,.42,.72),.22),ry(24),(2.9,.44,3.9)),DK,.5));TOY=len(P)-1
P.append((tr(cylinder(radius=.62,height=.16,sections=40),ry(24)@Rx@rz(0),(3.35,.84,3.72)),DK,.1));HOLE=len(P)-1
P.append((tr(cylinder(radius=.18,height=.2,sections=24),ry(24)@Rx,(1.75,.86,4.42)),RED_,.5));P.append((tr(cylinder(radius=.18,height=.2,sections=24),ry(24)@Rx,(2.15,.86,4.05)),GRN_,.5))
P.append((tr(cylinder(radius=.66,height=.10,sections=40),rx(68)@ry(10),(4.55,.10,2.3)),WHT,.3))   # lid on the floor
# duck
yb=hx('5a2e06 8e500a c07a10 e8a41c fcc83c ffe06c fff2a8 fffbe0')
P.append((tr(icosphere(4,1.),None,(-3.9,.75,-1.2),(1.15,.78,.85)),yb,.6));P.append((tr(icosphere(4,.62),None,(-3.2,1.75,-1.05)),yb,.6));P.append((tr(icosphere(3,.3),None,(-2.6,1.65,-.95),(1.1,.45,.9)),ORG,.4));P.append((tr(icosphere(3,.4),None,(-4.95,1.15,-1.2),(1.0,.6,.6)),yb,.4))
P.append((tr(icosphere(3,.09),None,(-2.82,1.93,-.60)),hx('08060c 14101a 30283a ffffff'),.9))
n0=None
def tex(i,X,N,v):
    x,y,z=X[...,0],X[...,1],X[...,2]
    if i==0:
        # planks run away from the viewer, slightly turned
        u=x*.985+z*.17;w=-x*.17+z*.985;W_=1.75;j=np.floor(u/W_);f=u/W_-j;off=(np.sin(j*12.9)*43.7)%1*9;s=np.floor((w+off)/9);g=((w+off)/9-s);ton=((np.sin(j*7.1+s*3.3)*917.3)%1-.5)*.13
        gr=vn(np.stack([u*2.6+j*5,w*.22,j*3.1],-1),2.4,4)*.10+vn(np.stack([u*9,w*.6,j],-1),2.,5)*.05;kn=np.sin((u*3+.8*vn(np.stack([u*.7,w*.25,j],-1),1.,7)*4)*2.4)*.035
        v=v*.86-.04+ton+gr+kn;v=np.where((f<.022)|(g<.004),.08,v);v=np.where((f>.022)&(f<.045),v+.08,v);d=np.hypot(x+.2,z+.2);v=v+.12*np.exp(-(d/4.)**2)-.10*np.clip((d-5)/7,0,1.6);return v,WOOD
    if i in CB:
        a,s=CB[i];c=np.array(P[i][0].vertices).mean(0);q=(X-c)@ry(a);nn=N@R@ry(a);out=v.copy();mx=np.abs(q).max(-1);
        for ax in range(3):
            o=[k for k in range(3) if k!=ax];fa=np.abs(nn[...,ax])>.8;U,V_=q[...,o[0]],q[...,o[1]];b=np.maximum(np.abs(U),np.abs(V_));fr=fa&(b>.74)&(b<.80);out=np.where(fr,out-.22,out)
            if s==0:sh=(np.hypot(U,V_)<.48)
            elif s==1:sh=(np.abs(U)<.45)&(np.abs(V_)<.45)
            else:sh=(np.abs(U)+np.abs(V_)<.60)
            out=np.where(fa&sh,out+.26,out)
        return out,P[i][1]
    if i==BALL:
        c=np.array([-3.6,1.35,2.9]);q=(X-c)@rz(28)@rx(18);b=np.abs(q[...,1])<.30;p=pal(v,RED_,bb(*v.shape));p2=pal(v,WHT,bb(*v.shape));p[b]=p2[b];e=np.abs(np.abs(q[...,1])-.30)<.05;p[e]=(70,10,22);return v,p
    if i==HOLE:return v*.55,DK
A=dict(R=R,c=C0,ext=EXT,w=300,h=520)
if __name__=="__main__":
  d=scene(P,**A,aol=2.2,aon=28,tex=tex,edge=.012,line=(26,10,14),amb=.12)
  pix=lambda q:(lambda z:(z[0]*520/EXT+150,260-z[1]*520/EXT))(R@np.array(q,float))
  pickle.dump(dict(im=d['im'],pid=d['pid'],R=R,s=520/EXT),open(D+'floor.pkl','wb'));print(pix((0,0,0)),520/EXT)
  cv2.imwrite('/tmp/bt/fl.png',cv2.resize(d['im'][...,::-1],None,fx=2,fy=2,interpolation=0))
