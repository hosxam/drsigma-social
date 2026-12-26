import sys;sys.path[:0]=['/home/claude/px/vid/quietnut','/home/claude/px']
from kit import *
import re as _re
VD='/home/claude/px/vid/';OUT=VD+'quietnut/';LD=lambda n:pickle.load(open(OUT+'a/'+n+'.pkl','rb'))
sin,cos=math.sin,math.cos;DM=np.tile(B8+.5,(66,38))[:H,:W]
N1,N2,N3=noise(H,W,1.6,21),noise(H,W,6,22),noise(H,W,20,23);NV=noise(H,W,1.2,5,8);NW=noise(H,W,1.4,8,16)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
rp=lambda v,p,d=.8:u8(ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d))
# ---- room, borrowed from fadingvolume and recoloured
FLY=372;WALLP=hx('1e2048 30346e 4a5298 6a78bc 90a0d8 b8c8ee dce8fc');WOODP=hx('2c1410 54281a 804428 ac6a3c d09458 ecc084 fbe2b4')
_s=open(VD+'fadingvolume/scen.py').read()
def _grab(a,b):i=_s.index('def '+a);exec(_s[i:_s.index(b,i+5)],globals())
_grab('paste(','def zoomd');_grab('stara(','def _homeb')
_sr=open(VD+'fadingvolume/scen.py').read();i=_sr.index('def rug(');exec(_sr[i:_sr.index('def block(')].replace('10163c 1c2860 2c4088 4462b0 6c8cd0','4a1020 7c1e34 b03a48 d8605c f0907c').replace('(16,14,40)','(70,14,30)'),globals())
_h=open(VD+'heatstroke/scen.py').read();i=_h.index('def ambulance');from PIL import Image,ImageDraw
def ID_(im):I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';return I,d
exec(_h[i:_h.index('def tablet')],globals());AMB=ambulance()
# ---- peanut: height field, lit from the upper left
SKN=hx('2a0a08 541810 82301a aa4e28 cc7440 e69c62 f8c892');KRN=hx('5a3410 8a5a1c b88434 dcae58 f2d088 fce8b8 fffbe6');SHL=hx('3c2410 684420 966a34 bc9050 dab478 f0d6a4 fff2d4')
_NC={}
def nut(r,rot=0.,kind=0):
    """kind 0 kernel in its red skin, partly peeled; 1 bare kernel; 2 pod"""
    r=max(3,int(round(r)));rot=int(round((rot%360)/10))*10%360;K=(r,rot,kind)
    if K in _NC:return _NC[K]
    n=int(r*3.2)|1;c=n//2;y,x=np.mgrid[:n,:n]-c;a=math.radians(rot);u=(x*cos(a)+y*sin(a))/r;v=(-x*sin(a)+y*cos(a))/r
    if kind==2:w=.60-.17*np.exp(-(v/.30)**2);h=1-(u/w)**2-(np.abs(v)/1.42)**4
    else:w=.60+.03*np.cos(v*2.2)+.07*v;h=1-(np.abs(u)/w)**2.2-(np.abs(v)/1.06)**2.5
    m=h>0;z=np.sqrt(np.clip(h,0,1))*.62*r;nz=noise(n,n,max(1.,r/14),9+kind);nb=noise(n,n,max(1.6,r/5),4)
    if kind==2:z=z+r*.045*(np.sin(v*13+1.2*np.sin(u*6))*np.cos(u*11))*m
    else:
        z=z-r*(.07 if kind==1 else .02)*np.exp(-((u+.02+.04*np.sin(v*2))/.04)**2)*np.clip((v+.80)*4,0,1)*m+r*.012*nb+r*.10*np.exp(-((u/.13)**2+((v+.88)/.12)**2))*m
    gy,gx=np.gradient(gaussian_filter(z,.6) if r>8 else z);N=np.dstack([-gx,-gy,np.ones_like(z)*.62]);N/=np.linalg.norm(N,axis=-1,keepdims=True);d=np.clip(N@np.array([-.50,-.62,.60]),0,1);sp=np.clip(N@np.array([-.30,-.36,.88]),0,1)**26
    val=.12+.70*d+.30*sp+.035*nz;im=rp(val,KRN if kind==1 else SHL if kind==2 else SKN,.8)
    if kind==0:
        pe=(u*.6+v*.9+.22*nb>.34);k=pe&m;im[k]=rp(val+.10,KRN,.8)[k];e=k&~cv2.erode(k.astype(np.uint8),np.ones((3,3))).astype(bool)&(h>.04);im[e]=(96,40,20)
        st=(np.abs(np.sin(u*9+v*1.5+nb*.8))>.985)&m&~pe;im[st]=u8(im[st]*.72)
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o&~m]=(24,8,12);_NC[K]=dict(im=im,m=o);return _NC[K]
def bowl(im,x,y,s,tilt=0.,full=1.):
    """blue glazed bowl; x,y = middle of its foot; tilt in degrees, pivots on the right edge of the foot"""
    w=int(150*s);h=int(110*s);C=np.zeros((h,w,3),np.uint8);M=np.zeros((h,w),bool);yy,xx=np.mgrid[:h,:w];cx=w/2;ry=h*.36;R=w*.40
    q=(xx-cx)/R;v=(yy-ry)/(h*.52);body=(yy>ry)&(v<1)&(np.abs(q)<np.sqrt(np.clip(1-np.clip(v,0,1)**2.2*.80,0,1)));t=.62-.40*q-.22*v+.03*np.sin(xx*1.7+yy);C[body]=rp(np.clip(t,0,.99),'0a1c4c 143c86 2062b8 3e92dc 7cc2f2 c4ecff ffffff')[body];b=body&(np.abs(v-.32)<.05);C[b]=(255,236,190);M|=body
    rim=(q**2+((yy-ry)/(h*.17))**2)<1;C[rim]=(190,226,250);inn=((q/.93)**2+((yy-ry)/(h*.145))**2)<1;C[inn]=rp(.30-.2*q,'0a1c4c 143c86 2062b8 3e92dc')[inn];M|=rim
    if full>0:
        r=np.random.default_rng(3)
        for i in range(int(24*full)):
            a=r.uniform(0,6.28);d=r.uniform(0,.72)**.6;nx=int(cx+R*.86*d*cos(a));ny=int(ry+h*.10*d*sin(a)-h*.05*(1-d));n=nut(14*s*1.0,r.uniform(0,360),2 if i%4==3 else i%2);paste2(C,M,n,nx,ny)
        fr=body&(yy>ry+h*.125*np.sqrt(np.clip(1-q**2,0,1)));C[fr]=rp(np.clip(t,0,.99),'0a1c4c 143c86 2062b8 3e92dc 7cc2f2 c4ecff ffffff')[fr];C[b&fr]=(255,236,190)
        lip=fr&(yy<ry+h*.170*np.sqrt(np.clip(1-q**2,0,1)));C[lip]=(206,236,255)
    o=cv2.dilate(M.astype(np.uint8),np.ones((3,3)))>0;C[o&~M]=(12,12,34);sg=-1 if tilt<0 else 1;p=(w*(.5+.2*sg),h*.88);n=int(w*2.2);A=cv2.getRotationMatrix2D(p,-tilt,1);A[0,2]+=n/2-p[0];A[1,2]+=n/2-p[1];C=cv2.warpAffine(C,A,(n,n),flags=0);o=cv2.warpAffine(o.astype(np.uint8),A,(n,n),flags=0)>0
    paste(im,dict(im=C,m=o),x+w*.20*sg,y,sh=0)
