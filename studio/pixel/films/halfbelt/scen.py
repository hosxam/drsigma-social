"""body map with its stripes, skin patch, ganglion, her, the girl, soap, tablet, drip"""
import sys;sys.path[:0]=['/home/claude/px/vid/halfbelt','/home/claude/px/vid/hungryjaw','/home/claude/px']
from kit import *
import pickle,os
from scipy.ndimage import gaussian_filter as gf
from facepe import paint
from oldage import age
HERE='/home/claude/px/vid/halfbelt/';A_=HERE+'a/'
LD=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
MP=LD('map' if os.path.exists(A_+'map.pkl') else 'mapT');X,Y=X_,Y_
for _q in MP['turn']:_q['noarm']=True
u8=lambda a:np.clip(a,0,255).astype(np.uint8);BB=np.tile(B8+.5,(66,38))[:H,:W]
RED=(206,26,48);TEAL=(20,150,138);AMB=(236,140,24);VIO=(120,70,200);GLOW=np.array([255,236,150])
def dith(im,k,col,a):
    """ordered-dither mix of a colour where k (mask), a = strength map or number"""
    q=k&(BB<a);im[q]=(im[q]*.45+np.array(col)*.55).astype(np.uint8)
def dust(im,t,n=22,col=(150,140,220),s=3):
    r=np.random.default_rng(s);x=(r.uniform(0,W,n)+t*r.uniform(-8,8,n))%W;y=(r.uniform(0,H,n)-t*r.uniform(4,14,n))%H
    for a,b,k in zip(x,y,r.integers(1,3,n)):im[int(b):int(b)+k,int(a):int(a)+k]=col
def _bgmap():
    im=bgd('120a26 1c1038 281848 36225c 463074',5,(150,250,120)).astype(np.uint8);g=(X.astype(int)%20==0)&(Y.astype(int)%4==0)|(Y.astype(int)%20==0)&(X.astype(int)%4==0);im[g]=(74,56,120);return im
BG=_bgmap()
# ------------------------------------------------ body map: which stripe does each skin pixel belong to
YPT=.625-np.cumsum(np.r_[0,np.linspace(.0205,.0250,11)]);EDG=np.r_[.625+.0205*np.array([3.5,2.5,1.5,.5]),(YPT[:-1]+YPT[1:])/2,YPT[-1]-.0125-.027*np.arange(9)]   # boundaries, top to bottom; stripe k lies between EDG[k],EDG[k+1]
T5=7  # EDG[3] is the top of T1 -> T5 = 3+4
drop=lambda th:np.interp(th/np.pi,[0,.30,.55,.78,1.],[0,.030,.058,.078,.066])
def prep(q):
    if 'lev' in q:return q
    q['im']=np.minimum(q['im'],np.array([200,219,240])).astype(np.uint8)
    P=q['P'].astype(np.float32);x,y,z=P[...,0],P[...,1],P[...,2]+.004;th=np.arctan2(np.abs(x),-z);b=y+drop(th);lev=np.clip(np.searchsorted(-EDG,-b)-1,-1,len(EDG)-2)
    arm=(np.abs(x)>np.interp(y,[.40,.50,.53,.60,.62],[.30,.185,.162,.142,.10]))&(not q.get('noarm',False))
    lev[arm|~q['m']|(y<.012)]=-1;q['lev']=lev;q['left']=x>0;q['th']=th;q['b']=b;q['edge']=np.zeros(lev.shape,bool)
    for dy,dx in((1,0),(0,1)):q['edge']|=(np.roll(lev,(dy,dx),(0,1))!=lev)&(lev>=0)
    q['mid']=np.abs(x)*q['view']['s'];q['front']=(P-q['view']['c'])@q['view']['R'].T[:,2];q['xs']=x*q['view']['s'];q['lum']=(q['im']@np.array([.3,.59,.11]))/255.;k=q['edge']&(lev>=0);q['im']=q['im'].copy();q['im'][k]=(q['im'][k]*.80).astype(np.uint8);return q
HUE=hx('2fb4c8 f0a63c 8a6ce0 5ccf7e e8688c 4a86ea d8d04a')
def bmap(q,a=None,hot=0.,front=9.,line=0.,neutral=1.):
    """a: function(level array,left array)->0..1 amount of stripe colour; hot: glow of her own stripe up to angle front"""
    prep(q);im=BG.copy();m=q['m'];b=q['im'];im[m]=b[m]
    if a is not None:
        k=q['lev']>=0;am=np.where(k,a(q['lev'],q['left'],q),0.);hu=HUE[(q['lev']+np.where(q['left'],3,0))%7];c=u8(hu*(q['lum'][...,None]*1.05+.12));w=am[...,None];im=np.where(k[...,None],im*(1-w)+c*w,im).astype(np.uint8);e=q['edge']&(am>.5);im[e]=u8(c[e]*.45)
    if hot>0:
        k=(q['lev']==T5)&q['left']&(q['th']<front);c=np.clip(np.array([255,92,72])*(q['lum'][...,None]*.85+.38),0,255);im[k]=(im[k]*(1-hot)+c[k]*hot).astype(np.uint8);e=k&(q['th']>front-.10)&(front<3.2);im[e]=(255,240,180)
    if line>0:midline(im,q,line)
    e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(16,10,40);return im
