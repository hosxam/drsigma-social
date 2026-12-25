"""the room inside his lung: a true 3-D cavity with standing germs, drawn by rm.c"""
import sys;sys.path[:0]=['/home/claude/px/vid/lastone','/home/claude/px']
from kit import *
import ctypes
HERE='/home/claude/px/vid/lastone/'
R_=ctypes.CDLL(HERE+'rm.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C');up=np.ctypeslib.ndpointer(np.uint8,flags='C');ip=np.ctypeslib.ndpointer(np.int32,flags='C');ci=ctypes.c_int
R_.room.argtypes=[fp,fp,fp,ci,ci,fp,up,ci,ci,fp,up,fp,ci,ctypes.c_float,fp,up,fp,ip];R_.caps.argtypes=[fp,fp,ci,ci,ci,fp,fp,up,fp,ip]
TL=np.tile(B8+.5,(160,60));BV=TL[:VH,:VW];dclip=lambda a:np.clip(a,0,255).astype(np.uint8)
FY=-.55;EL=np.array([1.55,1.30,2.20,FY],np.float32);FR=2.3
f32=lambda a:np.ascontiguousarray(a,np.float32)
def wn(h,w,s,seed):
    r=np.random.default_rng(seed).standard_normal((h,w)).astype(np.float32);k=int(s*4)+1;r=np.pad(r,((k,k),(k,k)),mode='wrap');g=cv2.GaussianBlur(r,(0,0),s)[k:-k,k:-k];return g/g.std()
def _wall():
    w=h=1400;n0=wn(h,w,44,1);n1=wn(h,w,14,2);n2=wn(h,w,5,3);n3=wn(h,w,1.6,4)
    r=np.random.default_rng(5);im=np.full((h,w),255,np.uint8)
    for x,y in r.uniform(0,w,(5200,2)):im[int(y),int(x)]=0
    d=cv2.distanceTransform(im,cv2.DIST_L2,5);lump=np.clip(1-d/13,0,1)**.7            # knobbly granulation tissue
    ca=(n0*.8+n1*.55+.25*n2);case=ca>.55;ed=np.clip((ca-.55)*2.2,0,1)                  # broken cheesy lining
    ht=np.where(case,.42+.35*np.minimum(ed,1)+.06*n2+.05*n3,.62*lump+.05*n2+.03*n3);ht=cv2.GaussianBlur(ht.astype(np.float32),(0,0),1.1);m=case.astype(np.uint8)
    for i in range(64):
        x,y=r.uniform(0,w,2);a=r.uniform(0,6.28);p=[]
        for j in range(60):p.append((x,y));a+=r.normal(0,.28);x+=7*math.cos(a);y+=7*math.sin(a)
        z=np.zeros((h,w),np.uint8);cv2.polylines(z,[np.array(p).round().astype(np.int32)],False,1,4 if i%3 else 7);k=(z>0)&~case;m[k]=2;ht[k]+=.14
    return f32(ht),m
def _floor():
    n=768;a=wn(n,n,30,11);b=wn(n,n,8,12);c=wn(n,n,2,13);ca=a*.8+b*.4;ps=ca>.55;ht=.35+.10*b+.05*c;ht=np.where(ps,.55+.25*np.clip((ca-.55)*2,0,1)+.05*b+.03*c,ht);m=np.where(ps,4,3).astype(np.uint8);return f32(cv2.GaussianBlur(ht.astype(np.float32),(0,0),1.2)),m
WT,WM=_wall();FT,FM=_floor();NS=np.zeros((768,768),np.float32)
PAL=np.zeros((12,12,3),np.uint8)
def sp(i,s):
    p=hx(s);PAL[i]=p[np.clip((np.arange(12)*len(p)/12).astype(int),0,len(p)-1)]
