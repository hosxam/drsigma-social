"""pieces for the zigzag film"""
from kit import *
import kit
from facepe import paint
A_='/home/claude/px/vid/zigzags/a/';_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
PR=_l('props');HD=_l('hand');FA=_l('face');BK_=_l('back')
X,Y=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];BV=BB[:VH,:VW];L=(20,3,10);GO=(255,206,90);MINT=(60,214,180);VIO=(150,110,255);INK=(18,16,28)
VY,VX=np.mgrid[0:VH,0:VW].astype(float);dim=lambda v,k:(v*k).astype(np.uint8);RN=np.random.default_rng(8).random((200,6))
n1,n2,n3,n7,n26=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,26,2)
def shadow(im,m,x,y,sc=1.,rot=0.,d=7,k=.42,al=.8):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x+d-w/2;A[1,2]+=y+d-h/2;q=cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0;q&=BB[:im.shape[0],:im.shape[1]]<al;im[q]=(im[q]*k).astype(np.uint8)
def prop(im,n,x,y,sc=1.,rot=0.,sh=7,al=None,tint=None):d=PR[n];shadow(im,d['m'],x,y,sc,rot,sh) if sh else None;return put(im,d['im'],d['m'],x,y,sc,rot,al,tint)
# ------------------------------------------------ the aura: a shimmering zigzag crescent round a blind patch
AP=np.array([(18,10,40),(255,255,255),(84,232,255),(30,16,70),(255,238,96),(255,255,255),(255,92,190),(24,12,54)],float)
def aura(v,t,cx,cy,R,k=1.,op=20.,span=250.,wid=None,blind=True):
    """v screen image (any size). R radius px, k strength 0..1, op = angle (deg) where the crescent is open. Each segment brightens slowly at 1.1 Hz, neighbours out of step"""
    if k<=0 or R<2:return v
    h,w=v.shape[:2];yy,xx=VY[:h,:w]-cy,VX[:h,:w]-cx;r=np.hypot(xx,yy*.86);th=np.degrees(np.arctan2(yy,xx));a=(th-op)%360-180;half=span/2
    wid=wid or 7+R*.16;amp=2.5+R*.085;nseg=22
    env=np.clip((half-np.abs(a))/38,0,1);q=(a+t*7)/360*nseg*2;f=q%1;tri=np.abs((q%2)-1)*2-1
    d=(r-R-tri*amp*env)/(wid*(.35+.65*env)+1e-6)                                    # -1..1 across the band
    sg=np.floor(q);band=(np.abs(d)<1)&(env>0);b=np.clip(np.floor((d+1)/2*len(AP)),0,len(AP)-1).astype(int)
    lum=.70+.30*np.sin(2*np.pi*1.1*t+sg*2.4+b*.9);b2=(b+(np.floor(sg/2).astype(int)%2)*0)
    vis=band&(BB[:h,:w]<k*np.clip(env*2.2,0,1))
    if blind:                                               # inside the curve the picture drops out
        z=np.clip((R-r)/(R*.55),0,1)*np.clip((r-R*.18)/(R*.25+1),0,1)*np.clip(env*1.4,0,1)*k*float(blind);m=z>.02+BB[:h,:w]*.85;s=6;lo=cv2.resize(cv2.resize(v,(max(1,w//s),max(1,h//s)),interpolation=cv2.INTER_AREA),(w,h),interpolation=0).astype(float);g=lo.mean(-1,keepdims=True)*.35+np.array([112,108,128])*.55;v[m]=g[m].astype(np.uint8)
    c=AP[b2]*lum[...,None];v[vis]=np.clip(c,0,255)[vis].astype(np.uint8)
    gl=(~band)&(np.abs(d)<1.35)&(env>.2)&(BB[:h,:w]<.35*k);v[gl]=(v[gl]*.45+np.array([150,120,255])*.5).astype(np.uint8);return v
# ------------------------------------------------ cafe table seen from her chair
def terrazzo():
    v=.66+.05*n26+.02*n1+.10*(1-Y/H);im=ramp(np.clip(v,0,.99),hx('6a5a78 8a7a96 ab9cb2 cbbecb e2d8dc f2ebe8 fbf7f1'),.7).copy();r=np.random.default_rng(3);C_=[(222,120,92),(70,140,150),(240,190,90),(120,90,130),(250,250,246),(180,110,130)]
    for i in range(330):
        x,y=r.integers(0,W),r.integers(0,H);s=r.uniform(1.5,6);p=cv2.convexHull((np.array([x,y])+r.normal(0,s,(7,2))).astype(np.int32));c=C_[r.integers(6)];cv2.fillPoly(im,[p],c);cv2.polylines(im,[p],True,tuple(int(q*.7) for q in c),1)
    return im
TERR=terrazzo()
def fronds(t,im):
    s=np.zeros((H,W),np.uint8)
    for j,(bx,by,a0) in enumerate(((330,-30,2.35),(340,90,2.75))):
        a0+=.03*math.sin(t*1.1+j)
        for i in range(12):
            u=i/11;x=bx+math.cos(a0)*u*300;y=by+math.sin(a0)*u*300
            for sd in(-1,1):a=a0+sd*(1.0-.4*u)+.04*math.sin(t*1.7+i);l=88*(1-.6*u)*(0.5+u*.6);p=np.array([(x,y),(x+math.cos(a-.09)*l*.5,y+math.sin(a-.09)*l*.5),(x+math.cos(a)*l,y+math.sin(a)*l),(x+math.cos(a+.09)*l*.5,y+math.sin(a+.09)*l*.5)]).astype(np.int32);cv2.fillPoly(s,[p],1)
    k=(s>0)&(BB<.62);im[k]=(im[k]*np.array([.50,.50,.68])).astype(np.uint8)
PH=HD['ph'];PX0,PY0,PX1,PY1=PH['box']
def screenim(t,off=0.):
    """what is on the phone: a chat that scrolls up"""
    w,h=int(PX1-PX0)-13,int(PY1-PY0)-16;s=np.zeros((h,w,3),np.uint8);s[:]=(16,30,44);yy=np.arange(h);s[(yy%9)==0]=(18,34,50)
    M_=[(0,44,2,(34,56,78)),(1,70,1,(36,150,136)),(0,86,3,(34,56,78)),(1,52,2,(36,150,136)),(0,60,1,(34,56,78)),(1,88,3,(36,150,136)),(0,74,2,(34,56,78)),(1,44,1,(36,150,136))];o=(t*20+off);tot=sum(14+9*n for _,_,n,_ in M_);y=34-o%tot;i=0
    while y<h:
        sd,wd,n,c=M_[i%8];hh=6+9*n;x=6 if sd==0 else w-6-wd
        if y>-hh:
            cv2.rectangle(s,(x,int(y)),(x+wd,int(y)+hh),c,-1);cv2.rectangle(s,(x,int(y)),(x+wd,int(y)),tuple(min(255,q+40) for q in c),-1)
            for j in range(n):l=wd-14-((i*13+j*29)%26)*(j==n-1);cv2.rectangle(s,(x+6,int(y)+6+9*j),(x+6+max(8,l),int(y)+8+9*j),(214,228,236),-1)
        y+=hh+8;i+=1
    s[:26]=(26,60,92);s[25:27]=(12,20,32);cv2.circle(s,(15,13),8,(240,180,120),-1);cv2.circle(s,(15,16),5,(98,180,190),-1);cv2.rectangle(s,(29,7),(74,10),(236,242,248),-1);cv2.rectangle(s,(29,15),(56,17),(130,190,200),-1);s[h-20:]=(24,44,64);cv2.rectangle(s,(7,h-15),(w-28,h-6),(48,76,100),-1);cv2.circle(s,(w-14,h-11),7,(36,190,160),-1)
    if t%1<.55:s[h-13:h-7,12]=(230,240,250)
    g=(np.arange(w)[None]+np.arange(h)[:,None]*.5);k=((g>w*.9)&(g<w*1.12))|((g>w*1.2)&(g<w*1.25));s[k]=np.minimum(255,s[k].astype(int)+14).astype(np.uint8);return s
def pov(t,sway=1.):
    """world image: table, cup, her hand with the phone"""
    im=TERR.copy();fronds(t,im);prop(im,'cup',58,86,.95,0,10)
    for i in range(8):
        q=(t*.4+i/8)%1;x=60+8*math.sin(q*6+i*2);y=74-q*60;r=int(2+4*q);k=(np.hypot(X-x,Y-y)<r)&(BB<.32*(1-q));im[k]=(255,250,244)
    a=PH['im'].copy();s=screenim(t);x0,y0=int(PX0)+7,int(PY0)+8;fr=PH['front'][y0:y0+s.shape[0],x0:x0+s.shape[1]];q=a[y0:y0+s.shape[0],x0:x0+s.shape[1]];q[fr]=s[fr]
    fm=PH['front'];z=fm&(X>PX0+3)&(X<PX1-3)&(Y>PY0+3)&(Y<PY1-3)&~((X>=x0)&(X<x0+s.shape[1])&(Y>=y0)&(Y<y0+s.shape[0]));a[z]=(12,14,22);a[y0+3:y0+6,int((PX0+PX1)/2)-10:int((PX0+PX1)/2)+10][fr[3:6,s.shape[1]//2-10:s.shape[1]//2+10]]=(6,8,14)
    dx,dy=1.6*math.sin(t*1.3)*sway,2.2*math.sin(t*1.9+1)*sway;shadow(im,PH['m'],180+dx,300+dy,1.12,-6,16,.45,.75);put(im,a,PH['m'],180+dx,300+dy,1.12,-6);return im
# ------------------------------------------------ her
_fc={}
def bgc(seed,pal,gx,gy,gr=70):return bgd(pal,seed,(gx,gy,gr))
CAFE=bgc(5,'2a1838 44244c 663460 8e4a6a b86a70 dc9478 f6c490',240,120,90)
for i in range(16):                                         # soft lamps far behind her
    x,y,r=int(RN[i,0]*W),int(RN[i,1]*330),int(5+RN[i,2]*12);k=(np.hypot(X-x,Y-y)<r)&(BB<.5);CAFE[k]=np.minimum(255,CAFE[k].astype(int)+np.array([56,40,16])).astype(np.uint8)
CLIN=bgc(6,'0c2230 143444 1e4a5a 2e6674 4a8890 74aeb0 a8d4d0',60,120,90)
def face(t,bg,worry=.3,gaze=(0,0),smile=.1,eye=.95,pain=0.,y0=8,blink=True):
    f=FA[0];bl=blink and (t%2.6)>2.48;k=(round(worry,1),round(gaze[0]/.08),round(gaze[1]/.08),round(smile,1),bl,round(eye,1))
    if k not in _fc:
        q=paint(f['im'],f['P'],f['face'],.08 if bl else round(eye,1),worry,(round(gaze[0]/.08)*.08,round(gaze[1]/.08)*.08),1.,0.,smile,0.,.2);o=(cv2.dilate(f['m'].astype(np.uint8),np.ones((3,3)))>0)&~f['m'];_fc[k]=(q,o)
    q,o=_fc[k];q=q
    if pain>0:                                              # a throb on one side of the head
        P=f['P'];d=np.hypot((P[...,0]-.040)/.040,(P[...,1]-.790)/.034);z=f['m']&(d<1.25)&(BB<np.clip(1.25-d,0,1)*pain);q=q.copy();q[z]=(q[z]*.42+np.array([246,52,60])*.58).astype(np.uint8)
    im=bg.copy();dy=int(round(1.6*math.sin(t*2)))+y0;m=np.roll(f['m'],dy,0);m[:dy]=False;im[np.roll(o,dy,0)&(Y>dy)]=(20,12,30);im[m]=np.roll(q,dy,0)[m];return im
PAINP=(118,142)
_ef={}
def eyeclose(t):
    """one eye, close; the zigzag is mirrored in it"""
    f=FA[1];g=.10*math.sin(t*1.3);k=round(g/.05)
    if k not in _ef:_ef[k]=paint(f['im'],f['P'],f['m'],1.,.1,(k*.05,0),1.)
    return _ef[k].copy()
EP=lambda P,x,y:np.unravel_index(np.argmin((P[...,0]-x)**2+(P[...,1]-y)**2),P.shape[:2])[::-1]
EYC=EP(FA[1]['P'],.0305,.7655)
# ------------------------------------------------ head from behind, brain inside
HB_,BR,BC=BK_
XB=bgd('060a1c 0a1230 101c46 18295c 223a74',4,(150,230,120))
def ghost(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;m=d['m'];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);v=ramp(np.clip(g*.75,0,.99),hx('081232 0e2150 143470 1c4e92 2a70b2 46a0d0 86d8ee'),.8);v[e]=(120,226,250);return v,m
GH=ghost(HB_)
_z=BR['P'][BR['m']];OCC=np.array([_z[_z[:,2]<_z[:,2].min()+.012][:,0].mean(),.800,_z[:,2].min()])
def bd(d):q=np.linalg.norm((d['P']-OCC)*np.array([1,1.05,1.]),axis=-1);q[~d['m']]=9;return q
DB,DC=bd(BR),bd(BC);NB=noise(H,W,5,12)*.0035
def wavebrain(d,D_,f,t,w=.016):
    """f = how far the front has travelled (m). ahead: normal; at the front: bright; behind: quiet and dusky"""
    im=d['im'].copy();q=f-(D_+NB);g=(im@np.array([.3,.59,.11]))[...,None];bh=d['m']&(q>0);k=np.clip(q/.02,0,1)*np.clip(1-(q-.075)/.05,0,1);kk=(k*.62)[...,None];c=im*(1-kk)+(g*np.array([.60,.62,1.0])*.78)*kk;im[bh]=c[bh].astype(np.uint8)
    fr=d['m']&(q>-w)&(q<w*.7);l=np.clip(1-np.abs(q)/w,0,1);z=fr&(BB<l*1.5);gg=g[...,0]/255.;c=ramp(np.clip(.35+.65*gg*l+.25*l,0,.99),hx('7a2a10 c85a18 f59a28 ffd35c fff0a8 ffffff'),.8);im[z]=c[z];return im
def xhead(t,f):
    im=XB.copy();a,m=GH;k=m&(BB<.62);im[k]=a[k];b=wavebrain(BR,DB,f,t);e=(cv2.dilate(BR['m'].astype(np.uint8),np.ones((5,5)))>0);im[e]=(12,14,40);im[BR['m']]=b[BR['m']];return im
def closebrain(t,f):
    im=XB.copy();b=wavebrain(BC,DC,f,t,.013);e=(cv2.dilate(BC['m'].astype(np.uint8),np.ones((3,3)))>0);im[e]=(20,8,30);im[BC['m']]=b[BC['m']];return im
# ------------------------------------------------ inside the cortex: cells above, a vessel below
VT0,VB0=352,404                                              # lumen (same width all the time)
def soma(im,x,y,s,pal,lin,ap,seed):
    r=np.random.default_rng(seed);D=[]
    pts=bez([(x,y-s),(x+r.uniform(-7,7),(y+ap)/2),(x+r.uniform(-10,10),ap)],16);D.append((pts,max(2,s*.42)))
    for i in range(3):j=5+3*i;sd=1 if i%2 else -1;p=pts[j];D.append((bez([p,(p[0]+sd*r.uniform(8,15),p[1]-r.uniform(5,12)),(p[0]+sd*r.uniform(14,26),p[1]-r.uniform(16,30))],9),1.6))
    for sd in(-1,1):D.append((bez([pts[-1],(pts[-1][0]+sd*7,ap-7),(pts[-1][0]+sd*r.uniform(12,20),ap-r.uniform(12,20))],8),1.6));D.append((bez([(x+sd*s*.6,y+s*.6),(x+sd*s*1.7,y+s*1.0),(x+sd*s*r.uniform(2.2,3.2),y+s*r.uniform(1.5,2.4))],9),2.2));D.append((bez([(x+sd*s*.3,y+s*.8),(x+sd*s*.9,y+s*1.8),(x+sd*s*r.uniform(1.,1.6),y+s*r.uniform(2.6,3.4))],9),1.8))
    D.append((bez([(x,y+s*.8),(x+r.uniform(-4,4),y+s*3),(x+r.uniform(-8,8),y+s*5)],10),1.4))
    for p,w in D:cv2.polylines(im,[np.round(p).astype(np.int32)],False,lin,int(round(w))+3)
    for p,w in D:cv2.polylines(im,[np.round(p).astype(np.int32)],False,tuple(int(c) for c in pal[4]),int(round(w))+1)
    for p,w in D[:1]+D[4:]:cv2.polylines(im,[np.round(p-np.array([1,0])).astype(np.int32)],False,tuple(int(c) for c in pal[6]),1)
    x0,x1,y0,y1=max(0,int(x-2*s)),min(W,int(x+2*s)),max(0,int(y-2*s)),min(H,int(y+2*s));U,V=(X[y0:y1,x0:x1]-x)/s,(Y[y0:y1,x0:x1]-y)/s
    wd=np.clip(.30+.52*(V+1.1)/2,.1,.95)*np.sqrt(np.clip(1-((V-.0)/1.12)**4,0,1));q=np.abs(U)/np.maximum(wd,.05);k=q<1;o=q<1+2./s/np.maximum(wd,.2);sub=im[y0:y1,x0:x1];sub[o&(np.abs(V)<1.2)]=lin;v=.50-.30*U-.26*V+.05*n2[y0:y1,x0:x1];z=ramp(np.clip(v,0,.99),pal,.8);sub[k]=z[k]
    e=np.hypot(U+.0,(V-.28))<.36;sub[e]=lin;e=np.hypot(U,V-.28)<.29;sub[e]=pal[2];e=np.hypot(U+.08,V-.20)<.13;sub[e]=pal[8]
def cortex(mode):
    PAL=dict(n=('120820 24103a 3a1c56 543072 72488e 9468a8 b890c4 dabce0 f6e6f8','1a0a26 2e1436 44204a 5c3060',(18,6,26)),f=('6a2408 a84410 e07a1c f8a834 ffcc58 ffe48c fff4c0 fffce8 ffffff','4a1c30 6a2c34 8c4434 ac6438',(70,20,16)),q=('080c1e 101830 1a2644 26365a 364a70 4a6088 66809e 8ea6ba c0d0da','0a1020 10182c 182238 202e46',(6,8,18)))[mode]
    p=hx(PAL[0]);im=ramp(np.clip(.42+.16*n3*.5+.12*n26+.05*n1,0,.99),hx(PAL[1]),.9).copy();r=np.random.default_rng(2)
    for i in range(130):                                   # fine fibres
        x,y=r.uniform(0,W),r.uniform(20,330);a=r.normal(0,1.6);q=bez([(x,y),(x+r.uniform(-14,14),y+18),(x+r.uniform(-24,24),y+r.uniform(24,50))],8);cv2.polylines(im,[q.astype(np.int32)],False,tuple(int(c) for c in p[2+(i%2)]),1)
    N=[(38,150,11),(104,128,10),(172,156,11),(238,132,10),(286,160,10),(8,232,13),(72,248,15),(142,236,14),(206,254,15),(268,240,14),(40,312,12),(112,320,12),(182,322,12),(246,318,12)]
    for i,(x,y,s) in enumerate(N[:5]):soma(im,x,y,s,p,PAL[2],42+(i*17)%30,i)
    for i,(x,y,s) in enumerate([(30,486,13),(92,500,14),(150,482,13),(214,502,14),(272,486,13)]):soma(im,x,y,s,p,PAL[2],434+(i*5)%9,60+i)
    for i,(x,y,s) in enumerate(N[5:]):soma(im,x,y,s,p,PAL[2],(60 if i<5 else 160)+(i*23)%40,20+i)
    return im
def vesselwall(im,q):
    """wall, layered; q quiet tint. the opening never narrows"""
    s=X
    for up in(1,0):
        e=VT0+2.5*np.sin(X/37.) if up else VB0+2.5*np.sin(X/37.);d=(e-Y) if up else (Y-e);k=(d>0)&(d<6);c=(s/26+.5*(1-up))%1;v=.62+.2*np.cos((c-.5)*2*np.pi)-.06*d+.03*n2;z=ramp(np.clip(v,0,.99),hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6'),.7);im[k]=z[k];nu=k&(np.abs(c-.5)<.2)&(np.abs(d-3.2)<1.7);im[nu]=(96,40,104);im[k&(c<.05)]=(96,20,40)
        k=(d>=6)&(d<8);im[k]=(255,214,160);k=(d>=8)&(d<20);w=np.sin(d*1.2+1.5*np.sin(s*.07)+n7*.6);z=ramp(np.clip(.47+.24*w+.06*n2-.012*(d-8),0,.99),hx('2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8'),.7);im[k]=z[k];im[(d>=20)&(d<21.5)]=L
    k=(Y>VT0+2.5*np.sin(X/37.))&(Y<VB0+2.5*np.sin(X/37.));r=(Y-378-2.5*np.sin(X/37.))/26;z=ramp(np.clip(.62-.44*np.abs(r)**1.7+.05*n3,0,.99),hx('2a0612 4a0c1a 741a26 9c2c34 c44a46'),.9);im[k]=z[k]
CX={k:cortex(k) for k in 'nfq'}
for k in CX:vesselwall(CX[k],0)
RBS=[M.rbc(),M.rbc(lev=1)]
def rbcs(im,phase,dens,t,y0=378,hw=20,n=40):
    for i in range(n):
        if RN[i,3]>dens:continue
        l=RN[i,1]*2-1;x=(RN[i,0]*380+phase*(1.15-.45*abs(l)))%380-40;y=y0+l*hw+2.5*math.sin(x/37.)+1.2*math.sin(t*3+i);a=t*1.2*(RN[i,4]-.5)*3+i
        cell(im,x,y,8.5-1.5*RN[i,5],a,.42+.5*abs(math.sin(i*1.7+phase*.01)))
def cell(im,x,y,r,a,fl,pal=((70,8,18),(190,34,40),(232,74,64),(255,160,140))):
    c=(int(x),int(y));R_=(max(2,int(r)),max(2,int(r*fl)));g=math.degrees(a)
    if not(-14<x<W+14 and -14<y<H+14):return
    cv2.ellipse(im,c,(R_[0]+1,R_[1]+1),g,0,360,L,-1);cv2.ellipse(im,c,R_,g,0,360,pal[1],-1);cv2.ellipse(im,(c[0]-1,c[1]-1),(max(1,R_[0]-2),max(1,R_[1]-2)),g,0,360,pal[2],-1);cv2.ellipse(im,c,(max(1,int(R_[0]*.45)),max(1,int(R_[1]*.42))),g,0,360,pal[0] if fl<.6 else pal[1],-1);im[max(0,min(H-1,c[1]-R_[1]//2-1)),max(0,min(W-1,c[0]-2))]=(255,214,200)
def bead(im,x,y,r=6,pal='5a3004 9a5a0a d8921c f8c840 ffe88c fffbe0'):bbl(im,x,y,r,pal)
_bc={}
def bbl(im,x,y,r,pal):
    r=int(r);k=(r,pal)
    if k not in _bc:
        z=np.zeros((2*r+5,2*r+5,3),np.uint8);yy,xx=np.mgrid[-r-2:r+3,-r-2:r+3]/float(r);d=np.hypot(xx,yy);v=.62-.36*xx-.40*yy-.18*d*d;q=ramp(np.clip(v,0,.99),hx(pal),.7);z[:]=L;m=d<1+1.3/r;z[d<1]=q[d<1];z[np.hypot(xx+.35,yy+.4)<.22]=(255,255,255);_bc[k]=(z,m)
    z,m=_bc[k];x0,y0=int(x)-r-2,int(y)-r-2;h=2*r+5;a,b=max(0,-x0),max(0,-y0);c,d=min(h,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a or d<=b:return
    s=im[y0+b:y0+d,x0+a:x0+c];mm=m[b:d,a:c];s[mm]=z[b:d,a:c][mm]
# ------------------------------------------------ the stack
S_=88.;_R=None
def _nv(yaw,pitch):
    y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
RV=_nv(-20,15);pj=lambda p:(lambda q:np.stack([q[...,0]*S_,-q[...,1]*S_],-1))(np.asarray(p,float)@RV.T)
def ftex(w,h,pal,g,seed):
    yy,xx=np.mgrid[0:h,0:w].astype(float);v=g+.05*noise(h,w,2,seed)+.04*noise(h,w,.8,seed+1);e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));v+=np.where((e<4)&((yy<4)|(xx<4)),.24,0)-np.where((e<4)&~((yy<4)|(xx<4)),.20,0);return ramp(np.clip(v,0,.99),hx(pal),.7).copy()
def quad(im,m,tex,o,a,b):
    """texture with corner o, x axis to a, y axis to b"""
    h,w=tex.shape[:2];A=cv2.getAffineTransform(np.float32([[0,0],[w,0],[0,h]]),np.float32([o,a,b]));q=cv2.warpAffine(np.dstack([tex,np.full((h,w),255,np.uint8)]),A,(im.shape[1],im.shape[0]),flags=0,borderValue=(0,0,0,0));k=q[...,3]>0;im[k]=q[...,:3][k];m[k]=True
BPAL=dict(aura='140a34 261458 3c2280 5636a6 7450c8 9474e0 b49cf0 d2c4f8',pill='3c0620 640e34 901c4c b83066 d64e82 ea789e f6a4bc fccad8',base='0a1020 141c32 202a46 303c5c 444f72 5c688a 7a86a4 9ca6be')
BSZ=dict(aura=(2.1,.60,1.0),pill=(2.1,.60,1.0),base=(2.6,.50,1.3))
def block(n,front):
    """front = texture (h,w,3) drawn already"""
    w,h,d=BSZ[n];im=np.zeros((170,300,3),np.uint8);m=np.zeros((170,300),bool);c=np.array([150.,85.]);q=lambda x,y,z:(pj((x*w/2,y*h/2,z*d/2))+c);tw,th,td=int(w*S_),int(h*S_),int(d*S_);p=BPAL[n]
    quad(im,m,ftex(tw,td,p,.82,1),q(-1,1,-1),q(1,1,-1),q(-1,1,1));quad(im,m,ftex(td,th,p,.26,2),q(1,1,1),q(1,1,-1),q(1,-1,1));quad(im,m,front,q(-1,1,1),q(1,1,1),q(-1,-1,1))
    o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=L;m|=o;return im,m
def front(n,txtv,t=0.):
    w,h,d=BSZ[n];w,h=int(w*S_),int(h*S_);f=ftex(w,h,BPAL[n],.52,3)
    if n=='base':txt(f,(w//2+1,h//2+2),txtv,VT(32),(8,10,20),'mm');txt(f,(w//2,h//2),txtv,VT(32),(226,234,246),'mm');return f
    cv2.rectangle(f,(7,7),(66,h-8),(14,8,28),-1)
    if n=='aura':
        s=f[8:h-8,8:66].copy();q=np.full((h-16,58,3),(20,12,40),np.uint8);aura(q,t,36,(h-16)//2,17,1.,0.,250,5,False);f[8:h-8,8:66]=q
    else:
        a=PR['coc'];z=cv2.resize(a['im'],(56,38),interpolation=cv2.INTER_AREA);mm=cv2.resize(a['m'].astype(np.uint8),(56,38),interpolation=0)>0;q=f[(h-38)//2:(h-38)//2+38,9:65];q[mm]=z[mm]
    txt(f,(76+1,h//2+2),txtv,VT(48),(20,6,24),'lm');txt(f,(76,h//2),txtv,VT(48),(255,250,240),'lm');return f
BHT=BSZ['aura'][1]*S_*math.cos(math.radians(15));BASEY=402
PILLB=block('pill',front('pill','PILL'));BASEB=block('base',front('base','STROKE RISK'))
SBG=bgd('080a1a 0e1330 172046 22305e 30447a 44609a',9,(150,330,90))
_g=face(0,np.zeros((H,W,3),np.uint8),.3);_gm=_g.any(-1);_gv=ramp(np.clip((_g@np.array([.3,.59,.11]))/255*.72,0,.99),hx('0a1030 101c4a 182c66 224484 2e64a4'),.8);_k=_gm&(BB<.5);SBG[_k]=_gv[_k]
def rack(im,t):
    for x in(38,262):
        cv2.rectangle(im,(x-5,0),(x+5,BASEY+20),L,-1);z=(np.abs(X-x)<4)&(Y<BASEY+20);v=ramp(np.clip(.62-.09*(X-x)+.05*n2,0,.99),hx('1a2030 343e54 566278 7a889c 9caabc d6e0e8'),.7);im[z]=v[z]
    for i in range(9):
        y=int(BASEY-27-i*BHT-BHT/2+6)
        for x in(38,262):cv2.circle(im,(x,y),2,(20,24,36),-1)
        for x in range(48,252,9):
            if y>0:im[y:y+1,x:x+5]=(96,122,170)
SLOT=lambda i:BASEY-(BSZ['base'][1]*S_*math.cos(math.radians(15))/2)-BHT*(i+.5)+1
def stack(t,ya=None,yp=None,glow=0.):
    """ya, yp = lift in px above their seat (None = not there)"""
    im=SBG.copy();rack(im,t)
    for i in range(26):
        q=(t*.05+RN[i,0])%1;x=int(RN[i,1]*W);y=int((1-q)*H);im[y:y+1,x:x+1]=(120,170,220) if y<H else 0
    put(im,*BASEB,150,BASEY,1.)
    for n,l,i in(('aura',ya,0),('pill',yp,1)):
        if l is None:continue
        a,m=block('aura',front('aura','AURA',t)) if n=='aura' else PILLB;y=SLOT(i)-l
        if y<-90:continue
        if n=='aura' and glow>0:e=(cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0);put(im,np.full_like(a,(196,150,255)),e,150,y,1.,0,glow)
        put(im,a,m,150,y,1.)
    return im
