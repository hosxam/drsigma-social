import sys;sys.path.insert(0,'/home/claude/px/vid/sparring');sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
from facepe_q import paint as paintf
D_='/home/claude/px/vid/sparring/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
MIC,HND,PPL,HER,RHC=pk('mic'),pk('hands'),pk('ppl'),pk('her'),pk('rhc')
RN=np.random.default_rng(21).random((400,6));BV=np.tile(B8+.5,(66,38))[:VH,:VW];BMF=np.tile(B8+.5,(66,38))[:H,:W]
YV,XV=np.mgrid[0:VH,0:VW].astype(np.float32)
AMB=(232,150,40);LIL=(150,120,210);ICE=(70,170,210)
def rl(v,p,d=.8):
    p=hx(p) if isinstance(p,str) else p;h,w=v.shape;return p[np.clip((np.clip(v,0,.99)*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*d).astype(int),0,len(p)-1)].astype(np.uint8)
def sp(im,s,x,y,al=1.,sc=1.,tint=None):
    """paste rgba centred, nearest, dithered fade, tint=(rgb,amount)"""
    if abs(sc-1)>.03:s=cv2.resize(s,(max(1,int(s.shape[1]*sc)),max(1,int(s.shape[0]*sc))),interpolation=0)
    hh,ww=im.shape[:2];x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,ww-x0),min(h,hh-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e];c=q[...,:3]
    if al<1:k=k&(np.tile(B8+.5,(66,80))[y0+b:y0+d,x0+a:x0+e]<al)
    if tint is not None:c=(c*(1-tint[1])+np.array(tint[0])*tint[1]).astype(np.uint8)
    T[k]=c[k]
def ims(d):return np.dstack([d['im'],(d['m']*255).astype(np.uint8)]).astype(np.uint8)
def rotp(im,d,x,y,rot=0.,sc=1.,ax=None,sh=None):
    """paste sprite dict rotated; ax = sprite pixel that lands on x,y"""
    a,m=(d['im'],d['m']) if isinstance(d,dict) else (d[...,:3],d[...,3]>0);h,w=m.shape;ax=ax or (w/2,h/2);A=cv2.getRotationMatrix2D(ax,rot,sc);A[0,2]+=x-ax[0];A[1,2]+=y-ax[1];S_=(im.shape[1],im.shape[0]);a=cv2.warpAffine(a,A,S_,flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,S_,flags=0)>0
    if sh:
        o=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,sh[0]],[0,1,sh[1]]]),S_,flags=0)>0;o&=~m;im[o]=(im[o]*sh[2]).astype(np.uint8)
    im[m]=a[m];return m
def near(L,r):k=min(L,key=lambda q:abs(math.log(q/r)));return k,r/k
def spr(im,kind,t,x,y,r,ph=0.,al=1.,tint=None):
    """kind 'v' virus, 0/1/2 guard asleep/awake/eating ; r = pixel radius"""
    if r<2.2 or r>150:return
    if kind=='v':k,s=near(MIC['v'],r);q=MIC['v'][k][int(t*3+ph)%8]
    else:k,s=near([9,13,18,25,35,50],r);q=MIC['g'][(kind,k)][int(t*(5 if kind else 1.4)+ph)%8]
    sp(im,q,x,y,al,s if abs(s-1)>.09 else 1.,tint)
# ================================================= the hall: inside a blood vessel, sentry niches in the wall
A_,B_=1.,1.32;NT,NZ,ZP=1024,1664,10.4;DZ=1.3
NI=[(s,i*DZ+(.0 if s>0 else .65)) for i in range(8) for s in(1,-1)];HW_,P0,P1=.36,-.36,.20
def nmask(ph,z):
    """niche index+1 in wall coordinates (ph angle, z), 0 = wall ; also distance to its edge"""
    o=np.zeros(ph.shape,int);e=np.full(ph.shape,9.)
    for i,(s,z0) in enumerate(NI):
        d=np.abs((z-z0+ZP/2)%ZP-ZP/2);a=(ph if s>0 else np.pi-ph);a=(a+np.pi)%(2*np.pi)-np.pi;top=P1+.30*np.sqrt(np.clip(1-(d/HW_)**2,0,1));k=(d<HW_)&(a>P0)&(a<top);o[k]=i+1
        q=np.maximum(np.maximum(d-HW_,(P0-a)*1.1),(a-top)*1.1);q=np.where(k,9,q);e=np.minimum(e,q)
    return o,e
def _tex():
    f=D_+'a/hall.npz'
    if os.path.exists(f):q=np.load(f);return [q[k] for k in q.files]
    from scipy.spatial import cKDTree
    ph=(np.arange(NT)+.5)/NT*2*np.pi-np.pi;z=(np.arange(NZ)+.5)/NZ*ZP;PH,Z=np.meshgrid(ph,z,indexing='ij');S_=PH*1.16;r=np.random.default_rng(5);n=900;P=np.stack([r.uniform(-np.pi,np.pi,n)*1.16,r.uniform(0,ZP,n)],1);L=2*np.pi*1.16
    for _ in range(3):
        g=np.stack([r.uniform(-L/2,L/2,60000),r.uniform(0,ZP,60000)],1);T=np.concatenate([P+[a,b] for a in(-L,0,L) for b in(-ZP,0,ZP)]);w=np.array([1,.45]);j=cKDTree(T*w).query(g*w)[1]%n
        # lloyd step, periodic
        d=g-P[j];d[:,0]-=L*np.round(d[:,0]/L);d[:,1]-=ZP*np.round(d[:,1]/ZP);c=np.bincount(j,minlength=n)+1e-6;P=P+np.stack([np.bincount(j,d[:,0],n)/c,np.bincount(j,d[:,1],n)/c],1)
    T=np.concatenate([P+[a,b] for a in(-L,0,L) for b in(-ZP,0,ZP)]);wb=.035*np.sin(Z*9+S_*4)+.02*np.sin(S_*17-Z*5);Q=np.stack([(S_+wb).ravel(),(Z+wb*.6).ravel()*.45],1);d,j=cKDTree(T*np.array([1,.45])).query(Q,k=2);e=((d[:,1]-d[:,0])).reshape(NT,NZ);c=T[j[:,0]]*np.array([1,.45]);dx=(Q-c)
    lob=np.clip(e/.05,0,1);ny=(dx[:,0]/.12).reshape(NT,NZ);nx=(dx[:,1]/.12).reshape(NT,NZ);nu=np.hypot(ny*1.3+.1,nx*.9)
    v=.50+.13*lob-.34*(e<.010)+.07*ny*0-.06*nx+.05*(((j[:,0]%n)*37%17)/17.-.5).reshape(NT,NZ)*2;v+=.05*np.sin(S_*60+Z*7+4*np.sin(Z*5));v=np.where(nu<.42,v-.17+.10*(nu<.20)-.10*(nu>.34),v)
    N,E=nmask(PH,Z);rim=(E<.085);v=np.where(rim,.80-.45*np.abs(E/.085-.45)+.08*np.sign(np.sin(S_*34+Z*34)),v);v=np.where(E<.010,.10,v);v=np.where((E>.085)&(E<.105),.16,v)
    np.savez(f,(np.clip(v,0,1)*255).astype(np.uint8),N.astype(np.uint8),rim.astype(np.uint8));return _tex()