def midline(im,q,k,w=1.6,y0=0.,y1=.60):
    prep(q);z=(q['P'][...,2]>.0)&q['m']&(q['P'][...,1]<y1)&(q['P'][...,1]>lp(y1,y0,min(1,k)));d=np.abs(q['xs']);im[z&(d<w+5)&(BB<.40)]=(255,214,110);im[z&(d<w+1.5)]=(255,226,130);im[z&(d<w-.4)]=(255,255,236)
# ------------------------------------------------ blisters on the map
BL=hx('3c0a18 74182a a83844 d06a5c e89c7c f6c8a0 fee6c8 ffffff')
def ball(im,x,y,r,pal=BL,line=(60,8,22)):
    x0,x1,y0,y1=int(max(0,x-r-2)),int(min(im.shape[1],x+r+3)),int(max(0,y-r-2)),int(min(im.shape[0],y+r+3))
    if x1<=x0 or y1<=y0 or r<.8:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);dx,dy=(xx-x)/r,(yy-y)/r;d=dx*dx+dy*dy;o=im[y0:y1,x0:x1];o[(d<(1+1.1/r)**2)]=line;k=d<1;nz=np.sqrt(np.clip(1-d,0,1));v=.22+.55*np.clip(-.5*dx-.6*dy+.62*nz,0,1)+.16*np.clip(dx*.6+dy*.7,0,1);v[(np.hypot(dx+.36,dy+.40)<.26)]=.99
    bb=BB[:y1-y0,:x1-x0];o[k]=pal[np.clip(np.floor(v*len(pal)+(bb-.5)*.7),0,len(pal)-1).astype(int)][k]
def _sites(n=46,seed=4):
    r=np.random.default_rng(seed);o=[]
    for _ in range(4000):
        c=r.integers(0,9);th=np.clip(.55+c*.30+r.normal(0,.085),.4,3.02);f=np.clip(.5+r.normal(0,.20),.14,.86)
        if all(abs(th-a)*.14>.0085 or abs(f-b)*.023>.0062 for a,b,_ in o):o.append((th,f,r.uniform(.0040,.0064)))
        if len(o)>=n:break
    return o
SITES=_sites()
def sites(q):
    if 'st' not in q:
        prep(q);o=[];k=(q['lev']==T5)&q['left'];ys,xs=np.nonzero(k);t_=q['th'][k];f_=(EDG[T5]-q['b'][k])/(EDG[T5]-EDG[T5+1])
        for th,f,r in SITES:
            d=np.abs(t_-th)*.14+np.abs(f_-f)*.023
            if len(d)and d.min()<.004:i=d.argmin();o.append((xs[i],ys[i],r*q['view']['s'],th))
        q['st']=o
    return q['st']
def blist(im,q,g):
    """g(theta)->0..1 growth of the blister at that angle (seconds-driven)"""
    st=sites(q);R_=np.full(im.shape[:2],9.)
    for x,y,r,th in st:
        a=g(th)
        if a<=0:continue
        x0,x1,y0,y1=int(max(0,x-r*4)),int(x+r*4),int(max(0,y-r*4)),int(y+r*4);s=(slice(y0,y1),slice(x0,x1));R_[s]=np.minimum(R_[s],np.hypot(X[s]-x,Y[s]-y)/(r*2.3*min(1,a*1.6)+.01))
    k=(R_<1.25)&(q['lev']==T5)&q['left'];n=(1.25-R_)*1.5;s=k&(BB<n);im[s]=u8(np.array([222,58,62])*(q['lum'][s][:,None]*.75+.42))
    for x,y,r,th in st:
        a=g(th)
        if a>0:ball(im,x,y,r*(1.+.25*math.sin(min(1,a)*math.pi))*min(1,a))
# ------------------------------------------------ inside: ghost body, ribs, the one wire
def ghost(q,t,path=None,sp=None,glow=0.,bead=0.,dim=.34,rest=1.):
    if 'gh' not in q:
        prep(q);g=q['lum'];P=hx('0a0a30 141450 202478 3040a4 5470d0 90b0f0');b=ramp(np.clip(g*.62+.02,0,.99),P,.9).astype(np.uint8);im=BG.copy();im[q['m']]=b[q['m']];e=q['m']&(cv2.erode(q['m'].astype(np.uint8),np.ones((3,3)))==0);im[e]=(150,190,255);i=q['inn'];im[i['m']]=i['im'][i['m']];q['gh']=im
    im=q['gh'].copy()
    if rest<1:i=q['inn'];im[i['m']]=u8(im[i['m']]*(.35+.65*rest))
    a,m,hid=q['inn']['n'];im[m&~hid]=a[m&~hid];k=m&hid&(BB<.55);im[k]=u8(a[k]*.8);p=q['inn']['path']
    if glow>0:
        d=cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0;dith(im,d&~m,(255,120,60),glow*.6);im[m&(BB<glow)]=u8(im[m&(BB<glow)]*.35+np.array([255,110,64])*.75)
    bx,by=q['inn']['bead'][:2]
    if bead>0:
        for r,c in((13,(255,110,70)),(9,(255,190,110))):dith(im,np.hypot(X-bx,Y-by)<r+1.5*math.sin(t*9),c,bead*.6)
    return im,p,(bx,by)
