"""scenes of the wet sponge: chest behind the shirt, air sacs, the leaking vessel, chest wall with needle, tube and clamp, calendar, crowd"""
from kit import *
import kit
from scipy.spatial import cKDTree,Voronoi
from scipy.ndimage import gaussian_filter
D='/home/claude/px/vid/wetsponge/'
pk=lambda n:pickle.load(open(D+n+'.pkl','rb'))
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
AMB=hx('5a2c06 8e4e0a c07a14 e09a22 f4b838 ffd45e ffeb9a fff8d8');WAT=hx('0c2c58 164c86 2874b2 4a9cd4 7cc4ec b2e4fa e4f8ff');OUTL=(10,16,40)
WARD=pk('a/ward')
# ------------------------------------------------------------ small things
_BS={}
def ball(im,x,y,r,pal,ol):
    key=(r,pal.tobytes(),ol)
    if key not in _BS:
        k=np.zeros((H,W,3),np.uint8);k[:]=(255,0,255);kit._b(k,24,24,r,pal,ol);k=k[4:45,4:45];_BS[key]=(k,(k!=(255,0,255)).any(-1))
    a,m=_BS[key];x=int(round(x))-20;y=int(round(y))-20;ya,xa=max(0,-y),max(0,-x);yb,xb=min(41,im.shape[0]-y),min(41,im.shape[1]-x)
    if yb>ya and xb>xa:q=(slice(ya,yb),slice(xa,xb));s=im[y+ya:y+yb,x+xa:x+xb];s[m[q]]=a[q][m[q]]
def drop(im,x,y,r=4):ball(im,x,y,r,WAT,OUTL)
def bub(im,x,y,r,ol=(70,130,180)):
    x,y=int(x),int(y);cv2.circle(im,(x,y),r,ol,1);cv2.circle(im,(x,y),max(1,r-1),(226,244,252),-1 if r<3 else 1)
    if r>=3:im[y-1:y+1,max(0,x-2):x]=(255,255,255) if 0<y<im.shape[0] else 0
