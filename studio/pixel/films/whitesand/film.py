import sys;sys.path.insert(0,'/home/claude/px/vid/whitesand')
from kit import *
import kit;_b=kit._b
A_='/home/claude/px/vid/whitesand/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
C,DUR=cues('whitesand',dict(cough=('a cough',0,0),runny=('a runny',0,-.03),red=('and red',0,.02),wait=('the waiting',0,-.10),full=('is full',0,-.05),why=('so why',0,-.08),shut=('and shut',0,-.04),shine=('shine the',0,-.10),inside=('inside of',0,-.06),next=('next to',0,-.04),lining=('the lining',0,-.06),grains=('tiny white',0,-.10),like=('like somebody',0,-.08),spill=('spilled',0,0),cold=('a cold',0,-.08),dont=('doesnt do',0,0),skin=('his skin',0,-.08),but=('but in',0,-.06),two=('two a',0,0),rash=('a rash',0,-.04),hair=('hairline',0,0),walk=('walk down',0,-.04),this=('this is',0,-.10),here=('and heres',0,-.08),coughs=('he coughs',0,-.08),hang=('virus hangs',0,-.06),float=('it can',0,-.08),hours=('two hours',0,-.04),gone=('gone out',0,0),ten=('out of',0,-.02),nine=('about 9',0,-.05),so=('so she doesnt',0,-.08),orlab=('or for',0,-.05),mask=('a mask',0,-.10),room=('a room',0,-.08),call=('and a call',0,-.06),notall=('not every',0,-.08),nog=('so no',0,-.06),missed=('hed missed',0,-.08),nextc=('next child',0,-.10),runny2=('runny nose',1,-.05),red2=('red eyes',1,-.05),open=('open wide',0,-.06)),tail=1.0)
c=C;LIME=(120,170,40);TEAL=(20,150,138);SAND=(214,150,60)
KD,RW,RE,PW,PE,WK,TEN,CH,MA,TO,ST_,VR,PH,SD,SM=[ld(n) for n in('kids','roomW','roomE','ppW','ppE','walk','ten','cheek','macro','torch','staff','virus','phone','stand2','small')]
BY8=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def _mo(d):
    a=d['im'].astype(int);x0,y0=[int(q) for q in d['o']];yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];k=d['m']&(a.sum(-1)<215)&(np.abs(yy+y0-213)<7)&(np.abs(xx+x0-91)<7);ys,xs=np.nonzero(k);y0,y1=ys.min(),ys.max();x0,x1=xs.min(),xs.max();o=d['im']
    for y,x in zip(ys,xs):o[y,x]=(214,120,112) if y in(y0,y1) else (244,236,224) if y==y0+1 else (176,44,56)
    d['mo']=(float(xs.mean()+d['o'][0]),float(ys.mean()+d['o'][1]));print('mouth',d['mo'],y1-y0,x1-x0);return d
scr=lambda im,L:(255-(255-im.astype(np.float32))*(255-np.clip(L,0,255).astype(np.float32))/255).astype(np.uint8)
def nview(yaw,pitch):
    y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
def camera(yaw,pitch,ppm,cen):return dict(R=nview(yaw,pitch),c=np.array(cen,float),ppm=ppm)
WC=camera(17,15,150,(-.13,.10,-.4));EC=camera(-14,10,150,(.08,.10,-.2));FL=-.915;ZB=-1.25
def proj(cam,X):q=(np.asarray(X,float)-cam['c'])@cam['R'].T;return np.stack([q[...,0]*cam['ppm']+W/2,H/2-q[...,1]*cam['ppm'],q[...,2]],-1)
for _d in PE['boy'][1:3]:_mo(_d)
def spr(v,q,x,y,al=None):
    a,m=q[0],q[1];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(v.shape[0],y0+h),max(0,x0),min(v.shape[1],x0+w)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]
    if al is not None:k=k&(BY8[D]<al)
    v[D][k]=a[s][k]
def stick(im,zb,d,cam=None,T=None):
    if d is None:return
    x0,y0=[int(i) for i in d['o']];z=d['z']
    if T is not None:
        T=np.array(T,float);a=proj(cam,np.zeros(3));b=proj(cam,T);x0+=int(round(b[0]-a[0]));y0+=int(round(b[1]-a[1]));z=z+(b[2]-a[2])
    h,w=d['m'].shape;ya,yb,xa,xb=max(0,y0),min(H,y0+h),max(0,x0),min(W,x0+w)
    if ya>=yb or xa>=xb:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=d['m'][s]&(z[s]>zb[D]);im[D][k]=d['im'][s][k];zb[D][k]=z[s][k]
pp=lambda t,sp,n:(lambda i:i if i<n else 2*n-2-i)(int(t*sp)%(2*n-2))
# ---- the dots that hang in the air
_r=np.random.default_rng(11);NP=1500;LO=np.array([-1.25,-.55,-1.15]);HI=np.array([1.15,1.55,.95]);P0=_r.uniform(LO,HI,(NP,3));PHs=_r.uniform(0,6.28,(NP,6));FR=_r.uniform(.25,.75,(NP,3));DR=np.stack([_r.uniform(-.03,.05,NP),_r.uniform(-.02,.025,NP),_r.uniform(-.02,.02,NP)],1);SZ=_r.choice(3,NP,p=[.32,.42,.26]);TW=_r.uniform(1.2,4.5,NP);CO=_r.uniform(0,1,NP)
def pos(t):
    p=P0+DR*t+np.stack([np.sin(FR[:,i]*t*1.4+PHs[:,i])*.07 for i in range(3)],1);return LO+(p-LO)%(HI-LO)
LG=np.array([120,215,40.]);YG=np.array([215,240,70.]);HOT=np.array([246,255,214.])
def specks(im,zb,cam,p,t,on=1.,beam=None):
    """fine glowing dots at real room positions ; beam: extra light mask"""
    q=proj(cam,p);x=np.round(q[:,0]).astype(int);y=np.round(q[:,1]).astype(int);on=np.broadcast_to(on,(NP,));k=(x>2)&(x<W-3)&(y>2)&(y<H-3)&(on>.02);k[k]&=q[k,2]>zb[y[k],x[k]]-.02
    x,y,b,s,co=x[k],y[k],(on*(.68+.32*np.sin(t*TW+PHs[:,3])))[k],SZ[k],CO[k]
    if beam is not None:b=b*(.55+.9*beam[y,x])
    col=LG*(1-co[:,None])+YG*co[:,None];L=np.zeros((H,W,3));np.add.at(L,(y,x),(col*.5+HOT*.7)*b[:,None]*1.3)
    for dx,dy,w_ in((1,0,.8),(-1,0,.8),(0,1,.8),(0,-1,.8)):j=s>=1;np.add.at(L,(y[j]+dy,x[j]+dx),col[j]*(b[j]*w_)[:,None])
    j=s==2
    for dx,dy in((1,1),(1,-1),(-1,1),(-1,-1)):np.add.at(L,(y[j]+dy,x[j]+dx),col[j]*(b[j]*.6)[:,None])
    for dx,dy in((2,0),(-2,0),(0,2),(0,-2)):np.add.at(L,(y[j]+dy,x[j]+dx),col[j]*(b[j]*.4)[:,None])
    return scr(im,L)
