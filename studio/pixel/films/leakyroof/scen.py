"""places, live section, macro of the thin plate, props"""
import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from man import *
import kit,functools
noise=functools.lru_cache(128)(noise)
P_='/home/claude/px/vid/leakyroof/a/';LDP=lambda n:pickle.load(open(P_+n+'.pkl','rb'))
BT=np.tile(B8+.5,(80,60));DM=BT[:H,:W]
HELM=LDP('helm');TIE=LDP('tie')
def _shoe():
    for d in TIE:
        im,m=d['im'],d['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];b=m&(im.min(-1)>120)&(yy>h*.72)
        n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(b.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))));c=[i for i in range(1,n) if st[i,0]+st[i,2]/2>150];i=max(c,key=lambda i:st[i,4]);k=(l==i);x0,y0,ww,hh=st[i,:4]
        bt=np.array([np.flatnonzero(k[:,x]).max() if k[:,x].any() else 0 for x in range(w)]);s=k&(yy>bt[None]-4);im[s]=(30,96,190);s=k&(np.abs(yy-bt[None]+5)<1);im[s]=(20,40,90)
        for j in range(4):
            x=int(x0+ww*(.40+.11*j));y=int(np.flatnonzero(k[:,x]).min())+2;cv2.line(im,(x-3,y+5),(x+3,y),(30,96,190),1);cv2.line(im,(x-3,y+1),(x+3,y+6),(30,96,190),1)
        x=int(x0+ww*.40);y=int(np.flatnonzero(k[:,x]).min());cv2.ellipse(im,(x-5,y-2),(5,3),20,0,360,(30,96,190),1);cv2.ellipse(im,(x+5,y-3),(5,3),-20,0,360,(30,96,190),1)
_shoe();FLY=LDP('fly')[0];BIK=LDP('bike')[0];HND=LDP('hands')
BUST,FACE,NOSE,PROF,Q34,EAR=[Man(n) for n in('bust','face','nose','prof','q34','ear')]
SN,SO_=LDP('face_n'),LDP('face_o')
def pasta(im,a,m,ax,ay,x,y,sc=1.,rot=0.,ol=(16,12,24)):
    h,w=im.shape[:2];A=cv2.getRotationMatrix2D((ax,ay),rot,sc);A[0,2]+=x-ax;A[1,2]+=y-ay;q=cv2.warpAffine(a,A,(w,h),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(w,h),flags=0)>0
    if ol:o=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0;im[o]=ol
    im[k]=q[k];return k
def shade(im,k,a=.6,c=(24,30,70)):
    k=k&(DM[:im.shape[0],:im.shape[1]]<a);im[k]=(im[k]*.45+np.array(c)*.4).astype(np.uint8)
def glow(im,x,y,r,c,a):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>BT[y0:y1,x0:x1]*.9;s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.6,0,255).astype(np.uint8)
def cam(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32)
    v=cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return v,(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ------------------------------------------------------------ water
CLR=hx('08224e 0e469a 1a72c8 38a8ee 86dcff e2fbff');DRP=hx('3c96d8 78c4f0 aee2fa dcf6ff ffffff');SICK=hx('1c2a1e 48582a 7e8a38 b4b45a dcd894 f8f4cc')
def drop(im,x,y,r=5.,st=0.,al=1.):
    """a clear drop; st stretch"""
    h,w=im.shape[:2];R=int(r*2.6+4);x0,x1,y0,y1=int(max(0,x-R)),int(min(w,x+R)),int(max(0,y-R)),int(min(h,y+R))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);u=(xx-x)/r;v=(yy-y)/r;tp=np.clip(-v,0,2.2)/(1.6+st);wd=np.where(v<0,np.sqrt(np.clip(1-tp**1.15,0,1))*(1-.35*tp),np.sqrt(np.clip(1-v*v,0,1)));k=(np.abs(u)<wd)&(v<1)&(v>-1.6-st);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0
    s=im[y0:y1,x0:x1];s[o]=(22,66,128);val=np.clip(.52+.30*v+.16*u+.12*(np.hypot(u,v)>.7),0,.99);b=BT[y0:y1,x0:x1]-.5;c=DRP[np.clip((val*5+b*.8).astype(int),0,4)];mix=(s*.18+c*.82) if al>=1 else c;s[k]=np.clip(mix,0,255).astype(np.uint8)[k];g=k&(np.hypot(u+.36,v+.22)<.24);s[g]=(255,255,255)
def splash(im,x,y,q,sc=1.,seed=3):
    if not 0<=q<.5:return
    r=np.random.default_rng(seed)
    for i in range(17):
        a=lp(-2.8,-.34,(i+.5*r.random())/17);v=r.uniform(80,190)*sc;px=x+math.cos(a)*v*q;py=y+math.sin(a)*v*q+260*q*q*sc;rr=max(1.6,r.uniform(2.4,4.6)*sc*(1-q*1.6))
        if q<.42:drop(im,px,py,rr)
    if q<.3:
        R=q*110*sc;cv2.ellipse(im,(int(x),int(y+1)),(int(3+R),int(1+R*.3)),0,0,360,(226,250,255),2);cv2.ellipse(im,(int(x),int(y+2)),(int(1+R*.7),int(1+R*.2)),0,0,360,(70,170,236),1)
