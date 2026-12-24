"""her lunch table, the head laid open like an old wall chart, the back of the eye, what she sees, the clinic counter"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/hungryjaw']
from wall import *
from facepe import paint
from oldage import age
HERE='/home/claude/px/vid/hungryjaw/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HER,NEAR,TWO,JH,BR,TB,QU,LT,MP,EY=[pk(n) for n in('her','near','two','jawhand','bread','table','queue','light','map','eye')]
ORG=(255,140,30);TEAL=(20,160,150)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
RN=np.random.default_rng(7).random((400,5))
def paste(im,a,m,x=0,y=0,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def shadow(im,m,x,y,k=.55,col=(.58,.46,.52)):
    x,y=int(round(x)),int(round(y));z=np.zeros((H,W),bool);h,w=m.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0:z[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]
    z&=(DZ<k);im[z]=u8(im[z]*np.array(col))
def rsz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl2(cx,a/2,w-a/2);cy=cl2(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
cl2=lambda v,a,b:min(max(v,a),b) if a<=b else (a+b)/2
def dust(im,t,n=20,col=(255,240,210)):
    for a,b,c_,d,e in RN[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*300-t*5*(.4+c_))%300)
        if math.sin(t*2+d*20)>-.3:im[y,x]=u8(im[y,x]*.4+np.array(col)*.6)
# ------------------------------------------------- the room
def _room(side=0):
    v=.62+.05*noise(H,W,22,3)+.03*noise(H,W,3,5)+.16*(1-X/W)-.16*Y/H;im=ramp(np.clip(v,0,.99),hx('7a2a24 a6463a c8624c e07e60 f09a78 fbba98 ffd6ba'),.9).astype(np.uint8)
    def arch(x0,x1,y0,y1):c=(x0+x1)/2;r=(x1-x0)/2;return (np.abs(X-c)<r)&(Y<y1)&((Y>y0+r)|(np.hypot(X-c,Y-y0-r)<r))
    o=arch(196,312,44,232);i=arch(206,302,54,224);im[o]=ramp(np.clip(.66+.03*noise(H,W,3,6)-.0012*(X-196),0,.99),hx('1c4a4c 2a6a68 40908a 66b4a8 9ad4c4 cceee0'),.9)[o];im[o&~arch(198,310,46,230)]=(16,40,44)
    g=np.clip((Y-54)/170,0,1);im[i]=ramp(np.clip(.95-.5*g,0,.99),hx('8cc4d8 aedae0 cfecea ecf8f0'),.9)[i]
    L=noise(H,W,(7),12)+.6*noise(H,W,2.4,13);gr=i&(Y>132+16*noise(H,W,1,4,30)[60]);im[gr]=ramp(np.clip(.42+.16*L+.12*(1-g),0,.99),hx('123018 1e4c22 34702e 56943c 86b852 bcd884'),.9)[gr]
    fl=gr&(noise(H,W,2.6,21)>1.35);im[fl]=ramp(np.clip(.55+.15*noise(H,W,2,22),0,.99),hx('8a1450 c02a74 e65a98 f89cc0'),.9)[fl];im[(np.abs(X-254)<2.5)&i]=(40,110,106);im[(np.abs(Y-140)<2)&i]=(40,110,106);im[arch(206,302,54,224)&~arch(208,300,56,222)]=(18,46,50)
    # niche with two pots
    n=arch(8,70,96,196);im[n]=ramp(np.clip(.46+.04*noise(H,W,4,8)-.003*(Y-96),0,.99),hx('6a201e 96382e b8523e d06c50 e48c6a'),.9)[n];im[n&~arch(10,68,98,196)]=(92,26,26)
    for cx,yb,w,h,p in((28,194,12,38,hx('0c2a4a 1a4c78 3474a4 66a0c4 a6cce0')),(52,194,9,24,hx('5a3a0c 92641a c8962e eec45e fbe6a6'))):
        k=(Y<yb)&(Y>yb-h);q=(yb-Y)/h;ww=w*(.62+.50*np.sin(np.clip(q,0,1)*2.6))*np.where(q>.82,.72,1.);m=k&(np.abs(X-cx)<ww);im[m]=ramp(np.clip(.62-.36*(X-cx)/w,0,.99),p,.9)[m];im[k&(np.abs(np.abs(X-cx)-ww)<.8)]=(40,14,22)
    k=(Y>=194)&(Y<200)&(X>2)&(X<76);im[k]=(240,200,160);k=(Y>=200)&(Y<202)&(X>2)&(X<76);im[k]=(96,34,30)
    s=(np.abs(X*.8-Y*.6-(40))<34)&(Y<300)&(DZ<.30)&~o;im[s]=u8(im[s]*1.0+np.array([22,18,8]));return im
ROOM=_room()
GLS=(300,0)
def lantern(im,t,x=112):
    x=int(x+1.6*math.sin(t*1.3));cv2.line(im,(112,0),(x,22),(60,24,20),1);P=[(x-10,24),(x+10,24),(x+14,44),(x+7,56),(x-7,56),(x-14,44)];cv2.fillPoly(im,[np.array(P,np.int32)],(70,40,14));cv2.fillPoly(im,[np.array([(x-8,27),(x+8,27),(x+11,43),(x+5,53),(x-5,53),(x-11,43)],np.int32)],(250,196,90));cv2.line(im,(x,26),(x,54),(120,74,20),1);cv2.line(im,(x-12,42),(x+12,42),(120,74,20),1);cv2.circle(im,(x,40),3,(255,244,200),-1)
_F={}
def her(t,j=0.,eye=.78,worry=.1,gaze=(0,0),smile=0.,blink=True):
    """j 0..1 closed to open, phase from the caller as 0..4 for a chewing circle"""
    if blink and (t+.9)%2.9<.12:eye=.05
    k=(int(j)%4,round(eye,2),round(worry,1),round(gaze[0],2),round(gaze[1],2),round(smile,1))
    if k not in _F:
        if len(_F)>60:_F.clear()
        d=HER[k[0]];_F[k]=age(paint(d['im'],d['P'],d['face'],k[1],k[2],gaze,1.,0.,k[5]),d['P'],d['face'])
    return _F[k],HER[k[0]]['m']
MO=(150,196);DY=-14
def lunch(t,j=0,hand=None,bs=0,bread=None,jh=0.,body=0.,plate=None,empty=False,**k):
    """hand: 0 at the mouth .. 1 down out of sight (None none); bs bite state; bread (x,y,rot) loose; jh 0..1 other hand on her jaw"""
    im=ROOM.copy();lantern(im,t);dust(im,t);a,m=her(t,j,**k);b=1.0*math.sin(t*2.2)+body;y=DY+b;shadow(im,m,10,y+6,.5);paste(im,a,m,0,y)
    if jh>0:q=ss(jh,0,1);x_,y_=-12-10*(1-q),y+190*(1-q);shadow(im,JH['m'],x_+6,y_+8,.55,(.62,.5,.62));paste(im,JH['im'],JH['m'],x_,y_)
    if hand is not None:
        S_=BR[bs];x_=MO[0]-70+34*hand;y_=MO[1]-36+b+206*hand;shadow(im,S_['m']&(S_['pid']>=2) if empty else S_['m'],x_+6,y_+9,.55,(.62,.5,.62));paste(im,S_['im'],S_['m']&(S_['pid']>=2) if empty else S_['m'],x_,y_)
    T_=TB['front'];paste(im,T_['im'],T_['m'],0,268)
    im[508:]=im[507:508]
    if plate is not None:crust(im,*plate)
    if bread:crust(im,*bread)
    return im
_lb=BR[4];_ys,_xs=np.nonzero(_lb['m']);LBi,LBm=_lb['im'][_ys.min():_ys.max()+1,_xs.min():_xs.max()+1],_lb['m'][_ys.min():_ys.max()+1,_xs.min():_xs.max()+1]
def crust(im,x,y,r,sq=1.):
    """loose bread, sq flattens it onto the plate"""
    h,w=LBm.shape;s=int(math.hypot(h,w))+4;A=cv2.getRotationMatrix2D((w/2,h/2),r,1.);A[0,2]+=s/2-w/2;A[1,2]+=s/2-h/2;a=cv2.warpAffine(LBi,A,(s,s),flags=0);m=cv2.warpAffine(LBm.astype(np.uint8),A,(s,s),flags=0)>0
    if sq!=1:a=cv2.resize(a,(s,max(2,int(s*sq))),interpolation=0);m=cv2.resize(m.astype(np.uint8),(s,max(2,int(s*sq))),interpolation=0)>0
    if sq<.8:shadow(im,m,x-s/2+3,y-m.shape[0]/2+7,.6,(.6,.6,.72))
    e=dil(m,3)&~m;paste(im,np.zeros(a.shape,np.uint8)+np.array([70,30,14],np.uint8),e,x-s/2,y-m.shape[0]/2);paste(im,a,m,x-s/2,y-m.shape[0]/2)
def crumbs(im,t,t0,x,y,n=16,sd=1):
    q=t-t0
    if 0<q<.8:
        r=np.random.default_rng(sd)
        for i in range(n):vx,vy=r.uniform(-70,70),r.uniform(-110,10);a,b=int(x+vx*q),int(y+vy*q+330*q*q);cv2.rectangle(im,(a-1,b-1),(a+1+i%2,b+1),((250,226,166),(204,146,74),(238,196,120))[i%3],-1)
def pulse(v,x,y,t,col=(255,70,60),r0=10,n=3,sp=1.4):
    for i in range(n):
        u=(t*sp+i/n)%1;r=int(r0+34*u)
        if u<.85:cv2.circle(v,(int(x),int(y)),r,(70,10,20),4 if u<.5 else 3);cv2.circle(v,(int(x),int(y)),r,col,2 if u<.5 else 1)
_N={}
def close(t,eye=.75,worry=.4,gaze=(0,0),veil=0.):
    if (t+.4)%2.6<.12:eye=.05
    k=(round(eye,2),round(worry,1),round(gaze[0],2),round(gaze[1],2));d=NEAR['near']
    if k not in _N:
        if len(_N)>40:_N.clear()
        _N[k]=age(paint(d['im'],d['P'],d['face'],eye,worry,gaze,1.,0.,0.),d['P'],d['face'])
    im=ROOM.copy();a=_N[k];paste(im,a,d['m'],0,1.2*math.sin(t*2));return im
# ------------------------------------------------- the wall chart
PAPER=hx('b49a74 ccb48c dfcaa4 ecdcbc f5ead2 fbf5e6');INK=hx('16264e 26407a 3e62a4 648cc6 94b4de c2d6ec e6eff6')
def _chart(c):
    D=MP[c];S=D['shell'];h,w=S['m'].shape;s=w//300;yy,xx=np.mgrid[0:h,0:w];bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];n=cv2.resize(noise(H,W,24,3).astype(np.float32),(w,h));n2=noise(h,w,2,5);v=.74+.07*n+.03*n2-.25*np.clip(np.hypot((xx/w-.5)/.72,(yy/h-.45)/.75)-.55,0,1);im=q_(v,PAPER,bb).astype(np.uint8)
    gd=((xx%(30*s)<1)|(yy%(30*s)<1))&(bb<.5);im[gd]=u8(im[gd]*.88);m=S['m'];L=(S['im']@np.array([.3,.59,.11]))/255.;sk=S['pid']==0;L=np.where(S['pid']==1,L*1.25+.30,np.where(sk,L*.55+.42,L*.7+.42));f=np.clip(1.25-yy/h*.62,0,1)
    k=m&(bb<np.clip((1.02-yy/h)*3.4,0,1));im[k]=q_(np.clip(L,0,.99)*.72+.22,INK,bb)[k];e=dil(m,3)&~m&(yy<h*.86);im[e]=(28,44,88);return im
CH_={c:_chart(c) for c in('wide','near')};_M={}
HUN=hx('2a2432 443c50 645a70 867c90 a89eac c6bec6 e0dad8')
def chart(c,j=1,hung=0.,xr=0.):
    """layers in order; xr 0..1 lets the chewing muscles fade so the deep vessels show"""
    k=(c,j,round(hung*8),round(xr*8))
    if k in _M:return _M[k]
    if len(_M)>14:_M.pop(next(iter(_M)))
    D=MP[c];im=CH_[c].copy();h,w=im.shape[:2];bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    def lay(n,al=1.):q=D[n];m=q['m']&(bb<al) if al<1 else q['m'];im[m]=q['im'][m];return m
    lay('brain')
    if xr<1:lay('deep')
    lay('eye');lay('face');lay('mand%d'%j)
    if xr>0:m=D['temp']['m']|D['arch']['m'];
    mt=lay('temp',1-.86*xr);lay('arch',1-.6*xr);mm=lay('mass%d'%j,1-.45*xr);lay('art')
    if hung>0:
        q=(mm|(mt&False))&(bb<hung*1.05)&~D['art']['m'];g=(D['mass%d'%j]['im']@np.array([.3,.59,.11]))/255.;im[q]=q_(g*.95,HUN,bb)[q]
    if xr>0:lay('deep',xr);q=(D['eye']['pid']>=0)&D['eye']['m']&(bb<xr);im[q]=D['eye']['im'][q]
    _M[k]=im;return im
SITE=dict(mas=('mas','ms2','ms3'),tem=('stf','stp'),eye=('oph',),neck=('eca',))
def arc(P):return np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
def head(t,c='wide',j=1,hung=0.,xr=0.,glow={},flow={},n=1.):
    """glow {site:0..1} orange fire in that branch; flow {site:0..1} how much blood runs"""
    D=MP[c];im=chart(c,j,hung,xr).copy();s=2 if c=='near' else 1;h,w=im.shape[:2]
    for st,g in glow.items():
        if g<=0:continue
        z=np.zeros((h,w),np.uint8)
        for k in SITE[st]:
            P=D['px'][k]
            if st=='eye':P=P[int(len(P)*.25):]
            cv2.polylines(z,[P.round().astype(np.int32)],False,1,int(7*s))
        A=(D['deep'] if st=='eye' else D['art'])['m'];pu=.70+.30*math.sin(t*5);ys,xs=np.nonzero(z);b=(slice(max(0,ys.min()-9*s),ys.max()+9*s),slice(max(0,xs.min()-9*s),xs.max()+9*s));zz=z[b];r=im[b];B_=np.tile(B8+.5,(zz.shape[0]//8+1,zz.shape[1]//8+1))[:zz.shape[0],:zz.shape[1]]
        ha=(cv2.dilate(zz,np.ones((int(5*s)|1,)*2,np.uint8))>0)&(B_<.70*g*pu)&(~D['eye']['m'][b] if st=='eye' else True);r[ha]=u8(r[ha]*.22+np.array([255,140,24])*.78);q=(zz>0)&A[b]&(B_<g*1.1);L=(r[q]@np.array([.3,.59,.11]))/255.;r[q]=q_(L*1.05+.10*pu,HOT,B_[q])
    for i,(k,cnt) in enumerate((('cca',10),('eca',12),('ica',10),('stf',7),('stp',7),('mas',7),('ms2',3),('ms3',3),('fac',7),('oph',7))):
        if k in('ica','oph') and xr<.5:continue
        st=[a for a,b in SITE.items() if k in b];fl=flow.get(st[0],1.) if st else 1.;P=D['px'][k];L=arc(P);rd=D['rad'][k]
        for a in range(cnt):
            if (a+.5)/cnt>fl:continue
            q=((RN[a+i*13,0]+a/cnt)*L[-1]+t*(34 if k not in('cca','eca','ica') else 60)*s*(.5+.5*fl))%L[-1];i0=min(len(P)-2,max(0,int(np.searchsorted(L,q))-1));f=(q-L[i0])/(L[i0+1]-L[i0]+1e-6);x,y=P[i0]*(1-f)+P[i0+1]*f;R_=max(1,int(np.interp(q/L[-1],np.linspace(0,1,len(rd)),rd)*.62));x,y=int(x),int(y)
            if 2<x<w-3 and 2<y<h-3:
                if s==2 and R_>1:cv2.circle(im,(x,y),R_+1,(110,8,20),-1);cv2.circle(im,(x,y),R_,(255,196,170),-1) if False else cv2.circle(im,(x,y),R_,(196,22,34),-1);im[y-1,x-1]=(255,190,160)
                else:im[y:y+2,x:x+2]=(150,10,24);im[y,x]=(255,200,170)
    return im
def mpt(c,n):return MP[c]['pt'][n]
# ------------------------------------------------- the back of the eye
_bl=(BG@np.array([.3,.59,.11]))/255.
EBG=q_(np.clip((_bl-.35)*1.35,0,.99)*.82+.04*noise(H,W,20,31),hx('120a24 20123a 341f56 4c3074 684690 8a64aa')).astype(np.uint8)
AR0=EY['names'].index('c0');NV_=EY['names'].index('nv');EP={k:v for k,v in EY['px'].items()}
def nerve(t,flow=1.,hot=0.,sig=1.,dark=0.,ache=0.):
    im=EBG.copy();d=EY;m,pid=d['m'],d['pid'];shadow(im,m,8,12,.6,(.5,.4,.55));im[m]=d['im'][m];nv=pid==NV_;ar=pid>=AR0;b=EY['bare'];
    if sig>0:   # light messages run to the brain
        P=d['nr'];L=arc(P);px=X;q=np.zeros((H,W),bool);S_=(189-X)/189.;w=((S_*3.2-t*2.4)%1);k=nv&(w<.30)&(DZ<sig);im[k]=(255,250,206);k=nv&(w>=.30)&(w<.42)&(DZ<.5*sig);im[k]=(255,232,120)
    if hot>0:
        k=ar&(DZ<hot*(.75+.25*math.sin(t*5)));g=(im[k]@np.array([.3,.59,.11]))/255.;im[k]=q_(g*1.1+.08,HOT,DZ[k]);k=dil(ar,7)&~ar&~nv&(DZ<.34*hot);im[k]=u8(im[k]*.4+np.array([255,140,40])*.6)
    if dark>0:
        k=(nv|(m&(pid<NV_)))&(DZ<dark*1.05);g=(im[k]@np.array([.3,.59,.11]))/255.;im[k]=q_(g*(1-.30*dark)*.9,hx('0c0a16 1a1828 2c2a3e 444258 605e74 807e90'),DZ[k])
    for i in range(7):
        P=EP['c%d'%i];L=arc(P)
        for a in range(5):
            if (a+.5)/5>flow:continue
            q=(((a+RN[i*5+a,0])/5)*L[-1]+t*46*(.4+.6*flow))%L[-1];i0=min(len(P)-2,max(0,int(np.searchsorted(L,q))-1));x,y=int(P[i0][0]),int(P[i0][1])
            if 3<x<W-4 and 3<y<H-4 and ar[y,x]:cv2.circle(im,(x,y),2,(120,6,18),-1);im[y-1:y+1,x-1:x+1]=(255,196,170)
    if dark>0:im=u8(im*(1-.45*dark))
    return im
# ------------------------------------------------- what she sees
_D={}
def sees(t,veil=0.,black=0.):
    im=ROOM[:, ::-1].copy();d=TWO['dau'];eye=.05 if (t+.2)%2.3<.12 else .95;sm=.5
    if eye not in _D:_D[eye]=paint(d['im'],d['P'],d['face'],eye,0.,(0,.05),1.,0.,sm)
    b=1.2*math.sin(t*2.4);shadow(im,d['m'],8,b+6,.5);paste(im,_D[eye],d['m'],0,b);T_=TB['pov'];paste(im,T_['im'],T_['m'],0,160);dust(im,t)
    if veil>0:
        yb=lp(-30,H+30,veil)+9*np.sin(X*.055+t*2)+5*np.sin(X*.13-t*3);v=.46+.20*np.sin(X*.16+2.2*np.sin(Y*.012+t*.6)+t*.5)+.07*np.sin(X*.41+Y*.02)-.12*Y/H+.04*noise(H,W,3,41);C_=q_(v*(1-.86*black),hx('08080e 1a1a24 2e2e3a 464652 60606c 7c7c86 9a9aa2'));k=Y<yb;im[k]=C_[k];e=(Y>=yb-3)&(Y<yb);im[e]=(150,150,160) if black<.5 else (30,30,40);k=(Y>=yb)&(Y<yb+26)&(DZ<.5*(1-(Y-yb)/26));im[k]=u8(im[k]*.45)
    return im
# ------------------------------------------------- clinic counter
def _clin():
    im=np.zeros((H,W,3),np.uint8);s=34;v=.64+.05*noise(H,W,24,51)+.10*(1-X/W)-.06*Y/H;im[:]=ramp(np.clip(v,0,.99),hx('16505a 24707a 3c949a 66b6b6 9ad6d0 d2f0ea'),.9);k=((X%s)<1.5)|((Y%s)<1.5);im[k]=u8(im[k]*.80);k=(((X%s)>=1.5)&((X%s)<3))|(((Y%s)>=1.5)&((Y%s)<3));im[k]=u8(im[k]*1.06+8)
    c=Y>330;v=.62+.07*noise(H,W,2,52,15)+.12*(1-X/W)-.0014*(Y-330);im[c]=ramp(np.clip(v,0,.99),hx('7a6a74 a4949a c6bab8 e0d8d0 f4eee4 fffaf2'),.9)[c];im[328:332]=(255,252,244);im[332:334]=(130,112,122);return im
CLN=_clin()
def tag(im,x,y,s,w=None):
    w=w or len(s)*14+16;x,y=int(x),int(y);cv2.rectangle(im,(x-w//2+3,y-13+3),(x+w//2+3,y+14+3),(60,50,60),-1);cv2.rectangle(im,(x-w//2,y-13),(x+w//2,y+14),(24,20,34),-1);cv2.rectangle(im,(x-w//2+2,y-11),(x+w//2-2,y+12),(248,240,222),-1);txt(im,(x,y),s,VT(32),(30,24,44),'mm')
def usound(t,h,w):
    """grey scan: a dark round vessel with a thick wall in speckle"""
    r=np.random.default_rng(int(t*9)%5+3);yy,xx=np.mgrid[0:h,0:w];d=np.hypot((xx-w*.5)/1.15,yy-h*.52);g=.30+.14*np.sin(yy*.5+.8*np.sin(xx*.07))+.16*r.standard_normal((h,w));p=1+.05*math.sin(t*9);g=np.where(d<h*.30*p,.13+.05*r.standard_normal((h,w)),g);g=np.where(d<h*.13*p,.02,g);g=np.where(np.abs(d-h*.31*p)<1.2,.75,g);return u8(np.floor(np.clip(g,0,1)*7)/7*np.array([200,220,230])[None,None]*np.ones((h,w,1)) if False else (np.floor(np.clip(g,0,1)*7)/7)[...,None]*np.array([205,224,232]))
def prop(im,k,x,yb,sc,t):
    q=QU[k];a=q['im'].copy()
    if k=='us':
        s=q['pid']==1;ys,xs=np.nonzero(s);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;u=usound(t,y1-y0,x1-x0);z=np.zeros_like(a);z[y0:y1,x0:x1]=u;a[s]=z[s]
    if k=='st':a=a.copy();txt(a,(55,102),'STEROID'[:7],SK,(30,24,44),'mm') if sc<1.2 else None
    a,m=rsz(a,q['m'],sc);h=np.nonzero(m.any(1))[0].max()+1;x_,y_=x-m.shape[1]/2,yb-h;fl=np.zeros((H,W),bool);cv2_=np.zeros((H,W),np.uint8);cv2.ellipse(cv2_,(int(x+10),int(yb-3)),(int(m.shape[1]*.44),int(13*sc)),0,0,360,1,-1);fl=(cv2_>0)&(DZ<.6);im[fl]=u8(im[fl]*np.array([.58,.52,.62]));paste(im,a,m,x_,y_)
    if k=='st' and sc>=1.2:ys=np.nonzero((q['pid']==2).any(1))[0];txt(im,(int(x),int(y_+(ys.min()+ys.max())/2*sc)),'STEROID',VT(32),(170,24,48),'mm')
    return m
def stamp(v,q,s,cx,cy,col=(206,26,48),rot=9,k0=1.):
    if q<=0:return
    k=k0*(1+1.6*max(0,1-q/.12));w=len(s)*21+34;im=np.zeros((90,w,3),np.uint8);cv2.rectangle(im,(4,18),(w-5,72),col,5);cv2.rectangle(im,(11,25),(w-12,65),(250,240,224),-1);cv2.rectangle(im,(11,25),(w-12,65),col,1);txt(im,(w//2,46),s,VT(48),col,'mm');m=im.any(-1);A=cv2.getRotationMatrix2D((w/2,45),rot,k);A[0,2]+=cx-w/2;A[1,2]+=cy-45;a=cv2.warpAffine(im,A,(VW,VH),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[mm]=a[mm]
def doctor(t,q):
    """she is seen by the eye doctor: a small light at her eye"""
    im=CLN.copy();im[330:]=im[326:327];d=TWO['doc'];
    if 'doc' not in _D:_D['doc']=[paint(d['im'],d['P'],d['face'],e,.0,(-.16,-.06),1.,0.,.15) for e in(.9,.05)]
    # chart on the wall
    cv2.rectangle(im,(14,40),(92,150),(24,60,70),-1);cv2.rectangle(im,(16,42),(90,148),(250,248,238),-1)
    for i,(s_,yy) in enumerate((('E',62),('F P',88),('T O Z',110))):txt(im,(53,yy),s_,VT(48) if i==0 else VT(32),(30,34,50),'mm')
    for x in range(30,78,8):im[128:131,x:x+5]=(60,64,80)
    b=1.1*math.sin(t*2.1);a=_D['doc'][1 if (t+.5)%2.4<.12 else 0];x=lp(150,74,ss(q,0,.8));paste(im,a,d['m'],x,-6-b)
    h,m=her(t,0,eye=.92,worry=.3,gaze=(.10,.02),blink=False);shadow(im,m,-72,52+b,.5);paste(im,h,m,-84,46+b);ex,ey=TIP=(112,186+b)
    k=ss(q,.15,1.);lx,ly=lp(300,142,k)-LT['tip'][0]+0,lp(360,188,k)+b-LT['tip'][1];
    if k>.9:
        z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.array([(int(lx+LT['tip'][0]),int(ly+LT['tip'][1]-3)),(int(lx+LT['tip'][0]),int(ly+LT['tip'][1]+5)),(int(ex-8),int(ey+13)),(int(ex-8),int(ey-11))],np.int32)],1);g=(z>0)&(DZ<.5);im[g]=u8(im[g]*.4+np.array([255,248,190])*.6)
    paste(im,LT['im'],LT['m'],lx,ly);return im
# ------------------------------------------------- the scores
def panel(v,x,y,w,h,acc=(236,206,150)):
    v[y+3:y+h+4,x+3:x+w+4]=u8(v[y+3:y+h+4,x+3:x+w+4]*.35);v[y-2:y+h+2,x-2:x+w+2]=acc;v[y:y+h,x:x+w]=(30,16,40)
def flowbar(v,t,f,t0=-9):
    """FLOW TO THE EYE, always there"""
    u=ss(t,t0,t0+.2)
    if u<.5:return
    x,y,w,h=12,24,246,30;col=(96,226,176) if f>.62 else (255,186,64) if f>.3 else (255,84,84);lo=f<=.3
    panel(v,x,y,w,h,col if lo else (236,206,150));cx,cy=x+17,y+15;cv2.ellipse(v,(cx,cy),(12,7),0,0,360,(250,244,232),-1);cv2.circle(v,(cx,cy),5,(150,92,30) if f>.05 else (70,66,80),-1);cv2.circle(v,(cx,cy),2,(10,6,12),-1);v[cy-3:cy-1,cx-3:cx-1]=(255,255,255)
    txt(v,(x+36,y+8),'FLOW TO THE EYE',SK,(240,226,206),'lm');n=20;k=f*n
    for i in range(n):
        a=x+36+i*10;on=i+.5<k;c_=np.array(col) if on else np.array((62,44,76));v[y+15:y+25,a:a+8]=c_
        if on:v[y+15:y+17,a:a+8]=u8(c_*.5+128);sh=((i*10-t*60)%80)<9;v[y+17:y+25,a:a+8]=u8(c_*.6+100) if sh else c_
def achebar(v,t,a,bite=None,y=62,x=12,w=246):
    panel(v,x,y,w,34);x0=x+8
    if bite is not None:txt(v,(x0,y+18),'BITE',VT(32),(240,226,206),'lm');txt(v,(x0+88,y+18),str(bite),VT(32),(255,214,110),'rm');x0+=104
    txt(v,(x0,y+9),'ACHE',SK,(240,226,206),'lm');n=int((x+w-8-x0)//10)
    for i in range(n):
        b=x0+i*10;on=i+.5<a*n;c_=np.array((255,int(lp(190,60,i/n)),int(lp(90,60,i/n)))) if on else np.array((62,44,76));v[y+16:y+28,b:b+8]=c_
        if on:v[y+16:y+18,b:b+8]=u8(c_*.5+128)
if __name__=='__main__':
    import time;o=[];t0=time.time()
    for f in(lambda:lunch(0,2,0.,1),lambda:lunch(.6,0,None,bread=(214,336,14,.62),jh=1.,eye=.35,worry=1.),lambda:cv2.resize(head(1,'near',1,0,0,dict(mas=1,tem=1)),(W,H),interpolation=0),lambda:head(1,'wide',1,1,1,dict(eye=1)),lambda:nerve(1),lambda:nerve(1,.3,1,0,1.),lambda:sees(1),lambda:sees(1,.5),lambda:doctor(2,1),lambda:close(1)):
        t1=time.time();f();t1=time.time();a=f();print(round(time.time()-t1,3),end=' ');o.append(a.astype(np.uint8))
    c=CLN.copy();prop(c,'bx',236,318,.9,1);prop(c,'us',150,336,.9,1);prop(c,'st',84,410,1.4,1);o.append(c);v,p=view(c,150,260,1.12);flowbar(v,1,.8);achebar(v,1,.6,10);stamp(v,1,'TODAY',180,200);o.append(np.pad(v,((0,H-VH),(0,W-VW),(0,0))))
    cv2.imwrite(HERE+'t/sc.png',np.concatenate([np.concatenate(o[:6],1),np.concatenate(o[6:],1)],0)[...,::-1])