TX,NM,RIM=_tex()
# light of each lamp on a coarse wall map
_lp=(np.arange(128)+.5)/128*2*np.pi-np.pi;_lz=(np.arange(208)+.5)/208*ZP;_LP,_LZ=np.meshgrid(_lp,_lz,indexing='ij')
def _lm(i):s,z0=NI[i];a=0.62 if s>0 else np.pi-.62;d=(_LP-a+np.pi)%(2*np.pi)-np.pi;dz=(_LZ-z0+ZP/2)%ZP-ZP/2;return np.exp(-(d**2*1.35+dz**2)/.42)+.35*np.exp(-(d**2+dz**2)/1.8)
LMAP=np.stack([_lm(i) for i in range(16)]).astype(np.float32)
HER_=hx('14040c 2a0814 48101e 6a1c28 8e2e32 b0463e cc664e e08c68 f0b48c fad8b4 fff2dc');HIS_=hx('05060f 0a0d1e 121832 1c2648 2a3860 3c4e7a 546a94 7288ac 98aac4 c0cedc e6eef2')
HERB=hx('1c0a10 341420 542632 7c4040 a4604e c88862 e8b67e fbe0ac');HISB=hx('04050c 080a18 0e1328 161e3c 222e54 34446c 506288 7a8cac')
class Cam:
    def __init__(s,x=0,y=0,z=0,yaw=0,pitch=0,zm=1.,roll=0.):
        s.o=np.array([x,y,z],float);s.f=150.*zm;a,b=math.radians(yaw),math.radians(pitch);r=math.radians(roll);Ry=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);Rx=np.array([[1,0,0],[0,math.cos(b),math.sin(b)],[0,-math.sin(b),math.cos(b)]]);Rz=np.array([[math.cos(r),-math.sin(r),0],[math.sin(r),math.cos(r),0],[0,0,1]]);s.R=(Ry@Rx@Rz).astype(np.float32)
    def __call__(s,p):q=(np.asarray(p,float)-s.o)@s.R;z=max(q[2],.02);return 135+s.f*q[0]/z,240-s.f*q[1]/z,s.f/z,q[2]
def hall(cam,on,pal=HER_,palb=HERB,amb=.30,red=0.):
    """on = 16 lamp brightnesses"""
    X=(XV-134.5)/cam.f;Y=-(YV-239.5)/cam.f;R=cam.R;dx=R[0,0]*X+R[0,1]*Y+R[0,2];dy=R[1,0]*X+R[1,1]*Y+R[1,2];dz=R[2,0]*X+R[2,1]*Y+R[2,2];ox,oy,oz=[float(v) for v in cam.o]
    def hit(k):
        a2,b2=1/(A_*k)**2,1/(B_*k)**2;a=dx*dx*a2+dy*dy*b2+1e-9;b=ox*dx*a2+oy*dy*b2;c=ox*ox*a2+oy*oy*b2-1;t=(-b+np.sqrt(np.maximum(b*b-a*c,0)))/a;x,y,z=ox+t*dx,oy+t*dy,oz+t*dz;ph=np.arctan2(y/(B_*k),x/(A_*k));return t,ph,z
    ix=lambda ph,z:(np.clip(((ph+np.pi)/(2*np.pi)*NT).astype(np.int32),0,NT-1),((z/ZP*NZ).astype(np.int32))%NZ)
    t,ph,z=hit(1.);i,j=ix(ph,z);v=TX[i,j].astype(np.float32)/255.;n=NM[i,j];L=np.tensordot(np.asarray(on,np.float32),LMAP,1);l=L[i>>3,j>>3]
    lum=v*(amb+.95*l)+.10*l
    k=n>0;nk=k.any();back=np.zeros_like(k)
    if nk:
        t2,ph2,z2=hit(1.42);i2,j2=ix(ph2,z2);same=NM[i2,j2]==n;back=k&same;o_=np.concatenate([[0],np.asarray(on)]).astype(np.float32)[n];s0=np.array([0]+[a for a,_ in NI])[n];p2=np.where(s0>0,ph2,np.pi-ph2);p2=(p2+np.pi)%(2*np.pi)-np.pi
        lum=np.where(back,(.26+.10*np.sin(p2*70)*(np.abs(np.sin(z2*24))>.2))*(.55+.4*amb)+o_*np.clip(.62-1.5*(.35-p2),.05,.75),np.where(k,(.16+.10*amb)+.42*o_,lum))
    fog=np.clip(1.10-.135*np.maximum(t,0),0.10,1.);im=rl(lum*fog,pal,.9)
    q=k|(RIM[i,j]>0);b=rl(lum*fog*1.02,palb,.9);im[q]=b[q]
    if red>0:im=np.clip(im*np.array([1+.55*red,1-.25*red,1-.30*red])+np.array([46,0,6])*red,0,255).astype(np.uint8)
    return im
