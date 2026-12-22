"""small ray-tracer wrapper + the button battery"""
import os,sys;os.chdir('/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
from rt import *
from skin import vn,B8,hx
from organ import nview
import trimesh,pickle,cv2,math
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/px/vid/battery/assets_local/'
bb=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def pal(v,p,b,d=.75):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*d),0,len(p)-1).astype(int)]
LK=np.array([-.50,.62,.60]);LK/=np.linalg.norm(LK)
def scene(parts,R,c,ext,w,h,aol=.3,aon=24,shadow=True,L=LK,edge=.02,tex=None,line=(20,8,14),amb=.10,nosm=()):
    """parts: [(mesh,palette,gloss)] ; tex(i,X,N,v)->v,palette override. returns im,mask,pid,X"""
    V=[];F=[];M=[];o=0
    for i,(m,p,g) in enumerate(parts):V.append(np.asarray(m.vertices));F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(m.vertices)
    m=trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False);M=np.concatenate(M);c=np.array(c,float)
    I,t,N,P=cast(m,R,c,ext,w,h);H=t>=0;pid=np.where(H,M[t],-1);X=P@R+c;A=ao(I,t,N,P,aol,aon)
    df=np.clip(N@L,0,1);sh=np.ones((h,w))
    if shadow:
        k=np.flatnonzero(H.ravel());acc=np.zeros(len(k));r=np.random.default_rng(1)
        for i in range(4):
            q=L+r.normal(0,.05,3);q/=np.linalg.norm(q);acc+=I.intersects_first(P.reshape(-1,3)[k]+N.reshape(-1,3)[k]*ext*.002+L*ext*.001,np.tile(q,(len(k),1)))<0
        s=np.ones(h*w);s[k]=acc/4;sh=s.reshape(h,w)
    Hh=LK+np.array([0,0,1.]);Hh/=np.linalg.norm(Hh);sp=np.clip(N@Hh,0,1)
    v=amb+.62*df*(.12+.88*sh)*(.4+.6*A)+.20*A;im=np.zeros((h,w,3),np.uint8);b=bb(h,w)
    for i,(_,p,g) in enumerate(parts):
        k=pid==i
        if not k.any():continue
        vv=v+g*sp**50*sh+.25*g*sp**10*sh
        if tex is not None:
            q=tex(i,X,N,vv)
            if q is not None:vv,p=q
        im[k]=(pal(vv,p,b) if p.ndim==2 else p)[k]
    z=np.where(H,P[...,2],-99);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=H&((np.roll(z,(dy,dx),(0,1))-z>edge*ext)|((np.roll(pid,(dy,dx),(0,1))!=pid)&(np.roll(z,(dy,dx),(0,1))>z)))
    im[e]=line
    return dict(im=im,m=H,pid=pid,X=X.astype('f4'),N=N.astype('f4'),e=e)
def rev(prof,n=72):
    """revolve (r,z) profile around z"""
    a=np.linspace(0,2*np.pi,n,endpoint=False);P=np.array(prof,float);V=np.stack([P[:,None,0]*np.cos(a),P[:,None,0]*np.sin(a),np.repeat(P[:,1:],n,1)],-1).reshape(-1,3);F=[]
    for i in range(len(P)-1):
        for j in range(n):
            a_,b_,c_,d_=i*n+j,i*n+(j+1)%n,(i+1)*n+j,(i+1)*n+(j+1)%n;F+=[[a_,b_,d_],[a_,d_,c_]]
    m=trimesh.Trimesh(V,F,process=False);return m
def arc(cx,cz,r,a0,a1,n=5):return [(cx+r*math.cos(math.radians(a)),cz+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
# unit battery: radius 1, +z = positive (wide, flat) face, -z = negative cap (narrower)
PROF=[(1e-4,.17)]+arc(.94,.11,.06,90,0)+[(1.,-.08)]+arc(.97,-.08,.03,0,-90,4)+[(.90,-.11),(.88,-.075),(.86,-.075)]+[(.855,-.13)]+arc(.80,-.13,.05,0,-90,4)[::1]+[(1e-4,-.18)]
BM_=rev(PROF)
BM_.invert() if BM_.volume<0 else None
_g=Image.new('L',(256,256),0);_d=ImageDraw.Draw(_g);_f=ImageFont.truetype('/home/claude/px/vt.ttf',96)
_d.rectangle((116,28,140,92),fill=255);_d.rectangle((96,48,160,72),fill=255);_d.text((128,150),'3V',font=_f,fill=255,anchor='mm')
from scipy.ndimage import gaussian_filter
ENG=gaussian_filter(np.array(_g).astype(float)/255,1.2);EGY,EGX=np.gradient(ENG)
STEEL=hx('12141e 23283a 384058 566078 78849a 9ca8b8 bcc8d2 d8e2e8 eef6f8 ffffff')
def battery(R,px,n=None,dirt=0.,light=1.):
    """px = pixel diameter ; returns im,m"""
    n=n or int(px*1.08)//2*2+2;I,t,N,P=cast(BM_,R,np.zeros(3),2.*n/px,n,n);H=t>=0;X=P@R;NL=N@R
    face=H&(NL[...,2]>.9)&(X[...,2]>.15)
    # engraving
    u=np.clip(((X[...,0]*.62+.5)*256).astype(int),0,255);w=np.clip(((-X[...,1]*.62+.5)*256).astype(int),0,255);inside=face&(np.abs(X[...,0])<.8)&(np.abs(X[...,1])<.8);e=ENG[w,u]*inside
    n2=N.copy()
    if inside.any():
        g=np.stack([-EGX[w,u],EGY[w,u],0*e],-1)*inside[...,None]*2.2;n2=n2+(g@R.T);n2/=np.linalg.norm(n2,axis=-1,keepdims=True)+1e-9
    # brushed-metal reflection: environment is a soft window upper left + dark horizon
    rf=2*n2[...,2:]*n2-np.array([0,0,1.]);a=rf@LK
    r=np.hypot(X[...,0],X[...,1]);ang=np.arctan2(X[...,1],X[...,0]);br=.045*np.sin(ang*3+1)+.03*vn(np.stack([r*3,ang*.6,r*0],-1),14,3)
    v=.14+.34*np.clip(n2@LK,0,1)+.38*np.clip(a,0,1)**3+.16*np.clip(rf[...,1],-1,1)+br*(np.abs(NL[...,2])>.8)-.16*(e>.5)
    ring=H&(np.abs(r-.90)<.012)&(NL[...,2]>.9);v=np.where(ring,v-.22,v)
    gas=H&(X[...,2]<-.06)&(r>.853)&(r<.905)&(X[...,2]>-.125);v=np.where(H,v*light,0)
    im=pal(v,STEEL,bb(n,n),.8).astype(np.uint8);im[gas]=(26,24,34)
    z=np.where(H,P[...,2],-9)
    o=np.zeros((n,n),bool)
    for d in((0,1),(1,0),(0,-1),(-1,0)):o|=H&~np.roll(H,d,(0,1))
    im[o]=(14,12,22);return im,H
def rx(a):a=math.radians(a);return np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
def ry(a):a=math.radians(a);return np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
def rz(a):a=math.radians(a);return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
def show(ds,f,bg=(40,50,64),k=2):
    o=[]
    for im,m in ds:a=im.copy();a[~m]=bg;o.append(a)
    h=max(a.shape[0] for a in o);cv2.imwrite(f,cv2.resize(np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,3),(0,0))) for a in o],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