def paste2(C,M,d,x,y):
    h,w=d['m'].shape;x-=w//2;y-=h//2;a,b,c,e=max(0,x),max(0,y),min(C.shape[1],x+w),min(C.shape[0],y+h)
    if c>a and e>b:m=d['m'][b-y:e-y,a-x:c-x];C[b:e,a:c][m]=d['im'][b-y:e-y,a-x:c-x][m];M[b:e,a:c]|=m
# ---- the fork, cut open from the front.  viewer's left = his right side
TR=[(150,-60),(150,60),(148,176)];RG=[(148,176),(116,238),(88,318),(70,400),(56,560)];LF=[(148,176),(196,236),(258,300),(340,366)]
NS=(94.,292.);NROT=20
FH_,FW_=H,W
def _pd(P):
    best=np.full((H,W),1e9,np.float32);sv=np.zeros((H,W),np.float32);sg=np.zeros((H,W),np.float32);L=0
    P=np.array(bez(P,40) if len(P)>2 else P,float)
    for a,b in zip(P[:-1],P[1:]):
        d=b-a;l=np.hypot(*d);t=np.clip(((X_-a[0])*d[0]+(Y_-a[1])*d[1])/(l*l+1e-9),0,1);px,py=X_-a[0]-t*d[0],Y_-a[1]-t*d[1];q=np.hypot(px,py);k=q<best;best=np.where(k,q,best);sv=np.where(k,L+t*l,sv);sg=np.where(k,np.sign(d[0]*py-d[1]*px),sg);L+=l
    return best,sv,sg
LUNGC,_,_=cells(H,W,17,15,hx('2a0a1e 4c1430 782240 a63c54 cc6470 ea9490'),(26,6,20),seed=5,nuc=None)
def _airs():
    im=LUNGC.copy();v=np.clip(NW*.3+N2*.4,-1,1);return u8(im*(.72+.12*N3[...,None]))