def lampdraw(im,cam,on,pal):
    for i,(s,z0) in enumerate(NI):
        for w in(-ZP,0,ZP):
            z=z0+w
            if not .25<z-cam.o[2]<7:continue
            a=.60 if s>0 else np.pi-.60;x,y,sc,d=cam((A_*.93*math.cos(a),B_*.93*math.sin(a),z))
            if d<.25:continue
            r=.052*sc
            if r<1.2 or not -40<x<310:continue
            g=on[i];x_,y_=int(x),int(y)
            if g>.1:q=np.hypot(XV-x,YV-y);h=(q<r*4.2)&(BV<.62*g*np.clip(1.15-q/(r*4.2),0,1));im[h]=np.clip(im[h]*.45+np.array([255,206,120])*.6,0,255).astype(np.uint8)
            cv2.circle(im,(x_,y_),int(r+1.5),(18,10,18),-1);cv2.circle(im,(x_,y_),max(1,int(r)),(255,214,120) if g>.5 else (150,104,70) if g>.1 else (52,58,84),-1)
            if r>2.5:cv2.circle(im,(int(x-r*.3),int(y-r*.3)),max(1,int(r*.4)),(255,252,226) if g>.5 else (96,106,136),-1);cv2.line(im,(x_-int(r),y_-int(r)-1),(x_+int(r),y_-int(r)-1),(18,10,18),max(1,int(r*.4)))
def npos(i,z0=None,dep=1.12):s,z=NI[i];return np.array([s*A_*dep,B_*dep*math.sin(-.02),z if z0 is None else z0])
def fogc(d,his):k=cl((d-1.6)/6.5)*.85;return ((10,12,30) if his else (44,10,22),k)
def putall(im,cam,t,items,his=False):
    """items: (pos, kind, world radius, phase, alpha). painter's order"""
    L=[]
    for it in items:
        x,y,sc,d=cam(it[0])
        if d>.22:L.append((d,x,y,sc,it))
    for d,x,y,sc,(p,k,r,ph,al) in sorted(L,key=lambda q:-q[0]):
        if k=='r':
            R_=r*sc
            if R_<1.6 or R_>70:continue
            q=RHC['herl' if his else 'herm'][int(t*4+ph)%len(RHC['herl'])];sp(im,q,x,y,al,R_*2.2/q.shape[1],(fogc(d,his)[0],max(fogc(d,his)[1],.28 if his else 0)))
        elif k=='glow':
            R_=r*sc;q=np.hypot((XV-x),(YV-y)*2.0);h=(q<R_)&(BV<al*np.clip(1.2-q/R_,0,1));im[h]=np.clip(im[h]*.45+np.array([206,170,255])*.6,0,255).astype(np.uint8)
        else:spr(im,k,t,x,y,r*sc,ph,al,fogc(d,his))
def reds(t,n,z0,v=.55,his=False):
    o=[]
    for i in range(n):
        a,b,c,d,e,f=RN[i];an=a*6.283;ra=.50+.38*b;z=z0+.3+((c*7-t*v*(.7+.6*e))%7);o.append((np.array([math.cos(an)*ra,math.sin(an)*ra*1.25,z]),'r',.085,d*12,1.))
    return o
def quad(im,cam,pic,cs):
    """picture stuck on four 3-D corners (tl,tr,br,bl)"""
    P=[cam(c) for c in cs]
    if min(p[3] for p in P)<.2:return
    h,w=pic.shape[:2];M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32([p[:2] for p in P]));a=cv2.warpPerspective(pic,M_,(VW,VH),flags=0);k=a[...,3]>0;im[k]=a[k][:,:3]
def _portrait():
    h,w=120,92;yy,xx=np.mgrid[0:h,0:w].astype(float);e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));im=np.zeros((h,w,4),np.uint8);im[...,3]=255;im[...,:3]=rl(.42+.35*np.exp(-(((xx-46)/34)**2+((yy-52)/40)**2)),'2a1a3a 4a3058 745078 a47c94 d4b0ac f4dcc4')
    lit=np.where((xx<yy*w/h)&(xx<w-1-yy*w/h)|(yy<h/2)&(np.abs(xx-w/2)/w<np.abs(yy-h/2)/h),.8,.42);f=e<11;im[...,:3][f]=rl(lit+.16*np.sin(e*.9),'3c1c04 744010 b4741c e4ac3c fcd878 fff4c4')[f];im[e<1,:3]=(24,10,14);im[(e>=11)&(e<12.4),:3]=(50,24,14);q=im[...,:3].copy();sp(q,MIC['v'][28][1],46,56);im[...,:3]=q;return im