def _virus(r,seed=0):
    n=int(r*2+9);y,x=np.mgrid[0:n,0:n]-n/2+.5;d=np.hypot(x,y);a=np.arctan2(y,x);k=d<r;sp=(d<r+2.4)&(np.cos(a*9+seed)>.55);im=np.zeros((n,n,3),np.uint8);im[sp]=(255,150,214);im[(d<r+1)]=(40,6,44);v=np.clip(.35+.5*(-x-y)/(r*1.6)*.7+.25*np.sqrt(np.clip(1-(d/r)**2,0,1)),0,.99);PV=hx('4a0c50 7c1a80 b432a6 e25cc0 ff98dc ffe0f6');im[k]=PV[(v*6).astype(int)][k]
    c=d<r*.42;im[c]=(255,226,120);return im,sp|(d<r+1)
VR={r:[_virus(r,s) for s in(0,1.6)] for r in(3,4,5,7,9)}
def virus(im,x,y,r=5,j=0,dim=0.):
    a,m=VR[r][int(j)%2];h,w=m.shape;x0,y0=int(x-w/2),int(y-h/2);xa,ya,xb,yb=max(0,x0),max(0,y0),min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if xb<=xa or yb<=ya:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));o=im[ya:yb,xa:xb];o[m[s]]=u8(a[s][m[s]]*(1-dim)+np.array([60,60,120])*dim)
def onp(p,u):u=cl(u)*(len(p)-1);i=min(len(p)-2,int(u));return p[i][:2]*(1-u+i)+p[i+1][:2]*(u-i)
# ------------------------------------------------ inside the root: nerve cells of the ganglion
def _gang():
    im=cells(H,W,30,20,hx('1c0c34 2a1448 3c1f60 50307c 684498 8a64b4'),(16,6,30),seed=11,rot=.35)[0].astype(np.uint8)
    # bundles of wires, running from the skin (right) to the spine (left)
    fb=np.full((H,W),-1.);C=[((-10,150),(90,205),(190,300),(310,352)),((-10,120),(100,180),(200,268),(310,316)),((-10,182),(70,232),(180,334),(310,388))]
    PF=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678')
    for c in C:
        d,u=polyd(X,Y,bez([np.array(q,float) for q in c],60))[:2]
        k=d<17;f=.30+.42*np.sqrt(np.clip(1-(d/17)**2,0,1))+.16*np.sin(d*1.35)+.04*np.sin(u*90);v=ramp(np.clip(f,0,.99),PF,.8);im[d<19]=(34,12,10);im[k]=v[k]
    r=np.random.default_rng(3);S=[(62,92,36),(142,66,32),(226,96,40),(262,178,33),(38,300,38),(70,392,42),(158,410,38),(250,446,40),(132,136+4,30),(20,214-20,24)]
    for i,(x,y,R) in enumerate(S):cell(im,x,y,R,i)
    return im
def cell(im,x,y,R,s=0,big=False):
    n=gf(np.random.default_rng(s).standard_normal((H,W)),1.3);n/=n.std();a=np.arctan2(Y-y,X-x);d=np.hypot(X-x,Y-y)/(R*(1+.035*np.sin(3*a+s)+.02*np.sin(5*a+2*s)))
    k=d<1.27;im[k]=ramp(np.clip(.42+.25*np.cos(a+2.3)+.05*n,0,.99),hx('2a0c3a 44185a 642a7c 86429a a866b8'),.8)[k];im[(d>1.24)&(d<1.30)]=(22,6,30)
    N=int(R*.42)
    for j in range(N):
        t=2*np.pi*j/N+s;px,py=x+math.cos(t)*R*1.135,y+math.sin(t)*R*1.135;ball(im,px,py,max(2.4,R*.075),hx('2a0a4c 4a1c7c 7038ac 9c64d0 c8a0ec ffffff'),(20,4,34))
    k=d<1.;nz=np.sqrt(np.clip(1-d*d,0,1));v=.18+.40*np.clip(-.45*np.cos(a)*d-.62*np.sin(a)*d+.62*nz,0,1)+.05*n+.06*(1-d);im[k]=ramp(np.clip(v,0,.99),hx('5a1c1c 8a3424 b85430 dc7c40 f2a45c fcc884 ffe6b8'),.9)[k];im[(d>.965)&(d<1.02)]=(48,10,20)
    d2=np.hypot(X-x-R*.04,Y-y+R*.02)/(R*.44);k=d2<1;v=.46+.30*np.clip(-.5*(X-x)/R-.6*(Y-y)/R+.4,0,1)+.05*n;im[k]=ramp(np.clip(v,0,.99),hx('30306e 4a50a0 6c7cc8 96a8e4 c4d2f6 f0f4ff'),.8)[k];im[(d2>.93)&(d2<1.05)]=(26,20,70)
    if not big:ball(im,x+R*.10,y+R*.02,R*.12,hx('1a1450 34248a 5a48c0 9488ec d0c8ff'),(14,10,50))