def dripper(im,x,y,t,per,fall,r=4.5,grow=.6,sp=None,sc=1.):
    """drop swells at x,y for grow*per then falls `fall` px. sp -> splash there. returns phase"""
    p=(t/per)%1
    if p<grow:k=p/grow;drop(im,x,y+r*(.2+.9*k),r*(.35+.65*k),.2+.5*k)
    else:
        q=(p-grow)*per;d=430*q*q*sc
        if d<fall:drop(im,x,y+r+d,r,.7)
    if sp:
        q=(p-grow)*per-math.sqrt(max(0,(fall-r)/(430*sc)));q=q if q>=0 else q+per
        splash(im,x,y+fall,q,sc,int(t/per)+4)
_n1=noise(256,256,3,3);_n2=noise(256,256,2,8);_n1=_n1/_n1.std();_n2=_n2/_n2.std()
def fluid(im,ys,xs,ed,t,flow=8.,sick=None,k=1.):
    a=_n1[((ys/k-t*flow).astype(int))&255,((xs/k+t*3).astype(int))&255];b=_n2[((ys/k-t*flow*1.7).astype(int))&255,((xs/k*1.2+t*6).astype(int))&255];v=.52+.12*a+.09*b-.20*ed+.18*(b>2.3);z=BT[ys&7,xs&7];i=np.clip((np.clip(v,0,.999)*6+(z-.5)*.8).astype(int),0,5);c=CLR[i]
    if sick is not None:c=np.where((z<np.clip(sick+.2*a*(sick>0),0,.85))[:,None],SICK[i],c)
    im[ys,xs]=c
def prep(S):
    f=S['fluid'];ys,xs=np.nonzero(f);S['ys'],S['xs']=ys,xs;S['ed']=np.clip(1-cv2.distanceTransform(f.astype(np.uint8),cv2.DIST_L2,3)[ys,xs]/2.2,0,1);S['P']=lambda z,y:((z-S['z0'])*S['S'],(S['yt']-y)*S['S'])
    Z,Y=np.meshgrid(S['z0']+np.arange(S['w'])/S['S'],S['yt']-np.arange(S['h'])/S['S']);S['Z'],S['Y']=Z,Y;S['dg']=np.hypot(Z-.0645,(Y-.812))[ys,xs]
prep(SN);prep(SO_)
FLOW=np.array([(.0645,.8125),(.0646,.8065),(.0690,.7995),(.0790,.7945),(.0930,.7900),(.0990,.7840),(.1050,.7740),(.1130,.7665),(.1190,.7625),(.1240,.7590),(.1262,.7565)])
GAP=(.0645,.8065)
from scipy.interpolate import CubicSpline
def spl(p,n):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
from scipy.interpolate import PchipInterpolator as PC
def fpath(S,n=160):p=FLOW;u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];Q=PC(u,p)(np.linspace(0,u[-1],n));return np.stack(S['P'](Q[:,0],Q[:,1]),1)
SN['fp'],SO_['fp']=fpath(SN),fpath(SO_)
r_=np.random.default_rng(3)
def germ(im,x,y,r,a=0.,c=0):
    pal=[hx('1a0c34 3e1c6c 6c34a8 a05cd8 cf98f4 f6e2ff'),hx('0c2c14 1c5a24 38903a 6cc858 b4f090 f0ffd8')][c];l=(18,6,30) if c==0 else (6,24,12)
    dx,dy=math.cos(a)*r*.8,math.sin(a)*r*.8;M.blob(im,x-dx,y-dy,r,r,pal,l);M.blob(im,x+dx,y+dy,r,r,pal,l)
def sect(S,t,leak=0.,crack=0.,dura=0.,plate=0.,box=0.,sick=0.,drips=0.,flow=7.,gate=0.):
    im=S['pic'].copy();k=S['S']/3000.;w=1 if k<.6 else 2
    si=None if sick<=0 else np.clip(sick*1.3-S['dg']*14*(1.15-sick),0,.8);fluid(im,S['ys'],S['xs'],S['ed'],t,flow,si,k*1.3)
    if box>0:
        q=(S['ed']>.35)&(BT[S['ys']&7,S['xs']&7]<box);im[S['ys'][q],S['xs'][q]]=(214,248,255)
    if dura>0:
        d=S['dura'];p=.5+.5*math.sin(t*7);u=(S['Z']*60-t*1.3)%1;g=d&(DM_(S)<dura);im[g]=np.clip(im[g]*.35+np.array([255,206,84])*(.62+.10*p),0,255).astype(np.uint8);g=d&(u<.16)&(dura>.8);im[g]=(255,250,214)
    if plate>0:
        c=S['crib'];p=.5+.5*math.sin(t*8);g=c&(DM_(S)<plate);im[g]=np.clip(im[g]*.45+np.array([255,214,96])*(.55+.12*p),0,255).astype(np.uint8)
    if crack>0:
        a,b=S['P'](*GAP);a0,b0=S['P'](.0645,.8126);n=5;q=[(lp(a0,a,i/n)+(-1)**i*1.6*k,lp(b0,b,i/n)) for i in range(int(n*crack)+1)];Q=np.round(q).astype(np.int32)
        if len(Q)>1:cv2.polylines(im,[Q],False,(26,8,18),int(7*k)+1);cv2.polylines(im,[Q],False,(56,164,240),max(1,int(4*k)));cv2.polylines(im,[Q],False,(190,240,255),1)
    if leak>0:
        P=S['fp'];n=max(2,int(len(P)*leak));Q=np.round(P[:n]).astype(np.int32);cv2.polylines(im,[Q],False,(10,40,104),int(6*k)+2);cv2.polylines(im,[Q],False,(44,150,230),int(4*k)+1);cv2.polylines(im,[Q-[0,1]],False,(150,226,255),1)
        for j in range(12):
            u=((t*.55+j/12)%1)*(len(P)-1);i=int(u)
            if i<n:x,y=P[i];drop(im,x,y-1,(3.6 if j%3 else 5.)*max(k,.55),0.)
    if drips>0:
        x,y=S['fp'][-1];dripper(im,x,y,t,.55/drips*1.0,400,5.*max(k,.6),.35)
    return im
