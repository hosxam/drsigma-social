"""drawing for the second tumour: theatre, neck, body, adrenal, vessel, column, tests, doors, family"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/secondtumour']
from kit import *
import kit
from facepe import paint
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/secondtumour/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
TH,PR,NK,AD,BD,FC,TUB,HP=[pk(n) for n in('th','pr','neck','adr','body','fc','tube','hports')]
X,Y=X_,Y_;TL_=np.tile(B8+.5,(130,60));DZ=TL_[:H,:W];LG=np.array([.3,.59,.11]);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MAG=(255,96,206);GOL=(255,206,84);TEAL=(20,150,138);AMB=(236,164,36);BLUE=(60,130,230)
n2,n3,n7,n20=noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,20,5)
def cache(f,fn,new=False):
    p=HERE+'a/c_'+f+'.pkl'
    if new or not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
def pt(im,k,pal,v,d=.75):q=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d);im[k]=q[k]
def paste(im,a,m,x=0,y=0,al=1.,tint=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(TL_[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def resz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def glow(im,x,y,r,k,col=MAG,mix=.55):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;q=TL_[y0%8:y0%8+y1-y0,x0%8:x0%8+x1-x0]<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*(1-mix)+np.array(col)*mix)
def _spr(r,pal,line):
    n=int(r*2+7)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx(pal),line);return q,(q!=(1,2,3)).any(-1)
GB={r:_spr(r,'7a4a08 b87a10 eeb02c ffdc6a fff6c4 ffffff',(60,30,4)) for r in(2.,2.6,3.4,4.4,7.,15.)}
CR_={r:_spr(r,'0c4a50 1a7a7c 3cb0a8 8ce0d0 dcfff4',(4,34,40)) for r in(2.,2.6,3.4,5.,8.)}
def bead(im,x,y,r=3.4,S_=None):a,m=(S_ or GB)[r];paste(im,a,m,x-m.shape[0]//2,y-m.shape[0]//2)
rs=lambda a,f:cv2.resize(a,(max(3,int(round(a.shape[1]*f))),max(3,int(round(a.shape[0]*f)))),interpolation=0)
RBL=[[rs(a,f) for a in RB[0]] for f in(.5,.7,.95,1.3)]
DU_={r:_spr(r,'6a8a94 a0bec4 d4e8e6 f6fffa',(40,70,80)) for r in(2.,3.4,5.,7.)}
def dust(im,t,n=22,col=(220,255,236)):
    r=np.random.default_rng(7)
    for i in range(n):
        a,b,c_,d=r.random(4);x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def blue(v,k=.52):g=(v@LG)[...,None]/255.;return u8(v*(1-k)*np.array([.75,.85,1.15])+k*(g*np.array([90,170,255])+np.array([4,10,36])))
def cold(v):
    d=np.minimum(np.minimum(np.arange(VW),VW-1-np.arange(VW))[None],np.minimum(np.arange(VH),VH-1-np.arange(VH))[:,None]);k=TL_[:VH,:VW]<np.clip(1-d/46.,0,1)*.8;v[k]=u8(v[k]*.35+np.array([40,96,220])*.65);return u8(v*np.array([.93,.96,1.06]))
def lens(v,x,y,r,im,sc=1.,cx=150,cy=250,col=(230,255,246)):
    """round window onto another picture"""
    if r<4:return
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);v[d<r+5]=(6,20,26);v[d<r+3]=col;k=d<r;sx=np.clip((xx-x)/sc+cx,0,im.shape[1]-1).astype(int);sy=np.clip((yy-y)/sc+cy,0,im.shape[0]-1).astype(int);v[k]=im[sy,sx][k]
# ------------------------------------------------ gene thread: two tiny strands twisting along any path
def thread(im,P,t,k0=0.,k1=1.,al=1.,w=4.,pitch=20.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(2,int(L[-1]/1.5));s=np.linspace(0,L[-1],n);x=np.interp(s,L,P[:,0]);y=np.interp(s,L,P[:,1]);i0,i1=int(n*k0),int(n*k1)
    if i1-i0<2:return
    dx,dy=np.gradient(x),np.gradient(y);q=np.hypot(dx,dy)+1e-6;nx,ny=-dy/q,dx/q;a=s*2*np.pi/pitch-t*5;o=np.sin(a)*w;A=np.stack([x+nx*o,y+ny*o],1)[i0:i1].round().astype(np.int32);B_=np.stack([x-nx*o,y-ny*o],1)[i0:i1].round().astype(np.int32)
    for q_ in(A,B_):cv2.polylines(im,[q_],False,(50,4,48),4)
    for i in range(0,len(A),4):cv2.line(im,tuple(map(int,A[i])),tuple(map(int,B_[i])),(190,60,160),1)
    cv2.polylines(im,[A],False,MAG,2);cv2.polylines(im,[B_],False,(255,190,240),1)
    for j in range(3):
        i=int(((t*.55+j/3)%1)*len(A)) if len(A)>30 else 0;glow(im,*A[min(i,len(A)-1)],11,.9*al,(255,220,250))
# ------------------------------------------------ theatre
def _th():
    o={}
    for k in('off','on'):
        o[k]=[]
        for s in TH['sur']:a=TH['wide'][k].copy();q=s['m']&(s['z']>TH['wide']['z']);a[q]=s[k][q];o[k].append(a)
    b=TH['wide']['on'].copy();b=cv2.GaussianBlur(b,(0,0),7);b=cv2.resize(b[40:320,20:182],(W,H),interpolation=1);n=noise(H,W,9,4)[...,None];s=13.;o['blur']=u8(np.floor(b*(.72+.03*n)/s+DZ[...,None])*s);return o
TC_=cache('th',_th);SCR=TH['wide']['scr'];_sy,_sx=np.nonzero(SCR);SB=(_sx.min(),_sx.max(),_sy.min(),_sy.max())
def _cones():
    o=np.zeros((H,W));
    for (lx,ly),r,(tx,ty),s in((TH['pt']['wide']['lamp'],50,(120,300),96),(TH['pt']['wide']['lamp2'],34,(190,300),70)):
        u=np.clip((Y-ly)/(ty-ly),0,1.0);c=lx+(tx-lx)*u;w=r+(s-r)*u;o=np.maximum(o,(np.abs(X-c)<w)*(Y>ly+10)*(Y<318)*(1-.75*u)*np.clip(1.15-np.abs(X-c)/w,0,.5)*1.2)
    return o
CONE=_cones()
def theatre(t,on=1.,s=None,beat=1.1,bad=0.,asleep=False):
    s=(0 if (t*.8)%1<.5 else 1) if s is None else s
    im=TC_['on' if on>.5 else 'off'][s].copy()
    if on>.5:k=DZ<CONE*.42;im[k]=u8(im[k]*.62+np.array([226,240,196])*.40)
    x0,x1,y0,y1=SB;im[SCR]=(8,26,34);col=(255,74,88) if bad>.5 else (80,240,190);p=[]
    for x in range(max(0,x0),x1+1):
        q=((x/30.+t*beat)%1);y=(y0+y1)/2+8-(26 if bad>.5 else 15)*(math.exp(-((q-.2)/.09)**2)+.35*math.exp(-((q-.45)/.09)**2));p.append((x,int(y)))
    cv2.polylines(im,[np.array(p,np.int32)],False,tuple(int(c*.4) for c in col),3);cv2.polylines(im,[np.array(p,np.int32)],False,col,1)
    if bad>.5 and int(t*8)%2:cv2.rectangle(im,(max(0,x0),y0),(x1,y1),(255,60,70),2)
    dust(im,t);return im
HK=PR['hand']
def hook(t,on,h,rat=0.):
    """h 0 away .. 1 flat on the tray"""
    im=theatre(t,on,2 if h>.5 else 0);T=PR['tray'];ty=270;rx=int(round(2*rat*math.sin(t*90)));ry=int(round(2*rat*math.cos(t*73)))
    sh=np.roll(np.zeros(1),0);paste(im,np.zeros_like(T['on'])+8,T['m'],-15,ty+14,.6);paste(im,T['on' if on>.5 else 'off'],T['m'],-15+rx,ty+ry)
    if h>0:
        x=lp(330,-6,h);y=ty-40-46*(1-h);a,m=HK['im'],HK['m']
        if h>.4:paste(im,np.zeros_like(a)+6,m,x+3+16*(1-h),y+7+40*(1-h),.55)
        paste(im,a,m,x,y)
    return im
_mdl=lambda q,o,g,w=0.:(lambda a:(a.__setitem__(q['mk'],q['im'][q['mk']]),a)[1])(paint(q['im'],q['P'],q['face']&~q['mk'],o,w,g,0,0,0,0,0))
SUR=cache('sur',lambda:{(k,i):_mdl(FC[k],o,g,.15) for k in('sur','sur2') for i,(o,g) in enumerate(((1.,(0,0)),(.05,(0,0)),(.95,(-.25,-.25)),(.95,(.28,-.05))))})
def surg(t,k='sur',g=0,bg=None):
    im=(TC_['blur'] if bg is None else bg).copy();i=1 if (t%2.3)<.10 else g;y=int(round(1.4*math.sin(t*2.2)));paste(im,SUR[(k,i)],FC[k]['m'],0,34+y);dust(im,t);return im
# ------------------------------------------------ inside backdrops
BGN=cache('bgn',lambda:bgd('031216 06222a 0c3840 145058 206a6e',3,(150,240,150)));BGA=cache('bga',lambda:bgd('0a0a20 14143a 20225a 30367c 464ea0',6,(170,190,150)));BGP=cache('bgp',lambda:bgd('14061c 260c32 3c1650 542470 70368e',9,(150,230,150)))
def neck(t,g=1.,gl=0.):
    im=BGN.copy();i=int(round(cl(g)*(len(NK['f'])-1)));d=NK['f'][i];im[d['m']]=d['im'][d['m']];x,y=NK['pt']['nod']
    if gl>0:glow(im,x,y,46,gl*(.5+.25*math.sin(t*6)))
    for i in range(16):                                     # blood ticking up the carotids, down the veins
        r=np.random.default_rng(i);s=1 if i%2 else -1;xx=(70 if s>0 else 246)+r.uniform(-4,4);yy=(r.random()*520-t*95)%520;M.spr(im,RBL[0][int(i+t*4)%8],xx,yy) if 0 else None
    dust(im,t);return im
# follicles and C cells
def _fol():
    r=np.random.default_rng(11);P=[]
    for _ in range(9000):
        x,y=r.uniform(-20,320),r.uniform(-20,540);R=r.uniform(26,43)
        if math.hypot(x-152,y-232)<R+27 or any(math.hypot(x-a,y-b)<R+c+9 for a,b,c in P):continue
        P.append((x,y,R))
    im=cells(H,W,13,12,hx('2a0a24 481438 6a2250 8e3868 b05a84'),(24,4,22),5,nuc=(2.4,2.,((40,12,50),(80,30,90),(140,80,150)),.6))[0].astype(np.uint8);im=u8(im*(.72+.08*n20[...,None]))
    for x,y,R in P:
        a=np.arctan2(Y-y,X-x);d=np.hypot(X-x,Y-y)+1.6*np.sin(a*3+x)+1.1*np.sin(a*5+y);k=d<R;im[d<R+1.8]=(24,4,22);c=max(9,int(R*2*np.pi/11));q=(a/(2*np.pi)*c)%1;pt(im,k,'4a1440 7a2a5e a84a78 d0789a f0aebc fcdcd8',.60-.26*((X-x)*.5+(Y-y)*.7)/R+.05*n2);im[k&(np.abs(q)<.05)]=(66,14,54)
        nu=k&(((q-.5)*2*np.pi/c*d/3.2)**2+((d-R+5.5)/2.9)**2<1);im[nu]=(64,22,96);im[nu&(d<R-6)]=(140,90,170);z=d<R-11;pt(im,z,'5a1a10 8e3416 c05a22 e68a3e fab868 ffe2a4',.58-.30*((X-x)*.5+(Y-y)*.75)/R+.06*n7+.05*np.sin(d*.8));im[np.abs(d-R+11)<1]=(74,16,44);k=((X-x+R*.28)/6)**2+((Y-y+R*.34)/3)**2<1;im[k]=(255,246,214)
    return im,P
FOL,FP=cache('fol',_fol)
def _ccell():
    o={}
    for n,p in(('c','6a2a06 a84e0c e07c1c ffb044 ffdc8c fff6d6'),('t','4a0a44 86207a c03ea4 e870c0 ffb0dc ffe6f4')):
        for r in(5.,6.5,8.5):
            q=np.zeros((25,25,3),np.uint8);q[:]=(1,2,3);M.blob(q,12,12,r,r*.88,hx(p),(40,8,20),3);cv2.circle(q,(12,12),max(2,int(r*.38)),(70,18,60) if n=='t' else (96,34,16),-1);q[11,11]=(255,220,200);o[(n,r)]=(q,(q!=(1,2,3)).any(-1))
    return o
CC=_ccell()
def _cpos():
    r=np.random.default_rng(6);S_=[];T=[]
    for _ in range(5000):
        x,y=r.uniform(6,294),r.uniform(6,514);g=min(math.hypot(x-a,y-b)-R for a,b,R in FP)
        if 6<g and all(math.hypot(x-a,y-b)>17 for a,b in S_) and len(S_)<34:S_.append((x,y))
    for i in range(130):a=i*2.39996;d=7.4*math.sqrt(i+.3);T.append((152+math.cos(a)*d,232+math.sin(a)*d*.96,(5.,6.5,8.5)[int(r.integers(3))]))
    return S_,T
CS,CT=_cpos()
def tissue(t,g):
    """g 0..1 cluster of C cells grows"""
    im=FOL.copy()
    for i,(x,y) in enumerate(CS):q,m=CC[('c',6.5)];paste(im,q,m,x-12+.7*math.sin(t*3+i),y-12+.7*math.cos(t*2.6+i))
    n=int(1+g*(len(CT)-1));glow(im,152,232,30+80*math.sqrt(g),.9*g)
    if n>2:R=7.4*math.sqrt(n)+7;cv2.ellipse(im,(152,232),(int(R),int(R*.96)),0,0,360,(40,4,38),-1)
    for i in range(n-1,-1,-1):
        x,y,r=CT[i];q,m=CC[('t' if (i*37%100)/100<g*1.25 else 'c',r)];w=1.+.5*math.sin(t*5+i);paste(im,q,m,x-12+w*math.cos(i),y-12+w*math.sin(i))
    return im
# four women, one in four
BUST=cache('bust',lambda:{k:[paint(FC[k]['im'],FC[k]['P'],FC[k]['face'],o,w,(0,0),1,0,s) for o,w,s in((.95,.0,.15),(.05,0,.15),(1.,.55,0.))] for k in('her','mum','sis','aunt','girl')})
def bust(im,k,x,y,t,sc=1.,st=0,al=1.,tint=None,fr=(230,220,200),bg='1c0e34 2c1a4e 402a6c 5a4090'):
    w,h=int(130*sc),int(150*sc);x,y=int(x),int(y);q=1 if ((t+len(k)*.7+x*.01)%2.6)<.09 else st;a=BUST[k][q];m=FC[k]['m'];gy=np.linspace(.85,.2,150)[:,None]*np.ones((150,130));z=ramp(np.clip(gy,0,.99),hx(bg),.9);z[m]=a[m]
    if tint is not None:z=u8(z*(1-tint[1])+np.array(tint[0])*tint[1])
    if sc!=1:z=cv2.resize(z,(w,h),interpolation=0)
    o=np.ones((h+8,w+8),bool);fr_=np.zeros((h+8,w+8,3),np.uint8);fr_[:]=(18,8,24);fr_[1:-1,1:-1]=fr;fr_[3:-3,3:-3]=(18,8,24);fr_[4:-4,4:-4]=z;paste(im,np.zeros_like(fr_)+6,o,x-1,y+1,.6);paste(im,fr_,o,x-4,y-4,al)
def male(im,k,x,y,t,sc=1.,tint=None,fr=(230,220,200)):
    d=HP[k];return d
# ------------------------------------------------ the helix
def _helix(ph,sp=.0):
    im=np.zeros((560,260,3),np.uint8);m=np.zeros((560,260),bool);cx=130;A_=78;pi=2*np.pi;it=[]
    Z=[];
    for i in range(0,29):
        y=i*20;a=y/178*pi+ph;x=math.sin(a)*A_;z=math.cos(a);Z.append((abs(z)*0-.2,'r',i,y,x,z))
    for i in range(0,141):
        y=i*4;a=y/178*pi+ph
        for s in(0,1):Z.append((math.cos(a+s*np.pi),'b',i,y,math.sin(a+s*np.pi)*A_,s))
    Z.sort(key=lambda q:q[0]);PA=[hx('0e3a3e 1a5e60 2c8a86 52b8ac 9ce0cc e4fff2'),hx('2a1a52 46307e 6a4eac 9676d2 c4aaee f0e4ff')];BC=[((236,170,60),(120,196,240)),((120,220,150),(240,110,110)),((120,196,240),(236,170,60)),((240,110,110),(120,220,150))];RP=[]
    for q in Z:
        if q[1]=='r':
            _,_,i,y,x,z=q;c1,c2=BC[(i*7)%4];f=.62+.2*abs(z);e=13
            for (xa,xb),c in(((-x,0),c1),((0,x),c2)):
                p,q_=(int(cx+xa),y),(int(cx+xb),y);cv2.line(im,p,q_,(18,8,24),8);cv2.line(im,p,q_,tuple(int(v*f) for v in c),5);cv2.line(im,(p[0],y-1),(q_[0],y-1),tuple(int(min(255,v*f*1.3)) for v in c),1)
            RP.append((i,y,x))
        else:
            zz,_,i,y,x,s=q;r=8.5+2.*zz;im_=im;M.blob(im_,cx+x,y,r,r,(PA[s]*(.62+.38*(zz+1)/2)).astype(np.uint8),(10,8,22),0)
    return im,(im>0).any(-1),RP
HX=cache('hx',lambda:[_helix(i/16*np.pi*2) for i in range(16)])
def helix(t,on=1.,scan=None,bg=None):
    im=(BGP if bg is None else bg).copy();i=int(t*7)%16;a,m,RP=HX[i];a=a.copy();y,x=[(q[1],q[2]) for q in RP if q[0]==13][0];
    f=np.zeros((560,260,3),np.uint8);f[:]=a
    if on>0:
        X0,X1=int(130-abs(x)),int(130+abs(x));cv2.line(f,(X0,y),(X1,y),(60,0,50),12);cv2.line(f,(X0,y),(X1,y),MAG,8);cv2.line(f,(X0,y-2),(X1,y-2),(255,214,246),2);m=m.copy();m[y-6:y+7,X0:X1]=True
    R=cv2.getRotationMatrix2D((130,260),24,1.12);R[0,2]+=20;R[1,2]+=-10;F=cv2.warpAffine(f,R,(W,H),flags=0);K=cv2.warpAffine(m.astype(np.uint8),R,(W,H),flags=0)>0
    sh=np.roll(np.roll(K,9,0),7,1)&~K;im[sh]=u8(im[sh]*.5);im[K]=F[K];gx,gy=R@np.array([130,y,1])
    if on>0:glow(im,gx,gy,92,on*(.62+.2*math.sin(t*8)))
    if scan is not None:
        yy=int(scan*H);k=np.abs(Y-yy)<2;im[k]=(220,255,246);k=(Y<yy)&(Y>yy-46)&(DZ<(Y-yy+46)/46*.45);im[k]=u8(im[k]*.5+np.array([60,220,190])*.5)
    dust(im,t,18,(255,200,250));return im,(gx,gy)
# ------------------------------------------------ the long body
BH=860
def _body():
    v,m,e=BD['v'],BD['m'],BD['e'];bg=np.concatenate([BGN[:430],BGN[::-1][90:]],0)[:BH];o=bg.copy();g=gf(v,.6);o[m]=ramp(np.clip(g*.92,0,.99),hx('03141a 062630 0a3a46 125260 1e6e7a 349096 62b8b4 a4e0d2'),.9)[m];ed=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);o[ed|(e&m)]=(120,232,214)
    L=BD['lung'];k=L['m']&(TL_[:BH,:W]<.62);q=ramp(np.clip((L['im']@LG)/255*.62,0,.99),hx('062630 0c3e4c 185a68 2c7c86 58a4a6 98d0c8'),.8);o[k]=q[k];r=L['m']&(cv2.erode(L['m'].astype(np.uint8),np.ones((3,3)))==0);o[r]=(90,190,186)
    for n in('kid','neck'):k=BD[n]['m'];o[k]=BD[n]['im'][k]
    fe=np.zeros(m.shape);return o
BB=cache('body',_body);PT=BD['pt']
_tp,_ap=PT['thy'],PT['tum'];GP=np.array(list(map(tuple,bez([_tp,(_tp[0]+50,_tp[1]+30),(_tp[0]+34,_tp[1]+110),(_tp[0]+14,_tp[1]+150)],26)))+[tuple(q) for q in np.array(bez([(_tp[0]+14,_tp[1]+150),(_tp[0]-2,_tp[1]+186),(_ap[0]-40,_ap[1]-26),_ap],26))[1:]])
def body(t,y0,g1=1.,g2=0.,th=0.,gl=0.):
    """520-high window of the figure starting at row y0; g2 = second tumour size; th = how far the gene thread has run"""
    im=BB.copy()
    if g1>0:k=BD['nod']['m'];im[k]=BD['nod']['im'][k]
    if g2>0:
        d=BD['tum']
        if g2>=1:im[d['m']]=d['im'][d['m']]
        else:
            r=int(26);x,y=int(_ap[0]),int(_ap[1]);a=d['im'][y-r:y+r,x-r:x+r];m=d['m'][y-r:y+r,x-r:x+r];a,m=resz(a,m,g2);paste(im,a,m,x-m.shape[1]/2,y-m.shape[0]/2+(1-g2)*12)
    if th>0:thread(im,GP,t,0,th)
    glow(im,*_tp,34,(gl or .5)*(.6+.3*math.sin(t*6)));
    if g2>0:glow(im,*_ap,46,(gl or .6)*g2*(.6+.3*math.sin(t*6+1)))
    y0=int(cl(y0,0,BH-H));w=im[y0:y0+H];dust(w,t);return w
def whole(t,g2=1.):
    """the whole figure in one picture, both glands lit"""
    a=np.zeros((BH,W,3),np.uint8);a[:]=body_full(t,g2);z=cv2.resize(a,(int(W*.62),int(BH*.62)),interpolation=0);im=BGN.copy();h,w=z.shape[:2];return z
def body_full(t,g2=1.):
    im=BB.copy()
    for n in('nod','tum'):k=BD[n]['m'];im[k]=BD[n]['im'][k]
    thread(im,GP,t,0,1);[glow(im,*p,44,.85*(.6+.35*math.sin(t*6+i))) for i,p in enumerate((_tp,_ap))];return im
# ------------------------------------------------ the kidney and its cap
def _drop(base,q):return base
def kidney(t,g=1.,out=0.,calm=0.,loose=0.,bg=None,lift=(0,0),leak=0.,shut=0.):
    """g tumour size, out = lifted away, leak = beads pour down its vein, shut = quiet ring around it"""
    im=(BGA if bg is None else bg).copy();b=AD['base'];im[b['m']]=b['im'][b['m']];x,y=AD['pt']['t']
    if g>0:
        n=len(AD['t']);i=int(np.clip(round(g*n)-1,0,n-1));d=AD['t'][i];
        if calm<.9 and out<=0:glow(im,x,y,74,(1-calm)*g*(.62+.25*math.sin(t*6)))
        dx,dy=lift;a=d['im']
        if out>0:paste(im,np.zeros_like(a)+10,d['m'],dx+6,dy+14,.45*(1-out*.6))
        paste(im,a,d['m'],dx,dy,1.,((150,150,190),.34*calm) if calm>0 else None)
        r=np.random.default_rng(3)
        for j in range(26):                                 # beads shimmer inside the lump
            q=r.uniform(0,6.28);R=math.sqrt(r.random())*36*g;s=(1-calm)*1.8;bead(im,x+dx+math.cos(q)*R+s*math.sin(t*9+j),y+dy+math.sin(q)*R*.95+s*math.cos(t*8+j),(2.,2.6)[j%2]) if j/26<(1-.55*loose) else None
        if shut>0:
            R=54;n_=int(60*shut)
            for j in range(n_):q=-1.57+j*2*np.pi/60;x_,y_=x+dx+math.cos(q)*R,y+dy+math.sin(q)*R*.95;cv2.line(im,(int(x_),int(y_)),(int(x_+math.cos(q)*5),int(y_+math.sin(q)*5)),(4,40,44),5);cv2.line(im,(int(x_),int(y_)),(int(x_+math.cos(q)*5),int(y_+math.sin(q)*5)),(110,240,206),3)
    if leak>0:
        V=np.array(AD['pt']['vein']);L=np.r_[0,np.cumsum(np.hypot(*np.diff(V,axis=0).T))];r=np.random.default_rng(5)
        for j in range(int(150*leak)):
            s=(r.random()+t*r.uniform(.8,1.2))%1;q=s*(L[-1]+40)-40;o=r.uniform(-5,5)
            if q<0:k=1+q/40;bead(im,lp(x+r.uniform(-24,24),V[0][0],k),lp(y+r.uniform(-24,24),V[0][1],k),2.6)
            else:bead(im,np.interp(q,L,V[:,0])+o*.6,np.interp(q,L,V[:,1])+o,(2.6,3.4)[j%2])
    dust(im,t,18,(255,230,170));return im
# ------------------------------------------------ inside the gland: cells full of adrenaline beside a vein
VY0,VY1=214,326
def _med():
    im=np.zeros((H,W,3),np.uint8);c,=[cells(H,W,54,48,hx('2c0c2e 521a4a 7e3064 aa4e7c d07a96 f0b0b6'),(26,4,28),21,nuc=(10.,8.5,((44,16,70),(84,40,120),(160,110,190)),.8))[0].astype(np.uint8)];im[:]=u8(c*(.86+.10*n20[...,None]));w=3*np.sin(X/31.)+2*np.sin(X/13.+1);a,b=VY0+w,VY1+w
    k=(Y>a-14)&(Y<b+14);im[(Y>a-16)&(Y<b+16)]=(24,4,24);q=(X/30.+(Y>270)*.4)%1;d=np.where(Y<270,a-Y,Y-b);pt(im,k,'3a1a5a 5a3a8a 8464b8 b296dc e0ccf6',.62+.2*np.cos((q-.5)*6.28)-.02*d+.04*n2);nu=k&(np.abs(q-.5)<.2)&(np.abs(d-7)<3);im[nu]=(60,24,96);im[k&(q<.05)]=(40,14,60)
    l=(Y>a)&(Y<b);pt(im,l,'10061e 1e0a34 34124e 501e66 6c2e7a',.62-.35*np.abs((Y-(a+b)/2)/56)**1.6+.05*n3+.05*np.sin(X/9+n7));im[(np.abs(Y-a)<1)|(np.abs(Y-b)<1)]=(236,206,250);return im
MED=cache('med',_med)
def _mb():
    r=np.random.default_rng(8);o=[]
    while len(o)<250:
        x,y=r.uniform(4,296),r.uniform(4,516)
        if VY0-22<y<VY1+22:continue
        o.append((x,y,r.random(),r.uniform(.7,1.3),(2.6,3.4,4.4)[int(r.integers(3))]))
    return o
MB=_mb()
DKR=[u8(np.concatenate([a[...,:3]*np.array([.62,.5,.95]),a[...,3:]],-1)) if a.shape[-1]>3 else u8(a*np.array([.62,.5,.95])) for a in RBL[2]]
def medulla(t,q,sp=1.):
    """q seconds since it let go (negative: a trickle only)"""
    im=MED.copy();r=np.random.default_rng(2)
    for i in range(15):x=(r.random()*340+t*70*(1+.6*(q>0)))%340-20;M.spr(im,RBL[2][int(i+t*4)%8],x,VY0+16+r.random()*80+2*math.sin(t*3+i))
    for i,(x,y,p,s,R) in enumerate(MB):
        t0=(p*1.1) if q>=0 else None;ty=VY0+16+((i*37)%80)
        if q>=0 and q>t0:
            u=(q-t0)/.34
            if u<1:k=u*u*(3-2*u);bead(im,x+5*math.sin(u*6),lp(y,ty,k),R)
            else:xx=x+(u-1)*.34*230*s;bead(im,xx,ty+2*math.sin(t*4+i),R) if xx<306 else None
        elif q<0 and i%9==0:
            u=((t*.55+p)%1)*2.4
            if u<1:bead(im,x,lp(y,ty,u*u*(3-2*u)),R)
            else:xx=x+(u-1)*150;bead(im,xx,ty+2*math.sin(t*4+i),R) if xx<306 else None
        else:bead(im,x+.9*math.sin(t*5+i),y+.9*math.cos(t*4+i),R)
    return im
# ------------------------------------------------ an artery seen end-on, squeezing
def _ring(k):
    im=u8(cells(H,W,30,28,hx('0a1430 122450 1e3a74 305698 5a86c0'),(6,8,26),14,nuc=(4,3.4,((20,24,64),(40,50,110),(90,110,170)),.6))[0]*(.80+.08*n20[...,None]));x,y=X-150,Y-222;a=np.arctan2(y,x);wb=2*np.sin(a*3+1)+1.4*np.sin(a*5);D=np.hypot(x,y)+wb;Ro=139-6*k;Ri=88-62*k;fr=1+.0*k
    im[D<Ro+12]=(16,4,20);z=D<Ro+10;pt(im,z,'3c2040 6e4468 a4749a d8acc4 f8dce4',.55+.25*np.sin(D*.9+2*np.sin(a*7))+.06*n2);z=D<Ro;im[D<Ro+1.5]=(40,4,20);q=(D-Ri)/(Ro-Ri);nr=5;w=np.sin(q*nr*2*np.pi);row=np.floor(q*nr);u=(a/(2*np.pi)*(17+row*2)+row*.37)%1
    pt(im,z,'2a0514 5a0a26 90183a c4364a ea6456 ff9a78 ffcca4',.50+.20*np.cos((q*nr%1-.5)*np.pi)-.14*(x*.5+y*.75)/139+.05*n2+.05*k);im[z&(np.abs(q*nr%1)<.08)]=(64,6,28);im[z&(np.abs(u-.5)>.482)]=(74,8,32);nu=z&(((u-.5)/.12)**2+((q*nr%1-.5)/.26)**2<1);im[nu]=(74,22,86);im[nu&(q*nr%1<.45)]=(150,80,160)
    fold=(2+7*k)*np.abs(np.sin(a*(9)));L=D+fold;z=L<Ri+9;im[L<Ri+11]=(255,206,150);pt(im,z,'7a2048 b04468 dc7a8c f8b4b4 ffe4dc',.62+.2*np.cos(a*18)-.10*(x*.5+y*.7)/60);z=L<Ri;im[L<Ri+1.5]=(255,236,220);dd=np.clip(L/max(Ri,1),0,1);pt(im,z,'12020c 2c0616 520c20 7e162a ac2a36 d24a46',.10+.72*dd**1.7+.05*n3+.05*np.sin(np.log(dd+.05)*9+a*2));return im,Ri
RG=cache('ring',lambda:[_ring(i/9) for i in range(10)])
def ring(t,k):
    im,Ri=RG[int(round(cl(k)*9))];im=im.copy();r=np.random.default_rng(4)
    for i in range(34):
        z=(r.random()+t*.75)%1;a=r.uniform(0,6.28)+z*.5;R=(z**1.9)*(Ri-6-4*k);
        if R<2:continue
        f=0 if z<.45 else 1 if z<.72 or k>.5 else 2
        if i%2:M.spr(im,RBL[f][int(i+t*5)%8],150+math.cos(a)*R,222+math.sin(a)*R)
        else:bead(im,150+math.cos(a)*R,222+math.sin(a)*R,(2.,2.6,3.4)[f])
    if k>.02:
        for i in range(8):                                 # squeezing arrows
            a=i*np.pi/4+.39;R=128-10*k-4*math.sin(t*16);c,s=math.cos(a),math.sin(a);p=np.array([(R-15,0),(R+2,-9),(R+2,9)],float);q=np.stack([150+p[:,0]*c-p[:,1]*s,222+p[:,0]*s+p[:,1]*c],1).astype(np.int32);cv2.polylines(im,[q],True,(40,6,10),4);cv2.fillPoly(im,[q],(255,230,140))
    return im
# ------------------------------------------------ the pressure column that goes through the roof
RY=330                                                     # ceiling row on the tall picture
def _tower():
    h=1040;yy,xx=np.mgrid[0:h,0:W].astype(float);nn=np.tile(n7,(3,1))[:h];n_=np.tile(n2,(3,1))[:h];im=np.zeros((h,W,3),np.uint8);T_=TL_[:h,:W] if h<=1040 else 0
    def P(k,pal,v):q=ramp(np.clip(v,0,.99),hx(pal),.8);im[k]=q[k]
    P(yy<RY,'02040e 060a20 0c1438 162458 243a7c',.18+.62*(yy/RY)+.05*nn);r=np.random.default_rng(3)
    for _ in range(70):x,y=int(r.integers(W)),int(r.integers(RY-60));im[y,x]=(200,226,255);im[max(0,y-1),x]=(120,150,210) if r.random()<.3 else im[max(0,y-1),x]
    d=np.hypot(xx-236,yy-70);P(d<24,'a8b8d8 d0dcee f0f6ff',.7-.3*((xx-236)+(yy-70))/34);im[(np.hypot(xx-229,yy-64)<4)|(np.hypot(xx-243,yy-78)<3)]=(168,184,214)
    x=0
    while x<W:w=int(r.integers(26,46));t_=int(RY-20-r.integers(16,86));P((xx>=x)&(xx<x+w-3)&(yy>t_)&(yy<RY),'060a1c 0a1028 101a3a',.5+.05*nn);[im.__setitem__((slice(y,y+4),slice(q,q+3)),(255,214,120)) for y in range(t_+7,RY-24,11) for q in range(x+5,x+w-8,9) if r.random()<.5];x+=w
    k=(yy>=RY-14)&(yy<RY);P(k,'2a3846 566878 8ca0ae c4d2d8',.7-.03*(yy-RY+14)+.1*(np.floor(xx/22)%2));im[(yy>=RY-15)&(yy<RY-13)]=(226,238,240);k=(yy>=RY)&(yy<RY+26);P(k,'101a26 1c2a38 2c3e4e 40566a',.5+.2*np.sin(xx*.45)*(np.abs(yy-RY-13)<8));k=(yy>=RY+26)&(yy<RY+44);P(k,'568090 84aeb8 b4d6d6 e2f4ee',.72+.04*nn-.35*((xx%50)<2)-.02*(yy-RY-26));im[(yy>=RY+43)&(yy<RY+45)]=(10,34,40)
    k=yy>=RY+45;v=.50-.22*np.clip((yy-RY-45)/600,0,1)+.05*nn+.03*n_-.20*(((yy-RY-45)%44<2)|((xx+22*(np.floor((yy-RY-45)/44)%2))%60<2));P(k,'06161c 0c2a32 164048 225c60 34787a 509692 7cb8b0',v);im[(yy>RY+45)&(yy<RY+52)]=u8(im[(yy>RY+45)&(yy<RY+52)]*.6);return im
TW=cache('tower',_tower);TWH=1040
_tr=np.random.default_rng(12);TILES=[(_tr.uniform(-34,34),_tr.uniform(-2.6,-.5),_tr.uniform(120,420),_tr.uniform(6,15),_tr.uniform(-9,9),int(_tr.integers(4))) for _ in range(34)]
def tower(t,top,q):
    """top = row of the column head, q = seconds since it broke the roof"""
    im=TW.copy();x0,x1=112,188
    if q>=0:
        k=(np.abs(np.mgrid[0:TWH,0:W][1]-150)<50+6*np.sin(np.arange(TWH)[:,None]*.9))&(np.arange(TWH)[:,None]>RY-16)&(np.arange(TWH)[:,None]<RY+46);im[k]=(6,10,24)
    b=TWH-10;top=int(top);yy=np.arange(TWH)[:,None];xx=np.arange(W)[None];d=np.abs(xx-150.);
    im[(d<44)&(yy>max(RY+60,0) if q<0 else yy>top-26)&(yy>top-26)]=(8,20,26)
    k=(d<40)&(yy>top-20);im[np.broadcast_to(k,(TWH,W))]=(150,196,204)
    k=np.broadcast_to((d<36)&(yy>top-16),(TWH,W));im[k]=(16,40,50)
    cap=np.where(yy<top+34,np.sqrt(np.clip(1-((top+34-yy)/34.)**2,0,1))*35,35);k=np.broadcast_to((d<cap)&(yy>=top),(TWH,W));v=.62-.42*((xx-150)/36.)-.25*(np.abs(xx-150)/36.)**3+.06*np.sin(yy/7.+t*20)+.0*yy;v=np.broadcast_to(v,(TWH,W))
    r=ramp(np.clip(v,0,.99),hx('4a0414 7e0a1e b81628 e83038 ff6450 ffa478 ffe0b8'),.8);im[k]=r[k]
    for i in range(24):                                    # cells racing up
        a=(i*61%100)/100;y=TWH-((a*TWH+t*(520+(i%5)*60))%TWH)
        if y>top+36:M.spr(im,RBL[2][int(i+t*6)%8],150+((i*37)%50-25),y)
    for j in range(0,TWH,24):
        if j>top+4 and j<TWH-20:im[j:j+2,112:112+(16 if (j//24)%4 else 26)]=(236,250,246)
    if q>=0:
        for i,(dx,vy,sp,s,rot_,c) in enumerate(TILES):
            x=150+dx+dx*q*5.2;y=RY+10+vy*q*230+420*q*q;a=rot_*q;p=np.array([(-s,-s*.6),(s,-s*.5),(s*.8,s*.6),(-s*.7,s*.5)]);R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]);p=(p@R.T+[x,y]).astype(np.int32);cv2.fillPoly(im,[p],((226,244,238),(140,176,186),(96,120,140),(200,220,224))[c]);cv2.polylines(im,[p],True,(10,20,30),2)
        for i in range(26):
            a=(i*47%100)/100*6.28;R=q*240*(.4+(i%5)/6);x,y=int(150+math.cos(a)*(40+R)),int(RY+10+math.sin(a)*(16+R*.5));f=1-q/.7
            if f>0:bead(im,x,y,(2.,3.4,5.,7.)[int(cl(f*((i%3)+1)/3)*3.99)],DU_)
    return im
# ------------------------------------------------ score
def hud(v,t,t0,L):
    """blood pressure bar, no numbers"""
    u=ss(t,t0,t0+.16);w,h=158,38;x=VW-w-12;y=int(lp(-46,24,u))
    if y<4:return
    col=(80,226,180) if L<.45 else (255,190,70) if L<.68 else (255,74,88);bad=L>=.68 and int(t*7)%2
    v[y+3:y+h+3,x+3:x+w+3]=(4,6,12);v[y-2:y+h+2,x-2:x+w+2]=col if bad else (18,36,48);v[y:y+h,x:x+w]=(8,20,34);v[y:y+2,x:x+w]=col;txt(v,(x+8,y+6),'BLOOD PRESSURE',SK,(190,226,240));n=16
    for i in range(n):a=x+8+i*9;on=i<L*n+.3;v[y+20:y+32,a:a+7]=col if on else (28,46,62)
    if L>1:
        for i in range(3):a=x+w-4+i*0;v[y+18:y+34,x+w-6:x+w]=(255,240,220) if int(t*12)%2 else col
# ------------------------------------------------ the tests
TBI=TUB['im'].copy();_p=TUB['im']
def _tubes():
    a=TUB['im'].astype(float);m=TUB['m'];r=(a[...,0]>a[...,1]*1.45)&(a[...,0]>60);yy=np.arange(420)[:,None]*np.ones((1,130));cap=r&(yy<112);o=a.copy();g=(a@LG)/255.;o[cap]=ramp(np.clip(g*1.35,0,.99),hx('1e0a3c 3c1a6c 6234a0 8e5ecc bc96ea ecdcff'),.7)[cap];yy_=np.arange(420)[:,None]*np.ones((1,130));e=cv2.erode(m.astype(np.uint8),np.ones((9,9)))>0;b=e&(yy_>170);o[b]=ramp(np.clip(g*.78,0,.99),hx('2a0410 5a0a1c 8e1424 bc2430 dc4a48 f68a78 ffd8c8'),.7)[b];k=b&(yy_<174);o[k]=(255,150,130);return u8(o)
TBI=_tubes();CUP=PR['cup']
def bench():
    im=TC_['blur'].copy();k=Y>318+0*X;pt(im,k,'2a3846 4a5e6e 7a909c a8bcc4 d2e0e4 f2f8f8',.62-.0022*(Y-318)+.04*n7+.03*n2);im[(Y>316)&(Y<320)]=(240,250,250);return im
BEN=bench()
def nametag(im,x,y,w,s,q):
    """white strip with the test's name"""
    if q<=0:return
    w_=int(w*ss(q,0,.14));x0=int(x-w_/2);im[y-15+2:y+15+2,x0+2:x0+w_+2]=(8,14,22);im[y-16:y+16,x0-1:x0+w_+1]=(18,22,34);im[y-15:y+15,x0:x0+w_]=(250,250,240);im[y-15:y-11,x0:x0+w_]=(128,84,190)
