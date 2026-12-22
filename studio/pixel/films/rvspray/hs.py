"""the opened heart that fills and squeezes, the long glass body with veins that widen"""
from ves import *
from scipy.ndimage import gaussian_filter as _g
pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
CU=pk('cut');_im,_m,_kd,_ct=CU['im'],CU['m'],CU['kind'],CU['cut']
HBG=ramp(np.clip(.34+.12*noise(H,W,22,6)+.24*np.exp(-((X-150)**2+(Y-290)**2)/16000),0,.99),hx('060812 0c1222 142038 1e3254 2a4468'),.9).astype(np.uint8)
def _comp(m,x,y):
    n,l=cv2.connectedComponents(m.astype(np.uint8),connectivity=4);return l==l[y,x] if m[y,x] else m*False
_in=(_ct<0)&_m&(_im.sum(-1)>40)
_open=(_ct<0)&_m
RAm=_comp(_open&(_kd==2)&(X>38+0*Y),75,265)&(X>40)&(Y>232)
RAm&=~((X<52)&(Y>318))
RVm=_comp(_open&np.isin(_kd,(1,3,4))&(X>118),160,300)&(Y>215)
LVm=_comp(_open&np.isin(_kd,(0,3)),225,325)
RVW=((_ct==1)|((_kd==1)&_m)|((_ct==3)&(X<190)&(X>60)&(Y>300)))
LVW=((_ct==0)|((_kd==0)&_m))
_v=(_im@np.array([.3,.59,.11]))/255.
STUN=hx('14121e 262434 3c3a4e 565468 727084 908ea0 aeacba cccad4 e8e6ec')
CUTG=_im.copy();_q=ramp(np.clip(_v*1.05+.10,0,.99),STUN,.8);CUTG[RVW]=_q[RVW]
CUT0=np.where(_m[...,None],_im,HBG);CUTG=np.where(_m[...,None],CUTG,HBG)
_n1=noise(H,W,5,31);_n2b=noise(H,W,2,32)
VBL=hx('24061c 3e0c2a 5c143a 7c2048 9c345a be5470');ABL=hx('30040a 540a12 801420 ae2028 d43a34 f06a54')
def _bl(p,mot):return ramp(np.clip(.46+.13*np.sin(_n1*1.6+mot)+.05*_n2b,0,.99),p,.9)
VB_=[_bl(VBL,i*math.pi/4) for i in range(8)];AB_=[_bl(ABL,i*math.pi/4) for i in range(8)]
def sm_(P,n=300,s=4.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);return np.stack([_g(np.interp(u,L,P[:,i]),s,mode='nearest') for i in(0,1)],1)
WAYR=sm_([(62,530),(64,470),(66,420),(68,372),(72,335),(78,305),(94,292),(118,300),(140,316),(158,330),(172,318),(168,290),(162,262),(158,236),(152,212),(150,185),(149,160)])
WAYS=sm_([(62,130),(62,170),(66,205),(74,235),(84,270),(104,292),(124,303)])
WAYL=sm_([(208,292),(220,312),(236,336),(232,316),(218,298),(202,280),(194,268)])
WAYA=sm_([(112,232),(104,206),(108,176),(120,150),(134,126),(146,104),(150,78)])
_hr=np.random.default_rng(8);CEL=[(_hr.uniform(0,1),_hr.uniform(-1,1),int(_hr.integers(8)),_hr.uniform(0,6.3)) for _ in range(90)]
def at(P,u):i=cl(u)*(len(P)-1);j=int(i);k=min(len(P)-1,j+1);return P[j]*(1-i+j)+P[k]*(i-j),P[k]-P[max(0,j-1)]
def beat(t,hr=1.55):
    p=(t*hr)%1;return (ss(p,.0,.18)-ss(p,.32,.62))