@functools.lru_cache(4)
def _dm(h,w):return BT[:h,:w] if h<=BT.shape[0] and w<=BT.shape[1] else np.tile(BT,(2,2))[:h,:w]
DM_=lambda S:_dm(S['h'],S['w'])
# ------------------------------------------------------------ macro: brain, fluid, sheet, bone, lining, nose
BRN=hx('2c0c1c 521a30 7c3048 a24a5c c26a74 d98a8c eaa9a4 f5c6bc fbded4 fff0ea');DUR_=hx('3a1a22 6a3a34 9a6448 c89464 e8c088 f8e0b0 fff6dc');BNE=hx('2a2018 4e3e2c 76614a 9c8666 bca784 d4c2a0 e6d8ba f2e8d0 faf4e4 ffffff');SPN=hx('341c14 5a3626 805440 a4785a c09a76 d8b894 e8d0b0');MUC=hx('2c0a18 54162a 80283e a84254 c8646c de8a88 f0b0a6 fbd4c8');CAVP=hx('16060e 260c18 3a1424 521e30 6c2c3e 86404e')
MW=300;_x=X_[0];BRB=112+16*np.abs(np.sin((_x+22)*.0262))**.6*1.9+4*np.sin(_x*.09);DY=246+5*np.sin(_x*.021+.6);DT_=13;BY0=DY+DT_+5;BTH=31+4*np.sin(_x*.05+1);x0=152
JAG=noise(520,1,2.2,9)[:,0];JAG=JAG/np.abs(JAG).max()*7
def _lay():
    g=X_*0;d=BRB[None]-Y_;cx=(X_+22)*.0262/np.pi;fr=np.abs((cx%1)-.5)*2;v=np.clip(.60+.22*np.clip(1-d/60,0,1)*0-.40*np.clip(fr-.55,0,1)/.45*np.clip(1-d/260,0,1)+.16*np.cos((cx%1)*np.pi+.5)-.30*np.exp(-d/7)+.05*noise(H,W,1.4,3)+.05*noise(H,W,9,4),0,.99);br=ramp(v,BRN,.85)
    r=np.random.default_rng(6)
    for i in range(7):
        x=r.uniform(0,300);y=r.uniform(-5,40);p=[(x,y)];a=r.uniform(.4,2.6)
        for j in range(9):a+=r.normal(0,.35);x+=11*math.cos(a);y+=9*abs(math.sin(a))+2;p.append((x,y))
        q=np.round(bez(p,40) if 0 else np.array(p)).astype(np.int32);cv2.polylines(br,[q],False,(110,24,44),3);cv2.polylines(br,[q],False,(206,60,72),1)
    dv=(Y_-DY[None])/DT_;du=ramp(np.clip(.62-.30*np.abs(dv-.35)+.13*np.sin(X_*.30+np.sin(Y_*1.1+X_*.05)*2.2)+.06*noise(H,W,(1,5) if 0 else 1.2,8),0,.99),DUR_,.85)
    bv=(Y_-BY0[None])/BTH[None];nz=noise(H,W,2.6,12);co=(bv<.24)|(bv>.78);bn=ramp(np.clip(.72-.22*bv+.05*noise(H,W,1.1,13),0,.99),BNE,.85);hol=(nz>.55*np.std(nz)*1.6)&~co;sp=ramp(np.clip(.62+.10*nz/np.std(nz)*.6,0,.99),SPN,.85);bn[~co]=sp[~co];bn[hol]=ramp(np.clip(.30+.1*noise(H,W,1.5,3),0,.99),hx('3a1018 5e1c24 84303a a84a4c'),.8)[hol]
    mv=(Y_-BY0[None]-BTH[None]);mu=ramp(np.clip(.66-.016*mv+.08*np.sin(X_*.9+noise(H,W,3,5)*2)*(mv<12)+.05*noise(H,W,1.2,17),0,.99),MUC,.85)
    cv=ramp(np.clip(.40-.0012*(Y_-300)+.12*noise(H,W,16,18)+.10*np.exp(-((X_-x0)/70)**2),0,.99),CAVP,.9);return br,du,bn,mu,cv