GC=(150,246);GR_=62
def _gbase():
    im=_gang();c=bez([np.array(q,float) for q in((GC[0]+40,GC[1]+36),(214,300),(240,330),(312,338))],50);d,u=polyd(X,Y,c)[:2];im[d<12]=(34,12,10);k=d<10;im[k]=ramp(np.clip(.36+.5*np.sqrt(np.clip(1-(d/10)**2,0,1))+.05*np.sin(u*70),0,.99),hx('784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa'),.8)[k];cell(im,*GC,GR_,21,True);return im,c
GB,GW=_gbase()
def gang(t,inn=1.,wake=0.,out=0.,stop=0.,n=5):
    """inn: 0..1 the viruses arrive along the wire; wake 0 asleep 1 awake; out: they travel out; stop: medicine holds them"""
    im=GB.copy();x0,y0=GC[0]+2,GC[1]-1;R=np.hypot(X-x0,Y-y0)
    if wake<1:im=u8(im*(np.array([.62,.66,.92])*(1-wake)+wake)) if inn>=1 else u8(im*(1-(1-np.array([.62,.66,.92]))*ss(inn,.8,1.)))
    if wake>0:
        dith(im,(R<30),(255,90,150),wake*(.45+.12*math.sin(t*8))*(1-stop));dith(im,(R>=30)&(R<GR_+16),(255,150,90),wake*.28*(1-stop))
    if stop>0:dith(im,R<GR_,(120,240,220),stop*.40)
    P=np.concatenate([GW[::-1],np.array([[x0+18,y0+14]])]);N=n+int(wake*7*(1-0*stop))
    for i in range(N):
        a=i*2.4+.3;r=5+15*math.sqrt((i+.4)/12.);w=(1.2+3.4*wake*(1-stop))*math.sin(t*(1.1+5*wake*(1-stop))+i*1.7);tx,ty=x0+r*math.cos(a)+w*.6,y0+r*math.sin(a)+w*.5
        if inn<1 and i<n:
            u=cl((inn*1.55-i*.10));p=onp(P,u) if u<1 else np.array([tx,ty]);
            if u<=0:continue
            virus(im,p[0],p[1]+1.5*math.sin(t*9+i),5,t*6+i)
        elif stop<.75+i*.02 or i<5:virus(im,tx,ty,5,t*4*wake*(1-stop)+i,max(.72*stop,.45*(1-wake) if inn>=1 else 0.))
    if out>0:
        for i in range(8):
            u=((t*.85+i/8)%1)
            if u<out*1.2:p=onp(np.concatenate([np.array([[x0+20,y0+16]]),GW]),u);virus(im,p[0],p[1]+1.5*math.sin(t*11+i),5,t*9+i)
    return im
def zzz(v,x,y,t,k):
    if k<=0:return
    for i in range(3):
        u=(t*.42+i/3)%1
        if u<k:txt(v,(int(x+10+26*u+4*math.sin(u*7)),int(y-54*u)),'Z',VT(48 if u>.5 else 32),(206,220,255),'mm',(20,16,60))
# ------------------------------------------------ a flat patch of skin, close up
SKP=hx('5a2c22 7c4030 9c5840 ba7454 d2906c e4aa86 f0c2a0 f8d8bc feeedc');RDP=hx('5c0c18 86182a ae2c38 d04a4a e66c60 f2907c f8b49c fcd4bc fff0e0');VSP=hx('8a3c3a b05c50 d08868 e6b088 f4d0a8 fce8c8 fff8e8 ffffff');CRP=hx('2c1208 4a2210 6e3818 925220 b47434 d09a56 e8c284 f8e4b8')
MX=92
def _skinh():
    r=np.random.default_rng(2);h=np.zeros((H,W))
    for a,s,g in((.5,7.,1.),(-.72,8.5,.9),(1.45,11.,.5)):
        w=gf(r.standard_normal((H,W)),9)*46;u=(X*math.cos(a)+Y*math.sin(a)+w)/s;h-=g*np.exp(-((u-np.round(u))/.11)**2)
    n=gf(r.standard_normal((H,W)),2);return gf(h,.5)*.75+n*2.2
SKH=_skinh();_ry,_rx=np.gradient(SKH);_big=gf(np.random.default_rng(9).standard_normal((H,W)),34);_big/=_big.std()
def _pl():
    r=np.random.default_rng(12);o=[]
    for _ in range(6000):
        cx,cy=((120,190),(166,262),(214,196),(262,250),(128,316),(206,330),(282,330),(284,170))[r.integers(8)];x,y=cx+r.normal(0,17),cy+r.normal(0,17);R=r.uniform(7,14)
        if x-R<MX+5 or y<140 or y>372 or x>W+6:continue
        if all(np.hypot(x-a,y-b)>(R+q)*.93 for a,b,q in o):o.append((x,y,R))
        if len(o)>=34:break
    return sorted(o,key=lambda q:-q[0])
