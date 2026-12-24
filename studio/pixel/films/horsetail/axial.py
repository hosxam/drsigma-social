"""one disc from above (slice through the low back). front of the body at the top, back at the bottom.
bulge: sd = to one side, cn = straight back. every root is a disc that gets pushed; the ones that cannot get away go flat"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
OUT='/home/claude/px/vid/horsetail/'
PA=dict(bone=hx('3a2620 5c4030 806048 a48462 c0a27c d6bc96 e6d2ae f0e2c6 f8f0dc'),canc=hx('5c1c20 883430 b05a48 cc8264 e2a986 f2ccac'),ann=hx('14303e 20485c 34687a 508c98 78aeb2 a4ced0 d0eae8'),nuc=hx('2aa0c4 50c4dc 84e0ec b8f4f4 e6ffff ffffff'),fat=hx('5a2c10 86521a b47c2c d8a848 f0cc78 fae6ae'),mus=hx('2c0614 4a0e20 6c1a2e 8e2c3e b04452 cc666a e4928c'),dura=hx('4a3466 6e5490 967cb8 bea8da e2d6f4'),csf=hx('0a0618 140c2c 20143e 2e1e54'),
 b=hx('08305c 0e5298 1a7ad0 3aa8f4 80d4ff d8f6ff'),g=hx('5a3800 8a5600 c88a10 f4b820 ffdc60 fff6b8'),o=hx('5c1a10 8c2c1c c44c30 f07850 ffa884 ffe0d0'),v=hx('3a1068 5a1c98 8638d4 b060f8 d49cff f4e0ff'),x=hx('1c1a24 2e2c3a 464456 626074 848296 b0aec0'))
CXA,DY,CY=150,150,262                                         # disc centre y, canal centre y
nA,nB,nC=noise(H,W,22,3),noise(H,W,5,9),noise(H,W,2.2,4)
def smn(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell_(x,y,a,b,p=2.):r=(np.abs(x/a)**p+np.abs(y/b)**p)**(1/p);return (r-1)*min(a,b)
x,y=X_-CXA,Y_
disc0=np.maximum(ell_(x,y-DY,112,76,2.5),-(ell_(x,y-(DY+118),64,50)))        # kidney shaped: hollow at the back
ROOTS=[]
r_=np.random.default_rng(6)
for s in(1,-1):
    for i,(u,w) in enumerate(((36,-8),(38,8),(33,-22),(31,22),(23,-13),(25,5))):ROOTS.append((s*u,CY+4+w,7.,'b'))
for u,w,k in((-8,-2,'g'),(8,2,'g'),(-9,16,'o'),(9,18,'o'),(-14,30,'v'),(13,31,'v'),(0,28,'v'),(0,9,'v')):ROOTS.append((u,CY+4+w,6.2,k))
EXIT=[(74,CY-8,10.,'b'),(-74,CY-8,10.,'b')]                      # the root about to leave on each side
def blob(sd,cn):
    """signed distance of the disc material pushed out"""
    d=disc0.copy();yb=DY+58
    if cn>0:d=smn(d,ell_(x,y-(yb+cn*.5+4),30+cn*.16,14+cn*.55,2.2),9)
    if sd>0:d=smn(d,ell_((x-68)*.94+(y-yb+10)*.34,(y-yb+10-sd*.36)*.94-(x-68)*.34,22+sd*.18,14+sd*.46,2.2),9)
    return d
def solve(sd,cn):
    D=blob(sd,cn);gy,gx=np.gradient(cv2.GaussianBlur(D.astype(np.float32),(0,0),2));P=np.array([[a+CXA,b] for a,b,_,_ in ROOTS+EXIT],float);R=np.array([c for _,_,c,_ in ROOTS+EXIT]);n=len(ROOTS);home=P.copy()
    sac=lambda q:np.hypot((q[:,0]-CXA)/52,(q[:,1]-(CY+4))/43)
    for it in range(420):
        P[:]+=(home-P)*.02
        i=np.clip(P.round().astype(int),0,[W-1,H-1]);dd=D[i[:,1],i[:,0]];g=np.stack([gx[i[:,1],i[:,0]],gy[i[:,1],i[:,0]]],1);p=np.maximum(0,R*.72+3-dd);P+=g*p[:,None]*.5
        df=P[:,None]-P[None];ds=np.hypot(df[...,0],df[...,1])+1e-6;ov=np.maximum(0,(R[:,None]+R[None])*.80-ds);np.fill_diagonal(ov,0);P+=(df/ds[...,None]*ov[...,None]).sum(1)*.22
        s=sac(P[:n]);k=s>.86;P[:n][k]=(P[:n][k]-[CXA,CY+4])*(.86/s[k])[:,None]+[CXA,CY+4]
        e=P[n:];e[:,0]=np.where(e[:,0]>CXA,np.clip(e[:,0],CXA+62,CXA+90),np.clip(e[:,0],CXA-90,CXA-62));e[:,1]=np.clip(e[:,1],CY-26,CY+12)
    i=np.clip(P.round().astype(int),0,[W-1,H-1]);dd=D[i[:,1],i[:,0]];gap=dd/R;sq=np.clip(1.35-gap*.9,0,1)*(1 if sd+cn>4 else 0);ang=np.arctan2(gy[i[:,1],i[:,0]],gx[i[:,1],i[:,0]]);return D,P,R,sq,ang
def paint(sd,cn,dead=None):
    D,P,R,sq,ang=solve(sd,cn);v=np.full((H,W),.5);im=np.zeros((H,W,3),np.uint8);L=np.zeros((H,W),np.int8)
    def put_(k,p,val,l):im[k]=ramp(np.clip(np.broadcast_to(val,(H,W)),0,.99),PA[p],.8)[k];L[k]=l
    ax_=np.abs(x)
    # muscles behind and beside, with fat seams
    fib=np.sin((ax_*.5+y*.22)*.8+nA*3)*.08+.10*(nC-.5);put_(np.ones((H,W),bool),'mus',.40+.22*(nA-.5)+fib+.12*(nB-.5),1)
    se=np.minimum(np.abs(np.hypot(ax_-52,(y-392)*.72)-44-10*(nA-.5)),np.abs(np.hypot(ax_-150,(y-385)*.75)-62-12*(nA-.5)));se=np.minimum(se,np.where(y<330,np.abs(np.hypot(ax_-150,(y-190)*.8)-52-10*(nA-.5)),99));put_(se<2.6,'fat',.42+.4*nB,2)
    # psoas each side of the disc, front fat
    put_((y<DY-58+18*np.cos(x*.02)),'fat',.45+.35*(nA-.5)+.2*nB,2)
    # bone behind: facets, lamina, spinous process
    fc=np.minimum(ell_((ax_-92)*.9+(y-318)*.42,(y-318)*.9-(ax_-92)*.42,30,17,2.6),ell_((ax_-112)*.9+(y-292)*.42,(y-292)*.9-(ax_-112)*.42,28,14,2.6))
    lam=np.abs((y-322)-(66-ax_)*.62)/1.18-13;lam=np.maximum(lam,np.maximum(ax_-92,-ax_-1));sp=np.maximum(ax_-(9+5*np.exp(-((y-440)/26)**2)),np.maximum(352-y,y-452));B_=smn(smn(lam,sp,10),fc+0,4);k=B_<0;put_(k,'canc',.48+.35*(nB-.5)+.25*(nC-.5),3);put_(k&(B_>-5),'bone',.66-.012*(y-320)*.5-.10*(x>0),4)
    jo=np.abs((ax_-101)*.42-(y-305)*-.9)<2.2;put_(jo&(np.hypot(ax_-101,y-305)<27),'nuc',.6,5)
    # yellow ligament inside the lamina, epidural fat triangle
    can=np.minimum(ell_(x,y-(CY+6),64,54,2.4),np.maximum(ax_-104+.25*np.abs(y-(CY-8)),np.abs(y-(CY-8))-17));kc=(can<0)&(B_>-1);put_(kc&(can>-7)&(y>CY),'fat',.62+.2*nB,6);put_((can<-3)&(B_>0),'fat',.30+.30*nB,6)
    # sac: circle that gives way to the disc
    S_=np.maximum(ell_(x,y-(CY+4),54,45,2.2),-(D-3.5));k=S_<0;put_(k,'csf',.30+.25*nA-.2*(y>CY),7);put_(k&(S_>-3.2),'dura',.62-.004*(y-CY)-.002*x,8)
    # the disc itself
    k=D<0;rr=np.clip(1+D/72.,0,1);lamn=np.sin((-D)*.62+nA*1.2);put_(k,'ann',.50+.20*lamn+.10*(nB-.5)-.0012*(x+y-DY),9)
    nu=ell_(x,y-(DY-2),62,36,2.4);ch=np.full((H,W),99.)
    if cn>0:ch=np.minimum(ch,np.maximum(np.abs(x+2*np.sin(y*.2))-(5+cn*.10),np.maximum(DY-y,D+9)));ch=np.minimum(ch,np.maximum(D+11,ell_(x,y-(DY+66+cn*.5),30,24+cn*.42)))
    if sd>0:
        t_=np.clip((y-DY)/70,0,1);ch=np.minimum(ch,np.maximum(np.abs(x-66*t_)-(5+sd*.08),np.maximum(DY-y,D+9)));ch=np.minimum(ch,np.maximum(D+11,ell_(x-66,y-(DY+56+sd*.36),20,12+sd*.4)))
    nu=smn(nu,ch,6);k&=nu<0;put_(k,'nuc',.52+.010*np.minimum(-nu,30)+.16*(nB-.5)-.001*(x+y-DY),10)
    # roots
    names=[q[3] for q in ROOTS+EXIT];lab=np.zeros((H,W),np.int8)
    for i,((px,py),r,s,a) in enumerate(zip(P,R,sq,ang)):
        dx,dy=X_-px,Y_-py;u=dx*np.cos(a)+dy*np.sin(a);w=-dx*np.sin(a)+dy*np.cos(a);ra,rb_=r*(1-.62*s),r*(1+.42*s);e=np.hypot(u/ra,w/rb_);k=(e<1.0+1.4/ra);im[k]=(14,6,20);k=e<1;n_=np.clip(.86-.55*e**1.6-.045*(dx+dy)/r*2.2,0,.99);n_=n_-.10*((np.sin(dx*2.1+i)*np.sin(dy*2.1))>.35);im[k]=ramp(n_,PA[names[i]],.7)[k];lab[k]=i+1
    e=np.zeros((H,W),bool);G_=np.select([np.isin(L,(3,4)),np.isin(L,(9,10)),np.isin(L,(7,8)),L==5],[1,2,3,4],0)
    for s_ in((0,1),(1,0)):r=np.roll(G_,s_,(0,1));e|=(r!=G_)
    im[e&(lab==0)]=(26,8,18)
    return dict(im=im,lab=lab,P=P,sq=sq,L=L)
NM=[q[3] for q in ROOTS+EXIT]
if __name__=='__main__':
    import time;t=time.time();o=dict(sd=[paint(q,0) for q in np.linspace(0,46,9)],cn=[paint(0,q) for q in np.linspace(0,55,11)]);pickle.dump(o,open(OUT+'a/ax.pkl','wb'));print(time.time()-t)
    cv2.imwrite(OUT+'t/ax.png',np.concatenate([o['sd'][0]['im'],o['sd'][8]['im'],o['cn'][5]['im'],o['cn'][10]['im']],1)[180:330].repeat(2,0).repeat(2,1)[...,::-1])