LBR,LDU,LBN,LMU,LCV=_lay();MUT=24
STR=[(20+i*31+r_.uniform(-8,8),r_.uniform(-14,14)) for i in range(10)]
def macro(t,c=0.,d=0.,out=0.,germs=0.,sick=0.,gin=0.,hl=0.,quake=0.):
    """c bone split, d sheet split, out: water column running, germs 0..1 climbing, gin: how many got in"""
    im=LCV.copy();gb=(1.5+15*c)*(c>0);gd=30*d;ja=JAG[:,None]*(.5+.5*min(1,c*2));ed=np.abs(X_-x0-ja);sg=np.sign(X_-x0-ja);bend=16*d*np.exp(-np.clip(ed-gd/2,0,99)/20.)
    drp=np.where(sg>0,5*c,-1.5*c)*np.exp(-np.clip(ed,0,200)/110.)
    my0=BY0+BTH;yb=Y_-drp
    # fluid box
    fl=(Y_>BRB[None])&(Y_<DY[None]+bend+1);hole=(ed<gd/2+1)&(Y_>=DY[None]-1)&(Y_<my0[None]+MUT+4)&(ed<gb/2+7*d*np.clip(1-(Y_-DY[None])/40,0,1)+1) if d>0 else fl&False
    k=(yb>my0[None])&(yb<my0[None]+MUT)&(ed>gb*.42);im[k]=LMU[np.clip(yb.astype(int),0,H-1),X_.astype(int)][k];e=(np.abs(yb-my0[None]-MUT)<1.2)&(ed>gb*.42);im[e]=(40,10,24);e=(np.abs(yb-my0[None]-MUT+2)<1.)&(ed>gb*.42);im[e]=(255,214,204)
    k=(yb>BY0[None])&(yb<my0[None])&(ed>gb/2);im[k]=LBN[np.clip(yb.astype(int),0,H-1),X_.astype(int)][k];e=((np.abs(yb-BY0[None])<1)|(np.abs(yb-my0[None])<1))&(ed>gb/2);im[e]=(44,24,22)
    if c>0:
        e=(yb>BY0[None])&(yb<my0[None])&(ed>gb/2)&(ed<gb/2+2.2);im[e]=(250,236,206);e=(yb>BY0[None])&(yb<my0[None])&(ed>gb/2-2)&(ed<=gb/2);im[e]=(40,14,22)
        for s,x1,y1 in((-1,-26,9),(1,30,14),(1,22,25)):
            if c>.5:p=np.array([(x0+s*gb/2+JAG[int(BY0[150]+y1)],BY0[150]+y1),(x0+x1*.6,BY0[150]+y1-4),(x0+x1*1.2,BY0[150]+y1+2)],np.int32);cv2.polylines(im,[p],False,(50,24,24),2)
    ys,xs=np.nonzero(fl|hole);edg=np.clip(1-(ys-BRB[xs])/5,0,1);fluid(im,ys,xs,edg*.8,t,-26*out if out else 5,None if sick<=0 else np.clip(sick*1.35-np.hypot(xs-x0,ys-DY[150])/260*(1.1-sick),0,.8),1.25)
    for x,b in STR:                                   # fine threads that hang the brain in its water
        a=int(cl(x,0,299));q=np.array([(x,BRB[a]-1),(x+b*.5+3*math.sin(t*1.7+x),(BRB[a]+DY[a])/2),(x+b,DY[a]+1)],np.int32)
        if abs(x+b-x0)>gd/2+8:cv2.polylines(im,[q],False,(150,206,240),1)
    k=Y_<BRB[None]+1.2*np.sin(t*1.9);im[k]=LBR[k]
    if sick>0:e=k&(Y_>BRB[None]-16)&(DM<sick*.55);im[e]=np.clip(im[e]*.6+np.array([230,70,60])*.42,0,255).astype(np.uint8)
    e=np.abs(Y_-BRB[None]-1.2*np.sin(t*1.9))<1.1;im[e]=(56,14,34)
    dy=DY[None]+bend;k=(Y_>dy)&(Y_<dy+DT_)&(ed>gd/2);im[k]=LDU[np.clip((Y_-bend).astype(int),0,H-1),X_.astype(int)][k]
    if hl>0:g=k&(DM<hl*.7);im[g]=np.clip(im[g]*.55+np.array([255,214,96])*.5,0,255).astype(np.uint8)
    e=((np.abs(Y_-dy)<1)|(np.abs(Y_-dy-DT_)<1))&(ed>gd/2);im[e]=(66,26,30);e=(np.abs(Y_-dy-2)<1)&(ed>gd/2);im[e]=(255,246,216)
    if d>.05:
        r=np.random.default_rng(2)
        for s in(-1,1):
            for j in range(5):yy=DY[150]+14*d+2+j*2.6;xx=x0+JAG[int(yy)]+s*gd/2;cv2.line(im,(int(xx),int(yy)),(int(xx-s*r.uniform(4,10)*min(1,d*2)),int(yy+r.uniform(2,8))),(240,206,150),1)
    if out>0:                                          # the water falls through
        y1=my0[150]+MUT+3;L=H-y1;q=min(1,out*1.0);wv=6+1.8*np.sin(Y_*.12-t*16)+1.*np.sin(Y_*.31-t*23);u=np.abs(X_-x0-JAG[int(y1)]-2*np.sin(Y_*.05-t*5));k=(Y_>=y1-6)&(Y_<y1+L*q)&(u<wv);ys,xs=np.nonzero(k);
        o=(Y_>=y1-6)&(Y_<y1+L*q)&(u<wv+1.6)&~k;im[o]=(10,36,92)
        if len(ys):fluid(im,ys,xs,np.clip(u[k]/7-.4,0,1),t,150,None,1.)
        for j in range(9):
            p=(t*1.25+j*.37)%1;a=(-1)**j;drop(im,x0+a*(10+22*p*(.5+.1*j)),y1+4+p*p*190+10*p,2.2+.35*(j%4),.4)
    if germs>0:
        for j in range(15):
            p=(t*.34+j*.137)%1;p=min(p,1.);tt=p*1.25;s=(-1)**j
            if j/15>germs:continue
            if tt<.45:q=tt/.45;x=lp(x0+s*(60+9*(j%5)),x0+s*7,ss(q,0,1));y=lp(505-4*j,my0[150]+MUT+10,q)
            elif tt<.8:q=(tt-.45)/.35;x=x0+JAG[int(lp(my0[150]+20,DY[150],q))]+s*3*(1-q)+3*math.sin(q*9+j);y=lp(my0[150]+MUT+10,DY[150]-4,q)
            else:q=(tt-.8)/.45;x=x0+s*(8+130*q*(.4+.12*(j%6)));y=DY[150]-4-(24+13*(j%5))*q**.7
            if tt>=.45 and gin<=0 and tt>.55:continue
            germ(im,x,y,4.2,t*2+j,0)
    if quake>0:im=np.roll(im,(int(round(quake*4*math.sin(t*70))),int(round(quake*5*math.cos(t*63)))),(0,1))
    return im