def jet(t,shots,mouth,dirn=(0,-.05,1.)):
    P=pos(t);on=np.zeros(NP);r=np.random.default_rng(77);sh=r.integers(0,len(shots),NP);dl=r.uniform(0,.20,NP);v=r.uniform(.5,2.3,NP);d=np.array(dirn)+r.normal(0,.30,(NP,3));q=t-np.array(shots)[sh]-dl;k=q>0;e=((1-np.exp(-np.clip(q,0,9)*3.))/3.*v)[:,None];J=np.array(mouth)+d*e*1.25;s=np.clip(q/1.7,0,1)[:,None];s=s*s*(3-2*s);on[k]=np.clip(q[k]*9,0,1);return J*(1-s)+P*s,on
NIGHT=np.array([.30,.36,.62])
def dim(im,k):
    """the lights go down so that the dots can be seen"""
    return im if k<=0 else np.clip(im*(1-k*(1-NIGHT)),0,255).astype(np.uint8)
def beam_(x0,y0,a,w_=.20,L=420):
    dx,dy=X_-x0,Y_-y0;r=np.hypot(dx,dy)+1e-3;d=np.abs((np.arctan2(dy,dx)-a+np.pi)%(2*np.pi)-np.pi);return np.clip(1.25-d/w_,0,1)*np.clip(1.3-r/L,0,1)
def light(im,B,g=.5,col=(255,240,196)):
    k=np.floor(np.clip(B*g,0,1)*6+BY8*.95)/6;return np.clip(im+(np.array(col)-im*.35)*k[...,None]*.42+im*k[...,None]*.6,0,255).astype(np.uint8)
def gauge(v,t,t0,k,s,t1=99):
    """score : dots still in the air"""
    if t<t0:return
    x,w,h=18,234,40;y=int(lp(-48,26,ss(t,t0,t0+.15)))
    if y<3:return
    v[y+3:y+h+3,x+3:x+w+3]=(8,6,14);v[y-1:y+h+1,x-1:x+w+1]=(10,8,18);v[y:y+h,x:x+w]=(16,26,34);v[y:y+2,x:x+w]=(160,214,60);txt(v,(x+8,y+7),'DOTS IN THE AIR',SK,(190,226,150));n=20;f=k*n
    for i in range(n):
        a=x+8+i*6;v[y+20:y+33,a:a+4]=(34,50,54)
        if i<f:v[y+20:y+33,a:a+4]=(162,216,60) if (i<f-1 or int(t*12)%2) else (236,255,170);v[y+20:y+22,a:a+4]=(232,252,170) if i<f else (44,62,64)
    txt(v,(x+w-8,y+24),s,VT(32),(236,250,206),'rm')
def clockw(im,mins,cam=WC,cc=(.98,1.12,-1.19),R=.165):
    q=np.array(cc);f=lambda a,l:tuple(int(round(v)) for v in proj(cam,q+np.array([math.sin(a)*l,math.cos(a)*l,.01]))[:2])
    for i in range(12):a=i*math.pi/6;cv2.line(im,f(a,R*.84),f(a,R*.97),(44,30,40),2 if i%3==0 else 1)
    m=mins/60*2*math.pi;h=(9+mins/60)/12*2*math.pi;cv2.line(im,f(0,0),f(h,R*.5),(40,20,34),3);cv2.line(im,f(0,0),f(m,R*.8),(40,20,34),2);cv2.circle(im,f(0,0),2,(210,60,60),-1)