def tests(t,q1,q2,crumbs=0.,fall=None):
    im=BEN.copy()
    a,m=resz(TBI,TUB['m'],.76);y=lp(-380,24,ss(q1,0,.20));b=5*abs(math.sin((q1-.2)*15))*math.exp(-(q1-.2)*6) if q1>.2 else 0
    if q1>0:paste(im,np.zeros_like(a)+10,m,36+8,y-b+6,.4);paste(im,a,m,36,y-b)
    if q2>0:
        c,k=CUP['im'],CUP['m'];y=lp(-280,156,ss(q2,0,.20));b=6*abs(math.sin((q2-.2)*15))*math.exp(-(q2-.2)*6) if q2>.2 else 0;c,k=resz(c,k,.76);paste(im,np.zeros_like(c)+10,k,116+8,y-b+6,.4);paste(im,c,k,116,y-b)
    r=np.random.default_rng(4)
    for i in range(int(26*crumbs)):
        x,y=(66+r.random()*38,180+r.random()*110) if i%2 else (146+r.random()*98,218+r.random()*8);pair(im,x+math.sin(t*2+i),y+1.5*math.cos(t*2+i),i)
    dust(im,t);return im
def pair(im,x,y,i=0,r=2.6):a=i*1.3;bead(im,x-math.cos(a)*r,y-math.sin(a)*r,r,CR_);bead(im,x+math.cos(a)*r,y+math.sin(a)*r,2. if r<4 else 5.,CR_)
def _lum():
    im=u8(cells(H,W,40,34,hx('14202c 1e3444 2e4e60 46707e 78a4aa'),(8,14,24),31,nuc=(5,4,((20,30,54),(40,58,90),(90,120,150)),.6))[0]*(.85+.1*n20[...,None]));w=4*np.sin(X/43.);a,b=92+w,344+w;d=np.where(Y<220,a-Y,Y-b);k=(Y>a-30)&(Y<b+30);im[(Y>a-33)&(Y<b+33)]=(20,4,18);pt(im,k,'4a1024 8a2438 c24a50 ee8068 ffba94 ffe4c4',.56+.18*np.sin(d*.8+1.4*np.sin(X*.05))+.05*n2-.008*d);k=(Y>a-9)&(Y<b+9);q=(X/36.)%1;pt(im,k,'7a2448 b04a6c e08896 ffc4bc fff0e6',.62+.2*np.cos((q-.5)*6.28)-.03*d);im[k&(q<.045)]=(96,20,50);nu=k&(np.abs(q-.5)<.2)&(np.abs(d-5)<2.2);im[nu]=(96,40,112);l=(Y>a)&(Y<b);pt(im,l,'16040e 2c0818 480e22 6a182c 8e2836',.62-.34*np.abs((Y-(a+b)/2)/126)**1.8+.05*n3+.05*np.sin(X/11.+n7));im[(np.abs(Y-a)<1)|(np.abs(Y-b)<1)]=(255,236,224);return im