# ------------------------------------------------------------ places
def mk_yard():
    v=.70+.05*noise(H,W,18,2)+.035*noise(H,W,1.2,3)+.10*(X_/W)*0-.0002*Y_;im=ramp(np.clip(v,0,.99),hx('5a7a92 86a4b4 b2c8cc d6dfd6 eeeadb faf5e8 fffcf4'),.9)
    r=np.random.default_rng(8)
    for i in range(46):     # plaster chips
        x,y=r.integers(0,W),r.integers(0,H);cv2.ellipse(im,(int(x),int(y)),(int(r.integers(2,7)),int(r.integers(1,4))),int(r.integers(0,180)),0,360,(214,214,204),-1)
    # leaf shadows from a tree out of frame, soft blue
    sh=np.zeros((H,W),np.uint8)
    for i in range(120):
        a=r.uniform(-.9,.5);x,y=r.normal(228,60),r.normal(70,78);cv2.ellipse(sh,(int(x),int(y)),(int(r.integers(9,17)),int(r.integers(3,6))),math.degrees(a),0,360,1,-1)
    return im,sh>0
def finish_yard(im,sh,dx=0):
    s=np.roll(sh,dx,1);k=s&(DM<.72);im[k]=(im[k]*np.array([.66,.76,.92])).astype(np.uint8);return im
_yd,_ysh=mk_yard()
def door(im,x0,y0,x1,y1):
    k=(X_>=x0)&(X_<x1)&(Y_>=y0)&(Y_<y1);pl=((X_-x0)%26);v=.56+.05*np.sin(Y_*.5+noise(H,W,(9) ,5)*3)-.25*(pl<2)+.10*(pl>23)+.03*noise(H,W,1.,6);im[k]=ramp(np.clip(v,0,.99),hx('06303e 0a5062 127a8c 24a2ac 58c8c4 a4ecdc'),.9)[k]
    for a,b in((x0-9,x0),(x1,x1+9)):k=(X_>=a)&(X_<b)&(Y_>=y0-9)&(Y_<y1);im[k]=ramp(np.clip(.6+.05*noise(H,W,2,9)-.1*(X_-a)/9,0,.99),hx('5a4a56 8a7a7c baa9a0 ded0bc f4ead4'),.9)[k]
    k=(X_>=x0)&(X_<x1)&(Y_>=y0-9)&(Y_<y0);im[k]=(186,170,160);cv2.rectangle(im,(x0-9,y0-9),(x1+9,y1),(40,46,66),1);cv2.rectangle(im,(x0,y0),(x1,y1),(10,36,50),1)
    for yy in(y0+46,y1-60):
        if yy<y1:im[yy:yy+13,x0+2:x1-1]=ramp(np.clip(.7-.03*np.abs(Y_-yy-6),0,.99),hx('06303e 0a5062 127a8c 24a2ac 58c8c4'),.9)[yy:yy+13,x0+2:x1-1];cv2.rectangle(im,(x0+1,yy),(x1-1,yy+13),(6,42,56),1)
def floor(im,y0):
    k=Y_>=y0;d=(Y_-y0)/(H-y0);u=(X_-150)/(1+1.3*d);w=np.log1p(3*np.clip(d,0,1))*5;tl=((np.floor(u/19)+np.floor(w))%2)>0;j=(np.abs((u/19)%1-.03)<.05)|(np.abs(w%1-.05)<.07);v=.62+.05*noise(H,W,1.2,8)+.05*noise(H,W,9,9)
    a=ramp(np.clip(v+.0*d,0,.99),hx('6a2c20 9a4630 c4663f e08a58 f4b482 ffdcb2'),.9);b=ramp(np.clip(v-.06,0,.99),hx('4a2222 743226 9c4a34 c06a48 dc9268 f4c49c'),.9);im[k]=np.where(tl[...,None],a,b)[k];im[k&j]=(122,60,48);im[int(y0)-1:int(y0)+1]=(60,40,50)
def pot(im,x,y,s):
    k=(Y_>y)&(Y_<y+46*s)&(np.abs(X_-x)<(26-8*(Y_-y)/(46*s))*s);im[k]=ramp(np.clip(.62-.014*(X_-x)/s+.04*noise(H,W,1.4,3),0,.99),hx('4a1c18 7c3022 ae4c30 d87446 f4a670'),.9)[k];k=(Y_>y-9*s)&(Y_<y+2)&(np.abs(X_-x)<29*s);im[k]=ramp(np.clip(.70-.012*(X_-x)/s,0,.99),hx('4a1c18 7c3022 ae4c30 d87446 f4a670'),.9)[k];cv2.rectangle(im,(int(x-29*s),int(y-9*s)),(int(x+29*s),int(y+2)),(50,18,22),1)