PORT=_portrait()
def ropes(im,cam,z0,z1,part,q=1.,y0=-1.0,h=.52,hw=.62):
    """boxing ring standing on the vessel floor. part 'b' back and sides, 'f' front"""
    if q<=0:return
    C_=[(-hw,z0),(hw,z0),(hw,z1),(-hw,z1)];S_=[(2,3),(1,2),(3,0)] if part=='b' else [(0,1)]
    def P(x,y,z):a=cam((x,y,z));return (int(a[0]),int(a[1])),a[2],a[3]
    for a,b in S_:
        for j,c in enumerate(((226,52,64),(244,240,230),(60,118,220))):
            y=y0+h*(1-.28*j)*q;pts=[]
            for u in np.linspace(0,1,9):
                p=P(lp(C_[a][0],C_[b][0],u),y-.05*math.sin(u*math.pi),lp(C_[a][1],C_[b][1],u))
                if p[2]>.2:pts.append(p[0]);sc=p[1]
            if len(pts)>1:w=max(1,int(.026*sc));cv2.polylines(im,[np.array(pts,np.int32)],False,(18,10,20),w+2);cv2.polylines(im,[np.array(pts,np.int32)],False,c,w)
    for i in((2,3) if part=='b' else (0,1)):
        x,z=C_[i];a,sc,d=P(x,y0-.12,z);b=P(x,y0+(h+.06)*q,z)[0]
        if d>.2:w=max(2,int(.07*sc));cv2.line(im,a,b,(18,10,20),w+2);cv2.line(im,a,b,(206,160,70),w);cv2.line(im,(a[0]-w//4,a[1]),(b[0]-w//4,b[1]),(255,226,150),max(1,w//4));cv2.circle(im,b,max(2,int(w*.8)),(18,10,20),-1);cv2.circle(im,b,max(1,int(w*.6)),(250,210,110),-1)
# ================================================= HUD
def panel(v,x,y,w,h,col):
    v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(18,16,24);v[max(0,y):y+h,x:x+w]=(16,16,34);v[max(0,y):max(0,y+2),x:x+w]=col
def hud(v,t,t0,nv,ng,pop=0.,nap=False):
    """virus copies in numbers, six guard lamps"""
    y=int(lp(-50,26,ss(t,t0,t0+.18)))
    if y<0:return
    hot=nv>=8;panel(v,12,y,112,42,(255,80,96) if hot else (176,150,240));txt(v,(20,y+5),'VIRUS COPIES',SK,(196,190,230));txt(v,(116,y+28-int(3*pop)),str(nv),VT(32),(255,120,130) if hot else (236,228,255),'rm');sp(v,MIC['v'][7][int(t*3)%8],32,y+28)
    panel(v,134,y,124,42,(255,200,96) if ng else (90,100,140));txt(v,(142,y+5),'GUARDS',SK,(196,190,230))
    if nap:
        if ng==0:txt(v,(250,y+5),'ASLEEP',SK,(230,200,150),'ra')
    elif ng==0 and int(t*4)%2:txt(v,(250,y+5),'NONE',SK,(255,130,140),'ra')
    for i in range(6):
        x=151+i*18;cv2.circle(v,(x,y+27),7,(8,8,18),-1);cv2.circle(v,(x,y+27),6,(255,206,110) if i<ng else (150,112,70) if nap else (40,44,68),-1 if i<ng else 1)
        if i<ng:cv2.circle(v,(x-2,y+25),2,(255,250,220),-1)
def tick(v,x,y,k,s=1.):
    P=np.array([(0,10),(8,20),(26,-6)])*s+[x,y]
    for ww,cc in((9,(14,30,26)),(5,(60,214,140))):
        if k>0:e=P[0]+(P[1]-P[0])*cl(k*2);cv2.line(v,tuple(int(q) for q in P[0]),tuple(int(q) for q in e),cc,ww)
        if k>.5:e=P[1]+(P[2]-P[1])*(k*2-1);cv2.line(v,tuple(int(q) for q in P[1]),tuple(int(q) for q in e),cc,ww)
def tag(v,x,y,s,col,k=1.):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;h=int(28*cl(k))
    if h<4:return
    panel(v,x,y,w,h,col)
    if h>=28:txt(v,(x+w//2+1,y+15),s,VT(32),(248,244,230),'mm')
# ================================================= rooms and people
n3=noise(H,W,24,5);n1=noise(H,W,5,3)
def _sky():
    im=rl(np.clip(.25+.0021*Y_+.05*n3,0,.99),'3c7ab0 5a9cc8 86bcd8 b4d8e2 e0ecdc fbe8c0 ffd9a0')
    for x,h,w in((0,150,26),(24,205,20),(46,120,30),(74,240,16),(92,165,34),(126,130,26),(150,190,18),(170,140,40)):k=(X_>=x)&(X_<x+w)&(Y_>300-h);im[k]=rl(.35+.002*(300-Y_),'5a5a86 7c7ca0 a09cb4 c8bcc4')[k];q=k&((X_-x)%6<2)&(Y_%9<4);im[q]=(255,236,190)
    return im
SKY=_sky()
def motes(im,t,n=20,col=(255,236,196)):
    for i in range(n):a,b,c,d,e,f=RN[i+60];x=int((a*W+t*7*(1+e))%W);y=int((b*H-t*8*(1+d)+6*math.sin(t+c*6))%H);im[y,x]=col
def lay(im,z,q,dx=0,dy=0):
    x,y=q['o'];h,w=q['m'].shape;x+=int(round(dx));y+=int(round(dy));a,b=max(0,-x),max(0,-y);e,d=min(w,W-x),min(h,H-y)
    if e<=a or d<=b:return
    S_=(slice(y+b,y+d),slice(x+a,x+e));Q=(slice(b,d),slice(a,e));k=q['m'][Q]
    if z is not None:k=k&(q['z'][Q]>z[S_]);z[S_][k]=q['z'][Q][k]
    im[S_][k]=q['im'][Q][k]
def _wb():b=PPL['wbg'];im=np.where(b['m'][...,None],b['im'],SKY);z=np.where(b['m'],b['z'],-9).astype(np.float32);return im.astype(np.uint8),z
WBG,WBZ=_wb()
def wide(t,look=1.,walk=0.,vial=True):
    im,z=WBG.copy(),WBZ.copy();motes(im,t,14);bl=(t+.5)%2.7<.12;lay(im,z,PPL['wsis'][1 if (t+1.4)%3.1<.12 else 0],0,.6*math.sin(t*2.3));lay(im,z,PPL['wboy'][(2 if bl else 1) if look>.5 else 0],0,.6*math.sin(t*2.0+1))
    nx=walk*150;lay(im,z,PPL['wnur'],nx,-abs(math.sin(walk*9))*3);x,y=PPL['nhand']
    if vial:rotp(im,HND[('v',1,44,6)],x+nx+1,y-9-abs(math.sin(walk*9))*3,0,.62)
    return im,(x+nx,y-14)
def _wall(seed=0,berry=False):
    v=.50+.07*n3+.03*n1+.22*np.exp(-(((X_-60)/130)**2+((Y_-120)/170)**2));im=rl(v,'5a2614 7e3a1c a25428 c0703a d68c52 e6a870 f0c092 f7d6b2 fce9d0')
    if berry:       # a year ago: party bunting on a sage wall
        im=rl(v,'163020 244630 366044 4c7a5a 689472 86ac8c a6c4a8 c4dac4 e0ecdc')
        for j,(y0,sg) in enumerate(((70,26),(128,20))):
            xs=np.linspace(-10,310,60);ys=y0+sg*np.sin((xs+j*60)/300*np.pi*1.4);cv2.polylines(im,[np.stack([xs,ys],1).astype(np.int32)],False,(60,40,50),2)
            for i in range(9):x=8+i*35+j*14;y=y0+sg*math.sin((x+j*60)/300*math.pi*1.4);p=np.array([(x-11,y),(x+11,y+1),(x,y+25)],np.int32);cv2.fillPoly(im,[p],[(226,90,100),(244,190,80),(90,150,210),(240,232,214)][(i+j)%4]);cv2.polylines(im,[p],True,(50,30,44),1)
    return im
WALLA,WALLS=_wall(),_wall(1,True)
def sisb(t):
    im=WALLS.copy();motes(im,t);i=3 if (t+.2)%2.3<.11 else (0,1,2,1)[int(t*2.6)%4];lay(im,None,PPL['sis'][i],0,1.2*math.sin(t*3));return im
def boyb(t,mood='calm',pl=False):
    im=WALLA.copy();motes(im,t);bl=(t+.9)%2.6<.12;i={'calm':2 if bl else 1,'down':2 if bl else 0,'ok':5 if bl else (3,4)[int(t*2)%2]}[mood];q=PPL['boyp'][i] if pl and i>=3 else PPL['boy'][i];lay(im,None,q,0,1.2*math.sin(t*2.3));return im
def _drip():
    im,m=PPL['drip'][0];return [np.where(m[...,None],i,SKY).astype(np.uint8) for i,_ in PPL['drip']]
DRIP=_drip()
def driproom(t):
    im=DRIP[1 if (t+.6)%2.4<.12 else 0].copy();motes(im,t,14);u=(t*1.5)%1;x,y=48,int(lp(152,164,u*u));cv2.circle(im,(x,y),2,(255,236,160),-1)
    for i in range(5):                      # bright beads run down the line
        q=(t*.45+i/5)%1;P=np.array([(48,176),(52,250),(70,330),(100,356),(146,350)]);k=q*4;j=min(3,int(k));p=P[j]+(P[j+1]-P[j])*(k-j);im[int(p[1])-1:int(p[1])+1,int(p[0])-1:int(p[0])+1]=(255,226,120)
    return im
# ================================================= the fridge, seen from inside
def _herc():
    f=HER['face'];im=f['im'].copy().astype(float);r,g,b=im[...,0],im[...,1],im[...,2];k=f['m']&~f['face']&(r>b*1.12)&(Y_>300);v=(im@np.array([.3,.59,.11]))/255.;im[k]=rl(v*1.25+.18,'343a50 505a72 727e94 929eb0 b0bac8 c8d0da dce2e8 ecf0f3 f8fafb')[k];return im.astype(np.uint8)
HERI=_herc()
@functools.lru_cache(30)
def _nface(o,gy,s):f=HER['face'];return paintf(HERI,f['P'],f['face'],o,-.25,(0,gy),1.,0.,s,0.,.12)
OX0,OX1,OY0,OY1=58,246,70,392
def _doorin():
    """inside of the door: ribbed white panel with two racks"""
    h,w=340,214;yy,xx=np.mgrid[0:h,0:w].astype(float);e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));v=.62+.10*(1-yy/h)-.10*xx/w+.05*np.sin(yy/3.)*(e>16)-.25*(e<3)+.16*((e>8)&(e<12))-.2*((e>=12)&(e<15));im=rl(v,'22344e 3c5674 5c7c9a 86a6be b0cad8 d4e6ea f0f8f6 ffffff')
    for y in(118,250):
        for i,(x,ww,hh,c) in enumerate(((26,26,54,'7a2c4c b84c74 e88ca4 fcd0d4'),(58,34,42,'2c5a40 4c8c62 82bc8c c8e6c4'),(98,22,60,'7a4a10 bc7c20 ecb44c fce6a4'),(128,30,46,'2a3c74 4866a8 7c9cd4 c8daf4'),(164,24,56,'5a3a74 8460a4 b494cc e8d6f0'))):
            k=(xx>=x)&(xx<x+ww)&(yy>=y-hh+14)&(yy<y+14);im[k]=rl(.85-.6*(xx-x)/ww+.1*((yy-y)%20<2),c)[k];b=k&((xx<x+1)|(xx>x+ww-2)|(yy<y-hh+15.5));im[b]=(20,26,44)
        k=(yy>=y-14)&(yy<y+18)&(xx>14)&(xx<w-14);q=rl(.55+.3*(yy<y-10)-.2*(yy>y+13),'4a6e90 78a0bc a8cad8 dceef0 ffffff');k2=k&((np.add(yy,xx)%2<1)|(yy<y-10)|(yy>y+14));im[k2]=q[k2];im[(np.abs(yy-y-18)<1)&k|(np.abs(yy-y+14)<1)&k]=(24,40,64)
    im[e<1.2]=(14,20,36);return im
DOORI=_doorin()
def _cab(light):
    """fridge walls, ceiling lamp, glass shelf with other vials; opening is masked out"""
    pal=hx('0c1c30 183450 2a5474 447c9c 6aa6c0 9accda c8e8ec eefafa ffffff') if light else hx('04060e 070b18 0b1224 101a32 182642 243656 34486c')
    cx,cy=151,222;v=np.zeros((H,W));L=X_<OX0;R=X_>=OX1;T_=Y_<OY0;B=Y_>=OY1
    dL=(OX0-X_)/OX0;dR=(X_-OX1)/(W-OX1);dT=(OY0-Y_)/OY0;dB=(Y_-OY1)/(H-OY1);m=np.stack([dL,dR,dT,dB]);w=m.argmax(0);q=m.max(0);inn=q<=0
    v=np.where(w==0,.60-.18*q,np.where(w==1,.48-.12*q,np.where(w==2,.74-.10*q,.66+.05*q)))+.03*n3
    rb=((Y_-cy)/(1+.9*q)/13)%1;v-=np.where((w<2)&(rb<.16),.12,0);v+=np.where((w<2)&(rb>.16)&(rb<.28),.07,0);v[(q>0)&(q<.045)]=.10;v[(q>=.045)&(q<.10)]=.95 if light else .5
    fr=noise(H,W,3,8);v+=np.where((q>.55)&(fr>.42)&(w!=3),.22,0);im=rl(v,pal)
    k=(w==2)&(q>.30)&(q<.72)&(np.abs(X_-150)<70+30*q);im[k]=(255,255,246) if light else (30,44,70)
    return im,inn
CABL,OPEN=_cab(1);CABD,_=_cab(0)
def shelf(im,light,live=True,x=150,vials=True):
    """glass shelf near the camera with a row of killed-vaccine vials; returns where the live vial stands"""
    y0=404;k=(Y_>=y0)&(Y_<y0+15);q=rl(.62+.25*np.sin(X_/19+1)*(Y_<y0+4)-.02*(Y_-y0),'1a4a68 3a82a0 74bccc b8e4e6 f0fefa' if light else '060c1c 0c1830 142848 20406a 34608c');im[k]=q[k];im[(Y_>=y0-2)&(Y_<y0)]=(226,252,252) if light else (44,72,104);im[(Y_>=y0+15)&(Y_<y0+17)]=(8,18,34)
    k=(Y_>=y0+17);im[k]=(im[k]*(.62 if light else .8)).astype(np.uint8)
    if vials:
        for xx,s in((26,1.),(272,1.)):rotp(im,HND[('v',0,130,6)],xx,y0-60,0,s) if light else rotp(im,dk(HND[('v',0,130,6)]),xx,y0-60,0,s)
@functools.lru_cache(8)
def _dk(k):q=HND[k];return dict(im=np.clip(q['im']*np.array([.18,.26,.42]),0,255).astype(np.uint8),m=q['m'])
def dk(q):
    for k,v in HND.items():
        if v is q:return _dk(k)
def fridge(t,door,vy=None,hand=0.,grip=True,gx=0.,nurse=True,vx=150,face=.7):
    """door 0 open..1 shut; vy None = vial in the hand; hand 0 far..1 at the shelf; the lamp dies when the door is shut"""
    lit=door<.93;im=WALLA.copy();im=np.clip(im*.80,0,255).astype(np.uint8);motes(im,t)
    if nurse:
        o=.08 if (t+.4)%2.7<.11 else .56;f=HER['face'];a=_nface(o,-.22,.8);put(im,a,f['m'],128+gx,238+1.5*math.sin(t*2.2),.70)
        k=(Y_>366)&(np.abs(X_-128-gx)<118-.9*np.clip(400-Y_,0,60));im[k]=rl(.62-.0016*(X_-60)+.05*n3,'505a72 727e94 929eb0 b0bac8 c8d0da dce2e8 f8fafb')[k]
    h_=HND[('livep' if grip else 'openp')];cab=CABL if lit else CABD
    if door>0:                              # door leaf swings in from the right
        a=(1-door)*math.radians(84);xf=OX1-(OX1-OX0)*math.cos(a)/(1+.55*math.sin(a));g=1/(1+.55*math.sin(a));yc=(OY0+OY1)/2;hh=(OY1-OY0)/2;M_=cv2.getPerspectiveTransform(np.float32([(0,0),(214,0),(214,340),(0,340)]),np.float32([(xf,yc-hh*g),(OX1,OY0),(OX1,OY1),(xf,yc+hh*g)]));dd=DOORI if lit else (DOORI*np.array([.13,.20,.36])).astype(np.uint8);dd=(dd*(.62+.38*door)).astype(np.uint8) if lit else dd
        k=cv2.warpPerspective(np.full(DOORI.shape[:2],255,np.uint8),M_,(W,H),flags=0)>0;q=cv2.warpPerspective(dd,M_,(W,H),flags=0);im[k]=q[k]
    im=np.where(OPEN[...,None],im,cab).astype(np.uint8);shelf(im,lit)
    if vy is not None:rotp(im,HND[('v',1,130,6)] if lit else _dk(('v',1,130,6)),vx,404-62-vy)
    if hand>0:x,y=h_['v'];k=ss(hand,0,1);rotp(im,h_,lp(vx+150,vx,k),lp(150,336-(0 if vy is None else vy),k),0,1.22,(x,y),(5,6,.6))
    if lit:                                 # cold air rolls down
        for i in range(16):a,b,c,d,e,f=RN[i+100];x=(a*W+t*14*(c-.5))%W;y=(b*H*.9+t*30*(.6+d))%(H*.9);r=9+12*e;k=((X_-x)**2/3+(Y_-y)**2<r*r)&(BMF<.13);im[k]=np.clip(im[k]*.5+128,0,255).astype(np.uint8)
    return im
# ================================================= two giant vials on the shelf (600 wide world, pan with ox)
def _bigvial(live):
    """vial in section: glass wall, liquid, cap. returns rgb, mask, liquid mask"""
    x=X_-150;hw=np.where(Y_>178,98.,np.where(Y_>132,98-46*np.sqrt(np.clip((178-Y_)/46,0,1))**1.6,52.));bot=np.clip((Y_-392)/22,0,1);hw=hw-(1-np.sqrt(np.clip(1-bot**2,0,1)))*22;m=(np.abs(x)<hw)&(Y_>104)&(Y_<414);d=hw-np.abs(x);u=x/hw
    im=rl(.34+.10*n3+.20*np.exp(-((u+.35)/.4)**2)-.15*np.abs(u),'3a2450 5a3c74 80609c a88cc0 d0b8dc f0e0f0' if live else '1e3450 345474 547c9c 80a6c0 b0cedc e0f0f4').copy()
    liq=m&(Y_>196+2*np.sin(X_/9))&(d>9)&(Y_<404);air=m&~liq;im[air]=rl(.45+.2*(1-np.abs(u))+.05*n3,'4a5c74 7488a0 a0b4c4 ccdce2 f2f8f8')[air];g=m&((d<9)|(Y_>=404));im[g]=rl(.55-.5*u+.05*n1,'34506a 5c8098 90b2c2 c8e0e6 f6fefe')[g];im[m&(np.abs(d-9)<.8)]=(60,84,110);sf=liq&(Y_<202+2*np.sin(X_/9));im[sf]=(250,236,250) if live else (232,246,250)
    c=(np.abs(x)<(62-3*((Y_>92)&(Y_<98))))&(Y_>44)&(Y_<118);im[c]=rl(.72-.42*x/62+.10*np.sign(np.sin(x/2.2))*(Y_<92)+.15*(Y_<52),'5a1c08 8a3410 bc5418 e47c2c f6a654 fccc8c ffeccc' if live else '1a2230 2c384a 465468 66768a 8a98aa b2bcc8 e8eef2')[c];M=m|c;o=(cv2.dilate(M.astype(np.uint8),np.ones((3,3)),iterations=2)>0)&~M;im[o]=(14,16,34);im[c&(np.abs(Y_-95)<1.2)]=(20,18,30);return im,M|o,liq
BVL,BVK=_bigvial(1),_bigvial(0)
STR=[(np.abs(X_-78-.02*Y_)<5)&(Y_>205)&(Y_<380),(np.abs(X_-92)<1.6)&(Y_>215)&(Y_<350)]
SHB=rl(.52+.07*n3+.25*np.exp(-(((X_-150)/150)**2+((Y_-190)/150)**2))-.14*(np.abs((Y_/26)%1-.5)<.08),'0c1c30 183450 2a5474 447c9c 6aa6c0 9accda c8e8ec')
FRP=[(96,382,4),(140,390,1),(188,384,2),(118,366,3),(210,368,0),(162,370,5),(78,352,5),(150,346,0)]
def giants(t,ox,alive=1.,wake=0.,frost=0.):
    """ox 0 = killed vial centred, 300 = live vial centred"""
    im=np.roll(SHB,-int(ox*.4)%W,1).copy();k=Y_>=412;im[k]=rl(.55-.004*(Y_-412)+.12*np.sin((X_+ox)/17),'1a4a68 3a82a0 74bccc b8e4e6 f0fefa')[k];im[(Y_>=410)&(Y_<413)]=(232,254,254)
    for (V,M,Lq),x0,lv in((BVK,0,0),(BVL,300,1)):
        dx=int(round(x0-ox))
        if abs(dx)>=W:continue
        c=V.copy()
        if not lv:
            for x,y,i in FRP:sp(c,MIC['f'][30 if i%2 else 46][i],x,y,1,.86)
        else:
            for i in range(11):a,b,e,d,f,g=RN[i+140];x=150+math.sin(t*(.5+.5*a)*alive+i*2.1)*(62*(.4+.6*b));y=300+math.cos(t*(.45+.5*e)*alive+i*1.3)*(76*(.4+.6*d));spr(c,'v',t*(1+alive),x,y,20 if i%3 else 28,i)
        for s in STR:q=s&Lq;c[q]=np.clip(c[q]*.55+118,0,255).astype(np.uint8)
        c=np.where((M&(Lq|(V.sum(-1)>=0)))[...,None],c,0).astype(np.uint8);T=np.float32([[1,0,dx],[0,1,0]]);c=cv2.warpAffine(c,T,(W,H),flags=0);m=cv2.warpAffine(M.astype(np.uint8),T,(W,H),flags=0)>0
        s=cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,10],[0,1,6]]),(W,H),flags=0)>0;s&=~m;im[s]=(im[s]*.6).astype(np.uint8);im[m]=c[m]
    return im
