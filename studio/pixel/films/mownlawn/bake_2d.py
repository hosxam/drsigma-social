"""rods, yeast (budding), big cells for the close-up, gingham cloth, microscope field, acid strip"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mownlawn')
from pr3 import *
from film3 import ramp,polyd
import cv2
O={};HERE=D;YP=hx('4a2c3c 7c5454 ae8470 d8b48e f0d6b0 fcecd0 fff9e8 ffffff');GR=hx('062a14 0c4a1e 14702a 249a36 48c04a 82e066 c4f69a f4ffdc');GD=hx('041c1a 082e28 0e463a 18624e 287e60 44987092'.replace('44987092','449870')+' 6cb48c')
DE=hx('241c20 3c3030 5a4a40 7a6852 9a8866 baa884')
# ---- rods: capsule sprites at 25 angles
def rod(ang,L,r,pal,ol):
    n=int(L+2*r+6)|1;y,x=np.mgrid[0:n,0:n]-n//2;c,s_=math.cos(ang),math.sin(ang);a=x*c+y*s_;b=-x*s_+y*c;q=np.clip(a,-L/2,L/2);dx,dy=a-q,b;d=np.hypot(dx,dy);nx,ny=(dx*c-dy*s_)/r,(dx*s_+dy*c)/r;nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1));v=.10+.78*np.clip(-.48*nx-.60*ny+.64*nz,0,1);v+=.35*np.clip(-.40*nx-.50*ny+.77*nz,0,1)**30
    im=ramp(np.clip(v,0,.99),pal,.7);m=d<r+1.1;im[d>=r-.05]=ol;return np.dstack([im,m*255]).astype(np.uint8)
AN=np.radians(np.linspace(-180,175,72))
O['rod']={k:[rod(a,14,4.3,p,o) for a in AN] for k,p,o in(('f',GR,(4,24,16)),('b',GD,(4,18,22)),('d',DE,(22,14,18)))}
O['rodL']=[rod(a,70,24,GR,(4,24,16)) for a in(math.radians(-62),math.radians(-64),math.radians(-60))]
# ---- yeast seed: 9 bud steps
def yeast(k,w=54,h=54,sc=11.,k2=0.):
    s=S();s.ell((0,-.3,0),(1.0,1.22,1.0),1,0)
    if k>0:r=.22+.62*k;s.ell((.62+.42*k,.75+.62*k,.1),(r,r*1.18,r),1,1,.10,0,(0,0,-34))
    if k2>0:r=.2+.5*k2;s.ell((-.75-.4*k2,.55+.4*k2,.1),(r,r*1.15,r),1,2,.10,0,(0,0,38))
    o=s.render(w,h,.1,.25,sc,5,.5);im,M=shade(o,{1:(YP,.35,1.0)},dz=.7,edge=.12,ol=(60,28,44));return rgba(im,M)
O['yst']=[yeast(i/8) for i in range(9)]+[yeast(1,k2=i/6) for i in range(1,7)]
# ---- the big yeast cell: thick wall, vacuole, nucleus
h=w=210;y,x=np.mgrid[0:h,0:w].astype(float)-105;n1=noise(h,w,1.1,3);n2=noise(h,w,4,5);d=np.hypot(x/78,y/92);nx,ny=x/78,y/92;v=.60-.32*(nx*.5+ny*.7)+.05*n1;im=np.zeros((h,w,3),np.uint8);q=ramp(np.clip(v,0,.99),YP,.7);im[d<1]=q[d<1];a=d<.84;im[a]=(110,58,66);a=d<.81;q=ramp(np.clip(.62-.20*(nx*.5+ny*.7)+.07*n2+.04*n1-.35*np.clip((d-.6)/.21,0,1),0,.99),hx('6a2c4a 9a4c5c c87c70 e8ac8c f8d0ac ffe8cc'),.8);im[a]=q[a]
e=np.hypot((x+22)/32,(y+24)/34);im[e<1.06]=(120,60,86);q=ramp(np.clip(.6-.3*((x+22)*.5+(y+24)*.7)/34+.05*n1,0,.99),hx('6a5a9a 8c80be b0a8dc d2cef2 f0eefe'),.8);im[e<1]=q[e<1];e=np.hypot((x-26)/20,(y-26)/19);im[e<1.1]=(40,10,50);q=ramp(np.clip(.55-.3*((x-26)*.5+(y-26)*.7)/19+.10*n1,0,.99),hx('2a0a44 4a1c6c 6e3494 9458b8 bc8cd8'),.8);im[e<1]=q[e<1]
r=np.random.default_rng(3)
for i in range(16):
    a,b=r.uniform(0,6.28),r.uniform(.35,.72);X_,Y_=int(105+78*b*math.cos(a)),int(105+92*b*math.sin(a))
    if np.hypot((X_-83)/36,(Y_-81)/38)>1 and np.hypot((X_-131)/24,(Y_-131)/23)>1:cv2.ellipse(im,(X_,Y_),(6,3),int(r.uniform(0,180)),0,360,(120,40,60),-1);cv2.ellipse(im,(X_,Y_),(4,2),int(r.uniform(0,180)),0,360,(238,120,100),-1)
hl=(d<.975)&(d>.90)&(nx+ny<-.55);im[hl]=(255,255,250);m=d<1.02;im[(d>=.99)&m]=(48,20,40);O['big']=np.dstack([im,m*255]).astype(np.uint8)
# ---- gingham cloth
H,W=520,300;Y,X=np.mgrid[0:H,0:W].astype(float);wx=X+4*np.sin(Y/47)+.12*Y;wy=Y+4*np.sin(X/39+1)-.10*X;a=(np.floor(wx/30)%2>0).astype(int)+(np.floor(wy/30)%2>0);fold=.09*np.sin((X*.8+Y*.5)/46)+.05*noise(H,W,16,4);wv=.05*((X+Y)%2)+.03*noise(H,W,.8,6);P3=[hx('9ab4a8 b8cec0 d4e4d6 eaf4ea f8fcf4 ffffff'),hx('2a7a4a 429a5c 66b878 8ed096 b4e4b4 d6f4d0'),hx('0a4424 14602e 22803c 38a04c 5cbc64 8ad486')]
g=np.zeros((H,W,3),np.uint8)
for i,p in enumerate(P3):q=ramp(np.clip(.62+fold+wv,0,.99),p,.8);g[a==i]=q[a==i]
O['ging']=g
# ---- microscope: pale field, thin flat cells, budding yeast and threads
src=open(D+'bake_wall.py').read().split('# ---- yeast threads')[1].split('def grow')[0]
im=ramp(np.clip(.74+.05*noise(H,W,14,3)+.02*noise(H,W,1,4)-.42*np.clip(np.hypot(X-150,Y-250)/150-.45,0,1),0,.99),hx('4a6a7c 6e92a0 94b8be b8d6d4 d4eae2 e8f6ee f6fef8'),.8)
for cx,cy,rx,ry,ro in((70,170,46,36,20),(215,330,52,40,-30),(236,150,40,34,50),(80,360,44,36,-10)):
    t_=np.radians(ro);xx,yy=(X-cx)*np.cos(t_)+(Y-cy)*np.sin(t_),-(X-cx)*np.sin(t_)+(Y-cy)*np.cos(t_);an=np.arctan2(yy,xx);e=np.hypot(xx/rx,yy/ry)+.07*np.sin(an*5+cx)+.04*np.sin(an*9);k=e<1;im[k]=(im[k]*.80+np.array([200,150,190])*.20).astype(np.uint8);im[(np.abs(e-1)<.03)]=(120,110,150);q=np.hypot(xx/8,yy/7);im[q<1]=(136,96,160);im[(q<.6)]=(170,130,190)
r=np.random.default_rng(8);noise_=noise
g_=dict(np=np,polyd=polyd,X=X,Y=Y,ramp=ramp,noise=noise,math=math);TI=np.zeros((H,W,3),np.uint8);TT=np.full((H,W),9.);PV=hx('2c1c5c 4a3488 6c52b0 927cd0 b8a8e8 dcd2fa f6f2ff')
def tube(pts,t0,t1,w):
    d,p=polyd(X,Y,pts);L=np.linalg.norm(np.diff(pts,axis=0),axis=1).sum();k=(d<w+1.5)&(TT>8);TI[k]=(30,16,60);gx=np.gradient(d,axis=1);gy=np.gradient(d,axis=0);m=d<w;v=.62-.32*(d/w)*(gx+gy)*.7-.25*(d/w)**3;q=ramp(np.clip(v,0,.99),PV,.7);TI[m]=q[m];s_=m&(np.abs(((p*L)%26)-13)<.8);TI[s_]=(70,46,120);TT[(d<w+1.5)]=np.minimum(TT[d<w+1.5],(t0+(t1-t0)*p)[d<w+1.5])
for P,a,b in(([(60,300),(120,270),(170,240),(250,180)],0,.6),([(120,270),(150,300),(180,340),(190,372)],.15,.7),([(180,234),(176,200),(150,160),(140,140)],.25,.8),([(214,206),(230,230),(250,250)],.35,.9)):tube(bez(P,26),a,b,5.2)
O['mic']=dict(im=im,ti=TI,tt=TT.astype(np.float32),bud=[(98,262,.2,1),(136,284,.3,.9),(162,226,.35,1),(196,238,.45,.9),(168,320,.5,1),(150,178,.6,.9),(236,206,.65,.8),(110,205,.15,1),(205,285,.4,1),(92,318,.25,.9),(150,345,.55,.9),(212,160,.5,.8)])
def ystv(k):
    s=S();s.ell((0,-.3,0),(1.0,1.22,1.0),1,0)
    if k>0:r_=.22+.5*k;s.ell((.62+.42*k,.75+.62*k,.1),(r_,r_*1.18,r_),1,1,.05,0,(0,0,-34))
    o=s.render(54,54,.1,.25,11.,5,.5);i_,M=shade(o,{1:(PV,.35,1.05)},dz=.7,edge=.12,ol=(30,16,60));return rgba(i_,M)
O['ystv']=[ystv(k) for k in(0,.4,.8,1.)]
pickle.dump(O,open(AD+'two.pkl','wb'))
k=TT<2;b=im.copy();b[k]=TI[k];show(O['rod']['f'][::9]+O['rod']['d'][::18]+O['rodL'][:1]+O['yst'][::3]+[O['big']]+O['ystv'],D+'t/a.png',k=1.5,bg=(150,70,140));show([g,b],D+'t/b.png',k=1.5)