PB=_pl();CRN=gf(np.random.default_rng(6).standard_normal((H,W)),1.);CRN/=CRN.std()
def patch(t,g,line=0.,crust=lambda i:0.,hit=0.):
    """g(i)-> growth 0..1 of blister i (sorted from the outside toward the middle)"""
    gy,gx=_ry.copy(),_rx.copy();red=np.zeros((H,W));cov=np.zeros((H,W));cr=np.zeros((H,W));ao=np.zeros((H,W));spec=np.zeros((H,W))
    for i,(x,y,R) in enumerate(PB):
        a=g(i)
        if a<=0:continue
        r=R*min(1,a)*(1+.10*math.sin(min(1,a)*math.pi));E=int(R*3);s=(slice(max(0,int(y)-E),int(y)+E),slice(max(0,int(x)-E),int(x)+E));dx,dy=X[s]-x,Y[s]-y;d=np.hypot(dx,dy)/r;red[s]=np.maximum(red[s],np.clip(2.35-d,0,1.)*min(1,a*1.5));k=d<1;c=crust(i);hh=.95*(1-.55*c);z=np.sqrt(np.clip(1-d**2*.86,.06,1));gx[s]=np.where(k,dx/r/z*hh+(c*.30*np.sin(dx*.8+dy*.35)),gx[s]);gy[s]=np.where(k,dy/r/z*hh+(c*.30*np.cos(dy*.75-dx*.3)),gy[s]);cov[s]=np.maximum(cov[s],k*1.);cr[s]=np.where(k,c,cr[s]);ao[s]=np.maximum(ao[s],np.exp(-((d-1.08)/.14)**2));spec[s]=np.maximum(spec[s],(np.hypot(dx/r+.38,dy/r+.42)<.20)*(1-c))
    N=1/np.sqrt(1+gx*gx+gy*gy);L=(.50*-gx*-1*-1+.62*-gy*-1*-1)*0;df=np.clip((-gx*-.50*-1+-gy*-.62*-1+.62)*N,0,1);v=.16+.72*df+.035*_big-.20*ao
    red=red*(X>MX-1);im=ramp(np.clip(v,0,.99),SKP,.85);k=BB<red;a=ramp(np.clip(v,0,.99),RDP,.85);im[k]=a[k];k=(cov>0)&(BB>=cr);a=ramp(np.clip(v+.10,0,.99),VSP,.8);im[k]=a[k];k=(cov>0)&(BB<cr);a=ramp(np.clip(.10+.80*v+.07*CRN,0,.99),CRP,.35);im[k]=a[k];k=ao>.55;im[k]=im[k]*.62;im[spec>0]=(255,255,255);im=u8(im)
    if line>0:
        yl=H*line;d=np.abs(X-MX)-1.2*hit*np.exp(-hit)*0;z=Y<yl;im[z&(d<9)&(BB<.30)]=(255,214,110);im[z&(d<4)]=(255,226,130);im[z&(d<2)]=(255,255,236)
        if hit>0:
            for i in range(9):
                yy=130+i*30;u=(t*2.2+i*.37)%1;xx=MX+3+u*12;im[int(yy):int(yy)+2,int(xx):int(xx)+3]=(255,250,200)
    return im
# ------------------------------------------------ her, standing in her own hallway
def _hall():
    v=.50+.05*noise(H,W,16,4)-.0006*(Y-200)+.16*np.exp(-((X-60-(Y-60)*.35)/60)**2);im=ramp(np.clip(v,0,.99),hx('4a2010 6c3218 8e4a22 ae6630 cc8644 e2a65e f2c684 fae0ae'),.9).astype(np.uint8)
    y0=330;k=Y>y0;u,w=((X%36)-18)/18,(((Y-y0)%36)-18)/18;d=np.abs(u)+np.abs(w);r=np.hypot(u,w);T=ramp(np.clip(.52+.05*noise(H,W,5,7)-.10*u-.10*w,0,.99),hx('04202a 0c4450 1c727a 2c8a8e 46a4a2 98d2ca'),.8);im[k]=T[k];st=k&((d<.62)|((np.abs(u)<.46)&(np.abs(w)<.46)));im[st]=(238,226,196);im[k&(r<.24)]=(206,84,50);im[k&((np.abs(u)>.94)|(np.abs(w)>.94))]=(10,40,50);im[(Y>y0-9)&(Y<=y0)]=(244,232,206);im[(Y>y0)&(Y<y0+2)]=(60,24,16)
    im[60:176,206:282]=(70,28,14);im[63:173,209:279]=(214,150,60);im[70:166,216:272]=(24,60,84);s=(slice(70,166),slice(216,272));yy,xx=Y[s],X[s];im[s][yy>128+6*np.sin(xx*.12)]=(196,140,84);im[s][yy>146+5*np.sin(xx*.09+2)]=(150,92,56);im[s][np.hypot(xx-254,yy-92)<8]=(250,226,150);return im