DR_=np.clip(1.25-np.hypot((X-158)/62.,(Y-312)/70.),0,1);DL_=np.clip(1.30-np.hypot((X-228)/46.,(Y-314)/62.),0,1);DA_=np.clip(1.2-np.hypot((X-84)/52.,(Y-285)/60.),0,1)
def cutheart(t,grey=0.,rf=.85,lf=.9,rs=1.,ls=1.,flowin=1.,phase=None,travel=0.,hr=1.55,ripple=None):
    """grey: right wall stunned 0..1; rf, lf filling of right and left; rs, ls squeeze strength; flowin: cells on the way in; travel: running path clock"""
    b=beat(t,hr) if phase is None else phase;im=CUT0.copy()
    if grey>0:k=RIM<grey;im[k]=CUTG[k]
    mt=int(t*7)%8;wob=1.6*np.sin(X/9.+t*7)+.9*np.sin(X/5.-t*9)
    for m,f,yt,yb,B in((RAm,rf,236,338,VB_),(RVm,rf,222,378,VB_),(LVm,lf,278,352,AB_)):
        y=lp(yb,yt,f)+(wob if f<.97 else 0);k=m&(Y>y)&(RIM<.93);im[k]=B[mt][k];e=m&(np.abs(Y-y)<1.1)&(f<.97);im[e]=(214,120,150) if B is VB_ else (255,170,140)
    # squeeze
    a=.25*rs*b*1.+(.10*(1-rf) if rf<.8 else 0)-.03*grey;c=.62*ls*b-.34*lf+.34*max(0,.75-lf);gx=X+(X-178)*a*DR_+(X-228)*c*DL_+(X-84)*(.10*(1-rf))*DA_;gy=Y+(Y-318)*a*DR_+(Y-314)*c*DL_+(Y-285)*(.10*(1-rf))*DA_
    im=cv2.remap(im,gx.astype(np.float32),gy.astype(np.float32),0)
    # cells in: vena cava -> right atrium -> right ventricle -> lung artery
    n=int(44*flowin);wd=lambda u:9 if u<.32 else 17 if u<.66 else 12
    for i,(u,w,k,ph) in enumerate(CEL[:n]):
        q=(u+travel*.26)%1;p,d=at(WAYR,q);nrm=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6);x,y=p+nrm*w*wd(q)
        if y<lp(378,215,rf) and .34<q<.72 and rf<.5:continue
        M.spr(im,RCB[int(k+t*2+ph)%8],x,y)
    for i,(u,w,k,ph) in enumerate(CEL[50:50+int(9*flowin)]):
        q=(u+travel*.4)%1;p,d=at(WAYS,q);M.spr(im,RCB[int(k+t*2+ph)%8],p[0]+w*7,p[1])
    nl=int(12*lf**1.2);
    for i,(u,w,k,ph) in enumerate(CEL[60:60+nl]):
        q=(u+travel*.7)%1;p,d=at(WAYL,q);s=1-.35*b*ls;M.spr(im,RB[0][int(k+t*2+ph)%8],228+(p[0]+w*7-228)*s,314+(p[1]+w*5-314)*s)
    for i,(u,w,k,ph) in enumerate(CEL[72:72+int(16*lf**1.5*min(1,ls+.2))]):
        q=(u+travel*.8)%1;p,d=at(WAYA,q);M.spr(im,RB[0][int(k+t*2+ph)%8],p[0]+w*(11 if q<.7 else 5),p[1])
    if ripple is not None and 0<=ripple<1:
        for j in(0,.18):
            r=(ripple-j)*150
            if r>2:cv2.circle(im,(150,372),int(r),(255,236,200),2);cv2.circle(im,(150,372),int(r)+2,(180,40,60),1)
    return im
# ------------------------------------------------ long body
LO=pk('long');LH,LW=1300,460;LV=LO['bone']['view'] if isinstance(LO['bone'],dict) else None
L_=lambda o:(o['im'],o['m'])
def glass(z,m,bg,pal='0a1424 10203a 173152 21486e 3370a0 5aa6cc a4def0',sc=860.):
    zf=_g(np.where(m,z.astype(float),z[m].min()),1.4);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*sc**2);h,w=m.shape;v=np.clip((1-nz)**1.5*.85+.10+.04*noise(h,w,3,8),0,.99);k=ramp(v,hx(pal),.9);im=bg.copy();im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(120,200,226);return im
def lpix(q):q=np.asarray(q,float)-LV['c'];return np.stack([q[...,0]*LV['s']+LV['w']/2,LV['h']/2-q[...,1]*LV['s']],-1)
def _long():
    f=HERE+'a/longs.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    yy=np.arange(LH)[:,None]*np.ones((1,LW));bg=ramp(np.clip(.32+.10*noise(LH,LW,28,4),0,.99),hx('060910 0a0f1a 101826 182234'),.9).astype(np.uint8);z0=LO['skin']['z'].astype(np.float32).copy();zs=_g(np.where(z0<-1,0,z0),14.);w=_g(((np.abs(np.arange(LW)[None]-230)<30)&(yy>470)&(yy<692)&LO['skin']['m']).astype(np.float32),5.);z0=np.where(z0<-1,z0,z0*(1-w)+zs*w);b=glass(z0,LO['skin']['m'],bg)
    def lay(im,d,k,sel=None):
        m=d['m'] if sel is None else d['m']&sel;im[m]=(d['im'][m]*k+np.array((12,24,44))*(1-k)).astype(np.uint8)
    for n,k in(('bone',.55),('aorta',.5),('lung',.6)):lay(b,LO[n],k)
    o=[]
    for j,(hi,lo) in enumerate(((2,2),(2,3),(1,3),(1,3))):
        a=b.copy();lay(a,LO['ivc'][hi],1.,yy<400);lay(a,LO['ivc'][lo],1.,yy>=400);lay(a,LO['vein'][j],1.);o.append(a)
    pickle.dump(o,open(f,'wb'));return o