LUM=cache('lum',_lum)
def leftover(t,q):
    """adrenaline in the blood falls apart; the pieces stay"""
    im=LUM.copy();r=np.random.default_rng(6)
    for i in range(20):M.spr(im,RBL[(2,3)[i%2]][int(i+t*3)%8],(r.random()*350+t*52)%350-25,112+r.random()*214)
    for i in range(12):
        x=(r.random()*330+t*34)%330-15;y=120+r.random()*196;p=.12+r.random()*.75
        if q<p:bead(im,x,y,7.)
        else:u=cl((q-p)/.25);d=4+5*u;bead(im,x-d,y+3*u,5.,CR_);bead(im,x+d,y-3*u,(3.4,5.)[i%2],CR_);[bead(im,x+math.cos(j)*22*u,y+math.sin(j)*22*u,2.) for j in range(6)] if u<1 else None
    x,y=150,216;p=.42                                       # the big one in the middle
    if q<p:glow(im,x,y,52,.7,GOL);bead(im,x+2*math.sin(t*9),y,15.)
    else:
        u=ss(q,p,p+.22);glow(im,x,y,50,.6,(90,240,210))
        for s,R in((-1,8.),(1,8.)):bead(im,x+s*(7+13*u),y-s*5*u,R,CR_)
        if u<1:[bead(im,x+math.cos(j*.8)*(14+50*u),y+math.sin(j*.8)*(14+50*u),2.6) for j in range(8)]
    return im