HALL=_hall()
SD=LD('stand');EXP={}
def her(t,i,pain=0.,line=0.,z=1.):
    im=HALL.copy();d=SD[min(i,len(SD)-1)];m=d['m'];dy=int(round(1.4*math.sin(t*1.9)))
    M=np.roll(m,dy,0);sh=np.roll(M,(6,10),(0,1))&~M;im[sh]=u8(im[sh]*.55);a=np.roll(d['bl' if (t+.5)%2.1<.12 else 'im'],dy,0);im[M]=a[M]
    if pain>0:
        x,y=d['rib'];k=M&(np.hypot((X-x)/44,(Y-y-dy+(X-x)*.16)/12)<1);dith(im,k,(255,70,50),pain*(.55+.18*math.sin(t*10)))
    if line>0:
        P=np.array(d['mid']);yy=np.linspace(P[0][1],P[-1][1],80);xx=np.interp(yy,P[:,1],P[:,0]);n=max(1,int(80*line))
        sk=lambda a_,b_:any(int(im0[min(H-1,int(b_)+dy+o),int(a_)+e][0])>int(im0[min(H-1,int(b_)+dy+o),int(a_)+e][2])+18 for o in(-3,3) for e in(-3,3));im0=im.copy();zz_=[(a_,b_) for a_,b_ in zip(xx[:n],yy[:n]) if not sk(a_,b_)]
        for a_,b_ in zz_:
            if int(b_/7)%2==0:cv2.circle(im,(int(a_),int(b_)+dy),3,(120,60,10),-1)
        for a_,b_ in zz_:
            if int(b_/7)%2==0:cv2.circle(im,(int(a_),int(b_)+dy),2,(255,246,190),-1)
        if line<1:marker(im,xx[n-1],yy[n-1]+dy)
    return im,d
def marker(im,x,y):
    """a fat marker pen, nib at x,y"""
    p=lambda a,b:(int(x+a*.80+b*.60),int(y-a*.60+b*.80))
    q=lambda a0,a1,b0,b1,c:cv2.fillPoly(im,[np.array([p(a0,b0),p(a1,b0),p(a1,b1),p(a0,b1)],np.int32)],c)
    q(-1,14,-4,4,(20,14,30));q(1,13,-2,2,(255,214,90));q(12,86,-10,10,(20,14,30));q(14,30,-7,7,(70,74,96));q(30,84,-8,8,(236,238,246));q(30,84,-8,-3,(255,255,255));q(30,84,4,8,(168,174,200));q(60,84,-8,8,(236,150,30));q(60,84,-8,-4,(255,206,110))
# ------------------------------------------------ at six
GI=LD('girl')
def girl(t,spot=1.,vir=0.):
    im=GI['bg'].copy();bl=(t%2.3)<.12;q=GI[('b' if bl else 's') if spot>.25 else('hb' if bl else 'h')];x,y=q['o'];y+=int(round(1.2*math.sin(t*2.4)));h,w=q['m'].shape;h=min(h,H-y);s=(slice(y,y+h),slice(x,x+w));m=q['m'][:h];a=q['im'][:h].copy();c=(q['cm'][:h]>0);u=np.hypot(X[s]-150,Y[s]-160)
    k=c&(BB[:h,:w]<spot);a[k]=q['ci'][:h][k];im[s][m]=a[m]
    if vir>0:
        g=(im@np.array([.3,.59,.11]))/255.;b=ramp(np.clip(g*.55+.02,0,.99),hx('08082c 101048 1c1c6c 2c3094 4858c0 7c98e8'),.9);k=BB<vir;im[k]=b[k].astype(np.uint8);n,lab,st,ce=cv2.connectedComponentsWithStats((GI['s']['cm']==2).astype(np.uint8));ox,oy=GI['s']['o']
        for i in range(1,n):
            if st[i][4]>12:virus(im,ox+ce[i][0]+2*math.sin(t*3+i),oy+ce[i][1]+2*math.cos(t*2.6+i),4,t*5+i)
    return im
# ------------------------------------------------ close face
FN=LD('face');FD=FN['near'];_F={}
def _tip():
    P=FD['P'];k=FD['face']&(P[...,1]>.715)&(P[...,1]<.745)&(np.abs(P[...,0]+.006)<.02);z=np.where(k,P[...,2],-9);i=np.unravel_index(z.argmax(),z.shape);return i[1],i[0]
TIP=_tip();_e=np.abs(FD['P'][...,0]-.0305)+np.abs(FD['P'][...,1]-.764)+(~FD['face'])*9;EYE=tuple(int(q) for q in np.unravel_index(_e.argmin(),_e.shape))[::-1]
NB=[(3,-5,3.7),(9,1,3.2),(1,3,3.3),(11,-7,2.6),(-4,-2,2.5)]
def face(t,g,worry=.4,eye=.8,gaze=(0,0)):
    if (t+.3)%2.2<.12:eye=.05
    k=(round(eye,2),round(worry,1),round(gaze[0],2),round(gaze[1],2))
    if k not in _F:
        a=paint(FD['im'],FD['P'],FD['face'],eye,worry,gaze,1.,0.,0.);b=age(a,FD['P'],FD['face']).astype(float);y=FD['P'][...,1];w=np.where(y>.795,.32,.48)[...,None];br=np.abs(b-a.astype(float)).sum(-1)>150;_F[k]=np.where(br[...,None],b,a*(1-w)+b*w).astype(np.uint8)
    im=HALL.copy();dy=int(round(1.2*math.sin(t*2)));a=np.roll(_F[k],dy,0);m=np.roll(FD['m'],dy,0);im[m]=a[m];x,y=TIP[0],TIP[1]+dy
    if max(g(i) for i in range(5))>0:dith(im,np.hypot((X-x-4)/15,(Y-y+1)/11)<1,(214,50,56),.62)
    for i,(dx,dy_,r) in enumerate(NB):
        if g(i)>0:ball(im,x+dx,y+dy_,r*min(1,g(i))*(1+.2*math.sin(min(1,g(i))*math.pi)))
    return im