LILB=rl(.30+.10*n3+.42*np.exp(-(((X_-150)/110)**2+((Y_-215)/120)**2)),'1c1038 2e1c56 46307a 684e9c 9074ba bca2d4 e4d2ec')
def bigvirus(t,q):
    """one virus, close; q 0..1 its spikes sag and its colour washes out"""
    im=LILB.copy()
    for i in range(9):a,b,c,d,e,f=RN[i+170];spr(im,'v',t,(a*340+t*9)%340-20,40+b*430,10,i,1,((70,48,122),.5))
    s=1.30-.10*q+.02*math.sin(t*(7-5*q));a=MIC['v'][62][int(t*(6-4.5*q))%8];sp(im,a,150+4*(1-q)*math.sin(t*23),212+8*q+3*math.sin(t*2),1,s,((226,220,236),.42*q));return im
# ================================================= small desks: tablets, blood count, calendar
WOOD=rl(.42+.06*np.sin(Y_/5+3*n3+np.sin(X_/40)*2)+.04*n1-.14*((X_%75)<1.5),'1c1030 2e1c44 442c5c 604678 80649a a488b8 c8b2d2')
def tabs(t,q):
    im=WOOD.copy();T=MIC['tab'];a=T
    k=min(1.,q*2.2);y=lp(-90,250,ss(k,0,1))+ (5*math.exp(-(q*2.2-1)*6)*abs(math.sin(q*40)) if k>=1 else 0)*-1;m=np.dstack([T[...,:3]*0+12,T[...,3]]);sp(im,m,158,y+8,.5,1.1);sp(im,a,150,y,1,1.1)
    # a strip of days being ticked off
    for i in range(21 if q>.60 else 0):
        x,yy=39+(i%7)*32,72+(i//7)*36-int(130*(1-ss(q,.60,.70)));cv2.rectangle(im,(x-1,yy-1),(x+29,yy+31),(20,14,30),-1);cv2.rectangle(im,(x,yy),(x+28,yy+30),(246,241,226),-1);cv2.rectangle(im,(x,yy),(x+28,yy+6),(200,60,80),-1)
        if q>.70+.012*i:cv2.polylines(im,[np.array([(x+8,yy+18),(x+13,yy+23),(x+21,yy+12)],np.int32)],False,(150,60,90),2)
    return im
SCP=rl(.80+.05*n3+.03*n1,'8a6a80 b890a0 dcb8bc f0d8d4 fbeee6')
TC=hx('2a1258 45248a 6a44b8 9474d8 c0a6ee e8dafa')
def cells_(t,n,x0=0.):
    """counting chamber: red cells and n immune cells of 9"""
    im=SCP.copy();g=(X_%36<1)|(Y_%36<1);im[g]=(im[g]*.86).astype(np.uint8)
    for i in range(30):a,b,c,d,e,f=RN[i+200];x,y=(a*W+t*5*(c-.3))%W,b*H;q=RHC['herm'][int(c*12)%len(RHC['herm'])];sp(im,q,x,y,.9,.8,((240,190,186),.45))
    P=[(150,210),(84,150),(220,168),(100,268),(206,262),(48,220),(256,226),(150,118),(152,304)]
    for i,(x,y) in enumerate(P):
        k=cl(n-i)
        if k<=.02:continue
        x+=3*math.sin(t*1.7+i);y+=3*math.cos(t*1.4+i*2);r=21*(.6+.4*k)
        if k<.97 and int(t*20)%2:continue
        kit._b(im,x,y,r,hx('6a5a9a 9a8cc0 c4bade e6e0f2 ffffff'),(40,24,70));kit._b(im,x+1,y+1,r*.76,TC,(30,14,66))
    return im
def gauge(v,t,t0,val,name='IMMUNE CELLS'):
    y=int(lp(-60,26,ss(t,t0,t0+.18)));
    if y<0:return
    low=val<.2;panel(v,12,y,246,46,(255,80,96) if low else (120,220,170));txt(v,(20,y+5),name,SK,(200,196,232))
    for i in range(23):a=20+i*10;v[y+20:y+39,a:a+8]=(38,40,66) if i>=val*23 else ((255,86,100) if low else (110,220,160))
    if low and int(t*5)%3:txt(v,(250,y+5),'VERY LOW',SK,(255,140,150),'ra')
def calendar(v,t,nw,vial,drip,shk=0.):
    """four week rows between the vaccine and the treatment; nw = weeks ticked (0..4)"""
    v[:]=cv2.resize(WALLA,(W,H))[20:20+VH,15:15+VW];x,y,w,h=27,84,216,250;I=Image.fromarray(v);d=ImageDraw.Draw(I);d.rectangle((x+6,y+8,x+w+6,y+h+8),fill=(110,54,30));d.rectangle((x-2,y-2,x+w+2,y+h+2),fill=(24,16,28));d.rectangle((x,y,x+w,y+h),fill=(246,241,226));d.rectangle((x,y,x+w,y+30),fill=(60,130,126));d.rectangle((x,y+28,x+w,y+30),fill=(24,70,74))
    for i in range(6):a=x+22+i*34;d.rectangle((a-3,y-8,a+3,y+6),fill=(24,16,28));d.rectangle((a-1,y-7,a+1,y+5),fill=(210,220,226))
    for r in range(4):
        for c in range(7):
            a,b=x+9+c*29,y+40+r*52;f=(nw*7-(r*7+c));on=f>0;d.rectangle((a,b,a+25,b+44),fill=(252,206,128) if on else (232,224,206),outline=(150,130,120))
            if on:d.line((a+6,b+24,a+11,b+30),fill=(150,80,20),width=2);d.line((a+11,b+30,a+20,b+15),fill=(150,80,20),width=2)
    v[:]=np.array(I)
    if vial>0:k=ss(vial,0,1);rotp(v,HND[('v',1,76,6)],lp(-30,x+22,k),lp(20,y+34,k),lp(-50,8,k),1.05,None,(4,5,.6))
    if drip>0:k=ss(drip,0,1);bag(v,lp(320,x+w-14,k),lp(420,y+h-6,k),t)
def bag(v,x,y,t):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);x,y=int(x),int(y);d.rounded_rectangle((x-25,y-34,x+27,y+36),9,fill=(90,44,24));d.rounded_rectangle((x-27,y-37,x+25,y+33),9,fill=(24,14,20));d.rounded_rectangle((x-25,y-35,x+23,y+31),8,fill=(214,150,48));d.rounded_rectangle((x-22,y-32,x-12,y+26),4,fill=(250,206,110));d.rectangle((x-13,y-18,x+15,y+12),fill=(240,240,236),outline=(60,40,40));d.line((x-8,y-10,x+10,y-10),fill=(120,110,130),width=2);d.line((x-8,y-3,x+6,y-3),fill=(120,110,130),width=2);d.rectangle((x-6,y+31,x+4,y+42),fill=(24,14,20));d.rectangle((x-4,y+31,x+2,y+40),fill=(70,170,170));d.line((x-1,y+42,x-1,y+70),fill=(24,14,20),width=5);d.line((x-1,y+42,x-1,y+70),fill=(230,236,240),width=3);v[:]=np.array(I)