def fork_bake(n=9):
    T,R,Lf=_pd(TR),_pd(RG),_pd(LF);bk=_airs();o=[]
    ns=R[1][int(NS[1]),int(NS[0])];print('nut at s',ns)
    for i in range(n):
        k=i/(n-1)                                    # 0 breathed out, walls shut on the nut; 1 breathed in
        g=np.exp(-((R[1]-ns)/34.)**2);below=ss_a(R[1],ns+18,ns+60)
        rr=lp(33,37,k)+g*lp(-7.,7.5,k)-below*lp(8,1,k);rt=43+1.5*k;rl=lp(27,32,k)
        D=[T[0]-rt,R[0]-rr,Lf[0]-rl];d=np.minimum(np.minimum(D[0],D[1]),D[2]);w=np.argmin(np.stack(D),0)
        S3=[T[1],R[1]+7,Lf[1]+3];Q3=[T[2]*T[0]/rt,R[2]*R[0]/rr,Lf[2]*Lf[0]/rl];s=np.choose(w,S3);q=np.choose(w,Q3);wt=np.exp(-np.stack(D)/7.);wt/=wt.sum(0);d=d+.9*N1*0+.8*N2
        im=bk.copy()
        def lay(a,b,v,p):m=(d>=a)&(d<b);im[m]=rp(v,p)[m];return m
        lit=.5-.32*q*np.where(np.abs(q)>1,1,1)      # left wall bright, right wall dark
        lay(24,29,.45+.10*N1+.2*(lit-.5),'3a1026 6a2440 9a4458 c8747c eaa8a0')
        lay(8,24,.42+.09*N1+.06*NW+.25*(lit-.5),'4a0c1c 7c1a2a ac3238 d2524c ec8070 fab8a0')
        per=np.where(w==0,27.,23.);u=((s/per)%1-.5)*per;cc=(u/(per*.36))**2+((d-15.5)/5.6)**2;m=(cc<1)&(d>6);vv=.78-.42*cc-.03*u+.05*N1+.10*(lit-.5);im[m]=rp(vv,'2a4a64 4c7a94 7eaabc b2d4d8 dcf0ea fbfff6')[m];e=(cc>=1)&(cc<1.28)&(d>6)&(d<24);im[e]=(58,14,34)
        lay(0,8,.62+.10*N1+.10*np.sin(s*.9)*0+.35*(lit-.5),'6a1024 a02a3c d04e58 f07c78 ffaa9a ffd8c4')
        m=(d>=5.6)&(d<7.0);im[m]=(118,20,40);m=(d>=-1.4)&(d<.8);im[m]=(255,214,196)
        # inside: back wall of the tube, ridged by its rings
        ins=d<-1.4;zz=np.sqrt(np.clip(1-np.clip(q,-1,1)**2,0,1));v=0
        for wi,si,qi,pi_ in zip(wt,S3,Q3,(27.,23.,23.)):qi=np.clip(qi,-1,1);z_=np.sqrt(1-qi**2);v=v+wi*(.50-.30*qi-.30*z_+.13*np.cos(2*np.pi*si/pi_+1.1*z_)*z_)
        v=v+.04*N1+.03*N3-.16*np.exp(d/5.)*(q>0);im[ins]=rp(v,'26040e 4a0c1c 78182c a63044 cc5460 e88480 f8b4a4')[ins]
        ves=ins&(np.abs(np.sin(s*.11+3*q+1.6*N2))<.045)&(zz>.35);im[ves]=u8(im[ves]*.70+np.array([40,0,10]))
        m=(d>=29)&(d<30.5);im[m]=(24,6,20)
        o.append(dict(im=im.astype(np.uint8),ins=ins))
    return o