def bush(im,x,y,s,seed=4):
    r=np.random.default_rng(seed)
    for i in range(150):
        a=r.uniform(0,6.3);q=r.random()**.6;px=x+math.cos(a)*q*48*s;py=y+math.sin(a)*q*40*s;l=r.random()*.5+.5-(py-y)/(130*s)-(px-x)/(260*s);f=i>70 and r.random()<.55;c=(hx('5c0a3c 98145e d42c84 f860a8 ffa4d0') if f else hx('0c3020 18543a 2c7c4c 54a862 9ad888'))[int(cl(l,0,.99)*5)];cv2.ellipse(im,(int(px),int(py)),(int((4.5 if f else 7)*s)+1,int((3.6 if f else 3)*s)+1),int(r.integers(0,180)),0,360,tuple(int(v*.45) for v in c),-1);cv2.ellipse(im,(int(px)-1,int(py)-1),(int((4 if f else 6)*s),int((3 if f else 2.4)*s)),int(r.integers(0,180)),0,360,tuple(int(v) for v in c),-1)
def yard_wide():
    im=_yd.copy();door(im,28,92,106,372);finish_yard(im,_ysh);floor(im,372)
    k=np.hypot((X_-206)/84,(Y_-386)/9)<1;shade(im,k,.7);d=BIK;pasta(im,d['im'],d['m'],165,232,208,392,.92,-3,None)
    bush(im,284,300,.86);pot(im,284,346,1.);return im
def yard_close():
    im=_yd.copy();door(im,-40,120,58,560);finish_yard(im,_ysh,-10);bush(im,292,205,1.5,7);im=cv2.GaussianBlur(im,(0,0),1.6);n=(DM-.5)*14;return np.clip(im+n[...,None],0,255).astype(np.uint8)//6*6
def yard_step():
    im=_yd.copy();door(im,232,-20,330,266);finish_yard(im,_ysh,-60);im=np.clip(cv2.GaussianBlur(im,(0,0),1.4)+(DM-.5)[...,None]*14,0,255).astype(np.uint8)//6*6;floor(im,272);return im
WIDE,CLOSE,STEP=yard_wide(),yard_close(),yard_step()
def road():
    im=ramp(np.clip(.16+.78*(Y_/330)+.05*noise(H,W,16,3),0,.99),hx('1c2c5e 2c4a86 4a72aa 7a9cc0 b0bccb e0c8b8 f8d8b0'),.9)
    r=np.random.default_rng(4)
    for x,h_,w_ in((-10,120,60),(46,84,54),(96,146,40),(132,96,66),(196,132,46),(240,74,70)):
        y0=330-h_;im[y0:330,max(0,x):x+w_]=ramp(np.clip(.45+.05*noise(H,W,3,x+20)-.1*((X_-x)/w_),0,.99),hx('2c3c68 40568a 5a74a4 7a92b8'),.9)[y0:330,max(0,x):x+w_]
        for yy in range(y0+8,322,15):
            for xx in range(max(0,x)+6,min(W,x+w_)-7,12):im[yy:yy+7,xx:xx+5]=(150,176,204) if r.random()<.6 else (48,64,104)
    k=Y_>=330;im[k]=ramp(np.clip(.5+.08*noise(H,W,1.,6)+.05*noise(H,W,12,7),0,.99),hx('20263c 2e3650 424a66 5a627c 767e94'),.9)[k];im[328:332]=(200,196,190);im[332:338]=(110,116,136)
    for x in range(-20,W,74):cv2.fillPoly(im,[np.array([(x,430),(x+44,430),(x+38,438),(x-8,438)],np.int32)],(222,218,200))
    return im
ROAD=road()
DARK=bgd('080b18 0e1426 162038 20304e 2c4468',3,(150,220,120));PLUM=bgd('140a22 201236 301c4c 442a66 5c3c84',5,(150,220,130))
def eardrum(t,k=1.):
    im=DARK.copy();im[:]=ramp(np.clip(.2+.1*noise(H,W,20,3),0,.99),hx('04040a 08080f 0e0e18 16162a'),.9);cx,cy=150,212;r=np.hypot(X_-cx,Y_-cy);th=np.arctan2(Y_-cy,X_-cx)
    ca=r<128+0*th;im[ca]=ramp(np.clip(.70-.0052*(128-r)+.05*noise(H,W,2,5)+.12*np.cos(th+2.2),0,.99),hx('3a1814 6a2e22 9a4a36 c87456 e8a27c fccca4'),.9)[ca]
    dr=np.hypot((X_-cx)/1.0,(Y_-cy)/1.08)+3*np.sin(th*3+1);d=dr<92;v=.42+.10*noise(H,W,14,8)+.05*noise(H,W,1.6,9)+.16*np.cos(th+2.3)*(dr/92)-.10*(dr/92)**4+.05*np.sin(th*30+noise(H,W,5,2)*2)*(dr>30)+.03*np.sin(t*1.5+X_*.03);a=ramp(np.clip(v+.06,0,.99),hx('1c0a2e 34124a 501c5c 6e2a68 90406e b8647e e09aa0'),.9);nrm=ramp(np.clip(v+.35,0,.99),hx('6a5a62 948488 baaaa6 dcd0c4 f2eadc'),.9);im[d]=np.where((DM<k)[...,None],a,nrm)[d]
    e=np.abs(dr-92)<2;im[e]=(236,196,170);e=np.abs(dr-95)<1.4;im[e]=(74,28,30)
    for w,c in((11,(70,30,44)),(8,(206,176,150)),(4,(248,230,204))):cv2.line(im,(128,138),(148,218),c,w);cv2.circle(im,(127,138),w//2+3,c,-1);cv2.circle(im,(149,219),w//2+2,c,-1)
    q=np.array([(156,230),(186,282),(166,288)],np.int32);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[q],1);g=(m>0)&(DM<.38);im[g]=(226,190,214)
    k_=(r>=128)&(r<140);im[k_]=ramp(np.clip(.5+.4*np.cos(th+2.3),0,.99),hx('0a0a12 1c1c28 36364a 5c5c76 9494ac'),.9)[k_];im[np.abs(r-140)<1]=(4,4,8);return im