def tube(t,q=0.):
    """blood tube with a paper label; q 0..1 label drops off"""
    im=rl(.34+.10*n3+.35*np.exp(-(((X_-150)/110)**2+((Y_-230)/150)**2)),'10202c 1c3644 2c5262 447484 6c9ca4 a4c6c4 dcece2');u=(X_-150)/46.;b=np.clip((Y_-400)/46,0,1);m=(np.abs(u)<np.sqrt(1-b**2))&(Y_>112)&(Y_<446)
    s=np.roll(np.roll(m,9,1),8,0)&~m;im[s]=(im[s]*.55).astype(np.uint8);g=.62-.42*u-.5*np.clip(np.abs(u)-.8,0,1);im[m]=rl(g,'3a5468 6c8a9c a4bec8 d4e6ea f8fefe')[m];k=m&(Y_>176+2*np.sin(X_/8+t*2))&(np.abs(u)<.90)&(Y_<440);im[k]=rl(g-.06+.04*n1,'2a040c 540a18 8a1624 b82834 dc4c4c f48a78')[k];k=m&(np.abs(u+.62)<.07)&(Y_>126)&(Y_<420);im[k]=(im[k]*.4+150).clip(0,255).astype(np.uint8)
    c=(np.abs(X_-150)<54)&(Y_>66)&(Y_<126);im[c]=rl(.70-.36*(X_-150)/54+.08*np.sign(np.sin((X_-150)/2.4)),'2a0c44 4a1c74 7038a4 9a64c8 c8a0e4 f0dcfa')[c];o=(cv2.dilate((m|c).astype(np.uint8),np.ones((3,3)),iterations=2)>0)&~(m|c);im[o]=(14,14,30);im[c&(Y_<69)]=(236,214,248)
    L=np.zeros((110,122,3),np.uint8);yy,xx=np.mgrid[0:110,0:122].astype(float);L[:]=rl(.80-.32*(xx-61)/61,'8a7a68 b8a890 dcd0b8 f2ead6 fffaf0');L[:2]=L[-2:]=L[:,:2]=L[:,-2:]=(30,22,34)
    txt(L,(62,34),'HIV',VT(48),(150,30,60),'mm')
    for y in(66,78,90):L[y:y+3,18:104 if y<90 else 72]=(150,140,130)
    rotp(im,dict(im=L,m=np.ones((110,122),bool)),150-30*q*q,284+330*q*q,28*q,1.,None,(5,6,.6));return im
def scope(im,cx,cy,R):
    """round field with a dark rim"""
    d=np.hypot(X_-cx,Y_-cy);k=d>R;im[k]=rl(.35+.08*n3,'0a0c1c 141a30 202a48 304064')[k];e=np.abs(d-R)<5;im[e]=rl(.5-.4*(X_-cx)/R-.4*(Y_-cy)/R,'3a2a1c 6e5030 b08a4c e8c884 fff4cc')[e];e=np.abs(np.abs(d-R)-5.5)<1;im[e]=(14,10,20)