RBCP=hx('3a0610 6d0f1c a81e2a d63f3f f07a66 ffb9a0')
def rbc(im,x,y,r=6):
    ball(im,x,y,r,RBCP,(30,4,12));x,y=int(round(x)),int(round(y))
    if 2<y<im.shape[0]-3 and 2<x<im.shape[1]-3:cv2.circle(im,(x,y),max(1,r//2-1),(150,24,36),-1)
def tubeline(im,P,w,flow=0.,t=0.,pal=AMB,ol=(24,14,36),clear=False):
    P=np.asarray(P,float);q=[P.round().astype(np.int32)];c=pal if not clear else hx('3c5a74 6a8ea6 94b8ca bcd8e4 d8ecf2 eef8fa ffffff ffffff')
    cv2.polylines(im,q,False,ol,w+3);cv2.polylines(im,q,False,tuple(map(int,c[2])),w);cv2.polylines(im,[q[0]-np.array([0,max(1,w//6)])],False,tuple(map(int,c[4])),max(1,w-4));cv2.polylines(im,[q[0]-np.array([0,max(1,w//3)])],False,tuple(map(int,c[6])),max(1,w//5))
    if flow:
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(L[-1]/11)
        for i in range(n):
            d=(t*flow*60+i*L[-1]/n)%L[-1];x,y=np.interp(d,L,P[:,0]),np.interp(d,L,P[:,1]);j=i%3-1;y+=j*w*.22;cv2.line(im,(int(x),int(y)),(int(x)-(3 if flow>2 else 1),int(y)),(255,250,214) if i%2 else (150,84,10),1)
# ------------------------------------------------------------ hud
def hud(v,t,lit=None,oxy=None,y=26,red=False):
    if lit is not None:
        x,w,h=11,112,44;v[y+3:y+h+3,x+3:x+w+3]=(10,8,22);v[y:y+h,x:x+w]=(26,20,48);c=(255,206,80) if not red else (255,84,96);v[y:y+2,x:x+w]=c;txt(v,(x+8,y+24),'LITRES',SK,(196,190,226),'lm');txt(v,(x+w-8,y+24),'%.1f'%lit,VT(48),c,'rm')
    if oxy is not None:
        x,w,h=131,128,44;v[y+3:y+h+3,x+3:x+w+3]=(10,8,22);v[y:y+h,x:x+w]=(26,20,48);c=(90,220,250) if oxy>.75 else (255,186,70) if oxy>.5 else (255,84,96);v[y:y+2,x:x+w]=c;txt(v,(x+8,y+6),'OXYGEN',SK,(196,190,226));n=int(round(14*cl(oxy)))
        for i in range(14):
            on=i<n and not(oxy<.6 and i==n-1 and int(t*8)%2);v[y+22:y+37,x+8+i*8:x+14+i*8]=c if on else (52,44,82)
            if on:v[y+22:y+24,x+8+i*8:x+14+i*8]=np.minimum(255,np.array(c)+50)
# ------------------------------------------------------------ the ward
_sky=ramp(np.clip(.95-.55*Y_/220+.05*noise(H,W,16,3),0,.99),hx('3a86c8 58a6de 82c4ec b2e0f4 e0f4f8 fff6e0'),.9)
def sky(im,m,t,zoom=1.):
    s=np.roll(_sky,int(t*2),1).copy();hz=int(118*zoom)
    for i,(cx,cy,r) in enumerate(((210,40,20),(238,48,15),(258,60,24),(150,66,16),(172,60,12),(196,96,18))):cv2.ellipse(s,(int((cx+t*3)%330)-10,int(cy*zoom)),(int(r*1.7),int(r*.62)),0,0,360,(250,250,246),-1)
    im[m]=s[m];return im
_kw={}
def lev(L,cam):
    """screen row of the fluid surface for L litres"""
    return LV[cam][0]+(LV[cam][1]-LV[cam][0])*L/2.
def _pr(cam,p):
    ya,pi_=np.radians([cam[0],cam[1]]);y_,p_=ya,pi_;R=np.array([[1,0,0],[0,np.cos(p_),-np.sin(p_)],[0,np.sin(p_),np.cos(p_)]])@np.array([[np.cos(y_),0,np.sin(y_)],[0,1,0],[-np.sin(y_),0,np.cos(y_)]]);q=(np.array(p,float)-np.array(cam[3]))@R.T;return 150+q[0]*cam[2],260-q[1]*cam[2]
BAGC=np.array([-.30,-.665,.235]);WCAM=(-6,9,250,(-.04,-.14,0));BCAM=(-6,9,880,tuple(BAGC+[0,.045,0]))
LV={n:tuple(_pr(c,BAGC+[0,-.19+.165*l,.045])[1] for l in(0,2)) for n,c in(('W',WCAM),('B',BCAM))}
def ward(k,i,t,L=1.8,flow=2.,bagcam='W'):
    f=WARD[k][i];im=f['im'].copy();sky(im,f['sky'],t,1. if k[0]=='W' else 1.6)
    if k[0]=='W':
        b=f['bagm'];e=WARD['Wemp'][0]['im'];g=WARD['Wsm'][0]['im'];y=lev(L,'W');q=b&(Y_<y);im[q]=e[q];q=b&(Y_>=y);im[q]=g[q];q=b&(np.abs(Y_-y)<.8);im[q]=(255,246,200)
    if flow:
        P=np.asarray(f['tube']);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(4,int(d[-1]/9))
        for j in range(n):
            u=(t*flow*50+j*d[-1]/n)%d[-1];x,yy=int(np.interp(u,d,P[:,0])),int(np.interp(u,d,P[:,1]))
            if 1<x<W-2 and 1<yy<H-2 and f['tubem'][yy,x]:im[yy:yy+2,x:x+2]=(255,252,220) if j%2 else (170,98,12)
    return im
def bagshot(t,L,flow=1.,stop=0.,drip=False,shk=0.):
    f,e=WARD['Bag'];im=e['im'].copy();b=f['bagm']|e['bagm'];y0=lev(L,'B');yw=y0+(2.2*flow)*np.sin(X_*.09+t*9)+1.2*flow*np.sin(X_*.21-t*13);q=b&(Y_>=yw);im[q]=f['im'][q]
    q=b&(np.abs(Y_-yw)<2);im[q]=(255,248,206);q=b&(Y_>yw+2)&(Y_<yw+9)&(RIM<.5);im[q]=(255,214,90)
    x0=136;yt=151                     # inlet under the white bar
    if flow>.5:
        w=int(5+5*min(1.6,flow));yy=int(y0);cv2.rectangle(im,(x0-w,yt),(x0+w,yy+6),(232,160,30),-1);cv2.rectangle(im,(x0-w+2,yt),(x0-w+5,yy+4),(255,238,160),-1);cv2.rectangle(im,(x0+w-3,yt),(x0+w,yy+4),(176,104,16),-1)
        for i in range(7):yq=yt+((t*520+i*37)%max(20,yy-yt));cv2.line(im,(x0-w+7+(i*5)%max(3,w),int(yq)),(x0-w+7+(i*5)%max(3,w),int(min(yy,yq+12))),(255,250,214),1)
        r=np.random.default_rng(int(t*24))
        for i in range(int(12*flow)):cv2.circle(im,(int(x0+r.normal(0,17)),int(yy-abs(r.normal(0,9))+3)),int(r.integers(1,4)),(255,236,150),-1)
    else:
        q=(t*1.15)%1;yd=yt+4+(y0-yt)*min(1,(q*1.35)**2)
        if q<.74:ball(im,x0,yd,4,AMB,(90,44,6))
        else:cv2.ellipse(im,(x0,int(y0)),(int(4+60*(q-.74)),int(2+12*(q-.74))),0,0,360,(255,250,214),1)
        ball(im,x0,yt+1,int(2+2*q),AMB,(90,44,6))
    if flow:tubeflow(im,f,t,flow)
    if stop>0:
        ys=int(lev(1.5,'B'));x1=int(lp(24,276,stop));im[ys-2:ys+3,24:x1]=(90,8,26);im[ys-1:ys+2,24:x1]=(236,44,62)
        if stop>.6:cv2.rectangle(im,(196,ys-30),(262,ys-3),(90,8,26),-1);cv2.rectangle(im,(198,ys-28),(260,ys-5),(236,44,62),-1);txt(im,(229,ys-16),'STOP',VT(32),(255,250,240),'mm')
    return im
def tubeflow(im,f,t,flow):
    ys,xs=np.nonzero(f['tubem'])
    for j in range(6):
        y=int((t*flow*130+j*22)%128);k=xs[ys==y]
        if len(k)>8:im[y:y+5,int(k.mean())-4+(j*3)%8]=(255,250,214)
# ------------------------------------------------------------ chest
CA={k:pk('tc/C'+k) for k in('cage','ll','misc','heart')};RL=pk('a/rl');GN=pk('a/gown');SPX=.036*520/.56
def place(im,z,c,dx=0,dy=0):
    y0,x0,a,m,zz=c;y0=int(y0)+dy;x0=int(x0)+dx;h,w=m.shape;ya,xa=max(0,-y0),max(0,-x0);yb,xb=min(h,H-y0),min(w,W-x0)
    if yb<=ya or xb<=xa:return
    s=(slice(y0+ya,y0+yb),slice(x0+xa,x0+xb));q=(slice(ya,yb),slice(xa,xb));k=m[q]&(zz[q]>z[s]);im[s][k]=a[q][k];z[s][k]=zz[q][k]
def mk(c,dx=0):M_=np.zeros((H,W),bool);y0,x0,a,m,z=c;x0=int(x0)+dx;h,w=m.shape;M_[y0:y0+h,x0:x0+w]=m[:,:W-x0];return M_
CAV=np.zeros((H,W),bool)
for _d in np.linspace(0,SPX*.55,6):CAV|=mk(RL[0][1],int(_d))
CAV=cv2.dilate(cv2.morphologyEx(CAV.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((3,3)))>0
_ys,_xs=np.nonzero(CAV);CT,CB,CL,CR=_ys.min(),_ys.max(),_xs.min(),_xs.max()
_wa=np.arctan2(Y_-292,X_-148);WIN=(np.abs((X_-148)/118.)**2.6+np.abs((Y_-294)/142.)**2.6)**(1/2.6)+.012*np.sin(_wa*11)+.008*np.sin(_wa*23+1)
CBG=ramp(np.clip(.22+.07*noise(H,W,4,3),0,.99),hx('120818 24102a 3a1a3a 50284a'),.8);SHB=GN['im'].copy();SHB[~GN['m']]=ramp(np.clip(.6+.06*noise(H,W,20,2),0,.99),hx('2a8a96 48a2ac 6cbcc0 98d4d4'),.8)[~GN['m']]
_FT=noise(H,W,7,14)
DRN=bez([(10,392),(40,378),(56,352),(66,322),(74,308)],34)
def chest(t,F,k,s=0.,b=0.,water=0.,drain=1.,flow=0.,win=1.,air=False):
    """F fluid round the lung 0..1 (level), k how pressed the lung is, s push on the heart, water inside the lung"""
    if win<=.28:return SHB.copy()
    im=CBG.copy();z=np.full((H,W),-8.);bi=int(round(b*2));ns=4;si=int(round(cl(s)*ns));place(im,z,CA['cage']['back'][bi]);j=z>-7;im[j]=(im[j]*.80+np.array([14,14,40])*.2).astype(np.uint8)
    dc=CA['misc']['di'][min(ns,int(round(max(s,F*.6)*ns)))][bi];zb=z.copy();place(im,z,dc);below=np.cumsum(z>zb+1e-4,0)>0;place(im,z,CA['ll'][si][bi]);z1=z.copy();ki=int(round(cl(k)*12));dx=int(round(s*SPX*.5));place(im,z,RL[ki][int(round(b))],dx);rm=(z>z1+1e-4)
    if F>.01:
        x=(X_-CL)/(CR-CL);y=CB+6-(CB-CT-6)*F-13*np.clip(1-x*1.3,0,1)**2+1.2*np.sin(X_*.12+t*3)*(1 if flow else .5);cav=CAV&~rm&~below&(z<.04);q=cav&(Y_>y);v=np.clip(.56-.30*(Y_-y)/260+.07*_FT+.10*np.clip((60-X_)/40,0,1)+.05*np.sin((Y_+X_*.4)*.07-t*2),0,.99);a=ramp(v,AMB,.9);im[q]=(im[q]*.14+a[q]*.86).astype(np.uint8);e=cav&(np.abs(Y_-y)<1.4);im[e]=(255,246,196)
        e=q&(cv2.dilate(rm.astype(np.uint8),np.ones((3,3)))>0);im[e]=(120,62,8);r=np.random.default_rng(6)
        for i in range(26):
            xx=int(r.uniform(CL,CR)+3*math.sin(t+i));yy=int(r.uniform(CT,CB)+(t*(6+40*flow)+i*9)%40-20)
            if 0<=yy<H and 0<=xx<W and q[yy,xx]:im[yy,xx:xx+2]=(255,244,180)
    elif k>.05:q=CAV&~rm&(z<.04)&(RIM<.35);im[q]=(im[q]*.5+np.array([40,30,74])*.5).astype(np.uint8)
    if water>.01:
        ys,xs=np.nonzero(rm);a0,a1=ys.min(),ys.max();y=a1-(a1-a0)*water+2*np.sin(X_*.14+t*4);q=rm&(Y_>y);v=np.clip(.62-.26*(Y_-y)/200+.08*_FT,0,.99);a=ramp(v,WAT,.9);im[q]=(im[q]*.36+a[q]*.64).astype(np.uint8);e=rm&(np.abs(Y_-y)<1.6);im[e]=(236,250,255);r=np.random.default_rng(9)
        for i in range(46):
            xx=int(r.uniform(xs.min(),xs.max())+2*math.sin(t*3+i));yy=int(a1-((r.uniform(0,230)+t*r.uniform(16,34))%230))
            if yy<H and q[yy,xx]:bub(im,xx,yy,int(r.integers(1,4)))
    place(im,z,CA['misc']['air'][si]);place(im,z,CA['misc']['ijv'][si]);hs=CA['heart'];place(im,z,hs[si][int((t*1.35%1)*len(hs[0]))])
    if water>.6:
        for i in range(9):bub(im,150+5*math.sin(i*2.3+t*4),250-((t*30+i*17)%130),2+i%2)
    if drain>0:
        n=max(2,int(34*drain));P=DRN[:n];tubeline(im,P,9,0,t,clear=flow<=0 and F<.01)
        for i in range(max(0,n-14),n,4):x_,y_=P[i].astype(int);im[y_-1:y_+2,x_-1:x_+2]=(60,30,20)
        if flow:tubeline(im,P[::-1],9,flow,t)
    o=SHB.copy();q=WIN<win;o[q]=im[q]
    for lo,hi,c in((0,.022,(70,18,34)),(.022,.060,(236,164,134)),(.060,.072,(110,44,50)),(.072,.110,(250,250,252)),(.110,.120,(96,120,184))):e=(WIN>=win+lo*win)&(WIN<win+hi*win);o[e]=c
    e=(WIN>=win+.120)&(WIN<win+.17)&(RIM<.45);o[e]=(o[e]*.78).astype(np.uint8);return o
# ------------------------------------------------------------ air sacs
def _sacs():
    r=np.random.default_rng(4);gx,gy=np.meshgrid(np.arange(-1,5),np.arange(-1,7));P=np.stack([(gx+.5*(gy%2))*88+r.uniform(-15,15,gx.shape)+6,gy*82+r.uniform(-13,13,gx.shape)+12],-1).reshape(-1,2);d,i=cKDTree(P).query(np.stack([X_,Y_],-1).reshape(-1,2),k=6);P0=P[i[:,:1]];X=np.stack([X_,Y_],-1).reshape(-1,2)
    q=P[i[:,1:]];n=q-P0;L=np.linalg.norm(n,axis=2);ds=(((q+P0)/2-X[:,None])*n).sum(2)/L;c=7.;sd=-c*np.log(np.exp(-ds/c).sum(1));return P,i[:,0].reshape(H,W),sd.reshape(H,W),ds.min(1).reshape(H,W)
SP,SID,SSD,SHD=_sacs();_vo=Voronoi(SP);_VR=[]
for (a,b),rv in zip(_vo.ridge_points,_vo.ridge_vertices):
    if -1 in rv:continue
    p,q=_vo.vertices[rv[0]],_vo.vertices[rv[1]]
    if max(abs(p[0]-150),abs(q[0]-150))<230 and max(abs(p[1]-260),abs(q[1]-260))<340 and np.hypot(*(p-q))>26:_VR.append((p,q))
TIS=hx('3a1030 5c1c44 82305a a84c70 c87088 e29aa6 f6c8c6 ffe8e0');AIR=hx('0a1434 122250 1c3672 2a5096 4070b8 6496d4');LUM=hx('4a0818 7a1024 a81c30 cc3a40 e86a5a')
_n1=noise(H,W,9,21);_n2=noise(H,W,2.4,22);_n3=noise(H,W,20,23);_cel,_,_cg=cells(H,W,13,12,hx('5c1c44 82305a a84c70 c87088 e29aa6'),(60,16,48),7)
def _sacstate(o):
    T=lp(33,10.5,o)*(1+(.24*_n1+.10*_n3)*(1-o)**.8);wv=(1-o)*(5*np.sin(X_*.16+_n1)+4*np.sin(Y_*.19+_n3));sac=(SSD+wv*.6)>T;dd=SSD+wv*.6-T;im=_cel.copy();im=np.clip(im*(.72+.28*np.clip(SHD/T,0,1))[...,None],0,255).astype(np.uint8)
    lw=lp(3.2,5.2,o)*(1+.45*(1-o)*_n1);lum=SHD+.5*(1-o)*wv*.4<lw
    k=lum;im[k]=ramp(np.clip(.40+.22*(lw-SHD)/6+.08*_n2,0,.99),LUM,.8)[k];k=(~lum)&(SHD+.2*(1-o)*wv<lw+1.8);im[k]=(255,176,150);k=(~lum)&(SHD<lw+3.0)&(SHD>=lw+1.8);im[k]=(84,18,44)
    cy=SP[SID][...,1];cx=SP[SID][...,0];k=sac;im[k]=ramp(np.clip(.36-.0065*(X_-cx)-.0075*(Y_-cy)+.05*_n1,0,.99),AIR,.9)[k];k=sac&(dd<4.2);im[k]=ramp(np.clip(.62-.012*(X_-cx)-.012*(Y_-cy),0,.99),hx('8a3c62 b8607e dc909e f8c4c0 fff0e8'),.8)[k];k=sac&(dd<1.2)|((~sac)&(dd>-1.3));im[k]=(44,10,40);k=sac&(dd>=4.2)&(dd<7)&(X_<cx);im[k]=(im[k]*.7).astype(np.uint8);return im,sac&(dd>=4.2),SP
_SF=D+'a/sacs.pkl'
if not os.path.exists(_SF):pickle.dump([_sacstate(o)[:2] for o in np.linspace(0,1,11)],open(_SF,'wb'))
SACS=pickle.load(open(_SF,'rb'));_RND=np.random.default_rng(8).uniform(0,1,(60,4))
_SR=np.zeros(len(SP));_SR[:]=38
def sacs(t,o,leak=0.,fill=0.,speed=1.):
    im0,sac=SACS[int(round(cl(o)*10))];im=im0.copy()
    for i,(p,q) in enumerate(_VR):                          # cells squeeze along the walls
        for j in range(2):
            u=(t*speed*(.16+.10*o)+j/2+i*.37)%1;x,y=lp(p[0],q[0],u),lp(p[1],q[1],u)
            if -8<x<W+8 and -8<y<H+8:rbc(im,x,y,4 if o<.6 else 5)
    if fill>0:
        fl=fill*(.55+.75*_RND[SID%60,0]);cy=SP[SID][...,1];y=cy+40-82*np.clip(fl,0,.93)+1.6*np.sin(X_*.2+t*5+SID);q=sac&(Y_>y);im[q]=ramp(np.clip(.66-.0105*(Y_-y)+.05*_n1,0,.99),WAT,.9)[q];e=sac&(np.abs(Y_-y)<1.4);im[e]=(240,252,255);r=np.random.default_rng(5)
        for i,(cx,c) in enumerate(SP):
            if 0<cx<W and 0<c<H:
                f=min(.93,fill*(.55+.75*_RND[i%60,0]));yl=c+40-82*f
                for j in range(7):
                    x=cx+r.uniform(-26,26);yy=yl+r.uniform(-5,6)+1.5*math.sin(t*4+j+i)
                    if 0<=int(yy)<H and 0<=int(x)<W and sac[int(yy),int(x)]:bub(im,x,yy,2+j%3)
    if leak>0:
        for i,(p,q) in enumerate(_VR):
            m=(p+q)/2;n=np.array([-(q-p)[1],(q-p)[0]]);n=n/np.hypot(*n);sg=1 if i%2 else -1
            for sg in(1,-1):
                g=lp(p,q,.36+.28*_RND[i%60,1 if sg>0 else 2]);a=g+n*sg*5
                if not(0<g[0]<W and 0<g[1]<H):continue
                cv2.line(im,tuple(int(v) for v in g+n*sg*3),tuple(int(v) for v in g+n*sg*13),(120,206,246),3 if leak>.5 else 2)
                for j in range(2):
                    u=(t*1.5+_RND[(i*3+j)%60,3]+j/2)%1
                    if u<leak:e=g+n*sg*(11+20*u);e[1]+=16*u*u;drop(im,e[0],e[1],3)
    return im
# ------------------------------------------------------------ one tiny vessel, close
_VB=None
def vessel(t,g,flow=1.):
    """g 0 squashed .. .45 stretched .. 1 gaps wide open and leaking"""
    global _VB
    st=ss(g,0,.4);gp=ss(g,.4,1);y0=lp(222,188,st);y1=lp(262,302,st);sag=lambda x:5*np.sin(x/64.)
    if _VB is None:
        a=ramp(np.clip(.34+.10*noise(H,W,14,31)+.0009*(260-np.abs(Y_-260)),0,.99),AIR,.9);_VB=a
    im=_VB.copy();yc=Y_-sag(X_);tw=lp(34,20,st)
    k=(yc>y0-tw-14)&(yc<y1+tw+14);im[k]=_cel[k];e=(np.abs(yc-(y0-tw-14))<1.2)|(np.abs(yc-(y1+tw+14))<1.2);im[e]=(40,8,36)
    for ya,sg in((y0-tw-14,1),(y1+tw+14,-1)):k=((yc-ya)*sg>1)&((yc-ya)*sg<9);im[k]=ramp(np.clip(.72-.05*(yc-ya)*sg+.05*_n2+.10*np.sin(X_*.22),0,.99),hx('8a3c62 b8607e dc909e f8c4c0 fff0e8'),.7)[k];k=np.abs((yc-ya)*sg-9.6)<.9;im[k]=(70,16,50)
    k=(yc>y0)&(yc<y1);im[k]=ramp(np.clip(.34+.9*np.minimum(yc-y0,y1-yc)/110+.07*_n1,0,.99),hx('4a0818 6e1024 961a30 bc3240 d85450'),.9)[k]
    # lining cells : plates that slide apart
    pit=lp(66,92,st)+0*gp;ln=lp(64,58,gp) if st>.5 else lp(66,80,st);ln=lp(68,pit-2,st)-26*gp;gaps=[]
    for wy,sg,o in((y0,-1,0),(y1,1,.5)):
        for i in range(-1,6):
            cx=(i+o)*pit+18;yy=wy+sag(cx)+sg*3;M.blob(im,cx,yy,ln/2+1,7.5,hx('6a1a3e 9a3a58 c86478 ec9a9a ffd4c4'),(40,6,28),rot=.078*math.cos(cx/64.));cv2.ellipse(im,(int(cx),int(yy)),(10,4),0,0,360,(92,34,110),-1);cv2.ellipse(im,(int(cx)-2,int(yy)-1),(5,1),0,0,360,(160,96,180),-1);gaps.append((cx+pit/2,wy+sag(cx+pit/2),sg))
    n=lp(9,8,st)
    for i in range(int(n)):
        x=(t*flow*lp(16,62,st)+i*W*1.2/n)%(W*1.2)-24;y=(y0+y1)/2+sag(x)+lp(0,26,st)*math.sin(i*2.4+t*.7);r=int(lp(9,15,st))
        if st<.5:M.blob(im,x,y,17,9,RBCP,(30,4,12))
        else:M.blob(im,x,y,r,r*.86,RBCP,(30,4,12),rot=t*.8+i);M.blob(im,x,y,r*.45,r*.36,hx('6d0f1c 8c1826 a81e2a'),(120,20,32))
    if gp>.05:
        for gi,(gx,gy,sg) in enumerate(gaps):
            if not -20<gx<W+20:continue
            w=int(3+11*gp);ya=int(gy-sg*4);yb=int(gy+sg*(tw+16));a,b_=sorted((ya,yb));cv2.rectangle(im,(int(gx-w/2),a),(int(gx+w/2),b_),(46,122,190),-1);cv2.rectangle(im,(int(gx-w/2)+1,a),(int(gx-w/2)+3,b_),(178,228,250),-1)
            for j in range(5):
                u=(t*1.25+j/5+gi*.23)%1
                if u<gp:
                    x=gx+(10*math.sin(j*2.1+gi))*u;y=yb+sg*(4+(118 if sg>0 else 46)*u);y+=0 if sg>0 else 60*u*u;drop(im,x,y,3+(j+gi)%4)
                u2=(t*1.7+j/5)%1;im[int(lp(ya,yb,u2))%H,int(gx-w/2)+2+(j*2)%max(2,w-2):][:2]=(240,252,255)
        yl=H-6-70*gp+2*np.sin(X_*.1+t*4);q=Y_>yl;im[q]=ramp(np.clip(.7-.006*(Y_-yl)+.05*_n1,0,.99),WAT,.9)[q];im[np.abs(Y_-yl)<1.5]=(240,252,255)
    return im
# ------------------------------------------------------------ chest wall in section, needle just above a rib
RIBY=(108,262,416)
def _wall():
    h,w=H,112;Yq,Xq=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,3),np.uint8);wv=2.5*np.sin(Yq/52.)+noise(h,w,14,2);x=Xq+wv
    sk=ramp(np.clip(.62-.045*x+.10*noise(h,w,2,1),0,.99),hx('42201a 7a4230 a86a4c d09a74 f0c6a0'),.8);fa,_,_=cells(h,w,13,12,hx('8a5a18 b8822a dcae48 f2d272 fff0b0'),(96,56,16),5);st=np.sin((x*.55+Yq*.95+3*noise(h,w,7,3))*.62);mu=ramp(np.clip(.44+.24*st+.09*noise(h,w,2,8)-.10*((x-66)/30)**2,0,.99),hx('3a0810 5e121a 861f24 ac3634 cc5a4c ec8e78'),.8)
    im[:]=mu;k=x<40;im[k]=fa[k];im[np.abs(x-40)<1]=(70,22,22);k=x<13;im[k]=sk[k];im[np.abs(x-13)<.9]=(96,40,34);im[x<1.3]=(40,14,14)
    for yy in RIBY:
        e=((x-70)/18)**2+((Yq-yy)/27)**2;k=e<1;im[k]=ramp(np.clip(.82-.020*(x-70)-.012*(Yq-yy)+.08*noise(h,w,1.5,6),0,.99),hx('6e5a40 9a8462 c4b088 e6d8b4 fffaea'),.7)[k];k=e<.52;s,_,gp=cells(h,w,6,6,hx('5a1a1e 7e2c2c a8483e c87058'),(236,214,176),9);im[k]=s[k];im[(e<1)&(e>.90)]=(34,18,18);im[(e<.56)&(e>.50)]=(120,92,66)
        for j,(px,py,p) in enumerate(((74,yy+33,hx('1c2a5a 3a55a0 6a8ad0 c0d4f4')),(72,yy+43,hx('5a0c14 a41e26 e0483e ffb09a')),(74,yy+51,hx('7a5410 c09030 eccc60 fff4c0')))):M.blob(im,px,py,5.5 if j<2 else 3.6,5 if j<2 else 3.6,p,(24,6,16))
    k=x>96;im[k]=ramp(np.clip(.95-.10*(x-96)+.06*noise(h,w,2,12),0,.99),hx('8a3048 b85468 dc8488 f6b8b0 fff0e6'),.7)[k];im[np.abs(x-96)<.8]=(70,18,34);m=x<104;im[(x>102.6)&m]=(30,6,18);return im,m
WL,WLM=_wall();WX=128
_lt,_,_lg=cells(H,W,20,18,hx('5a2030 8a3c4e b86272 dc8e92 f6c0ba'),(60,16,34),12);_OB=ramp(np.clip(.55+.08*noise(H,W,24,5),0,.99),hx('1c5a70 2a7286 44909c 6cb0b4 9cd0cc'),.9)
NY=214                                  # needle height: just over the top of the middle rib
def section(t,pull,ndl=1.,L=.3):
    """pull 0..1 syringe drawn back"""
    im=_OB.copy();a=ramp(np.clip(.50+.10*_FT+.05*np.sin(Y_*.06-t*2),0,.99),AMB,.9);k=X_>WX+90;im[k]=a[k]
    lx=lp(266,256,L)+5*np.sin(Y_/70.+1)+2*np.sin(t*2);k=X_>lx;im[k]=_lt[k];k=(X_>lx)&(X_<lx+7);im[k]=ramp(np.clip(.95-.11*(X_-lx),0,.99),hx('8a3048 b85468 dc8488 f6b8b0 fff0e6'),.7)[k];im[np.abs(X_-lx)<1.2]=(50,12,28)
    s=im[:,WX:WX+112];s[WLM]=WL[WLM];r=np.random.default_rng(3)
    # shirt with its small opening
    x0=WX-13+3*np.sin(Y_/38.);op=np.abs(Y_-NY)<17;k=(X_>x0)&(X_<x0+11)&~op;im[k]=ramp(np.clip(.8-.04*(X_-x0)+.05*_n2,0,.99),hx('8a94ba aab4d2 ccd4e6 e8edf5 ffffff'),.8)[k];k2=k&(((Y_/16)%1)<.35);im[k2]=(92,136,200);k=(np.abs(X_-x0)<1)&~op|((np.abs(np.abs(Y_-NY)-17)<1.2)&(X_>x0)&(X_<x0+11));im[k]=(50,60,120)
    for i in range(14):
        yy=(r.uniform(60,470)+0);xx=WX+108+r.uniform(0,18);u=(t*.8+i/18)%1;y=lp(yy,NY,u**2*.8*(pull>0));im[int(y)%H,int(lp(xx,234 if 0 else xx,u))]=(255,246,190)
    off=int((1-ndl)*-150);tx=WX+124+off;I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(16,16,40);hb=WX-26+off
    d.rectangle((hb,NY-2,tx-7,NY+2),fill=(196,208,222),outline=ol);d.polygon([(tx-8,NY-2),(tx,NY+2),(tx-8,NY+2)],fill=(236,242,250),outline=ol);d.line((hb,NY-1,tx-9,NY-1),fill=(255,255,255))
    d.polygon([(hb-14,NY-8),(hb,NY-4),(hb,NY+4),(hb-14,NY+8)],fill=(226,60,120),outline=ol);bl=62;bx=hb-14-bl;d.rectangle((bx,NY-19,hb-14,NY+19),fill=(214,234,242),outline=ol);e=int(hb-16-(bl-8)*pull);d.rectangle((e,NY-16,hb-16,NY+16),fill=(240,178,48));d.rectangle((e,NY-16,hb-16,NY-11),fill=(255,240,180));d.rectangle((e,NY+11,hb-16,NY+16),fill=(190,118,20));d.rectangle((e-6,NY-17,e,NY+17),fill=(46,42,74))
    for i in range(1,8):d.line((bx+i*8,NY-19,bx+i*8,NY-(9 if i%2 else 13)),fill=(60,70,120))
    d.rectangle((bx-4,NY-27,bx,NY+27),fill=(180,206,220),outline=ol);d.rectangle((e-90,NY-5,e-6,NY+5),fill=(236,240,248),outline=ol);im[:]=np.array(I)
    if pull>0 and ndl>.98:
        for i in range(9):q=(t*2.2+i/9)%1;x=int(lp(tx-6,hb,q));im[NY,x-3:x]=(255,214,90)
    return im,(WX+70,RIBY[1]-20),(tx-10,NY)
# ------------------------------------------------------------ tube, clamp, hand
HND=pk('a/hand');_b0=WARD['Csm'][0]['im'];_s=cv2.resize(cv2.resize(_b0,(25,44),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR).astype(float);CLB=np.clip(np.floor(_s/18+RIM[...,None]*.9)*18*np.array([.62,.60,.80]),0,255).astype(np.uint8)
def clamp(t,k,shut):
    """k hand comes in 0..1 ; shut 0..1"""
    im=CLB.copy();y=218;cx=172;gap=lp(17,3,shut);dy=lambda x:6*np.sin(x/60.+.4);yc=Y_-y-dy(X_);sq=np.clip(1-((X_-cx)/20)**2,0,1)**.7;hw=17-(17-3)*shut*sq;d=np.abs(yc);live=shut<.6
    k_=d<hw+4;im[k_]=ramp(np.clip(.7-.022*yc,0,.99),hx('4a6c88 7ea4ba b4d2de def0f4 ffffff'),.7)[k_];k_=d<hw;v=np.clip(.62-.021*yc+.05*np.sin(X_*.10+t*(9 if live else .4))+.05*_n1,0,.99);im[k_]=ramp(v,AMB,.8)[k_];im[np.abs(d-hw-4)<1]=(26,20,56);im[np.abs(d-hw)<.8]=(130,78,14);q=(yc<-hw*.45)&(yc>-hw*.62)&(d<hw);im[q]=(255,250,220)
    for i in range(26):
        x=(((t if live else 0)*-150+i*37)%330)-10
        if not live and x>cx-20:x=(x+7*math.sin(t+i))
        yy=y+dy(x)+11*math.sin(i*2.7);
        if live:cv2.line(im,(int(x),int(yy)),(int(x)+7,int(yy)),(255,246,190) if i%2 else (170,100,14),1)
    for sg in(-1,1):                                      # two jaws, raspberry plastic
        yy=int(y+dy(cx)+sg*(gap+10));a=np.array([(cx-30,yy-8),(cx+26,yy-8),(cx+30,yy),(cx+26,yy+8),(cx-30,yy+8)]);cv2.fillPoly(im,[a+[3,4]],(40,34,70));cv2.fillPoly(im,[a],(196,44,104));cv2.fillPoly(im,[np.array([(cx-28,yy-6),(cx+24,yy-6),(cx+24,yy-3),(cx-28,yy-3)])],(250,140,180));cv2.polylines(im,[a],True,(50,8,40),2)
        for x in range(cx-20,cx+24,8):cv2.line(im,(x,yy+sg*2),(x,yy+sg*6),(120,16,60),1)
    cv2.ellipse(im,(cx+28,int(y+dy(cx))),(12,int(gap+12)),0,-90,90,(50,8,40),9);cv2.ellipse(im,(cx+28,int(y+dy(cx))),(12,int(gap+12)),0,-90,90,(214,60,120),5)
    if k>0:
        h=HND[int(round(shut*3))];sc=1.45;tipx=(h['idx'][0]+h['th'][0])/2-8;tipy=(h['idx'][1]+h['th'][1])/2;X0=lp(cx-160,cx-6,k);Y0=lp(y+300,y+dy(cx)+4,k);put(im,h['im'],h['m'],X0-(tipx-170)*sc,Y0-(tipy-170)*sc,sc)
    return im,(cx,y+int(dy(cx)))
# ------------------------------------------------------------ calendar, crowd, wall suction
_cb=ramp(np.clip(.5+.07*noise(H,W,18,6)-.0006*(Y_-200),0,.99),hx('1c5a68 2c747e 468e94 6aaaaa 98c8c4'),.9)
def calendar(t,turn,mark):
    """a blank wall calendar; turn 0..1 flips the top page"""
    im=_cb.copy();x0,y0,x1,y1=52,120,248,372;im[y0+8:y1+10,x0+9:x1+10]=(18,56,68)
    def page(cur,sh=1.):
        a=np.zeros((y1-y0,x1-x0,3),np.uint8);a[:]=(np.array([250,246,236])*sh).astype(np.uint8);a[:44]=(214,52,112) if cur==0 else (60,110,190);a[42:45]=(110,16,60)
        for i in range(7):
            for j in range(5):
                x,y=14+i*25,62+j*36;a[y:y+24,x:x+18]=(np.array([226,220,214])*sh).astype(np.uint8);a[y:y+3,x:x+18]=(np.array([176,170,190])*sh).astype(np.uint8)
        return a
    a=page(1)
    im[y0:y1,x0:x1]=a
    if mark>0:cv2.ellipse(im,(x0+14+4*25+9,y0+62+2*36+12),(19,20),-10,0,int(360*mark),(224,40,70),3)
    if turn<1:
        b=page(0);h=int((y1-y0)*(1-turn));sk=turn*46
        if h>3:
            c=cv2.resize(b,(x1-x0,h),interpolation=0);q=np.clip(c*(1-.35*turn),0,255).astype(np.uint8)
            for r in range(h):o=int(sk*(r/h)**2);im[y0+r,min(W-1,x0+o):min(W,x1+o)]=q[r,:min(W,x1+o)-min(W-1,x0+o)]
            im[min(H-1,y0+h),x0:x1]=(90,60,90)
    for i in range(9):x=x0+14+i*21;cv2.ellipse(im,(x,y0-2),(4,9),0,0,360,(40,36,70),2);im[y0-9:y0+2,x-1]=(220,226,240)
    cv2.rectangle(im,(x0,y0),(x1,y1),(40,30,70),2);return im
_m=WARD['Wsm'][0]
def _mini(k,i):
    f=WARD[k][i];ys,xs=np.nonzero(f['man']);a,b,c,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1;s=.255;sz=(int((d-c)*s),int((b-a)*s));m=cv2.resize(f['man'][a:b,c:d].astype(np.float32),sz,interpolation=cv2.INTER_AREA)>.45;o=np.where(f['man'][...,None],f['im'],(26,20,48)).astype(np.uint8);return cv2.resize(o[a:b,c:d],sz,interpolation=cv2.INTER_AREA),m
MINI=[_mini('Wsm',0),_mini('Wco',1)]
def crowd(t,q):
    """rows of the same patient; a red ring that will not settle"""
    im=ramp(np.clip(.36+.05*noise(H,W,20,9) if 0 else .36-.0005*(Y_-200),0,.99),hx('0e0c2a 181640 262458 36366e'),.9).copy();n=int(q*7);r=np.random.default_rng(3+n);sel=(int(r.integers(1,5)),int(r.integers(1,6)))
    for j in range(8):
        for i in range(6):
            on=(i,j)==sel;a,m=MINI[1 if on else 0];x=int(18+i*46+(10 if j%2 else 0)+a.shape[1]/2);y=int(56+j*58+a.shape[0]/2);b=a if on else np.clip(a*np.array([.42,.44,.66])+np.array([10,8,30]),0,255).astype(np.uint8);h,w=m.shape;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
            y0,x0=y-h//2,x-w//2
            if y0<0 or x0<0 or y0+h>H or x0+w>W:continue
            s=im[y0:y0+h,x0:x0+w];s[o]=(8,6,24);s[m]=b[m]
            if on:cv2.circle(im,(x,y),30,(90,8,26),5);cv2.circle(im,(x,y),30,(246,60,78),2)
    return im
SU=pk('a/suct');SG=pk('a/sponge')
def suction(t):
    im=SU['im'].copy();j=SU['jar'];y=-.33+.21*min(1,.35+.18*t);q=j&(SU['Y']<y);im[q]=ramp(np.clip(SU['v']*.9-.05,0,.99),AMB,.8)[q];q=j&(np.abs(SU['Y']-y)<.003);im[q]=(255,248,206);cx,cy=map(int,SU['face']);r=int(SU['r'])
    for a in range(-210,31,24):b=math.radians(a);cv2.line(im,(int(cx+(r-12)*math.cos(b)*.93),int(cy+(r-12)*math.sin(b))),(int(cx+(r-5)*math.cos(b)*.93),int(cy+(r-5)*math.sin(b))),(60,60,100) if a<-30 else (226,40,60),2)
    a=math.radians(-210+226*min(1,ss(t,.05,.45))+5*math.sin(t*50));cv2.line(im,(cx,cy),(int(cx+(r-14)*math.cos(a)*.93),int(cy+(r-14)*math.sin(a))),(226,40,60),3);cv2.circle(im,(cx,cy),5,(40,36,70),-1);rr=np.random.default_rng(int(t*30))
    for i in range(16):xx=int(cx+rr.uniform(-46,46));yy=int(rr.uniform(330,470));q=0<=yy<H and 0<=xx<W and j[yy,xx] and SU['Y'][yy,xx]<y;(bub(im,xx,yy,int(rr.integers(1,4))) if q else None)
    return im
def sponge(k,book=None,t=0.):
    """k 0 flat..1 open; book None or how far it has lifted, px"""
    i=int(round(cl(k)*12));im=SG['F'][i]['im'].copy()
    if book is not None:
        b=SG['book'];dy=int(SG['top'][i]-SG['bot']-book)
        if dy>-460:
            m=np.zeros((H,W),bool);a=np.zeros((H,W,3),np.uint8);m[:H+dy]=b['m'][-dy:] if dy<0 else b['m'][:H];a[:H+dy]=b['im'][-dy:];im[m]=a[m]
    return im
if __name__=='__main__':
    I=[chest(1.,.95,1.,.5,0,drain=0),chest(1.,.4,.6,.2,0,flow=1.5),chest(1.,0,0,0,.5),chest(1.,0,0,0,.5,water=.6),sacs(1.,0),sacs(1.,.5),sacs(1.,1.,1.),sacs(1.,1.,1.,.6),vessel(1.,0),vessel(1.,.4),vessel(1.,1.),section(1.,.6)[0],clamp(1.,1.,0)[0],clamp(1.,1.,1.)[0],calendar(0,.4,0),crowd(0,0),suction(.6),sponge(0,0),sponge(.6,140),bagshot(1.,.7,1.6),bagshot(1.,1.5,.2,1.),ward('Wsm',0,1.,1.)]
    while len(I)%8:I.append(I[0]*0)
    cv2.imwrite(D+'t/sc.png',np.concatenate([np.concatenate(I[i:i+8],1) for i in range(0,len(I),8)],0)[...,::-1])