def ctsec(S):
    g=np.zeros((S['h'],S['w']));p=(S['pic']@np.array([.3,.59,.11]))/255.;g[:]=0;sk=S['sk']|S['bone']|S['fluid']|S['brain'];g[sk]=.34;g[S['brain']]=.40+.06*p[S['brain']];g[S['fluid']]=.22;g[S['nose']]=.03;b=S['bone'];g[b]=.80+.2*p[b];g[S['dura']]=np.maximum(g[S['dura']],.5);t=(S['pic'].min(-1)>200)&(S['Z']>.095)&(S['Y']<.75)&(S['Y']>.72);g[t]=1.
    air=(S['pic'].max(-1)<62)&sk&~S['fluid']&(S['Z']>.02);g[air]=.02;tu=S['nose']&(S['pic'][...,0]>206);g[tu]=.36
    g=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.1);n=noise(S['h'],S['w'],.8,4);n=n/n.std();return ramp_(np.clip(g+.022*n,0,.99),hx('04060a 0e1218 1c222a 303840 4a545c 6a767e 909ca2 b8c2c6 dde4e6 ffffff'))
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(v*len(p)+(_dm(h,w)-.5)*.8),0,len(p)-1).astype(int)].astype(np.uint8)
CTN=ctsec(SN)
def gantry(t,q):
    """he lies on the table; the head slides into the ring"""
    im=ramp(np.clip(.46+.05*noise(H,W,16,4)+.02*noise(H,W,1,2),0,.99),hx('2a3a5c 3c5078 546a92 7288aa 98aac2'),.9);im[(X_%50<1)&(Y_<392)|((Y_%50<1)&(Y_<392))]=(66,84,120);k=Y_>=392;im[k]=ramp(np.clip(.45+.05*noise(H,W,2,7)-.0*Y_,0,.99),hx('26304a 36435f 4a5a78 627492'),.9)[k];im[391:393]=(24,32,52)
    # far half of the ring
    dx=lp(170,40,q)
    a=(X_>30)&(X_<140)&(Y_>60)&(Y_<392);bore=((Y_-236)/92.)**2<1;im[a]=ramp(np.clip(.34-.002*(X_-30)+.02*noise(H,W,1.,3),0,.99),hx('10182a 1c2840 2c3c58 40546e'),.9)[a]
    # table
    k=(Y_>282)&(Y_<300)&(X_>dx-6);im[k]=ramp(np.clip(.85-.035*(Y_-282),0,.99),hx('3c4a62 66788e 98a8b8 c8d4dc f0f6f8'),.9)[k];k=(Y_>=300)&(Y_<392)&(X_>190)&(X_<262);im[k]=ramp(np.clip(.6-.006*(X_-190),0,.99),hx('3c4a62 66788e 98a8b8 c8d4dc'),.9)[k];im[282]=(20,28,44);im[300]=(20,28,44)
    f=PROF.face(open=(.0,.0));pasta(im,f,PROF.m,60,200,dx+104,280,.70,90)
    # near shell of the ring: a band on the left with a slot of light
    sh=(X_>-10)&(X_<96)&(Y_>40)&(Y_<392);
    v=.86-.0062*np.abs(X_-36)-.0006*np.abs(Y_-200)+.02*noise(H,W,1.,3);cut_=sh&(((Y_-226)/84.)**2+((X_-104)/36.)**2<1);im[sh&~cut_]=ramp(np.clip(v,0,.99),hx('4a5a72 7a8aa0 a8b6c4 d0dae0 ecf2f4 ffffff'),.9)[sh&~cut_];cv2.rectangle(im,(-12,40),(96,391),(24,32,52),2)
    e=np.abs(((Y_-226)/84.)**2+((X_-104)/36.)**2-1)<.05;im[e&(X_<97)]=(60,76,100)
    for j in range(9):
        yy=int(70+((t*150+j*36)%310));
        if 44<yy<386:im[yy:yy+12,10:20]=(90,220,255);im[yy:yy+3,10:20]=(230,252,255)
    txt(im,(50,124),'CT',VT(48),(44,60,96),'mm')
    lx=int(104);k=(np.abs(X_-lx)<1.2)&(Y_>142)&(Y_<284);im[k]=np.clip(im[k]*.3+np.array([255,40,50])*.8,0,255).astype(np.uint8);return im