# ------------------------------------------------ two doors
def doors(t,i,a=0.,b=0.):
    d=PR['doors'][i];im=d['im'].copy();bk=d['back'];L=bk&(X<150);R=bk&(X>150)
    for K,on,src,c in((L,a,NKD,(60,220,170)),(R,b,ADD,(255,190,70))):
        if K.any():im[K]=src[K];
    for xx,on,c in((70,a,(70,240,180)),(230,b,(255,196,80))):
        if on>0:glow(im,xx,260,120,.42*on,c,.35)
    for (x,y),on,c in zip(PR['sg'],(a,b),((60,200,150),(236,164,36))):
        q=(np.abs(X-x)<57)&(np.abs(Y-y)<16);im[q]=u8(np.array(c)*(.34+.72*on))
    return im
def _dn():
    o=[]
    for s,(cx,sc),bg in((NK['f'][-1],(70,.52),BGN),(None,(236,.56),BGA)):
        im=u8(bg*1.25);
        if s is None:s=dict(im=AD['base']['im'].copy(),m=AD['base']['m']|AD['t'][-1]['m']);k=AD['t'][-1]['m'];s['im'][k]=AD['t'][-1]['im'][k]
        a,m=resz(s['im'],s['m'],sc);paste(im,a,m,cx-m.shape[1]/2,150);o.append(im)
    return o
