import sys;sys.path.insert(0,'/home/claude/px/vid/firebreak')
from kit import *
import functools,plan as pl
ME='/home/claude/px/vid/firebreak/'
C,DUR=cues('firebreak',dict(she=('shes the',0,-.08),novax=('couldnt have',0,-.05),why=('so why',0,-.06),her=('her immune',0,-.08),weak=('weak',0,0),forh=('for her',0,-.08),isnt=('isnt safe',0,0),nos=('she has',0,-.08),shield=('shield',0,0),think=('think of',0,-.08),jump=('it has',0,-.08),p1=('from person',0,-.0),p2=('to person',0,0),out0=('burns out',0,0),boy=('a boy',0,-.08),left=('it jumps',0,0),leftw=('left',0,0),im1=('immune',1,-.03),right=('it jumps',1,0),rightw=('right',0,0),im2=('immune',2,-.03),behind=('behind him',0,0),im3=('immune',3,-.03),now=('it has',1,-.05),goes=('it goes',0,0),out=('it goes',0,.17),rows=('three rows',0,-.05),genes=('good genes',0,-.07),no=('no',1,0),if_=('if that',0,-.07),touch=('touched her',0,0),could=('she could',0,-.03),exp=('exposed like',0,-.08),doc=('a doctor',0,-.05),same=('same day',0,0),take=('take away',0,-.08),chil=('children',0,0),runs=('and the',0,-.02),thru=('straight through',0,0),fast=('the faster',0,-.08),tight=('the tighter',0,-.03),polio=('polio',0,-.06),n80=('80 in',0,.2),meas=('measles 95',0,-.06),n95=('95',0,.2),dont=('you dont',0,-.08),let=('by letting',0,-.05),fire=('fire in',0,0),with_=('you build',0,-.08),vax=('vaccines',0,0),doesnt=('she doesnt',0,-.08),near=('but nearly',0,-.07),guard=('was guarding',0,-.05)),tail=1.05)
CUTS=['she','why','her','forh','nos','think','jump','boy','if_','exp','take','fast','with_','doesnt','near']
L_=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
KD,RM,MID,MD2,FC,BU,VI,DC=[L_(n) for n in('kids','room','mid','mid2','face','bust','vial','doc')]
CYN=np.array([96,226,255.]);AMB=(236,140,30);CB=(40,170,220);WHT=(246,241,226)
_SY,_SX=np.mgrid[0:VH,0:VW].astype(float);BTs=(np.tile(B8,(VH//8+1,VW//8+1))[:VH,:VW]+.5);BT=np.tile(B8+.5,(66,38))[:H,:W]
# ---------------------------------------------------------------- the spark
def glow(v,x,y,R,col=(255,120,20),al=.8):
    R=int(R);y0,y1,x0,x1=max(0,int(y)-R),min(VH,int(y)+R),max(0,int(x)-R),min(VW,int(x)+R)
    if y0>=y1 or x0>=x1:return
    q=v[y0:y1,x0:x1];d=np.hypot(_SX[y0:y1,x0:x1]-x,_SY[y0:y1,x0:x1]-y)/R;l=np.floor(np.clip(1-d,0,1)**1.6*al*7+BTs[y0:y1,x0:x1])/7;q[:]=np.clip(q*(1+.6*l[...,None])+l[...,None]*np.array(col)*.8,0,255).astype(np.uint8)
FIRE=hx('5a0a10 a01c10 dc3c0c f8700c ffa01c ffcc3c fff08c ffffff')
def ember(v,x,y,r,t,g=1.,tr=None):
    """live spark: white core, jagged turning rays, cinders. tr = previous points"""
    if r<.6:return
    if tr:
        n=len(tr)
        for i,(a,b) in enumerate(tr):
            q=(i+1)/n;rr=max(1,int(r*.62*q));c=FIRE[min(6,1+int(q*5.5))];X,Y=int(a+math.sin(i*7+t*30)*r*.25),int(b+math.cos(i*5+t*26)*r*.25)
            if q>.12 and (i+int(t*30))%3!=0 or q>.6:cv2.circle(v,(X,Y),rr,tuple(int(k) for k in c),-1)
    glow(v,x,y,r*5.2*g+8,al=.85*g);R=int(r*2.3)+2;y0,y1,x0,x1=max(0,int(y)-R),min(VH,int(y)+R+1),max(0,int(x)-R),min(VW,int(x)+R+1)
    if y0<y1 and x0<x1:
        dx,dy=_SX[y0:y1,x0:x1]-x,_SY[y0:y1,x0:x1]-y;d=np.hypot(dx,dy)/r;a=np.arctan2(dy,dx);e=1.05+.42*np.abs(np.sin(a*2.5+t*5))**6+.62*np.abs(np.sin(a*3.5-t*3.4+1))**10+.12*np.sin(a*9+t*21);l=np.clip(1-d/e,0,1);k=l>0;im=FIRE[np.clip((l**.62*8.6+(BTs[y0:y1,x0:x1]-.5)*.8).astype(int),0,7)];v[y0:y1,x0:x1][k]=im[k]
    rn=np.random.default_rng(int(t*15));n=5 if r<9 else 12
    for i in range(n):
        a=rn.uniform(0,6.28);q=rn.uniform(1.3,2.7)*r;X,Y=int(x+q*math.cos(a)),int(y+q*math.sin(a)-r*.4);s=1 if r<14 else int(rn.integers(1,4))
        if 0<=X<VW-s and 0<=Y<VH-s:v[Y:Y+s,X:X+s]=FIRE[int(rn.integers(4,8))]
def fizz(v,x,y,q,s=1.,n=26,seed=1,ash=True):
    """a spark that dies: cinders fly and cool, then a curl of smoke"""
    if not 0<=q<1.6:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(0,6.28);u=r.uniform(20,95)*s;l=r.uniform(.25,.9);X=x+math.cos(a)*u*q*(1-.35*q);Y=y+math.sin(a)*u*q*.8+70*s*q*q
        if q<l:c=FIRE[max(0,min(7,int(7.5*(1-q/l))))];z=max(1,int(round((2.2 if i%3 else 3.2)*s*(1-q/l)+.5)));X,Y=int(X),int(Y);v[max(0,Y):max(0,Y+z),max(0,X):max(0,X+z)]=c
    if ash:
        for i in range(9):
            u=q*1.1-i*.07
            if 0<u<1.2:X=x+math.sin(u*6+i)*5*s*u+4*u;Y=y-34*s*u;R=max(1,int((2+5*u)*s**.7));y0,y1,x0,x1=max(0,int(Y)-R),min(VH,int(Y)+R+1),max(0,int(X)-R),min(VW,int(X)+R+1);k=(np.hypot(_SX[y0:y1,x0:x1]-X,_SY[y0:y1,x0:x1]-Y)<R)&(BTs[y0:y1,x0:x1]<.42*(1.2-u));v[y0:y1,x0:x1][k]=(176,182,204)
def hexhit(v,x,y,q,R=60,dur=.55):
    """shield flares where the spark lands"""
    if not 0<=q<dur:return
    k=q/dur;rr=R*(.35+.75*ss(k,0,.5));y0,y1,x0,x1=max(0,int(y-rr)),min(VH,int(y+rr)+1),max(0,int(x-rr)),min(VW,int(x+rr)+1)
    if y0>=y1 or x0>=x1:return
    X,Y=_SX[y0:y1,x0:x1]-x,_SY[y0:y1,x0:x1]-y;s=max(5,R*.16);a=X/s;b=(Y-X*.577)/s/1.0;d=np.hypot(X,Y)/rr;cx=np.round(a/1.5);cyy=np.round((Y/s-(cx%2)*.866)/1.732);ux=np.abs(a-cx*1.5);uy=np.abs(Y/s-(cx%2)*.866-cyy*1.732);h=np.maximum(uy/.866,ux+uy*.577);e=h>.84;f=(1-k)*np.clip(1.15-d,0,1);w=v[y0:y1,x0:x1];m=(d<1)&((e&(BTs[y0:y1,x0:x1]<f*2.4))|(BTs[y0:y1,x0:x1]<f*.55));w[m]=np.clip(w[m]*.3+CYN*.85,0,255);m=(np.abs(d-.97)<.05)&(BTs[y0:y1,x0:x1]<1.4-1.3*k);w[m]=(225,252,255)
# ---------------------------------------------------------------- the classroom
@functools.lru_cache(6000)
def spr(L,i,st,sq):
    q=KD[64*L,i,st];s=sq/48;h,w=q['m'].shape;W2,H2=max(1,int(round(w*s))),max(1,int(round(h*s)));rz=lambda a:cv2.resize(a.astype(np.uint8),(W2,H2),interpolation=0);m=rz(q['m'])>0;P=9;k=np.pad(rz(q['k'])>0,P);z=64*L*s/64
    k8=k.astype(np.uint8);o=cv2.dilate(k8,np.ones((3,3),np.uint8)) if z<1.7 else cv2.dilate(k8,cv2.getStructuringElement(2,(5,5)));d=cv2.distanceTransform(1-k8,cv2.DIST_L2,3);return rz(q['im']),m,k,(o>0)&~k,np.clip(1-d/(3.5+1.6*z),0,1)*(~k),rz(q['pl'])>0
PX=lambda s,o=(0,.12,.1):pl.px(pl.pos(*s)+np.array(o))
DESK=lambda s:PX(s,(0,.235,.30));CHEST=lambda s:PX(s,(0,.26,.06));HEAD=lambda s:PX(s,(0,.50,.06))
C0={s:PX(s) for s in pl.SEATS}
def idle(s,t,look=None):
    if s==pl.HER:return 'b' if (t+.4)%3.1<.12 and 0 else 'd'
    u=(t*.55+pl.PHS[s])%5
    if (t+pl.PHS[s])%2.7<.12:return 'b'
    if look is not None:
        a=look[0]-C0[s][0];
        if abs(a)>14:return 'r' if a>0 else 'l'
        return 'f' if look[1]>C0[s][1]-30 else 'u'
    return 'f' if u<2.6 else 'd' if u<3.6 else 'l' if u<4.3 else 'r'
def room(t,cam,sh,look=None,dim=1.,pls=0.,warm=None,her=None):
    """sh(seat)->0..1.6 shield; warm(seat)->0..1; returns view, p"""
    cx,cy,z=cam;L=next((l for l in(1,2,4) if l>=z*.72),4);A=np.float32([[z/L,0,VW/2-cx*z],[0,z/L,VH/2-cy*z]]);v=cv2.warpAffine(RM[L],A,(VW,VH),flags=0);p=lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2)
    sq=max(1,int(round(z/L*48)));O=np.zeros((VH,VW),np.float32);G=np.zeros((VH,VW),np.float32);I=np.zeros((VH,VW),np.float32);PL_=np.zeros((VH,VW),bool);w=np.zeros((VH,VW),np.float32);PP={}
    for s in pl.SEATS:
        X,Y=p(*C0[s]);r=64*z
        if X<-r or X>VW+r or Y<-r or Y>VH+r:continue
        i=pl.LOOKS[s];st=her if (s==pl.HER and her) else idle(s,t,look);q=KD[64*L,i,st];im,m,k,o,g,pm=spr(L,i,st,sq);e=sq/48;x0=int(round(X+(q['o'][0]-q['wh'][0]/2)*e));y0=int(round(Y+(q['o'][1]-q['wh'][1]/2)*e));h,b=m.shape
        a0,a1,b0,b1=max(0,y0),min(VH,y0+h),max(0,x0),min(VW,x0+b)
        if a0<a1 and b0<b1:
            u=(slice(a0-y0,a1-y0),slice(b0-x0,b1-x0));t_=(slice(a0,a1),slice(b0,b1));mm=m[u];v[t_][mm]=im[u][mm]
            for B in(O,G,I,w):B[t_][mm]=0
            PL_[t_][mm]=False;PL_[t_]|=pm[u]
            if pm.any():yy,xx=np.nonzero(pm);PP[s]=(x0+xx.mean(),y0+yy.mean())
        S_=sh(s);W_=warm(s) if warm else 0
        if S_>.02 or W_>.02:
            P=9;a0,a1,b0,b1=max(0,y0-P),min(VH,y0+h+P),max(0,x0-P),min(VW,x0+b+P)
            if a0<a1 and b0<b1:
                u=(slice(a0-y0+P,a1-y0+P),slice(b0-x0+P,b1-x0+P));t_=(slice(a0,a1),slice(b0,b1))
                if S_>.02:O[t_]=np.maximum(O[t_],o[u]*S_);G[t_]=np.maximum(G[t_],g[u]*S_);I[t_][k[u]]=S_
                if W_>.02:w[t_]=np.maximum(w[t_],(k[u]*.8+g[u])*W_)
    f=v.astype(np.float32)*dim if dim!=1 else v.astype(np.float32);pu=.85+.15*math.sin(t*5)
    a=(np.floor(G*.85*pu*4+BTs)/4)[...,None]*.62;f=f*(1-a)+CYN*a;a=(I*.16)[...,None];f=f*(1-a)+CYN*a
    k=O>BTs*.9;f[k]=CYN*.8+np.clip(O[k]-1,0,1)[:,None]*90+20
    if warm:a=(np.floor(w*4+BTs)/4)[...,None]*.42;f=f*(1-a)+np.array([255,150,50])*a
    v=np.clip(f,0,255).astype(np.uint8)
    if pls>0:
        for s,(x,y) in PP.items():
            if sh(s)>.3:glow(v,x,y,(5+3.2*z)*(1+.15*math.sin(t*7+pl.PHS[s])),(60,190,255),pls)
        k=PL_;v[k]=(240,252,255)
    return v,p,PP
WIDE=(150,272,1.);ctr=lambda s,dx=0,dy=0:(lambda q:(q[0]+dx,q[1]+dy))(C0[s])
allon=lambda s:1. if s in pl.IMM else 0.
# ---------------------------------------------------------------- HUD
_TW=functools.lru_cache(400)(lambda s:int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32))))
def box(v,x,y,w,h,col):
    if y<2:return False
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,14);v[y-1:y+h+1,x-1:x+w+1]=(8,8,20);v[y:y+h,x:x+w]=(20,24,52);v[y:y+2,x:x+w]=col;v[y+h-1,x:x+w]=(44,52,96);return True
def tag(v,q,s,x,y,col=CYN):
    """word stamp that pops where it happens"""
    if q<0:return
    k=1+.0*q;w=_TW(s)+12;h=28;x=int(np.clip(x-w/2,6,VW-w-6));y=int(y-8*math.exp(-q*14)*math.cos(q*30));col=tuple(int(c) for c in col)
    if box(v,x,y,w,h,(255,255,255) if q<.07 else col):txt(v,(x+w//2,y+15),s,VT(32),(255,255,255) if q<.07 else col,'mm')
def life(v,t,t0,k):
    """how long the spark can still burn"""
    if t<t0:return
    y=int(lp(-40,27,ss(t,t0,t0+.15)));col=(255,176,50) if k>.35 else (255,92,60)
    if not box(v,14,y,126,28,col):return
    txt(v,(20,y+15),'SPARK',VT(32),col,'lm');n=10;m=int(math.ceil(k*n-.02))
    for i in range(n):x=86+i*5;v[y+8:y+21,x:x+4]=col if i<m else (48,46,66)
# ---------------------------------------------------------------- her, close
def soft(a,k=.8):l=cv2.resize(cv2.resize(a,(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=1)*k;return (np.floor(l/16+BT[...,None]*.95)*16).clip(0,255).astype(np.uint8)
SOFT=soft(MD2['bg'],.95);DB=(DC['bg']).copy()
def stick(im,q,dx=0,dy=0):
    x,y=q['o'];h,w=q['m'].shape;x+=int(dx);y+=int(dy);a,b,c,d=max(0,y),min(H,y+h),max(0,x),min(W,x+w);u=(slice(a-y,b-y),slice(c-x,d-x));m=q['m'][u];im[a:b,c:d][m]=q['im'][u][m];return (slice(a,b),slice(c,d)),u
def aura(im,k_,val,seed=0,t=0.):
    """shield line around a big mask (canvas sized)"""
    if val<=.02:return
    k8=k_.astype(np.uint8);d=cv2.distanceTransform(1-k8,cv2.DIST_L2,3);a=(np.floor(np.clip(1-d/15,0,1)*(~k_)*val*4+BT)/4)[...,None]*.6;im[:]=np.clip(im*(1-a)+CYN*a,0,255);e=(d>0)&(d<=2.2)&(BT<val*1.1);im[e]=(170,244,255)
def full(q):m=np.zeros((H,W),bool);x,y=q['o'];h,w=q['m'].shape;m[y:y+h,x:x+w]=q['k'];return m
FM={('M',n):full(MID[n]) for n in MID if n!='bg'};FM.update({('N',n):full(MD2[n]) for n in MD2 if n!='bg'})
def dustm(im,t,n=26,col=(220,214,190)):
    r=np.random.default_rng(6)
    for i in range(n):
        x=(r.uniform(0,300)+9*math.sin(t*.7+i))%300;y=(r.uniform(0,420)-t*r.uniform(3,9))%420
        if math.sin(t*1.3+i*2)>-.3:im[int(y),int(x)]=np.clip(im[int(y),int(x)]*.4+np.array(col)*.6,0,255)
def her2(t,st):im=MD2['bg'].copy();dustm(im,t);stick(im,MD2[st]);return im
# ---------------------------------------------------------------- scenes
def hook(t):
    """the spark spits off his desk, flies at us and dies on a shield"""
    b=ctr(pl.BOY,0,8);z=2.5+.14*ss(t,0,1.4);v,p,_=room(t+.5 if t<1.6 else t,(b[0],b[1],z),lambda s:0,None,.92);x0,y0=p(*DESK(pl.BOY));k=ss(t,.08,.50)**1.35
    f=lambda k:(lp(x0,140,k)+34*math.sin(k*3.1),lp(y0,190,k)-70*math.sin(k*3.14)*(1-k*.4),4.6+86*k**2.2)
    if t<.52:
        x,y,r=f(k);ember(v,x,y,r*(1+.08*math.sin(t*50)),t,1. if k<.5 else .6,[f(max(0,k-j*.05))[:2] for j in range(8,0,-1)] if k>.03 else None)
    q=t-.50
    if q>=0:hexhit(v,140,190,q,170,.75);flash(v,q-.0) if q<.05 else None;fizz(v,140,190,q,2.6,90,5);ember(v,140,190+30*q,34*max(0,1-q*3.2),t,.6)
    return v,shake(q,10)
def jumprow(t):
    """three desks; it hops from child to child, finds nobody next, and burns out"""
    a=C['jump'];h1,h2,h3=C['p1']-.05,C['p2']-.02,C['out0'];bx=lp(0,250,ss(t,h1+.1,h2+.35));im=ROW.copy();v=np.empty((VH,VW,3),np.uint8);o=int(bx*.45);v[:]=im[:VH,o:o+VW]
    XS=(95,255,415);Y=262;SP=[(XS[0]-70,Y-150)]+[(x-4,Y+26) for x in XS]
    T0=[(a,a+.40),(h1,h1+.36),(h2,h2+.34)]
    for j,(X,i) in enumerate(zip(XS,(5,3,2))):
        q=KD[256,i,'b' if (t+j*.8)%2.3<.12 else ('f' if t>T0[j][1] else 'l')];x0=int(X-bx-q['wh'][0]/2+q['o'][0]);y0=int(Y-q['wh'][1]/2+q['o'][1]);h,w=q['m'].shape;c0,c1=max(0,x0),min(VW,x0+w)
        if c0<c1:
            m=q['m'][:,c0-x0:c1-x0];g=q['im'][:,c0-x0:c1-x0].astype(float)*.86;on=ss(t,T0[j][1]-.05,T0[j][1]+.1)*(1-.75*ss(t,T0[j][1]+.35,T0[j][1]+.8))*(1-ss(t,h3,h3+.25));g=np.clip(g*(1+np.array([.5,.18,-.1])*on),0,255).astype(np.uint8);sy,sx=y0+h-10,X-bx;k_=((_SX-sx)/84)**2+((_SY-sy)/16)**2<1;v[k_]=(v[k_]*.55).astype(np.uint8);v[y0:y0+h,c0:c1][m]=g[m]
    def pt(T):
        P=SP[0]
        for j,(u0,u1) in enumerate(T0):
            if T>=u0:u=cl((T-u0)/(u1-u0));A,B=SP[j],SP[j+1];P=(lp(A[0],B[0],u),lp(A[1],B[1],u)-(92 if j else 10)*math.sin(math.pi*u))
        return P
    e=pt(t);last=max((u for u in(T0[0][1],T0[1][1],T0[2][1]) if t>=u),default=a);lf=cl(1-(t-last)/1.15) if t>T0[2][1] else cl(1-(t-last)*.55) if t>T0[0][1] else 1.;dead=t>h3+.12
    if not dead:ember(v,e[0]-bx,e[1],lp(4,13,lf**.6),t,1,[(pt(t-.018*j)[0]-bx,pt(t-.018*j)[1]) for j in range(8,0,-1)])
    else:fizz(v,e[0]-bx,e[1],t-h3-.12,1.1,34,9)
    for u0,u1 in T0:
        q=t-u1
        if 0<q<.3:X=pt(u1)[0]-bx;Y_=pt(u1)[1]+8;cv2.ellipse(v,(int(X),int(Y_)),(int(10+130*q),int(5+40*q)),0,0,360,(255,190,70) if q<.15 else (190,90,40),2)
    life(v,t,a+.05,0 if dead else lf);return v
def mkrow():
    y,x=np.mgrid[0:VH,0:VW+130].astype(float);n=noise(VH,VW+130,30,3);n2=noise(VH,VW+130,2,4);v=.42+.10*n+.05*n2-.28*np.abs(y-170)/300;im=ramp2(v,'0a0c24 101538 18204e 222c64 303c7c 445496');k=y>330;im[k]=ramp2(.62-.35*(y-330)/150+.06*n2+.10*((np.floor((x+ (y-330)*.5)/46)+np.floor((y-330)/22))%2),'06081a 0c1028 141a3e 1e2654 2c366c')[k];im[329:331]=(8,8,20);return im
def ramp2(v,p):p=hx(p);h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.85),0,len(p)-1).astype(int)].astype(np.uint8)
ROW=mkrow()
# ---- the boy brings it in
JP=[('left',pl.LEFT),('right',pl.RIGHT),('behind',pl.BEHIND)]
def boyscene(t):
    c=C;D=DESK(pl.BOY);hits=[(c['leftw']+.05,pl.LEFT),(c['rightw']+.05,pl.RIGHT),(c['behind']+.42,pl.BEHIND)];ex=[(c['now']+.42,(5,2)),(c['now']+.80,(5,4))];dead=c['out'];FIN=DESK(pl.BEHIND)
    def pt(T):
        P=D
        for h,s in hits:
            Z=CHEST(s);a0=h-.36
            if T>=a0:
                u=cl((T-a0)/.36);P=(lp(D[0],Z[0],u),lp(D[1],Z[1],u)-20*math.sin(math.pi*u))
                if T>=h:u=cl((T-h)/.34);E=D if s!=pl.BEHIND else FIN;P=(lp(Z[0],E[0],u),lp(Z[1],E[1],u)-16*math.sin(math.pi*u))
        for h,s in ex:
            Z=CHEST(s);a0=h-.22
            if T>=a0:
                u=cl((T-a0)/.22);P=(lp(FIN[0],Z[0]-(5 if s[1]>3 else -5),u),lp(FIN[1],Z[1],u)-10*math.sin(math.pi*u))
                if T>=h:u=cl((T-h)/.22);P=(lp(Z[0],FIN[0],u),lp(Z[1],FIN[1],u)-8*math.sin(math.pi*u))
        return P
    def sh(s):
        a=allon(s)
        for h,k in hits+ex:
            if s==k and t>=h:a+=1.1*math.exp(-(t-h)*4)
        return a
    e=pt(t);b=ctr(pl.BOY,0,2);r=c['rows'];mid=(150,(C0[5,3][1]+C0[8,3][1])/2+16);cam=keys(t,[(c['boy'],(b[0]-2,b[1]+8,3.1)),(c['left']-.15,(b[0],b[1]+2,2.5)),(c['leftw'],(b[0]-13,b[1],2.05)),(c['right']-.05,(b[0]-13,b[1],2.1)),(c['rightw'],(b[0]+13,b[1],2.05)),(c['behind']-.12,(b[0]+13,b[1],2.1)),(c['im3'],(b[0]+1,b[1]-24,2.4)),(c['now'],(b[0]+1,b[1]-24,2.05)),(c['goes'],(b[0]+1,b[1]-28,2.3)),(r-.02,(b[0]+1,b[1]-28,2.8)),(r+.42,(mid[0],mid[1],1.62)),(c['genes']-.02,(mid[0],mid[1],1.66)),(c['genes']+.25,(C0[pl.HER][0],C0[pl.HER][1]+34,2.3)),(c['if_'],(C0[pl.HER][0],C0[pl.HER][1]+34,2.4))])
    lf=cl(1-(t-c['left'])/(dead-c['left'])) if t>c['left'] else 1.;v,p,_=room(t,cam,sh,e if t<dead+.6 else None,.90,0,(lambda s:.35 if s==pl.BOY and t<c['genes'] else 0));q=t-dead;z=cam[2]
    if q<0:X,Y=p(*e);ember(v,X,Y,(lp(1.6,4.2,lf**.7)*z/2.2+.6)*ss(t,c['boy']+.12,c['boy']+.42)*(1+.5*math.exp(-max(0,t-c['boy']-.4)*6)),t,1.1,[p(*pt(t-.02*j)) for j in range(7,0,-1)])
    elif q<1.6 and t<r+.1:X,Y=p(*FIN);fizz(v,X,Y,q,.9,30,3)
    for h,s in hits+ex:X,Y=p(*CHEST(s));hexhit(v,X,Y,t-h,30*z/2.4 if (h,s) in hits else 22,.55)
    for k,s,dx in(('im1',pl.LEFT,6),('im2',pl.RIGHT,-6),('im3',pl.BEHIND,0)):
        nx=c['right'] if k=='im1' else c['behind'] if k=='im2' else c['now']+.25
        if c[k]<=t<nx:X,Y=p(*HEAD(s));tag(v,t-c[k],'IMMUNE',X+dx,Y-44)
    if t>=r and t<c['genes']:       # three rows between the dead spark and her
        X0,Y0=p(*FIN);cv2.circle(v,(int(X0),int(Y0)),4,(12,8,20),-1);cv2.circle(v,(int(X0),int(Y0)),2,(150,120,120),-1)
        for j in range(3):
            tj=r+.30+j*.17;k=cl((t-tj)/.13)
            if k<=0:continue
            A,B=p(*DESK((5+j,3))),p(*DESK((6+j,3)));xx=int(A[0]+34);ya,yb=int(A[1]),int(lp(A[1],B[1],k));cv2.line(v,(xx,ya-3),(int(lp(A[0],B[0],k)+34),yb),(14,8,20),7);cv2.line(v,(xx,ya-3),(int(lp(A[0],B[0],k)+34),yb),(255,214,90),3)
            if k>=1:tag(v,t-tj-.13,str(j+1),(A[0]+B[0])/2+58,(A[1]+B[1])/2-15,(255,214,90))
    if t<r:life(v,t,c['boy']+.1,0 if q>0 else lf)
    return v
# ---- take some immune children away
def runscene(t):
    c=C;offt=[c['take']+.25+j*.13 for j in range(8)];sh=lambda s:(1-ss(t,offt[pl.OFF.index(s)],offt[pl.OFF.index(s)]+.12)) if s in pl.OFF else allon(s);P=[DESK(s) for s in pl.PATH[:-1]];hs=CHEST(pl.HER);E=(DESK(pl.HER)[0]-13,DESK(pl.HER)[1]-1);P.append(E);t0=c['runs']+.02;dt=.185
    def pt(T):
        u=(T-t0)/dt
        if u<=0:return P[0]
        j=min(5,int(u));w=min(1,u-j) if j<5 else 1-(1-cl((u-5)/1.8))**2;A,B=P[j],P[j+1];return (lp(A[0],B[0],w),lp(A[1],B[1],w)-13*math.sin(math.pi*w)*(j<5))
    done_=int(cl((t-t0)/dt/6)*6);hit=lambda s:(math.exp(-(t-t0-dt*pl.PATH.index(s))*1.6)*.38 if t>t0+dt*pl.PATH.index(s) else 0) if s in pl.PATH[:-1] else 0;e=pt(t)
    cam=keys(t,[(c['take'],(150,272,1.02)),(t0,(150,266,1.08)),(t0+.35,(142,240,1.6)),(t0+1.05,(140,186,2.5)),(c['fast'],(142,182,2.85))]);v,p,_=room(t,cam,sh,e if t>t0 else None,.88,0,hit);z=cam[2]
    for s,o in zip(pl.OFF,offt):
        q=t-o
        if 0<=q<.35:X,Y=p(*CHEST(s));cv2.circle(v,(int(X),int(Y)),int(6+44*q),(110,200,230) if q<.15 else (60,90,140),1)
    if t>t0:          # scorched trail along the gaps
        n=int((t-t0)/.02)
        for j in range(0,n):
            X,Y=p(*pt(t0+j*.02))
            if (j+int(t*20))%2==0:cv2.circle(v,(int(X),int(Y)),1 if z<1.8 else 2,(255,150,40) if n-j<14 else (170,60,24),-1)
    X,Y=p(*e);ember(v,X,Y,3.4*z**.8+1.2,t,1.1,[p(*pt(t-.016*j)) for j in range(8,0,-1)]);life(v,t,c['take']+.05,1.);n=sum(sh(s) for s in pl.IMM)/38
    y=int(lp(-40,27,ss(t,c['take']+.05,c['take']+.2)))
    if box(v,146,y,110,28,CYN):
        txt(v,(152,y+15),'WALL',VT(32),(150,236,255),'lm')
        v[y+8:y+21,204:250]=(48,46,66);v[y+8:y+21,204:204+int(round(46*n))]=(110,216,250);v[y+8:y+10,204:204+int(round(46*n))]=(210,248,255)
    return v
# ---------------------------------------------------------------- the wall of one hundred
CW,CH=24,27;_r=np.random.default_rng(95);_o=[int(i) for i in _r.permutation(100)]
def _spread():
    """five gaps far from each other, twenty gaps that contain them"""
    G5=[13,28,51,76,94];rest=[i for i in _o if i not in G5];G=list(G5)
    for i in rest:
        if len(G)==20:break
        if all(abs(i%10-j%10)+abs(i//10-j//10)>1 for j in G):G.append(i)
    for i in rest:
        if len(G)<20 and i not in G:G.append(i)
    return G5,G
GAP5,GAP20=_spread();FIRST80=[i for i in _o if i not in GAP20];NEXT15=[i for i in GAP20 if i not in GAP5];assert len(set(FIRST80))==80 and len(NEXT15)==15 and len(set(FIRST80+NEXT15))==95 and len(GAP5)==5 and len(set(FIRST80+NEXT15+GAP5))==100
FIRST80.sort(key=lambda i:(9-i//10)*10+_o.index(i)*.06);WL=[int(x) for x in np.random.default_rng(4).integers(2,10,100)]
def cellart(i,on,bl):
    im,m=BU[WL[i]*2+bl];o=np.zeros((CH,CW,3),np.uint8);y,x=np.mgrid[0:CH-2,0:CW-2];b=np.tile(B8+.5,(4,3))[:CH-2,:CW-2]
    if on:bg=hx('0c4a78 1678a8 30a8d4 74d8f4')[np.clip(((.95-y/34-x/70)*4+(b-.5)*.8).astype(int),0,3)];f=np.clip(im*.86+CYN*.14,0,255);bd=(150,240,255)
    else:bg=hx('0a0a1a 12122a 1c1a38')[np.clip(((.8-y/34)*3+(b-.5)*.8).astype(int),0,2)];f=im*np.array([.36,.32,.42]);bd=(58,52,88)
    c=bg.copy().astype(float);c[m]=f[m];o[1:-1,1:-1]=c.clip(0,255);o[1,1:-1]=bd;o[1:-1,1]=bd;o[-2,1:-1]=np.array(bd)*.55;o[1:-1,-2]=np.array(bd)*.55;return o
CELL={(i,on,bl):cellart(i,on,bl) for i in range(100) for on in(0,1) for bl in(0,1)}
cxy=lambda i:(15+(i%10)*CW+(4 if (i//10)%2 else -4),76+(i//10)*CH)
WBG=ramp2(.40+.12*noise(VH,VW,34,8)+.05*noise(VH,VW,2,9)-.18*_SY/VH,'060616 0a0c26 101438 18204e 242e66')
def litn(t):
    c=C;a=c['fast']+.1;b=c['n80'];n=int(round(80*ss(t,a,b)))
    if t>=c['meas']:n=80+int(round(15*ss(t,c['meas']+.02,c['n95'])))
    return n
def wall(t):
    c=C;v=WBG.copy();n=litn(t);ON=(FIRST80+NEXT15)[:n];S=set(ON);assert len(S)==n;late=ON[-6:] if (t<c['n80'] or c['meas']<t<c['n95']) else []
    for i in range(100):
        x,y=cxy(i);v[y+2:y+CH+2,x+2:x+CW+2]=(4,4,12)
    for i in range(100):
        x,y=cxy(i);o=CELL[i,int(i in S),int((t+i*.37)%3.3<.12)];v[y:y+CH,x:x+CW]=o
        if i in late:v[y+1:y+CH-1,x+1:x+CW-1]=np.clip(v[y+1:y+CH-1,x+1:x+CW-1].astype(int)+70,0,255)
        elif i in S and (int(t*9)+i*7)%53==0:v[y+1,x+1:x+CW-1]=255
    if t>c['meas'] :
        for i in GAP5:x,y=cxy(i);cv2.rectangle(v,(x,y),(x+CW-1,y+CH-1),(255,196,70) if int(t*6)%2 else (180,110,40),1)
    # sparks beating on the front of the wall: more and quicker as time goes on
    sp=lp(.7,2.3,ss(t,c['fast'],c['polio'])) if t<c['polio'] else 1.0 if t<c['meas'] else 2.1;m=(4 if sp<1.2 else 9) if t<c['dont'] else 14
    for j in range(m):
        per=.95/sp if t<c['polio'] else (1.1 if t<c['meas'] else .55);u=(t/per+j*.618);k=int(u);u-=k;r=np.random.default_rng(j*100+k);tg=ON[int(r.integers(len(ON)))] if ON else 95;X1,Y1=cxy(tg);X1+=CW/2;Y1+=CH/2;X0=r.uniform(-20,290);Y0=VH-20
        f=lambda w:(lp(X0,X1,w)+18*math.sin(w*6+j),lp(Y0,Y1,w))
        if u<.6:w=u/.6;X,Y=f(w);ember(v,X,Y,3.6,t+j,.55,[f(max(0,w-.05*q)) for q in range(6,0,-1)])
        else:q=(u-.6)*per;hexhit(v,X1,Y1,q*1.2,17,.42);fizz(v,X1,Y1,q,.5,10,j,False)
    # counter
    y=int(lp(-60,24,ss(t,c['fast'],c['fast']+.15)))
    if box(v,14,y,242,46,CYN):
        txt(v,(22,y+15),'IMMUNE',VT(32),(150,236,255),'lm');txt(v,(248,y+15),f'{n} OF 100',VT(32),(255,255,255),'rm');a=22;w=226;v[y+28:y+41,a-1:a+w+1]=(8,8,20);v[y+29:y+40,a:a+w]=(40,42,72);v[y+29:y+40,a:a+int(w*n/100)]=(70,200,240);v[y+29:y+31,a:a+int(w*n/100)]=(190,246,255)
        for m_,k in((80,'polio'),(95,'meas')):
            if t>c[k]:x=a+int(w*m_/100);v[y+26:y+43,x-1:x+2]=(255,206,80)
    return v
# ---------------------------------------------------------------- vaccines light them up again
def relight(t):
    c=C;a=c['with_'];tb=c['vax']-.02;cx,cy=C0[5,3];on=lambda s:0. if s not in pl.IMM else ss(t,tb+math.hypot(C0[s][0]-cx,C0[s][1]-cy)/430,tb+math.hypot(C0[s][0]-cx,C0[s][1]-cy)/430+.10)*(1+.6*math.exp(-max(0,t-tb-.3)*4));v,p,_=room(t,keys(t,[(a,(150,272,1.12)),(c['doesnt'],(150,272,1.0))]),on,None,lp(.62,.92,ss(t,tb,tb+.4)),.8*ss(t,tb,tb+.3));q=t-tb;X,Y=p(cx,cy)
    if 0<q<.7:R=int(q*430);[cv2.circle(v,(int(X),int(Y)),max(1,R-6*j),(200,250,255) if j==0 else (70,170,220),3-j) for j in range(3)]
    k=1-(1-cl((t-a)/.22))**3;o=ss(t,tb+.14,tb+.40);y=lp(-140,206,k)-330*o+5*math.sin(t*9)*(k>=1);pul=1+.10*math.exp(-max(0,q)*9)*(q>0);glow(v,135,y,120,(40,150,220),.8*(1-o)+.2);put(v,VI['im'],VI['m'],135,y,.78*pul,5*math.sin(t*4));return v
# ---------------------------------------------------------------- nearly every arm
def arms(t):
    c=C;g=c['guard'];e=DUR-1/30;A=C0[6,4];Bq=C0[pl.HER];b=ctr(pl.BOY,0,8);end=c['guard']+.78
    cam=keys(t,[(c['near'],(A[0]-14,A[1]+38,3.9)),(g-.05,(C0[6,2][0]+8,C0[6,2][1]-8,3.9)),(g+.42,(Bq[0]+2,Bq[1]+52,1.75)),(end,(Bq[0]+2,Bq[1]+56,1.68)),(e-.04,(b[0],b[1],2.5)),(e+1,(b[0],b[1],2.5))])
    off=1-ss(t,end+.12,e-.10);v,p,PP=room(lp(t,.5,ss(t,end,e)) if t>end else t,cam,lambda s:allon(s)*off,None,lp(.72,.92,ss(t,end,e)),.95*off);X,Y=p(*CHEST(pl.HER));k=ss(t,g-.2,g+.25)*(1-ss(t,end-.05,end+.2))
    if t<g+.1 and off>.9:
        for s,(x,y) in PP.items():
            if s in pl.IMM and 0<x<VW and 0<y<VH:cv2.circle(v,(int(x),int(y)),int(7+7*((t*1.6+pl.PHS[s])%1)),(150,240,255),1)
    if k>.02:
        for s,(x,y) in PP.items():
            if s not in pl.IMM:continue
            d=math.hypot(X-x,Y-y);n=max(2,int(d/7))
            for i in range(n):
                u=((i+t*4)%n)/n
                if u<k*1.05 and u<.93:a,b_=int(lp(x,X,u)),int(lp(y,Y,u));v[max(0,b_):max(0,b_+2),max(0,a):max(0,a+2)]=(120,226,255) if i%3 else (225,250,255)
        for j in(0,1):R=26+5*j+2*math.sin(t*6+j);cv2.ellipse(v,(int(X),int(Y)-6),(int(R),int(R*1.05)),0,0,360,(200,250,255) if j==0 else (60,170,220),2-j)
    x,y=p(*DESK(pl.BOY));r=4.6*ss(t,end+.42,e-.02)
    if r>.8:ember(v,x,y,r*(1+.08*math.sin(t*50)) if t<e-.03 else r,t if t<e-.03 else 0.,1.)
    return v
# ---------------------------------------------------------------- film
VBG=ramp2(.44+.10*noise(H,W,40,5)+.05*noise(H,W,2,6)+.34*np.exp(-(((X_-150)/110)**2+((Y_-230)/130)**2)),'1a0a24 2a1236 3e1c4c 562a64 70407c 905a98 b47cb4')
EBG=ramp2(.20+.10*noise(H,W,34,2)+.05*noise(H,W,2,3)+.38*np.exp(-(((X_-150)/120)**2+((Y_-230)/140)**2)),'08060e 140a18 241020 3a162a 561e2c 782a28')
def frame(t):
    c=C;sx=sy=0
    if t<c['she']:v,s=hook(t);sx,sy=s;LB(v,t,.05,c['she']-.04,'MEASLES CAME TO','HER SCHOOL',None,RED,30)
    elif t<c['why']:
        a=c['she'];st='db' if (t-a)%1.7>1.58 else 'd';im=her2(t,st);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['why'],(150,232,1.42))]));LB(v,t,a+.02,c['novax']-.03,'ONE CHILD','IN THE BACK ROW',None,(210,60,140));LB(v,t,c['novax'],c['why']-.04,"COULDN'T HAVE",'THE VACCINE',None,RED)
    elif t<c['her']:
        a=c['why'];im=SOFT.copy();dustm(im,t,40);n='b' if t<a+.30 or .95<t-a<1.05 else 'f';stick(im,FC[n],0,1.5*math.sin(t*2.4)+8);v,p=view(im,*keys(t,[(a,(150,272,1.10)),(c['her'],(150,258,1.22))]));LB(v,t,a,c['her']-.04,"WHY DIDN'T SHE",'CATCH IT?',None,BLU)
    elif t<c['forh']:
        a=c['her'];w=c['weak'];im=MID['bg'].copy();dustm(im,t);stick(im,MID['Ld' if (t+1)%3<2 else 'Lf']);stick(im,MID['Rd' if t%3<2 else 'Rf']);on=ss(t,a+.15,a+.35);m=FM['M','Ld']|FM['M','Rd'];aura(im,m,on,0,t);st='db' if (t-a)%1.5>1.38 else 'd';stick(im,MID[st])
        q=t-a-.45;f=0 if q<0 else (.95*ss(q,0,.12) if q<.35 else (.75 if int(t*22)%3 else .1) if t<w else .8*(1-ss(t,w,w+.22))*(int(t*24)%2));m=FM['M',st].copy()
        if q>.35:m2=(noise_h>lp(-1.4,1.0,ss(t,a+.8,w+.1)));e=np.zeros_like(im);
        g=im.copy();aura(g,m,f,1,t)
        if q>.35:im[m2]=g[m2]
        else:im=g
        if t>w:
            r=np.random.default_rng(3);q=t-w
            for i in range(40):
                an=r.uniform(0,6.28);X=150+52*math.cos(an)+30*math.cos(an)*q;Y=250+74*math.sin(an)+130*q*q+20*q
                if q<r.uniform(.3,.7):im[int(Y):int(Y)+2,int(X):int(X)+3]=(150,236,255)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['forh'],(150,256,1.28))]));LB(v,t,a+.02,c['forh']-.04,'BORN WITH WEAK','DEFENCES',None,(210,60,140))
    elif t<c['nos']:
        a=c['forh'];im=VBG.copy();b=c['isnt'];k=1-(1-cl((t-a)/.2))**3;y=lp(-120,212,k)+3*math.sin(t*3);r=4*math.sin(t*2.2);sh=np.roll(np.roll(BLANK(y,r),10,0),8,1);im[sh]=(im[sh]*.5).astype(np.uint8);put(im,VI['im'],VI['m'],150,y,1.,r)
        rn=np.random.default_rng(2)
        for i in range(22):X=int(rn.uniform(10,290)+6*math.sin(t+i));Y=int((rn.uniform(0,520)-t*rn.uniform(8,22))%520);cv2.circle(im,(X,Y),1+i%2,(220,150,210),-1 if i%3 else 1)
        v,p=view(im,150,258,keys(t,[(a,(0,0,1.12)),(c['nos'],(0,0,1.20))])[2])
        if t>b:
            q=t-b;X,Y=135,197;R=int(lp(150,98,ss(q,0,.12)));cv2.circle(v,(X,Y),R,(60,4,16),15);cv2.circle(v,(X,Y),R,(226,34,52),10);cv2.circle(v,(X,Y),R+3,(255,120,120),2);d=int(R*.707);cv2.line(v,(X-d,Y-d),(X+d,Y+d),(60,4,16),15);cv2.line(v,(X-d,Y-d),(X+d,Y+d),(226,34,52),10);sx,sy=shake(q-.1,6)
        LB(v,t,a+.02,b-.04,'FOR HER','A LIVE VACCINE...',None,(210,60,140));LB(v,t,b,c['nos']-.04,'IS NOT SAFE','',None,RED)
    elif t<c['think']:
        a=c['nos'];h=C0[pl.HER];on=lambda s:allon(s)*ss(t,a+.05+abs(s[0]-1)*.05,a+.17+abs(s[0]-1)*.05);v,p,_=room(t,keys(t,[(a,(150,272,1.0)),(a+.55,(150,268,1.02)),(c['think'],(h[0],h[1]+62,1.75))]),on,None,.86);X,Y=p(*HEAD(pl.HER));LB(v,t,a+.02,c['think']-.05,'SHE HAS NO SHIELD','OF HER OWN',(int(X),int(Y)-14) if 0 else None,(210,60,140));q=t-c['shield']
        if q>-.1:R=int(lp(70,30*1.5,ss(q,-.1,.1)));X,Y=p(*CHEST(pl.HER));[cv2.ellipse(v,(int(X),int(Y)-6),(R,R),0,an+t*60,an+t*60+26,(255,120,190),2) for an in range(0,360,45)]
    elif t<c['jump']:
        a=c['think'];im=EBG.copy();v=im[20:20+VH,15:15+VW].copy();k=ss(t,a,a+.35);r=lp(6,56,k)*(1+.05*math.sin(t*23)+.04*math.sin(t*37));ember(v,135+3*math.sin(t*9),196+3*math.cos(t*7),r,t,.9);rn=np.random.default_rng(5)
        for i in range(60):
            u=(t*rn.uniform(.5,1.3)+rn.uniform())%1;an=rn.uniform(0,6.28);d=lp(40,210,u);X,Y=int(135+d*math.cos(an)),int(196+d*math.sin(an)-50*u*u);z=1+i%3
            if 0<=X<VW-z and 0<=Y<VH-z:v[Y:Y+z,X:X+z]=FIRE[max(1,int(7*(1-u)))]
        LB(v,t,a+.02,c['jump']-.04,'THINK OF MEASLES','AS A SPARK',None,AMB)
    elif t<c['boy']:v=jumprow(t);a=c['jump'];LB(v,t,a+.02,c['p2']+.42,'IT HAS TO JUMP','CHILD TO CHILD',None,AMB);LB(v,t,c['p2']+.46,c['boy']-.04,'OR IT','BURNS OUT',None,AMB)
    elif t<c['if_']:
        v=boyscene(t);g=c['genes'];n=c['no'];LB(v,t,c['boy']+.02,c['left']-.04,'A BOY','BRINGS IT IN',None,AMB);LB(v,t,c['left'],c['right']-.04,'IT JUMPS LEFT','',None,CB);LB(v,t,c['right'],c['behind']-.04,'IT JUMPS RIGHT','',None,CB);LB(v,t,c['behind'],c['now']-.04,'BEHIND HIM','',None,CB);LB(v,t,c['now'],c['goes']-.03,'NOWHERE','TO LAND',None,CB);LB(v,t,c['goes'],c['rows']-.04,'IT GOES OUT','',None,CB);LB(v,t,c['rows'],g-.04,'THREE ROWS','FROM HER',None,(230,170,40))
        if t>=g:b=card(v,t-g,'SHE JUST HAS','GOOD GENES',290);cross(v,t-n,*b);sx,sy=shake(t-n-.1,5)
    elif t<c['exp']:
        a=c['if_'];f=c['touch'];k=ss(t,a,f+.05);fr=max(0,t-f);X,Y=lp(-14,62,k),lp(400,206,k)-30*math.sin(math.pi*k);im=SOFT.copy();im=(im*.62).astype(np.uint8);n='b' if .55<t-a<.65 or 1.75<t-a<1.85 else 'h';s_,u=stick(im,FC[n],58,8+1.2*math.sin(t*2.2));h=FC[n]['hot'][u];m=FC[n]['m'][u];w=im[s_].astype(float);g=np.floor(h*k*1.05+BT[s_[0],s_[1]]*.6)/6;w=np.clip(w*(.80+.42*g[...,None])+g[...,None]*np.array([96,40,-6]),0,255);im[s_][m]=w[m]
        v,p=view(im,*keys(t,[(a,(150,268,1.10)),(f+.05,(146,262,1.14)),(c['exp'],(144,258,1.20))]));x,y=p(X,Y);tr=[(x-6*j*(1-k*.55),y+6*j*(1-k*.6)) for j in range(9,0,-1)];ember(v,x,y,lp(9,21,k)*(1+.04*math.sin(t*31)),t*(1 if t<f else .35)+0,.75,tr)
        if t>f:q=t-f;[cv2.circle(v,(int(x),int(y)),int(34+j*9+4*math.sin(t*6)),(255,206,110) if j==0 else (190,90,40),1) for j in(0,1)];sx,sy=shake(q,5)
        LB(v,t,a+.02,c['could']-.04,'IF THAT SPARK','HAD TOUCHED HER',None,AMB);LB(v,t,c['could'],c['exp']-.04,'SHE COULD HAVE','CAUGHT IT',None,RED)
    elif t<c['take']:
        a=c['exp'];im=DB.copy();u=(t-a);b='c' if u%2.1>1.98 else 'b' if .7<u%1.6<1.1 else 'a';calendar(im,t);stick(im,DC['g'+b]);stick(im,DC['w'+b]);v,p=view(im,*keys(t,[(a,(140,250,1.10)),(c['doc'],(134,226,1.24)),(c['take'],(134,222,1.32))]));LB(v,t,a+.02,c['doc']-.04,'EXPOSED CHILD','LIKE HER?',None,(210,60,140));LB(v,t,c['doc'],c['take']-.04,'SEE A DOCTOR','THAT SAME DAY',None,GRN)
    elif t<c['fast']:
        v=runscene(t);a=c['take'];LB(v,t,a+.02,c['runs']-.04,'TAKE AWAY SOME','IMMUNE CHILDREN',None,CB);LB(v,t,c['runs'],c['fast']-.04,'IT RUNS','STRAIGHT THROUGH',None,RED)
    elif t<c['with_']:
        v=wall(t);c_=c['dont'];LB(v,t,c['fast']+.03,c['tight']-.03,'FASTER SPREAD','',None,AMB);LB(v,t,c['tight'],c['polio']-.04,'NEEDS A','TIGHTER WALL',None,CB);LB(v,t,c['polio'],c['meas']-.04,'POLIO: ABOUT 80','IN EVERY 100',None,CB);LB(v,t,c['meas'],c_-.05,'MEASLES: 95','IN EVERY 100',None,AMB)
        if t>c_:b=card(v,t-c_,'BUILD IT BY','LETTING IT SPREAD',170);cross(v,t-c['fire'],*b);sx,sy=shake(t-c['fire']-.1,6)
    elif t<c['doesnt']:v=relight(t);LB(v,t,c['with_']+.02,c['doesnt']-.04,'YOU BUILD IT','WITH VACCINES',None,GRN)
    elif t<c['near']:
        a=c['doesnt'];q=(t-a-.12)/.5;st='t%d'%int(q*5) if 0<=q<1 else 'd';im=her2(t,st);v,p=view(im,*keys(t,[(a,(150,242,1.30)),(c['near'],(150,238,1.38))]));LB(v,t,a+.02,c['near']-.04,"SHE DOESN'T",'KNOW IT',None,(210,60,140))
    else:v=arms(t);LB(v,t,c['near']+.02,c['guard']-.04,'NEARLY EVERY ARM','IN THAT ROOM',None,CB);LB(v,t,c['guard'],c['guard']+.86,'WAS GUARDING HER','',None,(210,60,140))
    if sx or sy:v=np.roll(v,(int(sy),int(sx)),(0,1))
    return cuts(v,t,C,CUTS)