def phone(t,q,ans=0.):
    im=ramp(np.clip(.46+.10*np.sin((Y_*.9+noise(H,W,(12),4)*26)*.16)+.04*noise(H,W,1.,3),0,.99),hx('16283a 20405a 2e5c78 447e96 6aa4b2'),.9)
    x0_,y0_,w,h=84,78,150,276;cv2.rectangle(im,(x0_+7,y0_+9),(x0_+w+7,y0_+h+9),(10,22,36),-1);cv2.rectangle(im,(x0_,y0_),(x0_+w,y0_+h),(14,16,26),-1);cv2.rectangle(im,(x0_+2,y0_+2),(x0_+w-2,y0_+h-2),(82,90,112),1);a,b,c,d=x0_+8,y0_+12,x0_+w-8,y0_+h-12
    k=(X_>=a)&(X_<c)&(Y_>=b)&(Y_<d);im[k]=ramp(np.clip(.25+.55*(Y_-b)/(d-b)+.03*noise(H,W,6,5),0,.99),hx('0c1840 14286a 1e4090 2c62b4 4a8cd0'),.9)[k]
    cx,cy=(a+c)//2,b+92
    for j in range(3):
        p=(t*.9+j/3)%1
        if ans<.5:cv2.circle(im,(cx,cy),int(34+34*p),(120,190,250) if p<.6 else (60,120,190),1)
    cv2.circle(im,(cx,cy),34,(10,20,48),-1);cv2.circle(im,(cx,cy),32,(236,242,248),-1)
    # brain icon from the real model
    bi=BRI;hh,ww=bi['m'].shape;s=im[cy-hh//2:cy-hh//2+hh,cx-ww//2:cx-ww//2+ww];s[bi['m']]=bi['im'][bi['m']]
    txt(im,(cx,b+26),'CALLING' if ans<.5 else 'ON THE LINE',VT(32),(170,220,255) if ans<.5 else (130,250,190),'mm');txt(im,(cx,cy+56),'NEURO-',VT(32),(255,255,255),'mm');txt(im,(cx,cy+80),'SURGEON',VT(32),(255,255,255),'mm')
    r=17+(2*math.sin(t*12) if ans<.5 else 0);col=(40,200,120);cv2.circle(im,(cx,d-32),int(r)+2,(6,30,30),-1);cv2.circle(im,(cx,d-32),int(r),col,-1);cv2.ellipse(im,(cx,d-26),(10,9),0,200,340,(255,255,255),4);return im
_b=asset('brain_side');_ys,_xs=np.nonzero(_b['m']);_q=(slice(_ys.min(),_ys.max()+1),slice(_xs.min(),_xs.max()+1));_sc=52/(_xs.max()-_xs.min());BRI=dict(im=cv2.resize(_b['im'][_q],None,fx=_sc,fy=_sc,interpolation=cv2.INTER_AREA),m=cv2.resize(_b['m'][_q].astype(np.uint8),None,fx=_sc,fy=_sc,interpolation=0)>0)
def lamp(v,t,t0,ok=None):
    """door-open lamp"""
    if t<t0:return
    y=int(lp(-46,26,ss(t,t0,t0+.18)));g=ok is not None and t>ok;s='HELP CALLED' if g else 'DOOR OPEN';x,w,h=14,int(VT(32).getlength(s))+46,34
    if y<0:return
    c=(60,226,140) if g else (255,62,66);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(16,16,28);p=.5+.5*math.sin(t*5);cx,cy=x+18,y+17
    for R,a in((15,.30),(12,.6)):
        k=np.hypot(np.arange(x,x+36)[None]-cx,np.arange(y,y+h)[:,None]-cy)<R;s_=v[y:y+h,x:x+36];s_[k]=(s_[k]*(1-a*(.6+.4*p))+np.array(c)*a*(.6+.4*p)).astype(np.uint8)
    cv2.circle(v,(cx,cy),8,(20,8,14),-1);cv2.circle(v,(cx,cy),7,c,-1);cv2.circle(v,(cx-2,cy-2),2,(255,240,236),-1);txt(v,(x+36,y+18),s,VT(32),(255,226,220) if not g else (214,255,232),'lm')
def clockf(v,x,y,r,a):
    cv2.circle(v,(x+2,y+3),r+2,(6,6,10),-1);cv2.circle(v,(x,y),r+2,(18,16,24),-1);cv2.circle(v,(x,y),r,(230,60,70),-1);k=np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y)<r-4;v[k]=CREAM[k]
    th=np.arctan2(np.arange(VW)[None]-x,-(np.arange(VH)[:,None]-y))%(2*np.pi);w=k&(th<a)&(np.hypot(np.arange(VW)[None]-x,np.arange(VH)[:,None]-y)<r-8);v[w]=(250,150,130)
    for i in range(12):b=i*math.pi/6;cv2.line(v,(int(x+(r-6)*math.sin(b)),int(y-(r-6)*math.cos(b))),(int(x+(r-10)*math.sin(b)),int(y-(r-10)*math.cos(b))),(50,44,60),2 if i%3==0 else 1)
    cv2.line(v,(x,y),(int(x+(r-11)*math.sin(a)),int(y-(r-11)*math.cos(a))),(30,24,40),3);cv2.line(v,(x,y),(x,y-r//2),(30,24,40),3);cv2.circle(v,(x,y),3,(226,40,56),-1)