# ------------------------------------------------ soap and tablet: relief sprites
def relief(w,h,f,pal,line=(30,8,30),sp=.9):
    y,x=np.mgrid[0:h,0:w].astype(float);z,m=f(x-w/2,y-h/2);gy,gx=np.gradient(gf(z,.8));N=1/np.sqrt(1+gx**2+gy**2);df=np.clip((-.50*-gx*-1+-.62*-gy*-1+.62)*N,0,1);s=np.clip((-.28*-gx*-1+-.36*-gy*-1+.88)*N,0,1)**40;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];im=pal[np.clip(np.floor((.10+.74*df+sp*.35*s)*len(pal)+(b-.5)*.8),0,len(pal)-1).astype(int)].astype(np.uint8);e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)),borderValue=0)==0);im[e]=line;return im,m
def _soap():
    def f(x,y):r=((np.abs(x/84)**3.2+np.abs(y/52)**3.2))**(1/3.2);i=((np.abs(x/62)**3.2+np.abs(y/33)**3.2))**(1/3.2);z=30*np.sqrt(np.clip(1-r**4,0,1));z-=3.5*np.exp(-((i-1)/.05)**2);w=np.exp(-((y-9*np.sin(x*.09))/3.)**2)*(np.abs(x)<44);w=np.maximum(w,np.exp(-((y-14-9*np.sin(x*.09))/3.)**2)*(np.abs(x)<34));z+=2.6*w;return z,r<1
    return relief(176,112,f,hx('4a1030 742048 a03a68 c85c8a e484aa f4aaC6 fccade ffe6f0 ffffff'))
def _pill():
    def f(x,y):r=((np.abs(x/62)**2.6+np.abs(y/33)**2.4))**(1/2.5);z=26*np.clip(1-r**3.4,0,1)**.55;z-=3.*np.exp(-(x/2.)**2)*(np.abs(y)<26);return z,r<1
    return relief(132,76,f,hx('0a1c4a 143474 2454a4 3c7ccc 64a4e6 94c8f6 c4e4fd ecf8ff ffffff'),(8,12,40))
SOAP=_soap();PILL=_pill();SMP=[cv2.resize(PILL[0],None,fx=.16,fy=.16,interpolation=0),cv2.resize(PILL[1].astype(np.uint8),None,fx=.16,fy=.16,interpolation=0)>0]
def _bath():
    u,w=(X%60),((Y-14)%60);v=.62+.03*noise(H,W,20,3)+.10*((u<3)|(w<3))-.12*((u>56)|(w>56))-.0004*(Y-200)+.10*np.exp(-((X-70)**2+(Y-120)**2)/9000);im=ramp(np.clip(v,0,.99),hx('0c3a4c 145468 1e7286 3a94a4 64b4be 96d2d6 c6eaea'),.8).astype(np.uint8);im[(u<1.5)|(w<1.5)]=(16,70,88)
    k=Y>318;im[k]=ramp(np.clip(.72-.0016*(Y-318)+.03*noise(H,W,9,5),0,.99),hx('58607c 7c88a4 a2aec6 c6d0e0 e2e8f2 f8fbff'),.8)[k];im[(Y>316)&(Y<320)]=(40,48,70);return im
BATH=_bath()
def bubble(im,x,y,r,t):
    if r<2:return
    cv2.circle(im,(int(x),int(y)),int(r),(30,80,110),1);cv2.circle(im,(int(x),int(y)),int(r)-1,(214,240,255),1);cv2.circle(im,(int(x-r*.35),int(y-r*.4)),max(1,int(r*.18)),(255,255,255),-1);cv2.ellipse(im,(int(x),int(y)),(int(r*.7),int(r*.7)),0,20,70,(255,190,230),1)
def soap(t,t0):
    im=BATH.copy();q=t-t0;y=lp(120,300,min(1,(q/.32))**2) if q<.32 else 300-9*abs(math.sin((q-.32)*13))*math.exp(-(q-.32)*7);k=(np.hypot((X-150)/92,(Y-352)/16)<1);im[k]=u8(im[k]*.62)
    for i in range(16):
        a=i/16*2*np.pi;bubble(im,150+92*math.cos(a),350+13*math.sin(a),(7+5*((i*7)%5)/5)*ss(q,.30,.55),t)
    put(im,*SOAP,150,y,1.,-6+6*ss(q,.1,.4));r=np.random.default_rng(4)
    for i in range(16):
        b=.34+i*.11;u=(q-b)
        if 0<u<2.4:bubble(im,r.uniform(50,250)+8*math.sin(t*2+i),322-u*r.uniform(50,110),r.uniform(4,13)*min(1,u*3),t)
    return im
