"""looking over the back of the tongue, down at the lid (real epiglottis mesh) and the airway under it. mm, x lateral, y up, z front"""
from rendm import *
import sys,math;sys.path.insert(0,'/home/claude/px/mesh')
A_=OUT+'a/'
_e=[m for n,m in trimesh.load('/home/claude/px/mesh/hra/larynx.glb').geometry.items() if 'epiglottic' in n] if 0 else None
def epi():
    os.chdir('/home/claude/px/mesh');from lib import load;m=dict(load('hra/larynx.glb'))['VH_M_epiglottic_cartilage'];os.chdir('/');m=trimesh.Trimesh(m.vertices,m.faces,process=True)
    for _ in range(2):m=m.subdivide()
    v=(m.vertices-np.array([-.0035,.665,.035]))*1000;m=trimesh.Trimesh(v,m.faces,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=6);return m
EP=epi();EV=np.asarray(EP.vertices);EN=np.asarray(EP.vertex_normals)
CH_C=np.array([0,19.,-1.7]);CH_R=np.array([13.8,15.5,13.5])
def lid(sw,push=0.,fold=0.):
    """sw 0 thin leaf .. 1 cherry ; push 0..1 pressed back and down ; fold 0..1 closes over the airway (swallow)"""
    t=1.1+1.6*sw;v=EV+EN*t
    if sw>0:
        d=v-CH_C;d[:,2]*=1.6;u=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9);s=CH_C+u*CH_R*(1+.035*vn(u,2.2,5)[:,None]);w=(ss(v[:,1],2,12)*sw)[:,None];v=v*(1-w)+s*w
    if fold!=0:
        j=np.array([0,5.,8.]);w=ss(v[:,1],2,13)[:,None];R=rot(0,0)@np.array([[1,0,0],[0,math.cos(a:=-math.radians(74*fold)),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);v=v*(1-w)+((v-j)@R.T+j)*w
    if push>0:
        w=ss(v[:,1],0,10)[:,None];v=v+w*np.array([0,-6.5,-7.5])*push
    return v
def walls(sw=0.,tr=1):
    """one loft: tongue and pharynx rim -> gutter -> rim of the inlet -> cords -> windpipe"""
    th=np.linspace(0,2*np.pi,121);s,c=np.sin(th),np.cos(th);f=np.clip(c,0,1);b=np.clip(-c,0,1);R=[];T=[];at=lambda x,y,z,k:(R.append(np.stack([x,y,z],1)),T.append(np.full(121,float(k))))
    ary=np.exp(-((np.abs(np.abs(th-np.pi)-.42))/.20)**2)
    # outer: far pharynx wall and tongue
    for z0,y0 in((-62,150),(-48,104),(-40,78)):zq=np.where(c>0,8+66*c,8-(z0-8)*-1*-1*0+(8-z0)*c*1.);at(46*s*(1-.10*b)*1.02,np.where(c>0,34*np.abs(c)**.7+46*(1-np.abs(c)**.7),y0*np.abs(c)**.7+46*(1-np.abs(c)**.7)),zq,0)
    for q in np.linspace(0,1,16):
        rx=46-20*q**.7;zc=lp_(8,-5,q);zf=lp_(74,27,q**.8);zb=lp_(-34,-25,q**.6);z=np.where(c>0,zc+(zf-zc)*c,zc-(zb-zc)*c);y=np.where(c>0,lp_(34,-3,q**2.1)*1.,lp_(58,-20,q))*np.abs(c)**.7+lp_(46,-16,q)*(1-np.abs(c)**.7);at(rx*s*(1-.10*b),y,z,0 if 1 else 0)
    # gutter
    for q in np.linspace(.15,1,7):
        g=np.sin(q*np.pi)*5;rx=lp_(26,13.5+2.*sw,q);z=np.where(c>0,lp_(27,12.5,q)*c-5*(1-c),-5+(lp_(25,15.5,q)-5)*c);y=np.where(c>0,lp_(-3,-1+4*sw*0,q)*c+(1-c)*lp_(-16,5,q),lp_(-20,-6,q)*b+(1-b)*lp_(-16,5,q))-g+q*ary*(4.5+3*sw);at(rx*s,y,z,1)
    # rim, inner side
    for q in np.linspace(0,1,12):
        rx=lp_(12.5-1.5*sw,6.5,q**.8)*(1-.18*np.exp(-((q-.86)/.10)**2));z=-4.5+np.where(c>0,lp_(15.5,8.5,q),lp_(9.5,8,q))*c;y=np.where(c>0,-1*c+5.5*(1-c),-5*b+5.5*(1-b))+ary*(4.5+3*sw)*(1-q)**2-24*q**1.25;at(rx*s,y,z,2)
    # cords : pale V
    for q in(0,.25,.5,.75,1):rx=lp_(6.6,4.6*GAP+.25,math.sin(q*math.pi)**.6);at(rx*s*(.30+.70*(.5-.5*c))*1.25,np.full(121,-24-4*q),-4.5+8.4*c,3)
    for q in np.linspace(0,1,70):
        y=-31-95*q;r=8.2+.55*np.sin(q*70*.62);at(r*s,np.full(121,y),-4.5-(y+31)*-.10*0-.33*(-y-31)*.9+r*c*np.where(c<0,.86,1),4)
    return np.stack(R),np.stack(T),th
GAP=1.
lp_=lambda a,b,k:a+(b-a)*k
TNG=hx('34060e 5a0e1c 86202e ac3a42 cc5a5a e27c74 f09e90 f9c2b2 ffe2d6');PNK=hx('2c0410 520c1c 7e1e30 a83a48 c85a60 df7f7c eea49a f8c8bc ffe8e0');DEEP=hx('08020c 160614 2c0a1c 481226 6a2034 8e3444 b2525a d07a76 eaa89e')
CHR=hx('2a0008 540410 86081a b41020 d61e28 ec3c36 f86a54 ffa284 ffdcc8');LEA=hx('5a2024 8c4038 b8685a d89080 eab4a0 f6d2c0 fce8dc fff6f0');CORD=hx('a88a84 dcc8bc f4ece0 fffaf2 ffffff')
def render(sw=0.,push=0.,fold=0.,pitch=52.,yaw=0.,cen=(0,6,2),scale=5.4,F=120.,aon=16,inf=None,col=None,tum=0.):
    """perspective: looking down the axis (pitch above the horizon, from the front)"""
    inf=sw if inf is None else inf;S=Scene();P,T,th=walls(inf);n=len(P);A=np.stack([P[...,0],P[...,1],P[...,2],T],-1)
    y_,p_=math.radians(yaw),math.radians(pitch);R=np.array([[1,0,0],[0,math.cos(p_),-math.sin(p_)],[0,math.sin(p_),math.cos(p_)]])@np.array([[math.cos(y_),0,math.sin(y_)],[0,1,0],[-math.sin(y_),0,math.cos(y_)]]);C=np.array(cen,float)
    def cam(V):q=(V-C)@R.T;k=F/np.maximum(F-q[...,2:],6);return np.concatenate([q[...,:2]*k,q[...,2:]],-1)*np.array([1,-1,1])
    if tum>0:
        zz=lambda a:cv2.resize(a.astype(np.float32),None,fx=5,fy=5,interpolation=cv2.INTER_LINEAR).astype(float);P=zz(P);T=zz(T);A=np.stack([P[...,0],P[...,1],P[...,2],T],-1);j=np.argmin((P[...,0]-TC[0])**2+(P[...,2]-TC[2])**2+400*(P[...,1]<-12));c=P.reshape(-1,3)[j];du=P-c;r_=np.sqrt((du[...,0]/7.4)**2+(du[...,1]/6.4)**2+(du[...,2]/6.4)**2);r_=r_*(1+.16*vn(P,.20,41)+.10*vn(P,.45,43));w_=np.exp(-r_**4*.8)*tum;nn_=np.array([-.25,.85,-.46]);nn_/=np.linalg.norm(nn_);bm=vn(P,.42,31)*.9+vn(P,.8,32)*.45;P=P+(nn_*((4.2+1.3*bm)*w_)[...,None]);A=np.concatenate([A,w_[...,None]],-1)
    else:A=np.concatenate([A,np.zeros(P.shape[:2]+(1,))],-1)
    S.grid(cam(P),A,1);v=lid(sw,push,fold);S.add(cam(v),EP.faces,np.c_[EV,np.ones(len(EV)),np.zeros(len(EV))],2);q=S.cast(c=(0,0,0),aon=aon,aol=9*scale,scale=scale);pt,A=q['part'],q['A'];x,y,z,k,tq=[A[...,i] for i in range(5)]
    n1=vn(A[...,:3],.16,3);n2=vn(A[...,:3],.55,7);n3=vn(A[...,:3],1.6,9);w=pt==1;e=pt==2;tong=w&(z>14)&(k<1.2)&(y>-6);ht=np.zeros((H,W));pap=vn(A[...,:3]*np.array([1,.6,1]),.42,14);ht+=np.where(tong,2.6*np.clip(vn(A[...,:3]*np.array([1,.8,1]),.27,14),-.1,1)+.7*np.clip(pap,-.2,1)+.4*n3,0)*scale/5+np.where(w&~tong,.35*n2+.12*n3,0)+np.where(e,.30*n2*(.4+sw),0)
    g=light(q['N'],q['ao'],ht,.42,.16,.60);dep=np.clip(1-np.clip(-(y+4),0,60)/46,.04,1);inn=w&(k>1.75);g=np.where(inn,g*(.12+.88*dep),g);tb=np.clip((z-6)/22,0,1)*w*(k<1.2);g=g*(1-.20*tb)-.03*tb-.0035*np.clip(z-34,0,40)*tb;g=np.where(w&(k<=1.75),g*np.clip(1.05-np.clip(-(y+6),0,20)/60,.5,1),g)
    b=np.tile(B8,(66,38))[:H,:W];im=np.zeros((H,W,3));f=lambda m,p,o=0.:im.__setitem__(m,p[np.clip(np.floor(np.clip(g+o,0,.999)*len(p)+b*.85),0,len(p)-1).astype(int)][m])
    f(w,PNK,.02);f(tong&(np.tile(B8,(66,38))[:H,:W]+.5<tb),TNG,.03);f(inn,DEEP,.02);ring=w&(k>3.6)&(np.sin((-31-y)/95*70*.62)>.2);f(ring,hx('0a0612 1c1424 38303e 5c5260 84788a b0a6b2 dcd4da'),.06);f(w&(np.abs(k-3)<.5)&(y>-31),CORD,-.04)
    if tum>0:f(w&(tq>.42),TUMP,.04);f(w&(tq>.16)&(tq<=.42),hx('3a0610 701020 a42430 cc4844 e87864 f8ae94 ffd8c4'),.0)
    if inf>0:kk=w&(k<2.3)&(z<14)&(b+.5<inf*.75*np.exp(-((np.hypot(x,z+4)-12)/9)**2));f(kk,CHR,.02)
    f(e,LEA if sw<=0 else np.array([lp_(np.array(a),np.array(c),ss(sw,0,.55)) for a,c in zip(LEA,CHR)]),.02 if sw<=0 else .0)
    # small vessels on the lid
    ix=np.clip(((x+18)*10).astype(int),0,359);iy=np.clip((y*10).astype(int),0,359);ve=e&(y>3)&(VES[iy,ix]>0);im[ve]=im[ve]*np.array([.86,.60,.62])
    ed=edges(q['P'],q['m'],2.2*scale)&~((k<1.6)&w);im[ed]=(34,4,14);im[~q['m']]=(20,4,12);return dict(im=im.clip(0,255).astype(np.uint8),hole=(inn&(y<1)),lid=e,z=q['P'][...,2].astype(np.float32))
TUMP=hx('2a0e30 481a46 6a2c5c 8e4470 ae6284 cc8898 e6b4b2 f8dcd2')
TC=(11,0,42)
def _ves():
    r=np.random.default_rng(4);a=np.zeros((360,360),np.uint8)
    def br(x,y,an,l,w):
        p=[(x,y)]
        for i in range(l):
            an+=r.normal(0,.16);x+=5*math.sin(an);y+=5*math.cos(an);p.append((x,y))
            if w>1 and r.random()<.12:br(x,y,an+r.choice([-1,1])*r.uniform(.5,1.),int(l*.45),w-2)
        cv2.polylines(a,[np.int32(p)],False,255,w)
    for x0,an in((140,-.5),(165,-.15),(192,.12),(215,.45)):br(x0,30,an,50,3)
    return a
VES=_ves()
def cords(g,**k):
    global GAP;GAP=g;return render(0,**dict(dict(pitch=94,fold=-.9,cen=(0,-6,-5),scale=11.),**k))
if __name__=='__main__':
    import time;t0=time.time()
    if 'test' in sys.argv:o=[cords(1.,fold=-.75,pitch=94,cen=(0,0,-6),scale=10.),cords(.5,fold=-.9,pitch=98,scale=11,cen=(0,-6,-5)),cords(.15,fold=-.9,pitch=94,scale=11,cen=(0,-6,-5)),cords(.4,pitch=90,scale=11.,cen=(0,-6,-5),fold=-1.1)]
    else:
        o=[cords(g) for g in np.linspace(1,.16,9)];pickle.dump([dict(im=q['im'],hole=q['hole']) for q in o],open(OUT+'a/thr.pkl','wb'))
    print(time.time()-t0);cv2.imwrite(OUT+'t/e.png',np.concatenate([q['im'] for q in o[:4]],1)[...,::-1])