sp(0,'2a0618 480c24 6c142e 901e36 b22c3c ce4244 e25e50 f07e64 faa684 ffd0b0')      # granulation
sp(1,'4a1e1c 74381e a05a26 c67e34 de9e4a ecba66 f4d288 fae4ae fff2d2 fffcf0')      # cheesy lining
sp(2,'20040e 42081a 701024 9c1c30 c63240 e2525a f07c7c faa8a4 ffd0cc fff0ee')
sp(3,'12050e 200a18 341224 4a1c30 64283c 80384a 9c4e5a b86c70 d4968e f0c8b8')      # floor
sp(4,'24120e 3e2214 5e3c1c 80582a a0783e be985a d6b67e e8d2a4 f6eaca fffaea')
sp(8,'02201e 04383a 08565a 10787a 1c9c98 34beb2 62d8c6 98ecda c8faec f0fffa')      # waxy jade germ
sp(9,'3c1002 6a2004 9c3a06 cc5a0a ee7e16 fca034 ffc05e ffdc92 fff0c6 fffdf0')      # the odd one: amber coat
sp(10,'16040c 2a0a14 42121e 5e1c26 7c2a2e 9a3e38 b85a4a d27c66 e8a68c fcd8c4')     # its dark bands
sp(11,'121016 22202a 363440 4c4a58 646272 7e7c8c 9a98a6 b4b2be ccccd4 e8e8ec')     # dead
class Cam:
    def __init__(s,x,y,z,yaw=0.,pitch=0.,f=250.,sx=0.,sy=0.):
        a,p=math.radians(yaw),math.radians(pitch);F=np.array([math.sin(a)*math.cos(p),math.sin(p),-math.cos(a)*math.cos(p)]);R=np.array([math.cos(a),0,math.sin(a)]);U=np.cross(R,F);s.p=np.array([x,y,z]);s.R,s.U,s.F,s.f=R,U,F,f;s.cx,s.cy=VW/2+sx,VH/2+sy;s.a=f32(np.r_[s.p,R,U,F,f,s.cx,s.cy])
    def pj(s,q):
        q=np.asarray(q,float)-s.p;z=max(1e-3,q@s.F);return s.cx+s.f*(q@s.R)/z,s.cy-s.f*(q@s.U)/z,z
def cam(t,K):
    """K = [(time,(x,y,z,yaw,pitch,f))]"""
    v=K[-1][1]
    if t<=K[0][0]:v=K[0][1]
    else:
        for (a,p),(b,q) in zip(K,K[1:]):
            if t<=b:k=ss(t,a,b);v=[lp(m,n,k) for m,n in zip(p,q)];break
    v=list(v);v[1]+=.006*math.sin(t*1.7);v[3]+=.35*math.sin(t*1.1);return v
def germ(x,z,h=.42,r=.044,lean=0.,dirn=0.,kind=0,dead=0.,br=0.,ph=0.,bend=0.,y=0.,grow=1.):
    """a rod standing on the floor; lean 0..90 degrees toward direction dirn (0 = right, 90 = toward us)"""
    h=h*grow;a=math.radians(lean);b=math.radians(dirn);s=math.sin(a)*(h-2*r);c=math.cos(a)*(h-2*r);y0=FY+r+y;return [x,y0,z,x+s*math.cos(b),y0+max(c,0),z+s*math.sin(b),r,kind,dead,br,ph,bend]
def rod(a,b,r=.044,kind=0,dead=0.,br=0.,ph=0.,bend=0.):return [*a,*b,r,kind,dead,br,ph,bend]
def shadows(G):
    m=np.zeros((768,768),np.uint8);u=lambda x:int((x/FR*.5+.5)*768*8)
    for g in G:
        if g[1]-FY>.5 or g[6]<=0:continue
        r=max(1,int(g[6]*167*1.25));lx=.55;hh=max(0,g[4]-FY)*.55     # light from the upper left throws them right and toward us
        cv2.line(m,(u(g[0]),u(g[2])),(u(g[3]+hh*lx),u(g[5]+hh*.35)),255,r*2,cv2.LINE_8,3)
    return f32(cv2.GaussianBlur(m,(0,0),3.))/255.
_v=np.zeros((VH,VW),np.float32);_m=np.zeros((VH,VW),np.uint8);_z=np.zeros((VH,VW),np.float32);_i=np.zeros((VH,VW),np.int32)
def draw(c,G,light=1.,amb=.24,gain=1.):
    """returns the frame and the depth map"""
    C=Cam(*c) if not isinstance(c,Cam) else c;lt=f32([-.75,1.0,.55,2.1*light,amb]);sh=shadows(G) if G else NS
    if G:
        G=[list(g) for g in G]
        for g in G:g[11]*=ss(math.hypot(g[3]-C.p[0],g[5]-C.p[2]),.40,.95)   # rods beside the lens stay straight, so their tips stay clean
    R_.room(C.a,EL,lt,VW,VH,WT,WM,WT.shape[1],WT.shape[0],FT,FM,f32(sh),768,FR,_v,_m,_z,_i)
    if G:R_.caps(C.a,lt,VW,VH,len(G),f32(G),_v,_m,_z,_i)
    q=np.clip(np.floor(np.clip(_v*gain,0,.999)*12+(BV-.5)*.85),0,11).astype(int);v=PAL[_m,q]
    a,z=_i,_z;e=np.zeros((VH,VW),bool)
    for ax in(0,1):
        for s in(1,-1):e|=(a>=0)&(np.roll(a,s,ax)!=a)&(np.roll(z,s,ax)>z)
    v[e]=(v[e]*.10+np.array([8,2,12])).astype(np.uint8);return v,z.copy(),C