def ss_a(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
_p=OUT+'a/fork.pkl'
if not os.path.exists(_p):pickle.dump(fork_bake(),open(_p,'wb'))
FK=pickle.load(open(_p,'rb'))
_bp=lambda P:np.array(bez(P,60),float)
BT,BR,BL_=_bp(TR),_bp(RG),_bp(LF)
def arcp(P):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return lambda s:(float(np.interp(s,d,P[:,0])),float(np.interp(s,d,P[:,1])))
_J=lambda A,B:arcp(np.concatenate([A,B[1:]]));PR_,PL_=_J(BT,BR),_J(BT,BL_);ST_=float(np.hypot(*np.diff(BT,axis=0).T).sum())
SN_=ST_+min(range(400),key=lambda s:math.hypot(PR_(ST_+s)[0]-NS[0],PR_(ST_+s)[1]-NS[1]))
_AB={}
def air(im,x,y,r,a=1.):
    r=int(r)
    if r not in _AB:
        n=2*r+3;y_,x_=np.mgrid[:n,:n]-r-1;d=np.hypot(x_,y_);v=.55-.5*(x_+y_)/(2*r)-.2*(d/r)**4;q=rp(v,'0e4a78 1e80b0 4cb8dc 9ce4f6 f0ffff');q[d>r-.4]=(8,40,70);_AB[r]=dict(im=q,m=d<=r+.5)
    paste(im,_AB[r],x,y,al=a)
def fork(t,k,ns=None,rot=NROT,flowR=0.,flowL=0.,pR=0.,pL=0.,nutr=40,scope=None,trap=0.,wet=0.,nuton=True,jig=(0,0)):
    """k open 0..1; ns = nut distance along trachea+right branch; flow = strength, p = phase (distance moved, + down)"""
    im=FK[int(round(cl(k)*8))]['im'].copy();ins=FK[int(round(cl(k)*8))]['ins']
    r_=np.random.default_rng(6)
    def stream(path,fl,ph,a,b,wd,n):
        for i in range(n):
            u=r_.uniform();o=r_.uniform(-1,1);z=r_.integers(3,6)
            if i/n>fl:continue
            s=a+((u*(b-a)+ph)%(b-a));x,y=path(s);x2,y2=path(s+4);n_=math.hypot(x2-x,y2-y)+1e-6;of=o*wd
            if path is PR_:
                g=math.exp(-((s-SN_)/30)**2)
                if nuton and ns is None:of=lp(of,math.copysign(27+8*k,o),g);z=min(z,lp(z,3,g))
            x-=(y2-y)/n_*of;y+=(x2-x)/n_*of
            if 0<=int(y)<H and 0<=int(x)<W and ins[int(y),int(x)]:air(im,x,y,z)
    stream(PL_,flowL,pL,0,ST_+240,18,34);stream(PR_,flowR,pR,ST_*.75,ST_+390,18,34)
    if trap>0:                                       # air held below the nut
        for i in range(int(26*trap)):
            x,y=PR_(SN_+46+r_.uniform(0,150));x+=r_.uniform(-19,19)+2*sin(t*3+i);y+=3*sin(t*2.1+i*1.7)
            if ins[int(min(H-1,y)),int(cl(x,0,W-1))]:air(im,x,y,r_.integers(4,7))
    if scope is not None:scope(im)
    if nuton:
        x,y=PR_(SN_ if ns is None else ns);d=nut(nutr,rot,1);x+=jig[0];y+=jig[1];sh=np.zeros((H,W),bool);h,w=d['m'].shape;a,b=int(x-w/2)+5,int(y-h/2)+7
        if b>0 and b+h<H and a>0:sh[b:b+h,a:a+w]=d['m'];q=sh&ins;im[q]=u8(im[q]*.5)
        paste(im,d,x,y)
    return im
# ---- lungs with the real tree
try:
    LU=LD('lung');BOY=LD('boy');CLN=pickle.load(open(VD+'tabletfortwo/a/clin.pkl','rb'))
except Exception as e:print('wait',e)
NPX=(123,259)
def lungs(t,kR,kL,bg,glow=1.,tree=.86,ndx=0):
    im=bg.copy();q=[(LU['R'],kR),(LU['L'],kL)]
    for L,k in q:
        d=L[int(round(cl(k)*(len(L)-1)))];m=d['m'];s=np.roll(np.roll(m,8,0),7,1)&~m;im[s]=u8(im[s]*.55);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(20,3,10);im[m]=d['im'][m]
    d=LU['tree'];m=d['m']&(DM<tree);o=(cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0)&~d['m']&(DM<tree);im[o]=(40,10,30);im[m]=d['im'][m]
    l=LU['lar'];im[l['m']]=l['im'][l['m']]
    if glow>0:
        x,y=NPX;r=np.hypot(X_-x,Y_-y);g=.5+.5*sin(t*3.2);k=(np.abs(r-(19+3*g))<1.3);im[k]=(255,214,80);paste(im,nut(10,30,1),x,y)
    return im
# ---- the boy
def boyat(im,k,x,y,flush=0.,dy=0,sc=1.):
    d=BOY[k];a,m=d['im'],d['m'];
    if flush>0:
        f=(d['pt']==3)&m;a=a.copy();a[f]=u8(a[f]*(1-.34*flush)+np.array([236,40,40])*.34*flush)
    if sc!=1:h,w=m.shape;z=(int(w*sc),int(h*sc));a=cv2.resize(a,z,interpolation=0);m=cv2.resize(m.astype(np.uint8),z,interpolation=0)>0
    h,w=m.shape
    k_=(np.hypot((X_-x+18*sc)/(116*sc),(Y_-y-86*sc)/(15*sc))<1)&(DM<.8);
    if k!='f0' and k!='f0c':im[k_]=u8(im[k_]*.55)
    paste(im,dict(im=a,m=m),x,y+dy)
