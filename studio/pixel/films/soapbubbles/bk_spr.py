"""small sprites: gloved hand, water hands, beads, cells, nose piece, backdrop of far bubbles"""
from bk_baby import *
from kit import HA,HMk,RB
O={}
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def lum(a):return (a.astype(float)@np.array([.3,.59,.11]))/255.
def toned(a,m,pal,lo=.15,hi=.95):
    g=np.clip((lum(a)-lo)/(hi-lo),0,.999);h,w=g.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];o=pal[np.clip(np.floor(g*len(pal)+b*.7),0,len(pal)-1).astype(int)];k=m&(lum(a)<.14);o[k]=pal[0]*.4;return u8(o)
H_=pickle.load(open('/home/claude/px/vid/coveredexit/a/hands.pkl','rb'))
GV=hx('062a2c 0a443e 0e6456 188670 2ea88c 58c8a8 94e4c8 d2f8e6');WT=hx('081a6e 1238a8 1e60dc 3f92f6 7cc0ff b8e2ff eefaff')
O['hand']=(toned(HA,HMk,GV,.22,.98),HMk)
def small(a,m,k):
    n=(int(a.shape[1]*k),int(a.shape[0]*k));b=cv2.resize(a.astype(np.float32)*m[...,None],n,interpolation=cv2.INTER_AREA);w=cv2.resize(m.astype(np.float32),n,interpolation=cv2.INTER_AREA);return b/np.maximum(w,.01)[...,None],w>.5
def rgb_(a,m,ol):
    a=np.pad(a,((2,2),(2,2),(0,0)));m=np.pad(m,2);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;q=np.zeros(m.shape+(4,),np.uint8);q[o]=(*ol,255);q[m,:3]=u8(a)[m];return q
def rotq(s,ang):
    h,w=s.shape[:2];n=int(math.hypot(h,w))+4;A=cv2.getRotationMatrix2D((w/2,h/2),ang,1.);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;return cv2.warpAffine(s,A,(n,n),flags=0)
for nm,key in(('wo','soft'),('wf','fist')):
    a=H_[key]['im'][:300];m=H_[key]['m'][:300];ys,xs=np.nonzero(m);a=a[ys.min():,xs.min():xs.max()+1];m=m[ys.min():,xs.min():xs.max()+1]
    for k,tag in((.25,'b'),(.18,'m'),(.105,'s')):
        # water: glassy, lit rim
        for full in(1,):
            A=cv2.getRotationMatrix2D((0,0),0,1);b,mm=small(a,m,k);g=toned(b,mm,WT,.18,.93);q=rgb_(g,mm,(4,14,70))
            O[nm+tag]=[rotq(q,-i*15) for i in range(24)]      # i*15 = clockwise turn from fingers-up
def ball(r,pal,ol):
    n=int(2*r+5)|1;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);bb=np.tile(B8+.5,(9,9))[:n,:n];v=.52-.34*(x+y)/(1.41*r)-.18*(d/r)**2+.45*np.exp(-((x+r*.38)**2+(y+r*.42)**2)/(r*.32)**2);p=pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+bb*.6),0,len(pal)-1).astype(int)];a=np.zeros((n,n,4),np.uint8);a[d<r+1.1]=(*ol,255);k=d<r;a[k,:3]=p[k];return a
O['gold']={r:ball(r,hx('8a4406 c87812 f0a81c ffd048 fff09c ffffff'),(50,18,6)) for r in(2,3,4,5,7)};O['air']={r:ball(r,hx('5a8ec0 9cc8ec d4f0ff ffffff ffffff'),(20,50,90)) for r in(2,3)}
O['drop']={r:ball(r,WT,(4,14,70)) for r in(2,3,4)}
O['rbc']={s:[cv2.resize(q,(s,s),interpolation=0) for q in RB[0]] for s in(9,13)}
# soap-making cell, cut open: layered gold bodies and a violet nucleus
n=61;y,x=np.mgrid[0:n,0:n]-30.;bb=np.tile(B8+.5,(9,9))[:n,:n];r=np.hypot(x/27,y/21)+.03*np.sin(np.arctan2(y,x)*5);P=hx('3a0a34 6a1a4c 9c3462 c8587a e88c94 f8c0b0 ffe6d8');v=.60-.20*(x+y)/27-.22*r**2+.06*noise(n,n,3,3);c=np.zeros((n,n,4),np.uint8);c[r<1.08]=(34,4,30,255);k=r<1;c[k,:3]=P[np.clip(np.floor(np.clip(v,0,.99)*7+bb*.7),0,6).astype(int)][k]
q=np.hypot((x+9)/9,(y-3)/8);k=q<1;c[k,:3]=hx('2a1464 46289a 6c4cc4 a088e4 d4c8fa')[np.clip(np.floor((.6-.25*(x+9+y-3)/9-.2*q)*5+bb*.7),0,4).astype(int)][k];c[(q>=1)&(q<1.14)]=(30,8,60,255)
for a,b,R in((9,-8,6.2),(15,4,6),(4,12,5),(-6,-12,4.6),(-19,-3,4)):
    q=np.hypot(x-a,y-b);k=q<R;c[k,:3]=np.where((np.floor(q*1.0)%2==0)[...,None],np.array([255,214,84]),np.array([196,112,20]))[k];c[(q>=R)&(q<R+1)]=(70,24,10,255)
O['cell2']=c
d=baby(.5,0,cpap=1,strain=0,**FACE);g=d['gear'];O['gear']=(d['im'],g);O['nose']=d['nose']
pickle.dump(O,open(AD+'spr.pkl','wb'))
S_=[rgba(*O['hand'])]+[O['wob'][i] for i in(0,3,9)]+[O['wfb'][0],O['wos'][0],O['wfs'][4],O['cell2'],O['gold'][7],rgba(*O['gear'])];show(S_,k=1.5,bg=(14,60,60))