noise_h=noise(H,W,14,7)
def BLANK(y,r):
    h,w=VI['m'].shape;A=cv2.getRotationMatrix2D((w/2,h/2),r,1.);A[0,2]+=150-w/2;A[1,2]+=y-h/2;return cv2.warpAffine(VI['m'].astype(np.uint8),A,(W,H),flags=0)>0
def calendar(im,t):
    x,y,w,h=40,66,74,82;im[y+3:y+h+3,x+3:x+w+3]=(40,70,84);im[y-1:y+h+1,x-1:x+w+1]=(20,14,30);im[y:y+h,x:x+w]=(250,246,232);im[y:y+26,x:x+w]=(206,44,60);txt(im,(x+w//2,y+14),'TODAY',VT(32),(255,255,255),'mm');k=ss(t,C['same'],C['same']+.2);p=[(x+18,y+54),(x+32,y+68),(x+58,y+38)]
    for i in range(3):
        for j in range(5):im[y+34+i*15:y+44+i*15,x+6+j*13:x+16+j*13]=(226,220,206)
    if k>0:
        a=(int(lp(p[0][0],p[1][0],min(1,k*2))),int(lp(p[0][1],p[1][1],min(1,k*2))));cv2.line(im,p[0],a,(10,90,70),9);cv2.line(im,p[0],a,(30,180,130),6)
        if k>.5:b=(int(lp(p[1][0],p[2][0],k*2-1)),int(lp(p[1][1],p[2][1],k*2-1)));cv2.line(im,p[1],b,(10,90,70),9);cv2.line(im,p[1],b,(30,180,130),6)
if __name__=='__main__':main('firebreak',frame,DUR,sys.argv)
