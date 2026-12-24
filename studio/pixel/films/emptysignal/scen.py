"""drawing: the pump table, the gland, the order book, the ring, the warning tiles"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptysignal']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/emptysignal/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HK,BAB,CLN,GL,PR,FC=pk('hook'),pk('baby'),pk('clin'),pk('gland'),pk('props'),pk('face')
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;GR=(20,150,138);AM=(255,206,96);ICEC=(60,150,220)
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
def paste(im,a,m,x,y,al=1.,tint=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def resz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def shadow(im,x,y,rx,ry,k=.7,d=.5):e=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(DZ<k);im[e]=u8(im[e]*d)
def glow(im,x,y,r,k,col=AM):
    if k<=0:return
    d=np.hypot(X-x,Y-y)/r;q=DZ<k*np.clip(1-d,0,1)**1.2;im[q]=u8(im[q]*.5+np.array(col)*.5)
RR=np.random.default_rng(7).random((400,5))
def dust(im,t,n=22,col=(255,226,170)):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
def _drop(r):
    """a milk pearl"""
    n=int(r*2+5)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);kit._b(q,n//2,n//2,r,hx('8a7cb4 b8aed0 e0d8ea f8f4f0 ffffff ffffff'),(58,34,84));return q,(q!=(1,2,3)).any(-1)
PEA={r:_drop(r) for r in(2.2,3.0,4.0,5.2,7.0)}
def pearl(im,x,y,r=3.0):a,m=PEA[r];paste(im,a,m,x-m.shape[0]//2,y-m.shape[0]//2)
def kf(K,t):return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
# ---------------------------------------------------------------- score
def lvl(L):return (70,214,160) if L<.42 else (255,190,70) if L<.68 else (255,78,84)
def hud(v,t,L,q=1.,hit=0.):
    """SWELLING bar across the top"""
    y0=int(lp(-40,24,cl(q)))
    if y0<-30:return
    x0,x1=12,VW-12;h=30;dy=int(round(hit*3*math.sin(t*60)));y0+=dy;c=lvl(L);a=max(0,y0-2);v[a+3:y0+h+5,x0+1:x1+3]=(8,5,14);v[a:y0+h+2,x0-2:x1+2]=(232,222,208);v[max(0,y0):y0+h,x0:x1]=(22,14,36)
    if y0<0:return
    txt(v,(x0+8,y0+15),'SWELLING',VT(32),(255,232,222),'lm');n=13;w=9;xs=x1-6-n*w
    for i in range(n):
        on=i/n<L-.02;v[y0+7:y0+h-7,xs+i*w:xs+i*w+w-2]=lvl(.3 if i<5 else .6 if i<9 else 1.) if on else (58,44,74)
        if on:v[y0+7:y0+9,xs+i*w:xs+i*w+w-2]=(255,240,230)
# ---------------------------------------------------------------- table with the pump
P_T=HK['pt'];DX_,DY_=P_T['dial'];DR=P_T['dr'];LMX,LMY=P_T['lamp'];SWX,SWY=P_T['sw'];BM_=HK['bot']['m'];BI=HK['bot']['im'].astype(float);_ys,_xs=np.nonzero(BM_);BY0,BY1,BX0,BX1=_ys.min(),_ys.max(),_xs.min(),_xs.max();BCX=(BX0+BX1)/2
_bl=(BI@np.array([.3,.59,.11]))/255.;_mk=ramp(np.clip(.30+1.05*_bl,0,.99),hx('7468a0 a498c4 cec4dc eae4ea fbf7f0 ffffff'),.8).astype(float)
_ed=BM_&~(cv2.erode(BM_.astype(np.uint8),np.ones((3,3)))>0)
def bottle(im,t,L,stream=0.):
    k=BM_;im[k]=u8(im[k]*.55+BI[k]*.30+np.array([26,38,56]));y=BY1-3-(BY1-BY0-30)*L
    m=k&~_ed&(Y>y+1.*np.sin(X*.4+t*5));
    if L>.01:im[m]=u8(_mk[m]);e=k&(np.abs(Y-y)<1.6);im[e]=(255,253,246)
    im[_ed]=(150,190,230);q=k&(np.abs(X-BX0-9)<2)&(Y>BY0+30)&(Y<BY1-12)&(DZ<.7);im[q]=(250,252,255)
    for i in range(4):yy=int(BY1-14-i*13);im[yy:yy+1,int(BX1-16):int(BX1-6)]=(70,90,140)
    if stream>0:
        for i in range(6):
            u=(t*2.6+i/6)%1
            if RR[i+int(t*2.6+i/6)%40,0]<stream:yy=lp(BY0+12,y,u*u);pearl(im,BCX+2,yy,3.0) if yy<y else None
def dial(im,t,g,lamp=0,hit=0.):
    """E .. F, and a red zone past F. g 0 empty, 1 full, 1.3 over"""
    d=np.hypot(X-DX_,Y-DY_);k=d<DR-1;im[k]=u8(np.array([250,240,222])*(1-.10*(DZ[k][:,None]<.4)*((X-DX_+Y-DY_)[k][:,None]>8)));an=np.degrees(np.arctan2(DY_-Y,X-DX_));A=lambda g:205-g*177.
    z=k&(d>DR-7);u=(205-np.where(an<-100,an+360,an))/177.;im[z&(u>=0)&(u<1.0)]=(98,190,170);im[z&(u<.18)&(u>=0)]=(120,120,170);im[z&(u>=1.0)&(u<1.36)]=(226,50,70)
    for q in np.linspace(0,1.3,8):a=math.radians(A(q));cv2.line(im,(int(DX_+(DR-8)*math.cos(a)),int(DY_-(DR-8)*math.sin(a))),(int(DX_+(DR-3)*math.cos(a)),int(DY_-(DR-3)*math.sin(a))),(40,24,60),1)
    for s,q in(('E',.05),('F',.95)):a=math.radians(A(q));txt(im,(int(DX_+(DR-13)*math.cos(a))+1,int(DY_-(DR-13)*math.sin(a))+2),s,SK,(50,30,70),'mm')
    x,y=int(DX_),int(DY_)+12;cv2.circle(im,(x,y+2),4,(124,108,170),-1);cv2.fillPoly(im,[np.array([(x-4,y+1),(x,y-6),(x+4,y+1)])],(124,108,170))
    a=math.radians(A(g)+hit*3*math.sin(t*50));e=(int(DX_+(DR-9)*math.cos(a)),int(DY_-(DR-9)*math.sin(a)));cv2.line(im,(int(DX_),int(DY_)),e,(40,14,40),4);cv2.line(im,(int(DX_),int(DY_)),e,(226,40,66),2);cv2.circle(im,(int(DX_),int(DY_)),3,(40,24,60),-1)
    c=[(150,60,80),(60,236,160),(255,70,70)][lamp]
    if lamp:cv2.circle(im,(int(LMX),int(LMY)),5,c,-1);cv2.circle(im,(int(LMX)-1,int(LMY)-2),1,(255,255,250),-1);glow(im,LMX,LMY,20,.45,c)
def room(t,reach=0.,on=False,g=1.,L=0.,stream=0.,lamp=0,hit=0.,cold=0.,focus=0.):
    i=int(round(cl(reach)*3));fr=0 if i==0 else i+1
    if fr==0 and (t*.37)%1<.045:fr=1
    im=HK['her'][fr]['im'].copy()
    if on and i==0:q=HK['on'];im[q['m']]=q['im'][q['m']]
    if focus>0:
        b=cv2.resize(im[1::3,1::3],(W,H),interpolation=0) if focus>.5 else im;k=~HK['on']['fg'];im[k]=u8(b*(1-.52*focus))[k]
    dust(im,t);dial(im,t,g,lamp,hit)
    if on:
        for s in(-1,1):
            for j in range(3):
                a=2+j*4+int(t*20)%4;x=int(P_T['pump'][0]+s*(56+a));y=int(P_T['pump'][1]);cv2.ellipse(im,(x,y),(3+j*2,14+j*6),0,-60 if s>0 else 120,60 if s>0 else 240,(150,170,240),1)
    bottle(im,t,L,stream)
    if cold>0:a,m=COLDs;x=lp(-130,20,cold);shadow(im,x+62,386,60,8);paste(im,a,m,x,302)
    return im
COLDs=resz(PR['cold']['im'],PR['cold']['m'],.42)
# ---------------------------------------------------------------- the gland
PTH=pk('paths');LEN=[np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))] for p,_,_ in PTH]
TH=900;YG=np.mgrid[0:TH,0:W][0].astype(np.float32);DZG=np.tile(B8+.5,(TH//8+1,W//8+1))[:TH,:W]
_sy=np.zeros((TH,W),np.float32);_sr=np.ones((TH,W),np.float32)
_s0=GL[0]['sid']
SACC={n:(np.nonzero((_s0==n)&GL[0]['lum'])[1].mean(),np.nonzero((_s0==n)&GL[0]['lum'])[0].mean()) for n in range(30) if ((_s0==n)&GL[0]['lum']).any()}
for g_ in GL:
    a=np.zeros((TH,W),np.float32)
    for n,(x,y) in SACC.items():k=g_['sid']==n;a[k]=(YG[k]-y)/20.
    g_['sy']=a
def gland(t,s,fill=1.,flow=1.,oy=0,jam=0.,glo=0.,throb=1.):
    """s swelling 0..1, fill of the sacs, flow = share of the pipe that carries milk, jam 0..1 backs it up above the narrow place"""
    p=max(0,math.sin(t*5.2))**2*.07*throb*(s>.3);i=int(np.clip(round((s+p)*7),0,7));g=GL[i];sl=slice(oy,oy+H);im=g['im'][sl].copy();lum=g['lum'][sl];sid=g['sid'][sl];u=g['u'][sl];d=g['d'][sl];ml=g['ml'][sl];yy=YG[sl]
    sac=sid>=0;f=fill+.05*np.sin(t*2.4+sid*1.7);k=lum&sac&(g['sy'][sl]>1.08-2.16*f+.05*np.sin(X*.5+t*4));im[k]=ml[k]
    k2=lum&sac&~k;im[k2]=u8(im[k2]*.72)
    fu=float(ss(flow,.52,.64));al=np.where(yy<498+3*np.sin(X*.8),max(fu,jam),fu*(1-jam));dt=DZ<al;duct=lum&~sac&dt;im[duct]=ml[duct];fr=((u-t*lp(64,22,jam)+3*np.sin(d*.8))/30.)%1;w=duct&(fr<.16)&(d<-2.6);im[w]=u8(ml[w]*np.array([.86,.84,.95]))
    k=lum&~sac&~duct;im[k]=u8(im[k]*.70)
    if fu*(1-jam)<.9:                                    # only pearls get through
        for n_,(p,r0,r1) in enumerate(PTH):
            Lp=LEN[n_];o=(t*lp(46,26,jam))%27
            for q in np.arange(o,Lp[-1],27):
                x=np.interp(q,Lp,p[:,0]);y=np.interp(q,Lp,p[:,1])-oy
                if y<-8 or y>H+8 or (jam>.5 and y+oy<498):continue
                rr=lp(np.interp(q,Lp,r0),np.interp(q,Lp,r1),s)*.80;pearl(im,x,y,max([z for z in PEA if z<=max(rr,2.2)]))
    if glo>0:k=(sac&lum)&(DZ<.55*glo*(.6+.4*np.sin(t*6+sid)));im[k]=u8(im[k]*.4+np.array([255,236,190])*.6)
    if s>.5:
        k=(DZ<.16*(s-.4)*(1+.5*math.sin(t*5.2)))&g['cus'][sl];im[k]=u8(im[k]*.6+np.array([255,90,50])*.4)
    return im
def gview(t,s,cx,cy,z,over=None,**kw):
    oy=int(np.clip(cy-260,0,TH-H));im=gland(t,s,oy=oy,**kw)
    if over:over(im,oy)
    return view(im,cx,cy-oy,z)
def arrow(im,x,y,dx,dy,s=1.,col=(255,214,90)):
    n=math.hypot(dx,dy);a=np.array([dx/n,dy/n]);b=np.array([-a[1],a[0]]);p=np.array([x,y]);P=np.array([p-a*34*s+b*7*s,p-a*14*s+b*7*s,p-a*14*s+b*16*s,p,p-a*14*s-b*16*s,p-a*14*s-b*7*s,p-a*34*s-b*7*s]).round().astype(np.int32);cv2.fillPoly(im,[P],col);cv2.polylines(im,[P],True,(40,8,24),2);cv2.line(im,tuple(P[0]),tuple(P[1]),(255,246,200),1)
# ---------------------------------------------------------------- the order book
INK=(56,34,72)
BKa,BKm=resz(PR['book']['im'],PR['book']['m'],.85)
def book(t,stampq=-1.,more=0.):
    im=gland(t,.55,1.,.6,oy=330,jam=.3);im=u8(im*np.array([.40,.36,.50]));bx,by=27,126;paste(im,np.zeros(BKa.shape,np.uint8)+np.array([10,4,18],np.uint8),BKm,bx+6,by+8,.8);paste(im,BKa,BKm,bx,by)
    L0,R0=46,160;yt=by+17
    txt(im,(L0,yt),'FEEDS',VT(32),INK);txt(im,(R0,yt),'ORDER',VT(32),INK);im[yt+29:yt+31,L0:L0+88]=(190,60,80);im[yt+29:yt+31,R0:R0+86]=(190,60,80)
    for j in range(5):
        y=yt+52+j*22;im[y:y+1,L0:L0+88]=(178,166,186);im[y:y+1,R0:R0+86]=(178,166,186)
        if j<2:
            for k in range(3):x=L0+10+k*24;cv2.line(im,(x-4,y-10),(x,y-5),(24,130,110),2);cv2.line(im,(x,y-5),(x+7,y-15),(24,130,110),2)
            for k in range(2):pearl(im,R0+12+k*22,y-9,5.2)
    if stampq>.0:
        cx,cy=L0+44,yt+118;P=cv2.boxPoints(((cx,cy),(90,36),-7)).astype(np.int32);cv2.polylines(im,[P],True,(206,30,52),3);z=np.zeros((60,130,3),np.uint8);txt(z,(65,30),'EMPTY',VT(48),(255,255,255),'mm');A=cv2.getRotationMatrix2D((65,30),7,.88);A[0,2]+=cx-65;A[1,2]+=cy-30;w=cv2.warpAffine(z,A,(W,H),flags=0)[...,0]>120;im[w]=(206,30,52)
    if more>0:
        txt(im,(R0,yt+84),'MORE'[:int(more*7)],VT(48),(206,30,52))
        for k in range(int(ss(more,.35,1.)*8)):pearl(im,R0+10+(k%4)*22,yt+136+(k//4)*16,7.0)
    if stampq>-.35:
        s=PR['stamp'];a,m=resz(s['im'],s['m'],.92);q=stampq;yy=lp(-80,0,ss(q,-.30,.0)) if q<0 else 0 if q<.12 else -170*ss(q,.12,.42);xx_=0 if q<.12 else 70*ss(q,.12,.42)
        if q<.42:paste(im,a,m,L0-30+xx_,yt+18+yy)
    return im
# ---------------------------------------------------------------- the circle
_h=HK['on']['im'];_ym,_xm=np.nonzero(HK['on']['m']);_sl=(slice(_ym.min(),_ym.max()+1),slice(_xm.min(),_xm.max()+1));_pi=_h.copy();dial(_pi,0.,.0,1)
ICO=[resz(_pi[_sl],HK['on']['m'][_sl],.52),resz(PR['book']['im'],PR['book']['m'],.21)]
def ring(v,t,q,lap,brk=-1.):
    """pump > order > milk > swelling, spinning; brk = seconds since it snapped"""
    cx,cy,R=VW//2,206,84;u=ss(q,0,.2)
    if u<=0:return
    for i in range(72):
        a=i/72*2*math.pi-math.pi/2
        if min(abs((i/18)-round(i/18)),1)<.24:continue
        if i/72>u:break
        x,y=cx+R*math.cos(a),cy+R*math.sin(a);hot=((lap-i/72)%1)<.20
        if brk>0:s=RR[i];x+=math.cos(a)*brk*(60+120*s[0])+ (s[1]-.5)*60*brk;y+=math.sin(a)*brk*(40+90*s[2])+330*brk*brk
        if 0<=y<VH and 0<=x<VW:cv2.circle(v,(int(x),int(y)),7,(24,8,30),-1);cv2.circle(v,(int(x),int(y)),5,(255,214,96) if hot else (196,60,84),-1);cv2.circle(v,(int(x)-1,int(y)-2),1,(255,250,220),-1)
    for j in range(4):
        a=j*math.pi/2-math.pi/2;x,y=cx+R*math.cos(a),cy+R*math.sin(a);on=((lap-j/4)%1)<.16;r=29+3*on
        if brk>0:s=RR[90+j];x+=math.cos(a)*brk*110;y+=math.sin(a)*brk*60+300*brk*brk*(1+.4*s[0])
        x,y=int(x),int(y);d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);v[d<r+3]=(24,8,30);v[d<r+1]=(255,214,96) if on else (240,226,206);v[d<r-1]=(58,30,84)
        if j<2:p,m=ICO[j];paste(v,p,m,x-m.shape[1]//2,y-m.shape[0]//2)
        elif j==2:
            for dx,dy,rr in((-9,5,7.),(9,4,7.),(0,-8,7.)):pearl(v,x+dx,y+dy,rr)
        else:
            for dx,dy,rr in((-8,-6,11),(9,-4,10),(0,9,11)):kit._b(v,x+dx,y+dy,rr*(1+.10*on),hx('5a0814 9c1822 d43a34 f6825e fed0b0'),(44,2,12))
# ---------------------------------------------------------------- faces and bubbles
_kb=BAB['im'][0].copy();_kb[:, 90:230]=_kb[:, 262:263]
_a=cv2.GaussianBlur(cv2.resize(_kb,(W,H),interpolation=1),(0,0),6).astype(float)*np.array([.8,.8,.95]);BGF=u8(np.floor(_a/22+DZ[...,None])*22)
def her(t,eye=.92,worry=.8,gaze=(0,0),smile=.1,dy=0):
    d=FC
    if (t*.41)%1<.05:eye=.06
    a=paint(d['im'],d['P'].astype(float),d['face'],eye,worry,gaze,1.,0.,smile,0.,.12);a=u8(a*np.array([.90,.84,.92]));m=d['m'];im=BGF.copy();b=int(round(1.2*math.sin(t*2.2)))+dy;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)));A=np.float32([[1,0,0],[0,1,b]]);o=cv2.warpAffine(o,A,(W,H),flags=0)>0;m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;a=cv2.warpAffine(a,A,(W,H),flags=0);im[o]=(14,10,24);im[m]=a[m];return im
def bubble(v,q,x,y,s,left=True):
    """what everyone says"""
    u=ss(q,0,.12)
    if u<=0:return
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+18;h=36;x0=x if left else x-w;hh=max(4,int(h*u));y0=y+(h-hh)//2+int(2*math.sin(q*9))
    P=np.array([(x0+16,y0+hh-2),(x0-2,y0+hh+14),(x0+32,y0+hh-2)]) if left else np.array([(x0+w-16,y0+hh-2),(x0+w+2,y0+hh+14),(x0+w-32,y0+hh-2)]);cv2.fillPoly(v,[P+[2,3]],(12,8,20));cv2.rectangle(v,(x0+3,y0+4),(x0+w+3,y0+hh+4),(12,8,20),-1);cv2.fillPoly(v,[P],(255,250,238));cv2.rectangle(v,(x0,y0),(x0+w,y0+hh),(30,18,44),2);cv2.rectangle(v,(x0+1,y0+1),(x0+w-1,y0+hh-1),(255,250,238),-1);cv2.polylines(v,[P[[0,1,2]]],False,(30,18,44),1)
    if u>.9:txt(v,(x0+w//2+1,y0+hh//2),s,VT(32),(44,24,60),'mm')
# ---------------------------------------------------------------- props on a night table
TBL=HK['bot']['im'][357:425,118:].copy()
def _bench(pal,seed,g):
    im=bgd(pal,seed,g);im[330:]=cv2.resize(TBL[:66],(W,190),interpolation=0);im[328:330]=(24,10,30);return im
BCOLD=_bench('081634 0e2450 163872 225298 3874b8 66a2d8',3,(150,230,110));BTAB=_bench('0c1a34 12304a 1a4a60 28707c 48989a 84c4b8',5,(150,220,110));BABX=_bench('1c0e30 2e1848 462664 623a80 8454a0 aa7cc0',7,(150,230,120))
CP=resz(PR['cold']['im'],PR['cold']['m'],.86)
FRO=[(RR[i,0]*230+35,RR[i,1]*110+215) for i in range(40)]
def cold(t,q):
    im=BCOLD.copy();u=ss(q,0,.22);y=int(lp(-120,176,u*u));shadow(im,155,366,112*u+4,16);paste(im,*CP,26,y)
    if q>.22:
        for i in range(26):
            a,b,c_,d,e=RR[i+40];p=(t*(.5+.5*b)+a)%1;x=int(30+c_*240+10*math.sin(t*2+d*6));yy=int(270-110*p);k=(np.hypot((X-x)/ (6+16*p),(Y-yy)/(4+7*p))<1)&(DZ<.30*(1-p));im[k]=u8(im[k]*.45+np.array([220,240,255])*.55)
        for i,(x,yy) in enumerate(FRO[:18]):
            if math.sin(t*5+i*2.1)>.2:x,yy=int(x),int(yy-22);im[yy-2:yy+3,x]=(255,255,255);im[yy,x-2:x+3]=(255,255,255)
    return im
def tablet(t,q):
    im=BTAB.copy();u=cl(q/.24);y=lp(-170,216,u*u);b=-abs(math.sin((q-.24)*16))*16*math.exp(-(q-.24)*7) if q>.24 else 0;shadow(im,155,374,20+70*u,8+10*u);c=PR['tab'];paste(im,c['im'],c['m'],65,y+b)
    if q>.24:
        for r in(0,.16):p=(q-.24-r)*1.6
        for r in(0,.2):
            p=(q-.24-r)/.8
            if 0<p<1:cv2.ellipse(im,(150,340),(int(60+110*p),int(20+36*p)),0,0,360,(150,236,214),2)
    return im
def leafc(v,x,y,top,s,q,w=84,h=88,rot=0):
    u=ss(q,0,.14)
    if u<=0:return
    y=int(y-(1-u)*70);x=int(x);v[max(0,y+4):y+h+4,x+4:x+w+4]=(10,6,18);v[max(0,y-2):y+h+2,x-2:x+w+2]=(30,16,34)
    if y<0:return
    v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+26,x:x+w]=(206,56,72);txt(v,(x+w//2+1,y+13),top,VT(32),(255,244,224),'mm');txt(v,(x+w//2+1,y+58),s,VT(48),(44,24,60),'mm')
    for i in(14,w-18):v[max(0,y-6):y+6,x+i:x+i+4]=(220,226,236)
def abx(t):
    im=BABX.copy();c=PR['abx'];shadow(im,110,378,96,14);a,m=resz(c['im'],c['m'],1.12);paste(im,a,m,-8,158);dust(im,t,16,(230,200,255))
    for j in range(4):im[int(268+j*9):int(270+j*9),84:(142 if j%2 else 126)]=(150,130,160)
    return im
def germ(im,x,y,a,t,s=1.,col=0):
    p=[(-13*s,0),(0,2.5*s*math.sin(t*5)),(13*s,0)];R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]);q=(np.array(p)@R.T+[x,y]).round().astype(np.int32)
    for th,c in((int(15*s),(10,40,20)),(int(11*s),(62,160,70)),(int(5*s),(160,226,110))):cv2.polylines(im,[q-(1 if th<8 else 0)],False,c,max(1,th))
def lens(v,t,x,y,q):
    r=int(56*ss(q,0,.18))
    if r<5:return
    d=np.hypot(X[:VH,:VW]-x,Y[:VH,:VW]-y);a=math.pi/4;h=(int(x+r*.72),int(y+r*.72));e=(h[0]+38,h[1]+38);cv2.line(v,h,e,(24,10,30),16);cv2.line(v,h,e,(150,92,54),10);cv2.line(v,(h[0]-2,h[1]-3),(e[0]-3,e[1]-4),(220,160,104),2);v[d<r+6]=(24,10,30);v[d<r+4]=(236,226,206);k=d<r;v[k]=(74,16,40);z=k&(DZ[:VH,:VW]<.25*(1-d/r));v[z]=(130,40,66)
    s=np.zeros((VH,VW,3),np.uint8)
    for i,(dx,dy,aa) in enumerate(((-22,-20,.4),(24,-8,1.5),(-8,26,2.9))):germ(s,x+dx+2*math.sin(t*3+i),y+dy,aa+.2*math.sin(t*2+i),t,1.05)
    w=(s>0).any(-1)&k;v[w]=s[w];kk=ss(q,.42,.56)
    if kk>0:
        o=int(38*kk)
        for th,c in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,(x-38,y-38),(x-38+2*o,y-38+2*o),c,th);cv2.line(v,(x+38,y-38),(x+38-2*o,y-38+2*o),c,th)
# ---------------------------------------------------------------- three warnings
def tiles(t,qs):
    v=np.zeros((VH,VW,3),np.uint8);v[:]=ramp(np.clip(.25+.2*noise(H,W,30,5)[:VH,:VW],0,.99),hx('14081e 200e2e 301640 442054'),.9)
    T=(('FEVER OVER','A DAY'),('REDNESS','SPREADS'),('SOFT LUMP','APPEARS'))
    for i,(q,(a,b)) in enumerate(zip(qs,T)):
        y=26+i*128;h=118;on=ss(q,0,.16);x0,x1=12,VW-12;v[y+4:y+h+4,x0+4:x1+4]=(6,2,10);v[y-2:y+h+2,x0-2:x1+2]=(255,92,92) if on>.5 else (92,70,110);w=98;p=np.zeros((h,w,3),np.uint8)
        if i==0:
            p[:]=ramp(np.clip(.5+.2*np.sin(Y[:h,:w]/20+t)+.1*(DZ[:h,:w]-.5),0,.99),hx('2a0a30 4c123c 7a1c40 a83040'),.9);c=PR['thermo'];R=cv2.getRotationMatrix2D((105,30),62,.72);R[0,2]+=50-105;R[1,2]+=62-30;a_=cv2.warpAffine(c['im'],R,(w,h),flags=0);m_=cv2.warpAffine(c['m'].astype(np.uint8),R,(w,h),flags=0)>0;p[m_]=a_[m_];lc=np.array(c['lcd']);k=cl(q/.9)
            z=np.zeros((60,210),np.uint8);x_0,x_1=lc[0][0],lc[1][0];z[int(lc[0][1])+4:int(lc[1][1])-3,int(x_0)+4:int(lp(x_0+10,x_1-3,k*(.9+.1*math.sin(t*9))))]=1;z=cv2.warpAffine(z,R,(w,h),flags=0)>0;p[z]=(255,96,70)
            for j in range(3):
                for s in range(26):yy=int(100-s*3.4);xx=int(18+j*10-0+4*math.sin(s*.5+t*7+j));p[yy:yy+2,xx:xx+2]=u8(p[yy:yy+2,xx:xx+2]*.4+np.array([255,150,80])*.6) if s<26*cl(q*1.5) else p[yy:yy+2,xx:xx+2]
        elif i==1:
            g0,g1=GL[0]['im'][560:560+h,186:186+w],GL[7]['im'][560:560+h,186:186+w];p[:]=g0;r=lp(14,86,ss(q,.1,1.1));d=np.hypot(X[:h,:w]-52,Y[:h,:w]-58)*(1+.10*np.sin(np.arctan2(Y[:h,:w]-58,X[:h,:w]-52)*5+1));k=d+22*DZ[:h,:w]<r;p[k]=g1[k];e=k&(DZ[:h,:w]<.35);p[e]=u8(p[e]*.6+np.array([255,40,40])*.4)
        else:
            p[:]=u8(GL[4]['im'][640:640+h,196:196+w]*.8);s=ss(q,.0,.5)*(1+.04*math.sin(t*6));wob=3*math.sin(t*6);M.blob(p,52,60,(40+wob)*s+2,(36-wob)*s+2,hx('6a3010 a86428 d89c48 f2cc80 fcecb8 fffce6'),(50,16,14),4)
            if s>.6:
                for j in range(9):a0=RR[j+200];pp=(t*.4+a0[0])%1;cv2.circle(p,(int(52+(a0[1]-.5)*44),int(78-34*pp)),2,(255,250,214),-1)
        pn=np.zeros((h,x1-x0,3),np.uint8);pn[:]=(246,238,222);pn[:,:w]=p;pn[:,w:w+2]=(30,16,34);txt(pn,(w+12,28),a,VT(32),(44,24,60));txt(pn,(w+12,58),b,VT(32),(200,34,56));
        if on<1:kk=np.tile(B8+.5,(h//8+1,VW//8+1))[:h,:x1-x0]>on;pn[kk]=u8(pn[kk]*.16+np.array([26,14,38]))
        v[y:y+h,x0:x1]=pn
    return v
# ---------------------------------------------------------------- the clinic
def _cl():
    q=np.array(CLN['cal'],np.float32);p=np.zeros((110,160,3),np.uint8);p[:]=(18,34,60);g=GL[4];b=g['im'].copy();b[g['lum']]=g['ml'][g['lum']];b=b[20:450,0:300];s=cv2.resize(b,(76,109),interpolation=cv2.INTER_AREA);p[1:110,10:86]=s
    for j in range(4):p[24+j*18:28+j*18,98:(148 if j%2==0 else 134)]=(130,190,220)
    A=cv2.getPerspectiveTransform(np.array([(0,0),(160,0),(160,110),(0,110)],np.float32),q);a=cv2.warpPerspective(p,A,(W,H),flags=0);m=cv2.warpPerspective(np.ones((110,160),np.uint8),A,(W,H),flags=0)>0;o=[]
    for im in CLN['im']:im=im.copy();im[m]=a[m];o.append(im)
    return o
CLI=_cl()