# ---- faces
def soft(a,k):
    l=cv2.resize(cv2.resize(a,(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=1).astype(float)*np.array(k);return (np.floor(l/22+BY8[...,None]*.95)*22).clip(0,255).astype(np.uint8)
FBE=soft(RE['im'][60:400,0:190],(.62,.66,.80));FBW=soft(RW['im'][60:400,60:300],(.70,.66,.78));FBN=soft(RE['im'][60:400,0:190],(.26,.34,.56))
def face(t,q,bg=None,dy=0,lit=None,gr=0.,rash=0.,drip=None):
    """lit : None = daylight, 0..1 torch on the mouth"""
    im=(FBE if bg is None else bg).copy();dy=int(round(dy+1.4*math.sin(t*3.1)));R=lambda a:np.roll(a,dy,0) if dy else a;m=R(q['m']);f=q['im'].copy()
    if rash>0:rashon(f,q['ry'],q['rn'],lp(7.98,6.0,rash))
    im[m]=R(f)[m]
    if drip is not None:
        x,y=drip;y+=dy;n=3+4*((t*.5)%1)
        for s in(-1,1):
            for j in range(int(n+4)):cv2.circle(im,(int(x+s*lp(9,11,j/8)),int(y+j*1.5)),2,(176,222,226),-1)
            cv2.circle(im,(int(x+s*11),int(y+n*1.6+5)),3,(206,240,240),-1);im[int(y+n*1.6+3):int(y+n*1.6+5),int(x+s*11-1):int(x+s*11+1)]=255
    if q['gr']:
        G=[(x,y+dy) for x,y in q['gr']];I=R(q['ins'])
        if lit is not None:
            cx=np.mean(np.nonzero(I)[1]);cy=np.mean(np.nonzero(I)[0]);b=np.clip(1.5-np.hypot((X_-cx)/92,(Y_-cy)/78),0,1);k=.40+.60*lit;im=np.clip(im*np.where(I[...,None],k*.75,lp(.62,.74,lit)+b[...,None]*.42*lit),0,255).astype(np.uint8)
            if lit>.5:im[I]=np.clip(im[I]*1.42+6,0,255).astype(np.uint8)
        if gr>0:
            for i,(x,y) in enumerate(G):
                if i/len(G)>gr:continue
                x,y=int(x),int(y);im[y-1:y+2,x-1:x+2]=(180,24,40);im[y:y+2,x:x+2]=(255,250,240)
                if math.sin(t*7+i*2.1)>.72:im[y,x-2:x+4]=255;im[y-2:y+4,x]=255
    elif lit is not None:im=np.clip(im*lp(.62,.8,lit),0,255).astype(np.uint8)
    return np.ascontiguousarray(im)
def rashon(im,ry,rn,front,dens=1.):
    """flat red blotches, everything above the front ; denser with time"""
    k=ry>front;d=np.clip((ry-front)*(1.6 if ry.max()>2 else 9),0,1);b=k&(rn>.75-.72*d*dens);e=b&~(np.roll(b,1,0)&np.roll(b,1,1)&np.roll(b,-1,0)&np.roll(b,-1,1));im[b]=np.clip(im[b]*np.array([.98,.52,.52])+np.array([10,2,8]),0,255);im[e&(BY8[:im.shape[0]]<.5)]=np.clip(im[e&(BY8[:im.shape[0]]<.5)]*1.12,0,255)
def tor(im,x,y,rot=38.,sc=1.,on=1):
    """gloved hand; the lamp tip lands on x,y"""
    d=TO;nx,ny=d['tip'];an=math.radians(rot);ox,oy=(nx-150)*sc,(ny-150)*sc;ox,oy=ox*math.cos(an)+oy*math.sin(an),-ox*math.sin(an)+oy*math.cos(an);put(im,d['im'],d['m'],x-ox,y-oy,sc,rot)
    if on:
        k=np.hypot(X_-x,Y_-y);im[(k<11)&(BY8<1.1-k/11)]=(255,244,200);im[k<5]=(255,255,246)
def spray(im,t,ts,x0,y0):
    q=t-ts
    if q<0 or q>1.5:return im
    r=np.random.default_rng(3);L=np.zeros((H,W,3))
    for i in range(230):
        a=r.uniform(0,6.283);s=r.uniform(40,360);e=(1-math.exp(-q*3.2))/1.3;x=x0+math.cos(a)*s*e;y=y0+math.sin(a)*s*e*.95;cl_=r.uniform()
        if not(4<x<W-5 and 4<y<H-5):continue
        y,x=int(y),int(x);b=1.25*(1-q/1.7);L[y-1:y+2,x]+=LG*b;L[y,x-1:x+2]+=LG*b;L[y,x]+=HOT*b
        if i%3==0:L[y-2:y+3,x-2:x+3]+=YG*.45*b
    im=scr(im,L)
    for i in range(9):
        a=r.uniform(0,6.283);s=r.uniform(80,300);e=(1-math.exp(-q*3.))/1.3;spr(im,VR['sm'][(int(t*10)+i)%len(VR['sm'])],x0+math.cos(a)*s*e,y0+math.sin(a)*s*e)
    return im
def cidx(t,s,n=5,d=.42):
    q=(t-s)/d;return int(q*n) if 0<=q<1 else None
# ---- rooms
def waiting(t,dad=1,lights=0.,P=None,on=0.,mins=0,coughs=(),kc=(),extra=(),bm=None,trail=None):
    im=RW['im'].copy();zb=RW['z'].copy();clockw(im,mins)
    il=ir=pp(t,3.,2);i=cidx(t,kc[0]) if len(kc) else None
    if i is not None:il=[2,2,2,3,3][i]
    i=cidx(t,kc[1]) if len(kc)>1 else None
    if i is not None:ir=[2,2,2,3,3][i]
    stick(im,zb,PW['kidL'][il]);stick(im,zb,PW['kidR'][ir]);stick(im,zb,PW['mom'][pp(t,1.6,4)])
    if dad:
        stick(im,zb,PW['dad'][pp(t,2.4,3)]);b=PW['boy'][pp(t,2.2,4)]
        for s in coughs:
            i=cidx(t,s-.08)
            if i is not None:b=PW['cough'][i]
        stick(im,zb,b)
    for d,T in extra:stick(im,zb,d,WC,T)
    im=dim(im,lights)
    if bm is not None:im=light(im,bm,.55*lights)
    if P is not None:im=specks(im,zb,WC,P,t,on,bm)
    return im,zb
def exam(t,doc=None,dr=0,boy=0,P=None,on=0.,lights=0.,sun=1.):
    im=RE['im'].copy();zb=RE['z'].copy();stick(im,zb,RE['doors'][int(round(cl(dr)*6))]);stick(im,zb,PE['dad'][pp(t,2.4,3)]);stick(im,zb,PE['boy'][boy])
    if doc is not None:stick(im,zb,doc)
    im=dim(im,lights)
    if P is not None:im=specks(im,zb,EC,P,t,on)
    return im,zb
# ---- inside the cheek
GSP=[]
for r_ in(1.5,2.,2.5,3.2):
    n=9;y,x=np.mgrid[0:n,0:n]-4.;d=np.hypot(x,y);m=d<=r_;a=np.zeros((n,n,3),np.uint8);a[m]=(250,246,238);a[m&(x+y>r_*.7)]=(206,186,190);a[m&(x+y<-r_*.5)]=(255,255,255);GSP.append((a,m,d<=r_+1.6))
GR_=sorted(CH['G'],key=lambda g:math.hypot(g[0]-184,(g[1]-200)*1.3))
def cheek(t,n=0.,lx=150,ly=230,lr=190,amb=.42,tw=1.):
    im=CH['im'];rr=np.hypot((X_-lx)/1.05,(Y_-ly)*1.0)/lr;k=np.clip(1.28-rr**2.2*.85,amb,1.18);k=np.floor(k*9+BY8*.95)/9;wet=1+.05*np.sin(t*2.2+X_/23+Y_/31);im=np.clip(im*(k*wet)[...,None]*np.where(k[...,None]<.6,np.array([.86,.80,1.12]),1.),0,255).astype(np.uint8)
    N_=len(GR_);j=0
    for i,(x,y,r) in enumerate(GR_):
        q=n*N_-i
        if q<=0:break
        a,m,h=GSP[(1.5,2.,2.5,3.2).index(r)];x,y=int(x),int(y);D=(slice(y-4,y+5),slice(x-4,x+5));s=im[D];kk=h&~m;s[kk]=(s[kk]*.45+np.array([150,8,26])*.55);s[m]=a[m]
        if q<1.5 or (tw and math.sin(t*5.5+i*1.7)>.975):im[y,x-5:x+6]=(255,255,255);im[y-5:y+6,x]=(255,255,255)
    return np.ascontiguousarray(im)
def macro(t,ts,fall=True):
    im=MA['im'].copy();sh=((X_+Y_*.5-t*60)%260)<26;k=sh&(BY8<.16);im[k]=np.clip(im[k]*1.25+18,0,255)
    r=np.random.default_rng(4);O=[]
    for i,(x,y,j) in enumerate(MA['G']):
        d=r.uniform(0,.50)+.0006*y;q=(t-ts-d)/.34 if fall else 9;g=MA['GR'][j]
        if q<0:continue
        if q<1:e=q*q;px,py=x-90*(1-q),y-330*(1-e);O.append((px,py,g,(1-q),x,y))
        else:
            b=2.5*abs(math.sin((q-1)*9))*math.exp(-(q-1)*3);O.append((x,y-b,g,0,x,y))
            if q<1.5:cv2.circle(im,(int(x),int(y)),int(g[2]+16*(q-1)),(255,214,190),1)
    for px,py,g,h,x,y in O:
        k=np.zeros_like(BY8,bool);R=g[2]*(1-.4*h);yy,xx=int(y)+4,int(x)+4;y0,y1,x0,x1=max(0,yy-24),min(H,yy+24),max(0,xx-24),min(W,xx+24);sub=np.hypot(X_[y0:y1,x0:x1]-xx-10*h,Y_[y0:y1,x0:x1]-yy-10*h)<R;s=im[y0:y1,x0:x1];s[sub]=(s[sub]*.55).astype(np.uint8)
    for i,(px,py,g,h,x,y) in enumerate(O):
        spr(im,g,px,py)
        if h==0 and math.sin(t*4+i*1.9)>.90:
            a,b=int(px-g[2]*.3),int(py-g[2]*.35)
            if 7<a<W-8 and 7<b<H-8:im[b,a-6:a+7]=255;im[b-6:b+7,a]=255
    return np.ascontiguousarray(im)
# ---- standing boy
SBG=bgd('0c1430 14204a 1e3264 2c4a80',9,(150,250,120))
def cal(v,t,ts,k,x=176,y=30):
    """tear-off calendar : TODAY, DAY 1, DAY 2"""
    w,h=80,66;f=['TODAY','DAY 1','DAY 2'];i=int(k);q=k-i;v[y+4:y+h+4,x+4:x+w+4]=(8,8,18);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=(246,238,218);v[y:y+18,x:x+w]=(206,56,58)
    for a in(18,60):v[y-6:y+6,x+a-2:x+a+2]=(196,204,214)
    txt(v,(x+w//2,y+42),f[min(2,i+(q>.5))],VT(32),(26,20,34),'mm')
    if 0<q<1:
        yy=int(y+18+(h-18)*abs(math.cos(q*math.pi)));v[yy-2:yy+1,x:x+w]=(120,110,110)
def body(t,k,lit=0):
    im=SBG.copy()
    for i in range(16):x=int((i*61+t*5)%W);y=int((i*97-t*8)%H);im[y,x]=(90,130,190)
    cv2.ellipse(im,(150,455),(92,14),0,0,360,(8,12,30),-1);q=SD[pp(t,2.,2)];f=q['im'].copy();fr=lp(.98,-.86,k)
    if k>0:rashon(f,q['ry'],q['rn'],fr,1.05)
    m=q['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(120,200,230);im[m]=f[m]
    if 0<k<1:
        b=im[m];g=np.exp(-((np.where(q['ry']>-8,q['ry'],9)-fr)/.02)**2)>.5;im[g&m]=(255,150,120)
    return im,fr
# ---- ten
TBG=bgd('200a1a 341226 4c1c34 6a2a44',14,(150,230,130))
def ten(t):
    im=TBG.copy();w0=c['nine']+.05;P_=[(3,112),(4,186),(3,260)];pt=[]
    for n,y in P_:pt+=[(150+(i-(n-1)/2)*57,y) for i in range(n)]
    order=[4,1,8,0,6,3,9,5,2,7];L=np.zeros((H,W,3));t0=c['ten']
    for i,(d,(x,y)) in enumerate(zip(TEN,pt)):
        k=order.index(i);q=t-w0-k*.085;last=k==9;pop=ss(t,t0+i*.03-.05,t0+.12+i*.03);R=int(26*pop)
        if R<3:continue
        hit=q>0 and not last;x,y=int(x),int(y+(-4*math.sin(math.pi*cl(q/.2)) if hit else 0));cv2.circle(im,(x+3,y+4),R+2,(14,4,12),-1);cv2.circle(im,(x,y),R+2,(236,255,170) if hit and q<.12 else (150,205,50) if hit else (226,206,186),-1);cv2.circle(im,(x,y),R,(20,50,24) if hit else (70,96,130),-1)
        if pop>.95:
            a=d['im']
            if hit:
                v=np.clip(d['v']/255.*1.0+.06,0,.99);a=LMP[np.clip((v*8+BY8[:62,:62]*.8).astype(int),0,7)]
                if q<.12:a=255-(255-a)//3
            m=d['m']&(np.hypot(X_[:62,:62]-31,Y_[:62,:62]-31)<26);spr(im,(a,m),x,y)
            if hit:L+=np.exp(-(((X_-x)/30)**2+((Y_-y)/30)**2))[...,None]*LG*(.12+.7*math.exp(-q*7))
    im=scr(im,L);p=pos(t);p2=proj(WC,p);on=ss(t,t0+.3,w0)
    return specks(im,np.full((H,W),-99.),WC,p,t,.75*on*(CO<.6))
LMP=hx('0e2008 1c4010 32661a 52902a 7eb83c b0dc5c daf49a fafee0').astype(np.uint8)
# ---- room of his own : sliding door with a round window
def _door():
    n=noise(H,W,1.6,9);n2=noise(H,W,22,4);wall=ramp(np.clip(.56+.05*n2+.035*n-.0006*Y_,0,.99),hx('0c343e 125058 1c6e74 34908e 5cb0a8 90ccc0 c0e2d6'),.8);d=(Y_>392);wall[d]=ramp(np.clip(.5+.05*n2-.002*(Y_-392),0,.99),hx('3a2418 6a4a34 9c7452 c49a72 e2c29c f4e0c2'),.8)[d];wall[388:392]=(20,16,26)
    leaf=np.zeros((H,W,3),np.uint8);lm=(X_>48)&(X_<252)&(Y_>84)&(Y_<470);v=.56+.03*n+.05*np.sin(Y_*.9+3*n2)*.3-.10*(X_-48)/204+.25*(X_<53)-.2*(X_>246);leaf[:]=ramp(np.clip(v,0,.99),hx('5a1a18 8c2c26 b84438 d86450 ee8a6e fab494 ffdcc4'),.8);rr=np.hypot(X_-150,Y_-228);g=rr<74;ring=(rr>=74)&(rr<84);leaf[ring]=ramp(np.clip(.55+.45*np.clip(-(X_-150)*.006-(Y_-228)*.007,-1,1),0,.99),hx('3a4456 5c687c 8a96a8 bcc6d2 eef4f8'),.7)[ring];leaf[(np.abs(rr-84)<1)|(np.abs(rr-74)<1)]=(16,12,24)
    h=(X_>64)&(X_<72)&(Y_>250)&(Y_<350);leaf[h]=(206,214,226);leaf[h&(X_>69)]=(120,130,150);leaf[(X_>62)&(X_<74)&((np.abs(Y_-250)<2)|(np.abs(Y_-350)<2))]=(40,40,60);lm=lm&~g
    fr=((np.abs(X_-46)<4)|(np.abs(X_-254)<4))&(Y_>80)|((np.abs(Y_-80)<4)&(X_>42)&(X_<258));wall[fr]=(236,230,216);wall[(np.abs(X_-41)<1)&(Y_>76)|(np.abs(X_-259)<1)&(Y_>76)]=(24,20,30);return wall,leaf,lm
DWALL,DLEAF,DLM=_door();ROOMI=ramp(np.clip(.55+.07*noise(H,W,20,3)-.0010*(Y_-80)+.03*noise(H,W,1.5,2),0,.99),hx('14283c 1e4460 32708c 5aa0b4 92c8d0 caeaea f4fcfa'),.8)
def isoroom(t):
    a=c['room'];k=ss(t,a+.10,a+.42);im=ROOMI.copy();cv2.rectangle(im,(196,96),(240,128),(60,76,96),-1)
    for i in range(5):cv2.line(im,(199,101+i*6),(237,101+i*6),(18,26,40),2)
    im[330:]=ramp(np.clip(.6+.04*noise(H,W,3,5),0,.99),hx('4a1024 782038 a43c58 cc6880 e8a0ac'),.7)[330:];im[328:331]=(24,12,24);q=SM[1 if (t*.8)%1>.93 else 0];dy=int(1.3*math.sin(t*3));m=np.roll(q['m'],8+dy,0);f=np.roll(q['im'],8+dy,0);im[m]=f[m]
    r=np.random.default_rng(5);L=np.zeros((H,W,3))         # his dots leave through the vent
    for i in range(170):
        u=(t*.45+r.uniform())%1;x=lp(150+r.normal(0,28),218+r.normal(0,12),u**.7);y=lp(250+r.normal(0,30),112+r.normal(0,8),u);x,y=int(x),int(y);b=min(1,u*6)*min(1,(1-u)*6);L[y,x]+=HOT*b;L[y,x-1:x+2]+=LG*b;L[y-1:y+2,x]+=LG*b
    im=scr(im,L);dx=int(lp(215,0,k));lf=np.roll(DLEAF,dx,1);lm=np.roll(DLM,dx,1)&(X_>=48+dx*0)&(X_<252)&(X_-dx>48);op=(X_>50)&(X_<250)&(Y_>84);o=DWALL.copy();o[op]=im[op];sh=np.roll(lm,-5,1)&op&~lm;o[sh]=(o[sh]*.5).astype(np.uint8);o[lm]=lf[lm];gl=op&~lm&(k>.9)&((((X_+Y_*.7)%120)<12)&(BY8<.4))&(np.hypot(X_-150,Y_-228)<74);o[gl]=np.clip(o[gl]+60.,0,255)
    on=t>a+.42;x0,x1,y0,y1=36,264,34,70;o[y0-2:y1+2,x0-2:x1+2]=(16,12,22);o[y0:y1,x0:x1]=(196,40,44) if on else (60,28,34);o[y0:y0+2,x0:x1]=(255,140,120) if on else (90,50,50);o=np.ascontiguousarray(o);txt(o,(150,53),'AIRBORNE ROOM',VT(32),(255,244,226) if on else (130,90,90),'mm');return o
# ---- phone
PBG=bgd('1c1226 2c1c3a 442c54 604070',21,(150,240,120))
def phone(t):
    a=c['call'];im=PBG.copy();im[330:]=ramp(np.clip(.5+.05*np.sin(X_*.3+6*noise(H,W,30,2))+.04*noise(H,W,2,5)-.0012*(Y_-330),0,.99),hx('2a1410 4c281c 74402a 9c5e3c c08456 e0ae7c'),.8)[330:];im[328:331]=(18,10,18)
    k=ss(t,a+.10,a+.42);rg=math.sin(t*55)*(1.4 if t<a+.14 else 0);b=PH['base'];m=np.roll(b[1],80,0);f=np.roll(b[0],80,0);s=np.roll(np.roll(m,7,0),8,1);im[s]=(im[s]*.5).astype(np.uint8);im[m]=f[m];sc=np.roll(PH['scr'],80,0)
    if t>a+.2:g=sc&((X_.astype(int)//3+int(t*14))%4!=0);im[g]=(190,255,220)
    h=PH['hs'];put(im,h[0],h[1],150+rg-10*k,260+80-96*k,1.,-24*k)
    if t>a+.35:
        for j in range(3):
            q=((t-a)*1.5+j/3)%1;cv2.ellipse(im,(96,196),(int(20+70*q),int(20+70*q)),0,-150,-30,(255,226,160) if q<.6 else (190,140,130),2)
    return np.ascontiguousarray(im)
def staff(t,a):
    im=FBN.copy();im=np.clip(im*1.5,0,255).astype(np.uint8);dy=int(round(1.4*math.sin(t*2.6)));f,m=ST_['onb' if (t-a)%1.7>1.55 else 'on'];m_=np.roll(m,dy,0);im[m_]=np.roll(f,dy,0)[m_];return np.ascontiguousarray(im)
def tile(v,t,t0,x,y,s,kind):
    """what other people would wait for : pops in, then gets crossed"""
    q=ss(t,t0,t0+.12)
    if q<=0:return
    w=h=int(74*q);x0,y0=x-w//2,y-h//2;v[y0+4:y0+h+4,x0+4:x0+w+4]=(10,8,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=(18,16,24);v[y0:y0+h,x0:x0+w]=(246,238,220)
    if q<.95:return
    if kind=='rash':
        cv2.circle(v,(x,y-6),23,(70,34,30),-1);cv2.circle(v,(x,y-6),22,(236,170,130),-1);r=np.random.default_rng(3)
        for i in range(15):a,b=r.uniform(0,6.28),r.uniform(0,18);cv2.circle(v,(int(x+b*math.cos(a)),int(y-6+b*math.sin(a))),int(r.integers(2,5)),(206,60,64),-1)
    else:
        cv2.rectangle(v,(x-9,y-29),(x+9,y+12),(60,50,70),-1);cv2.rectangle(v,(x-7,y-27),(x+7,y+6),(214,236,240),-1);cv2.circle(v,(x,y+8),8,(60,50,70),-1);cv2.circle(v,(x,y+7),7,(200,50,60),-1);cv2.rectangle(v,(x-7,y-8),(x+7,y+7),(200,50,60),-1);cv2.rectangle(v,(x-11,y-32),(x+11,y-26),(70,130,190),-1);v[y-24:y+4,x-5:x-3]=(255,255,255)
    txt(v,(x,y+27),s,SK,(30,22,36),'mm')
    q=t-t0-.38
    for a,b,d in(((x-40,y-40),(x+40,y+40),0),((x+40,y-40),(x-40,y+40),.12)):
        k=cl((q-d)/.1)
        if k>0:
            e=(int(lp(a[0],b[0],k)),int(lp(a[1],b[1],k)))
            for th,co in((9,(60,6,16)),(6,(226,34,52)),(2,(255,120,120))):cv2.line(v,a,e,co,th)
# ---- not every child
def _mini():
    a=cv2.resize(CH['im'][96:336,40:280],(74,74),interpolation=cv2.INTER_AREA);return a
MIN=_mini();NBG=bgd('0a2a32 10404a 185a62 2a7a7e',33,(150,220,140))
def many(t):
    a=c['notall'];im=NBG.copy();r=np.random.default_rng(9);has=[1,1,0,1,1,1,0,1,0,1];P_=[(3,92),(4,170),(3,248)];pt=[]
    for n,y in P_:pt+=[(150+(i-(n-1)/2)*58,y) for i in range(n)]
    for i,(x,y) in enumerate(pt):
        k=ss(t,a-.05+i*.03,a+.10+i*.03);R=int(27*k);x,y=int(x),int(y)
        if R<4:continue
        cv2.circle(im,(x+3,y+4),R+2,(4,16,20),-1);g=has[i];hot=t>c['notall']+.55+i*.03;cv2.circle(im,(x,y),R+2,(250,240,220) if (g or not hot) else (240,70,70),-1);sub=im[y-37:y+37,x-37:x+37];m=np.hypot(X_[:74,:74]-37,Y_[:74,:74]-37)<R;sub[m]=MIN[m]
        if g and k>.9:
            q=np.random.default_rng(40+i)
            for j in range(17):
                u,w_=q.normal(0,10),q.normal(0,7);u,w_=int(x+u),int(y+w_);on=t>a+.12+j*.02
                if on:im[w_-1:w_+2,u-1:u+2]=(150,10,28);im[w_:w_+2,u:u+2]=(255,252,244)
                if on and math.sin(t*6+j*2+i)>.93:im[w_,u-3:u+5]=255;im[w_-3:w_+5,u]=255
    return np.ascontiguousarray(im)
# ---- vaccine card
def vcard(t):
    a=c['missed'];im=np.clip(FBE*.62,0,255).astype(np.uint8);y0=int(lp(560,96,ss(t,a-.05,a+.16)));w,h=212,236;x0=44;I=np.zeros((h,w,3),np.uint8);pg=ramp(np.clip(.72+.03*noise(h,w,2,3)+.05*noise(h,w,20,4),0,.99),hx('b89a78 d8c09c ecdcbc f8eed6 fffaec'),.8);I[:]=pg;I[:40]=(28,110,116);I[[0,1,-1,-2]]=(20,14,24);I[:,[0,1,-1,-2]]=(20,14,24);txt(I,(w//2,21),'MMR VACCINE',VT(32),(255,248,230),'mm')
    for j,s in enumerate(('12 MONTHS','18 MONTHS')):
        y=58+j*86;I[y:y+72,14:w-14]=(236,220,190);n=int(t*8)%8
        for q in range(14,w-14,8):I[y:y+2,q+n//2:q+n//2+5]=(150,110,90);I[y+70:y+72,q-n//2+2:q-n//2+7]=(150,110,90)
        I[y:y+72,14:16]=(150,110,90);I[y:y+72,w-16:w-14]=(150,110,90);txt(I,(26,y+36),s,VT(32),(60,36,44),'lm');u=t-a-.28-j*.16
        if u>0:
            cx,cy=w-40,y+36;g=int(lp(26,16,ss(u,0,.1)))
            for th,co in((8,(90,10,20)),(5,(226,44,56))):cv2.line(I,(cx-g,cy-g),(cx+g,cy+g),co,th);cv2.line(I,(cx+g,cy-g),(cx-g,cy+g),co,th)
    b=min(H,y0+h);im[min(H,y0+6):min(H,y0+h+6),x0+6:x0+w+6]//=2
    if b>y0:im[y0:b,x0:x0+w]=I[:b-y0]
    return np.ascontiguousarray(im)
VBG=bgd('0a1a10 12301a 1c4a24 2c6a30',5,(150,210,110))
def virion(t):
    a=c['this'];im=VBG.copy();r=np.random.default_rng(3);n=len(VR['big'])
    for i in range(16):
        x=(r.uniform(0,W)+t*r.uniform(-20,20))%(W+40)-20;y=(r.uniform(0,H)+t*r.uniform(-16,16))%(H+40)-20;spr(im,VR['sm' if i%3 else 'mid'][int(t*7+i)%n],x,y)
    q=VR['big'][int(t*9)%n];s=lp(.5,1.75,ss(t,a-.05,a+.25))+.05*math.sin(t*4);put(im,q[0],q[1],150,214,s,t*8);return np.ascontiguousarray(im)
LIP=(150,268)
BMX,BMY=300,470
def frame(t):
    t=float(t)
    if t<c['wait']:
        if t<c['runny']-.02 or t>c['red']+9:
            j=ss(t,-.12,.22);i=int(round(lp(1,5,j)));on=t>=.27;im=face(t,KD['boyN'][i],lit=1. if on else 0.,gr=ss(t,.30,.6) if on else 0);x,y=lp(262,232,ss(t,0,.27)),lp(428,372,ss(t,0,.27));
            if on:im=light(im,beam_(x,y,math.atan2(318-y,170-x),.42,190),.35)
            tor(im,x,y,34,1.05,on);sx,sy=shake(t-.27,5);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(156,286,1.35)),(.27,(156,300,1.5)),(c['runny'],(170,312,1.95))]),(sx,sy,0))])
        elif t<c['red']:
            im=face(t,KD['boyN'][0],drip=(150,255));v,p=view(im,*keys(t,[(c['runny'],(150,228,1.5)),(c['red'],(150,236,1.75))]))
        else:im=face(t,KD['boyN'][0],drip=(150,255));v,p=view(im,*keys(t,[(c['red'],(150,206,1.36)),(c['wait'],(150,200,1.52))]))
        LB(v,t,.04,c['runny']-.04,'A COUGH','',None,RED);LB(v,t,c['runny'],c['red']-.03,'A RUNNY NOSE','',None,RED);LB(v,t,c['red'],c['wait']-.03,'RED EYES','',None,RED)
    elif t<c['why']:
        a=c['wait'];im,_=waiting(t,1,0,kc=(a+.95,a+.28),coughs=(a+.62,));v,p=view(im,*keys(t,[(a,(160,300,1.13)),(c['why'],(150,296,1.32))]));LB(v,t,a+.03,c['why']-.04,'THE ROOM IS','FULL OF THEM',None,GOLD)
    elif t<c['shine']:
        a=c['why'];s=c['shut']
        if t<s:
            i=[0,1,2,3,3,4][min(5,int((t-a)/.09))] if t<a+.54 else 3+pp(t,2.,2);im,_=exam(t,PE['doc'][i],0,0 if t<a+.25 else 1 if t<a+.38 else 2);dq=proj(EC,np.array([-.24,.44,-.34]))
            if t>a+.45:
                mx,my=PE['boy'][2]['mo'];rr=np.hypot(X_-mx-1,Y_-my);kk=np.floor(np.clip(1.15-rr/17,0,1)*5+BY8*.95)/5;im=scr(im,kk[...,None]*np.array([120,88,34.]))
        else:
            q=ss(t,s+.16,s+.52);im,_=exam(t,PE['shut'][int(round(q*4))],q,0)
        sx,sy=shake(t-s-.50,7);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(140,262,1.16)),(a+.5,(118,236,1.45)),(s-.03,(116,226,1.58)),(s+.12,(170,254,1.30)),(c['shine'],(204,238,1.55))]),(sx,sy,0))]);LB(v,t,a+.02,s-.03,'WHY DID SHE LOOK','IN HIS MOUTH...',None,RED);LB(v,t,s,c['shine']-.04,'...AND SHUT','THE DOOR?',None,RED)
    elif t<c['cold']:
        a=c['shine'];b=c['inside']+.30;m=c['like']
        if t<b:
            on=t>a+.22;im=face(t,KD['boyN'][5],lit=1. if on else 0.,gr=.0);x,y=228,376
            if on:im=light(im,beam_(x,y,math.atan2(318-y,176-x),.42,190),.35)
            tor(im,x,y,34,1.05,on);v,p=view(im,*keys(t,[(a,(160,300,1.4)),(a+.45,(168,312,1.9)),(b,(186,306,4.6))]));LB(v,t,a+.03,b-.05,'SHINE A LIGHT','',None,GOLD)
        elif t<m:
            lx=lp(60,170,ss(t,b,c['next']+.5));n=ss(t,c['grains']-.05,c['grains']+.85);im=cheek(t,n*.999,lx+6*math.sin(t*2),lp(300,216,ss(t,b,c['next']+.4)),lp(150,185,ss(t,b,c['lining'])))
            v,p=view(im,*keys(t,[(b,(90,300,1.9)),(c['next'],(120,280,1.30)),(c['next']+.55,(176,200,1.42)),(c['lining'],(176,206,1.42)),(c['lining']+.5,(170,240,1.75)),(c['grains'],(170,238,1.75)),(m,(178,224,2.05))]))
            LB(v,t,b+.05,c['next']-.04,'INSIDE HIS CHEEK','',None,TEAL);LB(v,t,c['next'],c['lining']-.04,'BY THE UPPER','BACK TEETH',p(184,138),TEAL);LB(v,t,c['lining'],c['grains']-.04,'THE LINING','IS RED',None,RED);LB(v,t,c['grains'],m-.04,'TINY WHITE GRAINS','',None,SAND)
        else:
            im=macro(t,m-.12);v,p=view(im,*keys(t,[(m,(150,240,1.12)),(c['cold'],(150,250,1.42))]));LB(v,t,m+.03,c['cold']-.04,'LIKE','SPILLED SAND',None,SAND)
    elif t<c['skin']:
        a=c['cold'];im=cheek(t,1.,170+20*math.sin(t*2),216,185);v,p=view(im,*keys(t,[(a,(172,226,1.55)),(c['skin'],(172,220,1.75))]));B=card(v,t-a,"IT'S JUST",'A COLD',290);cross(v,t-c['dont']+.02,*B)
    elif t<c['this']:
        a=c['skin'];r=c['rash']
        if t<c['but']:
            im=face(t,KD['boyO'][0] if (t*.7)%1<.93 else KD['boy'][2]);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['but'],(150,214,1.38))]));LB(v,t,a+.03,c['but']-.04,'HIS SKIN','LOOKS PERFECT',None,TEAL);cal(v,t,a,0)
        elif t<c['hair']+.30:
            q=KD['boyO'][0];k=.42*ss(t,r+.05,c['hair']+.45);im=face(t,q,rash=k);v,p=view(im,*keys(t,[(c['but'],(150,214,1.38)),(r,(150,200,1.40)),(c['hair']+.3,(150,172,1.75))]));cal(v,t,a,1*ss(t,c['but']+.12,c['but']+.38)+ss(t,c['two']-.05,c['two']+.22));LB(v,t,c['but']+.02,r-.03,'IN A DAY OR TWO','',None,GOLD);LB(v,t,r,c['hair']+.27,'A RASH STARTS','AT THE HAIRLINE',None,RED)
        else:
            z=c['hair']+.30;k=ss(t,z-.35,c['this']-.12);im,fr=body(t,k);v,p=view(im,*keys(t,[(z,(150,150,1.7)),(c['this']-.1,(150,272,1.10))]));LB(v,t,z+.04,c['this']-.04,'THEN IT WALKS','DOWN',None,RED);cal(v,t,a,2)
    elif t<c['here']:
        a=c['this'];im=virion(t);sx,sy=shake(t-a-.2,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,240,1.12)),(c['here'],(150,226,1.3))]),(sx,sy,0))]);LB(v,t,a+.05,c['here']-.04,'THIS IS MEASLES','',None,LIME)
    elif t<c['coughs']:
        a=c['here'];k=ss(t,a+.12,a+.7);im,_=exam(t,PE['after'][pp(t,2,2)],1,0,pos(t),k,.9*k);v,p=view(im,*keys(t,[(a,(196,240,1.5)),(c['coughs'],(150,250,1.15))]));LB(v,t,a+.03,c['coughs']-.04,"HERE'S WHY SHE",'SHUT THE DOOR',None,LIME)
    elif t<c['ten']:
        a=c['coughs'];h=c['hang'];f=c['float'];M_=np.array([-.42,.20,-.52]);S_=[a+.10,a+.45,a+.75]
        if t<h:
            s=a+.12;i=cidx(t,s,5,.5);q=KD['boyC'][i] if i is not None else KD['boyO'][0];im=face(t,q,bg=FBN);im=spray(im,t,s+.12,150,296);sx,sy=shake(t-s-.1,6);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,256,1.3)),(h,(150,250,1.15))]),(sx,sy,0))]);LB(v,t,a+.03,h-.04,'HE COUGHS','',None,LIME)
        else:
            J,on=jet(t,S_,M_);
            if t<f+.02:im,_=waiting(t,1,ss(t,h-.1,h+.35)*.85,J,on);v,p=view(im,*keys(t,[(h,(132,280,1.55)),(f,(150,250,1.18))]));LB(v,t,h+.03,f-.04,'THE VIRUS HANGS','IN THE AIR',None,LIME)
            else:
                g=t-f;ex=[];x=-.35+1.55*g
                if x<1.5:i=int(t*9)%8;ex=[(WK['d'][i],(x,0,.12)),(WK['b'][i],(x+.30,0,.12))]
                m=120*ss(t,f+.35,c['gone']-.05);bx=lp(20,280,.5-.5*math.cos((t-f)*2.6));im,_=waiting(t,0,.85,pos(t*1.5),1.,m,extra=ex,bm=beam_(BMX,40,math.atan2(300-40,bx-BMX),.24,430));v,p=view(im,*keys(t,[(f,(158,250,1.16)),(c['ten'],(164,236,1.24))]))
                s='%d MIN'%int(m) if m<60 else '1H %02d'%int(m-60) if m<119.5 else '2 HOURS';LB(v,t,f+.03,c['hours']-.04,'HE LEAVES.','THE DOTS STAY',None,LIME);LB(v,t,c['hours'],c['ten']-.04,'UP TO','2 HOURS',None,LIME)
            gauge(v,t,h+.05,ss(t,h,h+.8),'0 MIN' if t<f+.02 else s)
    elif t<c['so']:
        a=c['ten'];im=ten(t);v,p=view(im,*keys(t,[(a,(150,214,1.13)),(c['so'],(150,226,1.10))]));LB(v,t,a+.03,c['nine']-.04,'10 PEOPLE WITH','NO PROTECTION',None,GOLD);LB(v,t,c['nine'],c['so']-.04,'ABOUT 9','CATCH IT',None,LIME)
    elif t<c['mask']:
        a=c['so'];im=staff(t,a);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['mask'],(152,262,1.26))]));tile(v,t,a+.42,68,62,'RASH',"rash");tile(v,t,c['orlab'],202,62,'LAB',"lab");LB(v,t,a+.03,c['mask']-.04,"SHE DOESN'T WAIT",'',None,RED)
    elif t<c['room']:
        a=c['mask'];l=a+.32;q=KD['boyO'][0] if t<l else KD['boyM'][1 if l+.3<t<l+.42 else 0];im=face(t,q)
        if t<l:
            u=ss(t,a-.02,l);K_=KD['boyM'][0];put(im,K_['im'],K_['mk'],150+lp(190,0,u),260+lp(130,0,u),lp(1.8,1.,u),lp(-30,0,u))
        k=t-l
        if 0<=k<.3:cv2.ellipse(im,(150,300),(int(74+90*k),int(46+70*k)),0,0,360,(200,250,255),2)
        sx,sy=shake(k,4);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,250,1.4)),(c['room'],(150,250,1.24))]),(sx,sy,0))]);LB(v,t,a+.03,c['room']-.04,'MASK ON HIM','',None,TEAL)
    elif t<c['call']:
        a=c['room'];im=isoroom(t);sx,sy=shake(t-a-.42,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,240,1.11)),(c['call'],(150,226,1.18))]),(sx,sy,0))]);LB(v,t,a+.03,c['call']-.04,'A ROOM','OF HIS OWN',None,TEAL)
    elif t<c['notall']:
        a=c['call'];im=phone(t);v,p=view(im,*keys(t,[(a,(150,300,1.14)),(c['notall'],(144,280,1.30))]));LB(v,t,a+.03,c['notall']-.04,'CALL','PUBLIC HEALTH',None,TEAL)
    elif t<c['missed']:
        a=c['notall'];im=many(t);v,p=view(im,*keys(t,[(a,(150,200,1.12)),(c['missed'],(150,214,1.10))]));LB(v,t,a+.03,c['nog']-.04,'NOT EVERY CHILD','SHOWS THEM',None,SAND)
        if t>c['nog']:B=card(v,t-c['nog'],'NO GRAINS?',"HE'S CLEAR",300);cross(v,t-c['nog']-.85,*B)
    elif t<c['nextc']:
        a=c['missed'];im=vcard(t);v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['nextc'],(150,220,1.22))]));LB(v,t,a+.03,c['nextc']-.04,"HE'D MISSED",'HIS VACCINE',None,RED)
    else:
        a=c['nextc'];o=c['open']
        if t<c['runny2']:im=face(t,KD['girlO'][0],bg=FBW,dy=lp(60,0,ss(t,a,a+.25)));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['runny2'],(150,240,1.25))]))
        elif t<c['red2']:im=face(t,KD['girlN'][0],bg=FBW,drip=(150,255));v,p=view(im,*keys(t,[(c['runny2'],(150,228,1.5)),(c['red2'],(150,236,1.75))]))
        elif t<o:im=face(t,KD['girlN'][0],bg=FBW,drip=(150,255));v,p=view(im,*keys(t,[(c['red2'],(150,206,1.36)),(o,(150,200,1.52))]))
        else:
            j=ss(t,o+.02,o+.45);im=face(t,KD['girlN'][int(round(j*5))],bg=FBW,lit=0.);q=ss(t,o+.2,DUR-.25);tor(im,lp(420,262,q),lp(520,428,q),34,1.05,0);v,p=view(im,*keys(t,[(o,(150,250,1.3)),(DUR,(156,286,1.35))]))
        LB(v,t,a+.03,c['runny2']-.03,'NEXT CHILD','',None,GOLD);LB(v,t,c['runny2'],c['red2']-.03,'RUNNY NOSE','',None,RED);LB(v,t,c['red2'],o-.03,'RED EYES','',None,RED);LB(v,t,o,DUR-.12,'OPEN WIDE','',None,GOLD)
    return cuts(v,t,C,['runny','red','wait','why','shut','shine',c['inside']+.30,'like','cold','skin',c['hair']+.30,'this','here','coughs','hang',c['float']+.02,'ten','so','mask','room','call','notall','missed','nextc','runny2','red2','open'])
if __name__=='__main__':main('whitesand',frame,DUR,sys.argv)