def tablet(t,t0):
    q=t-t0;im=bgd('062a34 0c4450 14606a 1f7f86 36a0a0',9,(150,250,110)).astype(np.uint8);yb=286;y=lp(-60,yb,cl(q/.34)**2) if q<.34 else yb-16*abs(math.sin((q-.34)*9))*math.exp(-(q-.34)*5)
    for r_,c in((104,(12,50,62)),(100,(226,234,240)),(94,(248,250,252)),(76,(212,224,234)),(74,(236,242,246))):cv2.ellipse(im,(150,308),(r_,int(r_*.42)),0,0,360,c,-1)
    e=np.hypot((X-152)/60,(Y-316)/15)<1;im[e]=u8(im[e]*(1-.35*ss(q,.1,.34)));put(im,*PILL,150,y,1.,14*math.exp(-q*2)*math.cos(q*9)-8);dust(im,t,20,(170,236,230),8);return im
BAG=LD('bag');HOSP=ramp(np.clip(.40+.06*noise(H,W,20,8)+.05*np.cos(X/26.)-.0004*(Y-250),0,.99),hx('0c1430 141f46 1e2e5e 2c4278 3e5a94 5a7ab0'),.9).astype(np.uint8)
def drip(t):
    im=HOSP.copy();cv2.line(im,(150,-5),(150,104),(20,20,34),7);cv2.line(im,(150,-5),(150,104),(200,210,222),3);sc=.74;cx,cy=150+1.5*math.sin(t*1.6),186;put(im,BAG['im'],BAG['m'],cx,cy,sc,.8*math.sin(t*1.6))
    lx,ly=cx+(BAG['lab'][0]-110)*sc,cy+(BAG['lab'][1]-180)*sc;txt(im,(int(lx)+1,int(ly)-8),'DRIP',VT(32),(30,60,96),'mm');virus(im,lx,ly+13,5,0);cv2.line(im,(int(lx)-9,int(ly)+22),(int(lx)+9,int(ly)+4),(206,26,48),2)
    px=int(cx+(BAG['port'][0]-110)*sc);y0=int(cy+(BAG['port'][1]-180)*sc);cv2.line(im,(px,y0-4),(px,y0+20),(20,40,60),6);cv2.line(im,(px,y0-4),(px,y0+20),(170,214,230),4);a,b=y0+18,y0+92;sy=b-28
    for p,q,c in(((px-20,a),(px+20,b),(16,30,50)),((px-18,a+2),(px+18,b-2),(70,110,136)),((px-18,sy),(px+18,b-2),(130,200,232)),((px-18,sy),(px+18,sy+2),(236,252,255)),((px-22,a-3),(px+22,a+3),(220,232,240)),((px-22,b-3),(px+22,b+3),(220,232,240))):cv2.rectangle(im,p,q,c,-1)
    p=(t*2.6)%1;y=a+6+(sy-a-6)*p*p;cv2.circle(im,(px,int(y)),3,(236,250,255),-1)
    if p<.25:cv2.ellipse(im,(px,sy),(int(5+40*p),3),0,0,360,(255,255,255),1)
    cv2.line(im,(px,b+3),(px,H),(20,40,60),7);cv2.line(im,(px,b+3),(px,H),(150,206,230),4)
    for i in range(6):y=b+6+((t*120+i*44)%240);im[int(min(H-6,y)):int(min(H-1,y+6)),px-1:px+1]=(255,255,255)
    return im
WD=pickle.load(open('/home/claude/px/vid/borrowedache/a/ward.pkl','rb'))
def ward(t):
    d=WD['watch_a' if (t%1.9)>.13 else 'watch_b'];im=u8(d['f']*1.+d['s']*.8);p=(t*2.2)%1;y=100+60*p;im[int(y):int(y)+4,17:19]=(230,250,255);return im
# ------------------------------------------------ instruments
def panel(v,x,y,w,h,acc=(236,206,150)):v[y+3:y+h+4,x+3:x+w+4]=u8(v[y+3:y+h+4,x+3:x+w+4]*.35);v[y-2:y+h+2,x-2:x+w+2]=acc;v[y:y+h,x:x+w]=(30,16,40)
def painbar(v,t,a,x=12,y=26,w=150):
    panel(v,x,y,w,34,(255,120,90) if a>.5 else (236,206,150));txt(v,(x+8,y+18),'PAIN',VT(32),(250,226,206),'lm');n=8
    for i in range(n):
        b=x+64+i*10;on=i+.5<a*n;c=np.array((255,int(lp(190,50,i/n)),int(lp(90,60,i/n)))) if on else np.array((62,44,76));v[y+8:y+27,b:b+8]=c
        if on:v[y+8:y+11,b:b+8]=u8(c*.5+128)
def daychip(v,d,q,x=172,y=26,acc=(120,220,255)):
    panel(v,x,y,86,34,acc);j=int(-7*max(0,1-q/.16));txt(v,(x+8,y+18),'DAY',VT(32),(206,236,250),'lm');txt(v,(x+76,y+18+j),str(d),VT(32),(255,250,220),'rm')
def agechip(v,n,x=75,y=26):panel(v,x,y,120,44,(190,170,255));txt(v,(x+10,y+23),'AGE',VT(32),(214,204,250),'lm');txt(v,(x+110,y+23),str(n),VT(48),(255,250,220),'rm')
def ring(v,x,y,t,col=(255,90,70),r0=16):
    for i in range(2):
        r=int(r0+16*((t*1.3+i/2)%1));cv2.circle(v,(int(x),int(y)),r,(60,10,20),4);cv2.circle(v,(int(x),int(y)),r,col,2)