NKD,ADD=_dn()
# ------------------------------------------------ family
def _cur():
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'0a1a20 102c34 183f48 24565c 387074',.42+.17*np.sin(X/8.+1.6*np.sin(Y/120.)+.5*n7)+.10*(1-Y/H)+.03*n2);return im
CUR=_cur();ND=dict(mum=(150,66),her=(150,178),sis=(66,178),bro=(234,178),girl=(150,290))
def mp(im,k,cx,cy,r,t,tint=None,ring_=(230,220,200)):
    """round portrait"""
    cx,cy=int(cx),int(cy)
    if k=='bro':d=HP['bro'];a=d['im'];s=2.1*r/min(a.shape[:2]);z=cv2.resize(a,None,fx=s,fy=s,interpolation=0);oy=.06
    else:
        q=1 if ((t+len(k)*.7+cy*.01)%2.6)<.09 else (2 if k=='her' else 0);a=ramp(np.clip(np.linspace(.9,.3,150)[:,None]*np.ones((150,130)),0,.99),hx('1c0e34 2c1a4e 402a6c 5a4090'),.9);m=FC[k]['m'];a[m]=BUST[k][q][m];a=a[2:132];s=2.*r/130;z=cv2.resize(a,None,fx=s,fy=s,interpolation=0)
    if tint is not None:z=u8(z*(1-tint[1])+np.array(tint[0])*tint[1])
    yy,xx=np.mgrid[-r-6:r+7,-r-6:r+7];D=np.hypot(xx,yy)
    h,w=z.shape[:2];q=np.zeros(D.shape+(3,),np.uint8);q[:]=(12,20,28);q[D<r+4]=ring_;q[D<r+1]=(12,20,28);k_=D<r;sy=np.clip(yy+h//2,0,h-1);sx=np.clip(xx+w//2,0,w-1);q[k_]=z[sy,sx][k_];paste(im,np.zeros_like(q)+4,D<r+5,cx-r-3,cy-r-1,.6);paste(im,q,D<r+5,cx-r-6,cy-r-6)
def tree(t,k,know=0.):
    """k: the gene thread spreads from her to the others; know: question marks light up"""
    im=CUR.copy();H0=ND['her'];P=[[(150,138),(155,128),(145,118),(150,102)],[(110,178),(104,174),(108,182),(102,178)],[(190,178),(196,174),(192,182),(198,178)],[(150,218),(145,230),(155,240),(150,254)]]
    for p in P:thread(im,bez(p,24),t,0,1.,.6,3.5,16) if k>=1 else thread(im,bez(p,24),t,0,max(.0,k),.6,3.5,16)
    for n,(x,y) in ND.items():
        me=n=='her';lit=me or k>.95;mp(im,n,x,y,41 if me else 36,t,None if lit else ((20,40,60),.45),MAG if me else ((255,206,120) if know>0 and lit else (170,190,190)))
    glow(im,*H0,62,.35+.2*math.sin(t*7))
    dust(im,t,18);return im
def qm(v,p,t,t0):
    for i,n in enumerate(('mum','sis','bro','girl')):
        q=t-t0-.10*i
        if q>0:
            x,y=ND[n];x,y=p(x+26,y-28);r=int(13*(1+.5*math.exp(-q*9)*math.cos(q*22))*ss(q,0,.08))
            if r>4:cv2.circle(v,(x,y),r+2,(30,14,4),-1);cv2.circle(v,(x,y),r,(255,206,96),-1);txt(v,(x+1,y),'?',VT(32),(40,20,10),'mm')