LONGS=_long();PA_=LO['paths']
def _legs():
    o=[]
    for nm,n in(('FEM',300),('SAP',300),('PT1',160),('PT2',160)):
        P=PA_[nm]
        for s in(1,-1):o.append((nm,sm_(lpix(P*[s,1,1]),n,2.)))
    return o
LEGS=_legs();_ip=np.array([(.030,.120,.020),(.022,.140,.012),(.008,.163,.010),(-.006,.182,.010),(-.013,.215,.010),(-.016,.27,.008),(-.020,.33,.006),(-.022,.385,.006),(-.0215,.425,.010),(-.020,.452,.022)])
IVC=sm_(lpix(_ip),200,3.)
def longbody(t,o,pool,up,hr=1.55):
    """o vein width 0..1, pool 0..1 how much blood sits in the legs, up 0..1 how much still climbs"""
    k=o*3;i=int(k);im=LONGS[min(3,i)].copy();f=k-i
    if f>.05 and i<3:q=_RL<f;im[q]=LONGS[i+1][q]
    y,x,a,m=LO['heart'][int((t*hr%1)*6)];m=m.copy();m[max(0,190-y):]=False;s=im[y:y+a.shape[0],x:x+a.shape[1]];s[m]=(a[m]*.95).astype(np.uint8)
    r=np.random.default_rng(5)
    for nm,P in LEGS:
        n=len(P);w=lp(2.,8.5,o) if nm in('FEM','PT1') else lp(1.,6.,o);N=int((70 if n==300 else 34))
        for j in range(N):
            u0,l,kk=r.uniform(0,1),r.uniform(-1,1),int(r.integers(8));v=r.uniform(.8,1.2);rest=.10+.90*(j/N)**.75 if n==300 else j/N      # 0 groin, 1 ankle
            mov=(u0-t*.55*v)%1                          # climbing
            if j/N>.35+.65*pool+.2*0:continue
            u=lp(mov,rest,ss(pool,.0+.4*u0,.35+.55*u0));p=P[int(cl(u)*(n-1))];c=CB3[kk%4] if w>4 else CB2[kk%4];M.spr(im,c,p[0]+l*w+.8*math.sin(t*3+j),p[1]+.8*math.sin(t*2.2+j))
    for j in range(int(26*up)):
        u=(j/26+t*.6)%1;p=IVC[int(u*199)];M.spr(im,CB3[j%4],p[0]+4*math.sin(j*2.3),p[1])
    return im
_RL=np.tile(B8+.5,(LH//8+1,LW//8+1))[:LH,:LW]
CB3=[ball(r,'2c0820 5a1238 8c2450 b84668 e07c90 ffc4c4',(16,2,14)) for r in(2.6,3.,3.4,3.8)];CB2=[ball(r,'2c0820 5a1238 8c2450 b84668 e07c90 ffc4c4',(16,2,14)) for r in(1.6,1.8,2.,2.2)]
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
if __name__=='__main__':
    import time;t0=time.time();o=[cutheart(.0,0,.9,.95),cutheart(.18,0,.9,.95),cutheart(.0,1,.9,.95,0.),cutheart(.18,1,.35,.7,0.,flowin=.2),cutheart(.0,1,.06,.12,0.,flowin=0)];print((time.time()-t0)/5)
    K=np.zeros((H,W,3),np.uint8);K[RAm]=(0,0,255);K[RVm]=(0,200,0);K[LVm]=(255,0,0);K[RVW&~RVm]=(200,200,0);o.append(K)
    cv2.imwrite('/tmp/rv/hs.png',np.concatenate(o,1)[...,::-1])
    t0=time.time();q=[viewL(longbody(0,0,0,1),230,300,.8)[0],viewL(longbody(0,.5,.5,.5),230,800,.62)[0],viewL(longbody(0,1,1,0),230,900,.62)[0],viewL(longbody(0,1,1,0),160,900,1.)[0]];print((time.time()-t0)/4);cv2.imwrite('/tmp/rv/lb.png',np.concatenate(q,1)[...,::-1])
