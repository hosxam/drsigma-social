"""places, cells and props for silentpipe"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/silentpipe/'
X,Y=X_,Y_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];XV,YV=X[:VH,:VW],Y[:VH,:VW];TV=TL[:VH,:VW];INK=(18,5,16);WH=(246,241,226)
n1,n2,n3,n7,n20=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,20,5)
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
def pt(im,k,pal,v,d=.75):q=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d);im[k]=q[k]
def shade(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
LEGS,STOP,FULL,PAIN,OK,SIT=[pk(n) for n in('legs','stop','full','pain','ok','sit')];ART=pk('art')
def box(v,x0,y,w,h,col):v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(18,16,24);v[y:y+h,x0:x0+w]=(14,16,40);v[y:y+2,x0:x0+w]=col
# ================================================ the corniche at sunrise. s = metres run (px on the ground)
HOR=214;GR=292
def _sky():
    im=np.zeros((H,W,3),np.uint8);v=np.clip(Y/HOR,0,1);pt(im,Y<HOR+1,'1c2a6a 34408e 5a58aa 8a6cb4 c07eac ea9298 fcb084 ffd08a ffeaa8',v**1.15*.97+.025*n20,.95)
    for y,x,w,h in((62,60,70,6),(74,95,60,5),(110,230,80,6),(120,200,60,4),(150,70,90,4),(38,220,60,5)):
        k=((X-x)/w)**2+((Y-y+2*np.sin(X/9.))/h)**2<1-.3*(n3>.5);k&=TL<.75;im[k]=np.clip(im[k]*.55+np.array([255,190,170])*.5,0,255)
    d=np.hypot(X-214,Y-190);im[(d<46)&(TL<.5*(1-d/46))&(Y<HOR)]=(255,240,190);im[(d<17)&(Y<HOR)]=(255,250,224);return im
SKY=_sky()
def _town():
    m=np.zeros((HOR,600),np.uint8);r=np.random.default_rng(8);x=-10
    while x<600:
        w=int(r.integers(12,30));h=int(r.choice([16,24,34,46,64,88],p=[.25,.25,.2,.15,.1,.05]));m[HOR-h:,max(0,x):x+w]=1+(int(r.integers(2)))
        if h>50:m[HOR-h-12:HOR-h,x+w//2:x+w//2+2]=1
        x+=w+int(r.integers(-3,9))
    o=np.zeros((HOR,600,3),np.uint8);o[m==1]=(108,92,160);o[m==2]=(136,108,168);yy,xx=np.mgrid[0:HOR,0:600];l=(m>0)&(yy%6<2)&(xx%5<2)&(np.random.default_rng(1).random((HOR,600))<.5);l=l&(np.roll(m,3,1)>0)&(np.roll(m,-3,1)>0);o[l]=(255,214,150);e=(m>0)&(np.roll(m,1,1)==0);o[e]=(190,150,190);return o,m>0
TOWN,TM=_town()
def _palm():
    a=np.zeros((230,190,3),np.uint8);m=np.zeros((230,190),np.uint8);r=np.random.default_rng(3)
    P=np.array(bez([(96,229),(92,170),(84,110),(92,62)],40));
    for i,(x,y) in enumerate(P):
        w=5.5-1.8*i/40;cv2.circle(m,(int(x),int(y)),int(w)+1,1,-1);cv2.circle(a,(int(x),int(y)),int(w)+1,(30,12,26),-1)
    for i,(x,y) in enumerate(P):w=5.5-1.8*i/40;cv2.circle(a,(int(x),int(y)),int(w),(150,98,72) if i%3 else (96,58,54),-1);cv2.circle(a,(int(x-w*.4),int(y)),max(1,int(w*.4)),(214,154,104) if i%3 else (150,98,72),-1)
    for j in range(13):
        g=-3.45+j*.31;L=r.uniform(58,92);dr=(12+20*abs(math.cos(g)))*r.uniform(.6,1.3);Q=np.array(bez([(92,62),(92+math.cos(g)*L*.5,62+math.sin(g)*L*.55-14),(92+math.cos(g)*L,62+math.sin(g)*L*.45+dr)],26))
        for i in range(2,26):
            x,y=Q[i-1];l=13*math.sin(math.pi*min(1,i/26*.9+.1))+2;t=Q[min(25,i)]-Q[i-2];t/=np.hypot(*t)+1e-6
            for s in(-1,1):e=(int(x+t[0]*l*.6-t[1]*l*s*.8),int(y+t[1]*l*.6+abs(t[0])*l*.8*(1 if s>0 else .4)));cv2.line(a,(int(x),int(y)),e,(24,84,78) if s>0 else (52,146,104),2);cv2.line(m,(int(x),int(y)),e,1,2)
        cv2.polylines(a,[Q.astype(np.int32)],False,(150,206,126),1)
    e=(cv2.dilate(m,np.ones((3,3)))>0)&(m==0);a[e]=(20,20,52);return a,(m>0)|e
PAL,PAM=_palm()
_gz=np.clip((Y-GR)/(H-GR),0,1);DEP=.55+1.15*_gz                       # ground speed grows towards us
def corniche(t,s,mood=0,palms=True):
    """mood 0 sunny Sunday, 1 grey Monday"""
    im=SKY.copy();o=int(s*.03)%600;q=np.arange(W)+o;q%=600;k=TM[:,q];im[:HOR][k]=TOWN[:,q][k]
    z=(Y>=HOR)&(Y<GR+4);d=(Y-HOR)/(GR-HOR);pt(im,z,'0e3c5e 145a7a 1f7c94 3aa0aa 6cc4ba b6e4cc',.62-.30*d+.12*np.sin(Y*1.3+n7*1.6+t*2.2+X*.03)+.05*n2);g=z&(np.abs(X-214+4*np.sin(Y*.7+t*5))<10+34*d)&(np.sin(Y*1.9+t*6+X*.22+n3)>.25);im[g]=(255,236,186)
    # white sea rail
    x0=(X+s*.62)%46;r=(Y>250)&(Y<258);im[r]=(236,232,240);im[(Y>=258)&(Y<260)]=(120,112,160);im[(Y>=249)&(Y<250.5)]=(60,50,96)
    p=(x0<7)&(Y>=258)&(Y<GR+2);im[p]=(222,218,234);im[p&(x0>4.5)]=(146,138,182);p=(np.abs(Y-275)<1.6)|(np.abs(Y-266)<1.1);im[p&(x0>=7)]=(206,202,222)
    # paving: one blue lane, pale stones
    z=Y>=GR;u=(X-150)/DEP*1.+s*1.0+0;gy=(Y-GR);row=np.floor(np.sqrt(np.maximum(gy,0)*3.0));v=.60+.05*n2+.05*n3+.05*((np.floor(u/88)+row)%2)
    pt(im,z,'5a4460 86687c b28e94 d6b4aa eed2ba fcead2',v);j=z&((np.abs((u/88)%1)<.018/DEP)|(np.abs(np.sqrt(np.maximum(gy,0)*3.0)%1)<.10/DEP));im[j]=(142,110,124)
    l=(Y>=GR+14)&(Y<GR+100);pt(im,l,'1a2e6c 264692 3a66b4 5c8ed0 8cb8e4',.46+.05*n2+.04*n3+.10*(gy-14)/86);im[(np.abs(Y-GR-14)<1.2)|(np.abs(Y-GR-100)<2)]=(250,244,232);w=(np.abs(Y-GR-56)<2.4)&(((X-150)/.95+s*1.02)%90<46);im[w]=(250,244,232)
    im[(Y>=GR)&(Y<GR+3)]=(96,74,110)
    if palms:
        for i in range(3):
            x=int((i*230-s*.5)%690)-150
            if -150<x<W:a=max(0,x);b=min(W,x+190);y=GR+4-230;m=PAM[:,a-x:b-x];im[y:y+230,a:b][m]=PAL[:,a-x:b-x][m]
    if mood:g=(im@np.array([.3,.59,.11]))[...,None];im=np.clip((im*.42+g*np.array([.44,.52,.66]))*.86,0,255).astype(np.uint8)
    return im
def floorsh(im,x,y,rx,ry,al=.75):
    k=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(TL<al);im[k]=(im[k]*.42).astype(np.uint8)
def grade(a,mood):
    if not mood:return a
    g=(a@np.array([.3,.59,.11]))[...,None];return np.clip(a*.66+g*np.array([.24,.28,.38]),0,255).astype(np.uint8)
def man(im,d,x,y,sc=1.,mood=0):return put(im,grade(d['im'],mood),d['m'],x,y,sc)
def cal(v,q,word,x=146,y=26,col=(206,52,60)):
    """tear-off calendar page dropping in"""
    if q<0:return
    h=78;w=110;yy=int(lp(-100,y,ss(q,0,.14)))+100;J=np.pad(v,((160,0),(0,0),(0,0)));yy+=60;J[yy+4:yy+h+4,x+4:x+w+4]=(10,8,18);J[yy-2:yy+h+2,x-2:x+w+2]=(18,16,24);J[yy:yy+h,x:x+w]=CREAM[60:60+h,x:x+w];J[yy:yy+22,x:x+w]=col;J[yy:yy+3,x:x+w]=np.minimum(255,np.array(col)+60)
    for a in(22,w-28):J[yy-7:yy+8,x+a:x+a+6]=(200,206,216);J[yy-7:yy+8,x+a]=(255,255,255)
    txt(J,(x+w//2,yy+50),word,VT(32),(22,18,30),'mm');v[:]=J[160:]
# ================================================ the glass man and his heart
def glass(d,x,y,sc,t,hot=1.,big=.60,look=1.):
    """the same man as blue glass; his real heart beating inside"""
    im=bgd('070820 10123a 1c2056 2e3478 484e9c',4,(150,240,130));a=d['im'];l=(a@np.array([.3,.59,.11]))/255.;h,w=l.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=hx('0a1444 122468 1c3a90 2c58b4 4a82d0 7ab2e6 b4dcf6');z=p[np.clip((np.clip(l*.95,0,.99)*7+bb*.8).astype(int),0,6)];z[(a.max(-1)<40)]=(150,214,250)
    M_=put(im,z,d['m'],x,y,sc);q=d['pts']['heart'];hx_,hy=x+(q[0]-w/2)*sc+4,y+(q[1]-h/2)*sc+12;g=np.hypot(X-hx_,Y-hy);k=M_&(g<92)&(TL<.62*(1-g/92));im[k]=(120,40,110);A,m=HB[int((t*1.25%1)*24)];put(im,A,m,hx_,hy,big*(1.+.03*math.sin(t*7.8)));return im,(hx_,hy)
# ================================================ the artery
OX_,OY_=112,46
def _bg():
    im=np.zeros((H,W,3),np.uint8);u=X*.80+Y*.60;w=-X*.60+Y*.80;q=w/19.+.55*np.sin(u/46.)+.5*n20;f=np.abs((q%1)-.5)*2;pt(im,np.ones((H,W),bool),'0c0a2c 171548 262468 3a378a 5650a6 7a70c0',.50-.34*f**2.2+.06*np.sin(u*.85+2*n7)+.04*n2);im[f>.955]=(8,6,26)
    r=np.random.default_rng(3)
    for i in range(30):x,y=r.uniform(0,W),r.uniform(0,H);k=(((X-x)*.8+(Y-y)*.6)/8)**2+((-(X-x)*.6+(Y-y)*.8)/2.6)**2<1;im[k]=(150,110,190)
    return im
ABG=_bg()
def _comp(d):
    c=lambda a:a[OY_:OY_+H,OX_:OX_+W];im=ABG.copy();m=c(d['m']);s=np.roll(np.roll(m,9,0),6,1)&~m;im[s]=(im[s]*.45).astype(np.uint8);im[m]=c(d['im'])[m];return im,c(d['lum'])&~c(d['clot'])
AG,AT,AC=[[_comp(d) for d in ART[k]] for k in('g','tear','clot')]
AX=ART['ax'][::-1]-[OX_,OY_]                                   # from upper left (heart side) to lower right
PT={k:(v[0]-OX_,v[1]-OY_) for k,v in ART['pts'].items()}
_s=np.r_[0,np.cumsum(np.hypot(*np.diff(AX,axis=0).T))];LEN=_s[-1];axp=lambda s:np.stack([np.interp(s,_s,AX[:,i]) for i in(0,1)],-1)
UC=float(_s[np.argmin(np.hypot(AX[:,0]-PT['mid'][0],AX[:,1]-PT['mid'][1]))])
_r=np.random.default_rng(6);CEL=[(_r.uniform(0,LEN+60),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28)) for _ in range(64)]
def artery(t,tr,g=0.,tear=-1,clot=-1,tb=None,stop=0.):
    """tr = px the blood has travelled; stop 0..1 the channel is shut (cells pile up above, drain away below)"""
    im0,lum=AC[clot] if clot>=0 else AT[tear] if tear>=0 else AG[int(round(cl(g)*(len(AG)-1)))]
    im=im0.copy()
    for u,v,j,p in CEL:
        s=(u+tr*(1-.32*v*v))%(LEN+60)-30
        if stop>0:
            z=UC-66
            if s<z+26:s=lp(s,z-((u*7.3)%1)*150*(1-.2*v)-10*abs(v),stop)
            else:s+=stop*(LEN+60-s)*1.05
            if s>LEN+10:continue
        a=axp(s);b=axp(s+4)-axp(s-4);b/=np.hypot(*b)+1e-6;M.spr(im,RB[0 if abs(v)<.8 else 1][int(j+(t*4 if stop<.9 else 0)+p)%8],a[0]-b[1]*v*60+1.2*math.sin(t*5+p),a[1]+b[0]*v*60+1.2*math.cos(t*4+p))
    o=im0.copy();o[lum]=im[lum];return o
def _platelet(im,x,y,r,rot,sticky=0.):
    k=np.hypot(X-x,Y-y)<r+4;a=np.arctan2(Y-y,X-x)+rot;d=np.hypot(X-x,Y-y);R=r*(1+.45*sticky*np.maximum(0,np.cos(a*5))**6+.10*np.sin(a*3));im[k&(d<R+1.3)]=(56,20,52);pt(im,k&(d<R),'a86a8c d69ab0 f6cad0 fff0ea',.72-.30*((X-x)*.5+(Y-y)*.8)/r)
def _pls(i,j):
    z=np.full((H,W,3),(1,2,3),np.uint8);_platelet(z,150,260,6.5,i*math.pi/6,j/2.);z=z[246:275,136:165];return np.dstack([z,((z!=(1,2,3)).any(-1)*255).astype(np.uint8)])
PLS={(i,j):_pls(i,j) for i in range(12) for j in range(3)}
def platelet(im,x,y,r,rot,sticky=0.):M.spr(im,PLS[(int(rot/math.pi*6)%12,int(cl(sticky)*2.01))],x,y)
# ================================================ inside the wall, much closer
CW=60
def _micro(d):
    """d 0 healthy lining .. 1 scuffed"""
    im=np.zeros((H,W,3),np.uint8);r=np.random.default_rng(5);yb=182+4*np.sin(X/31.);pt(im,np.ones((H,W),bool),'1a0418 38081e 64122a 962238 c43c46 e4685a',.70-.0030*Y+.05*n3+.06*np.sin(X/13+n7+Y*.05))
    z=Y>yb;w=np.sin((Y+6*np.sin(X/36.+1)+5*n7)*.34)+.6*np.sin((Y*.8+X*.28)*.5+3*n7);pt(im,z,'2c1a52 463078 6a4a9c 9270bc bc9cd6 e2c8ec',.40+.13*w+.05*n2-.0006*(Y-200));f=z&(np.sin((Y-7*np.sin(X/44.)+4*n7)*.21+1)>.965);im[f]=(236,214,246)
    e=398+6*np.sin(X/14.)+3*np.sin(X/37.);k=Y>e;pt(im,k,'260a34 42185a 642a84 8a44a6 ae66be d08cd2',.46+.24*np.sin((Y-e)*.27+1.2*n7+.5*np.sin(X/40.))+.05*n2);im[np.abs(Y-e)<5]=(94,40,60);im[np.abs(Y-e)<3.4]=(255,222,146);im[np.abs(Y-e+1.6)<.9]=(255,248,214)
    for i in range(-1,6):
        cx=i*CW+30;hurt=d*(1 if i in(1,2,3) else .15);hw=31-(5.5 if i in(2,) else 4. if i in(1,3) else 0)*d;tilt=(.10 if i==1 else -.13 if i==3 else .03)*d*(1);u=(X-cx)/hw;yc=yb+2+tilt*(X-cx)-2*d*(i in(1,2,3));h=(9+9*np.exp(-(u*2.3)**2))*np.sqrt(np.clip(1-u**4,0,1));q=(Y-yc);m=(np.abs(u)<1)&(q>-h)&(q<h*.52)
        rag=m&(hurt>.5)&(n2>1.25)&(q<-h*.3);v=.60-.26*(q/(h+.1))+.05*n2-.16*u-.20*hurt*(n3>.3)
        im[(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)]=(44,8,36);pt(im,m,'7a2448 b0466a dc7c8c f6aeaa ffd6c6 fff4ea',v);n_=m&((u/.34)**2+((q+h*.30)/5.2)**2<1);pt(im,n_,'3a1656 5e2c80 8a50a8 b686cc',.60-.05*(q+4));im[rag]=(120,22,48)
        if hurt>.5:
            for j in range(3):x=int(cx-16+j*13+r.integers(-3,3));y=int(float(yb[0,min(W-1,max(0,x))])-12+tilt*(x-cx));cv2.line(im,(x,y),(x+7,y+7),(104,16,44),2);cv2.line(im,(x+1,y-1),(x+8,y+6),(255,226,214),1)
    return im
MIC=[_micro(i/5) for i in range(6)]
def _spr(f,s):
    z=np.full((s,s,3),(1,2,3),np.uint8);f(z);return np.dstack([z,((z!=(1,2,3)).any(-1)*255).astype(np.uint8)])
def _ldl(r):
    def f(z):
        yy,xx=np.mgrid[0:z.shape[0],0:z.shape[1]]-z.shape[0]//2;d=np.hypot(xx,yy);z[d<r+1.4]=(66,34,10);a=.62-.42*(xx*.5+yy*.8)/r;b=np.tile(B8,(9,9))[:z.shape[0],:z.shape[0]];k=d<r;z[k]=hx('8a5410 c88a1c f2bc38 ffe07a fff8d0')[np.clip((np.clip(a,0,.99)*5+b*.7).astype(int),0,4)][k]
        k=(d<r)&(np.abs(yy*.8-xx*.5-r*.15)<max(.8,r*.16));z[k]=(214,96,70)
    return _spr(f,2*int(r+3)+1)
LDL={r:_ldl(r) for r in(4,6,8,11)}
def _white(fat,seed,R):
    s=2*int(R*1.45)+3;yy,xx=np.mgrid[0:s,0:s].astype(float)-s//2;a=np.arctan2(yy,xx);d=np.hypot(xx,yy);r=np.random.default_rng(seed);ru=1+(.045*np.sin(a*3+seed)+.035*np.sin(a*8+2*seed)+.030*np.sin(a*13+seed*3)+.02*np.sin(a*21))*(1-.6*fat);B=R*ru;z=np.zeros((s,s,4),np.uint8);bb=np.tile(B8,(s//8+1,s//8+1))[:s,:s];nn=noise(s,s,2,seed+3)
    lig=.60-.40*(xx*.55+yy*.8)/R;z[d<B+1.6]=(22,10,52,255);k=d<B
    A=hx('28367a 3c54a4 5c7cc8 86a6e2 b8d0f4 e6f2ff').astype(float);C_=hx('8a6236 b88c4c deb974 f2dba0 fcf0cc fffcec').astype(float);i=np.clip((np.clip(lig+.07*nn,0,.99)*6+bb*.8).astype(int),0,5);z[k,:3]=(A[i]*(1-fat*.85)+C_[i]*fat*.85)[k]
    n=int(26*fat);P=[]
    for _ in range(900):
        if len(P)>=n:break
        q=r.uniform(0,6.28);e=R*.84*math.sqrt(r.uniform());c=R*r.uniform(.13,.22);x,y=e*math.cos(q),e*math.sin(q)
        if any(math.hypot(x-u,y-v)<c+w for u,v,w in P):continue
        P.append((x,y,c))
    ox=.42*fat*R;nu=(((xx+ox)*.8+(yy+ox*.4)*.6)/(R*.50))**2+((-(xx+ox)*.6+(yy+ox*.4)*.8)/(R*.32))**2<1;nu&=~(np.hypot(xx+ox-R*.16,yy+ox*.4+R*.30)<R*.20);nl=np.clip(lig-.1+.10*nn,0,.99);e=(cv2.dilate(nu.astype(np.uint8),np.ones((3,3)))>0)&k;z[e,:3]=(36,12,70);z[nu,:3]=hx('4a2080 6c38a4 9460c6 be92e0')[np.clip((nl*4+bb*.8).astype(int),0,3)][nu]
    for x,y,c in P:
        q=np.hypot(xx-x,yy-y);z[(q<c)&k,:3]=(150,104,50);w=(q<c-1)&k;z[w,:3]=(255,234,166);w=(q<c-1)&k&((xx-x)+(yy-y)<-c*.35);z[w,:3]=(255,253,232)
    return z
WC={(s,i):_white(i/7,s,lp(23,37,(i/7)**.8)) for s in(1,2,3) for i in range(8)}
def squash(a,sx,sy):return cv2.resize(a,(max(4,int(a.shape[1]*sx)),max(4,int(a.shape[0]*sy))),interpolation=0)
def smoke(im,t,k=1.,seed=0,y0=40,col=(196,190,206)):
    """grey wisps blowing along the channel"""
    D=np.zeros((H,W),np.float32)
    for i in range(7):
        P=[];o=(t*150+i*97+seed*40)%520-160
        for j in range(26):x=o+j*7;P.append((int(x),int(y0+i*17+11*math.sin(x*.035+i*1.7+t*3)+6*math.sin(x*.09+i))))
        cv2.polylines(D,[np.array(P,np.int32)],False,.75-.05*i,9-i%3)
    D=gf(D,3.2)*(1+.5*n7*.6)*k;q=TL<D;im[q]=np.clip(im[q]*.35+np.array(col)*.66,0,255).astype(np.uint8)
# ================================================ props
def tube(im,P,r,pal,ends=None,bands=None):
    """bent paper tube lit from the upper left; bands: [(u0,u1,palette)]"""
    P=np.array(P,float);x0,y0=np.floor(P.min(0)-r-3).astype(int);x1,y1=np.ceil(P.max(0)+r+3).astype(int);x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d,u=polyd(X[s],Y[s],[tuple(p) for p in P]);j=np.clip((u*(len(P)-1)).astype(int),0,len(P)-2);T=P[1:]-P[:-1];T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;q=(X[s]-P[j,0])*-T[j,1]+(Y[s]-P[j,1])*T[j,0];nx,ny=-T[j,1]*q/r,T[j,0]*q/r
    v=np.clip(.62+.38*(-.6*nx-.7*ny)-.12*(np.abs(q)/r)**3+.05*n1[s],0,.99);b=TL[s];z=im[s];z[d<r+1.2]=INK;k=d<r;o=ramp(v,pal,.7)
    for a,e,p in(bands or []):w=(u>=a)&(u<=e);o2=ramp(v,p,.7);o[w]=o2[w]
    z[k]=o[k]
PAP=hx('5a5468 8a8494 b4aeb6 d6d0d0 ece8e2 faf8f2 ffffff');FIL=hx('5a2a0c 8a4a18 b8702a d8944a eeb872 fcdca6');CHA=hx('0a080c 1a161c 302a32 4a434a 6a6268');EMB=hx('6a0a08 b81c0c f04a14 ff8a2a ffc860 fff4c0')
def stub(im,x,y,a,l=20,b=.6,r=4.6):
    c,s=math.cos(a),math.sin(a);p=bez([(x-c*l*.7,y-s*l*.7),(x+s*b*6,y-c*b*6),(x+c*l*.5,y+s*l*.5)],7);tube(im,p,r,PAP,bands=[(0,.42,FIL),(.86,1.01,CHA)])
TR=pk('tray');TS=.92;TX,TY=150,300
def _tray(n):
    z=np.zeros((H,W,3),np.uint8);a=TR['im'].copy();fl=TR['floor'];h,w=fl.shape;P=TR['P'].astype(float);nn=noise(h,w,2,7)+.6*noise(h,w,6,8);k=fl&(nn>.95-.22*n);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=ramp(np.clip(.45+.16*noise(h,w,1,9)+.1*nn,0,.99),hx('2a262e 4a444c 70686e 9a9294 c4bcb8 e8e2da'),.8);a[k]=g[k]
    b=np.full((H,W,3),(1,2,3),np.uint8);put(b,a,TR['m'],TX,TY,TS);r=np.random.default_rng(4);S_=[(118,300,.3,.6),(178,306,2.7,-.5),(142,288,-.4,.5),(166,290,1.0,.4),(128,316,2.2,.7),(104,306,1.2,-.4),(190,292,.2,.6),(152,318,-.2,-.6),(140,302,1.9,.5),(170,300,-.9,.5),(122,288,2.9,.6),(156,296,.6,-.6)]
    for x,y,q,e in S_[:n]:shade(b,((X-x-3)/15)**2+((Y-y-5)/7)**2<1,.6);stub(b,x,y,q,19,e)
    m=(b!=(1,2,3)).any(-1);return b,m
TRAY={n:_tray(n) for n in(0,3,12)}
def trayscene(bg,n):
    im=bg.copy();shade(im,(((X-TX-16)/134)**2+((Y-TY-20)/82)**2<1)&(Y>237)&(TL<.93),.42);a,m=TRAY[n];im[m]=a[m];return im
HC=pk('cig');HO=(HC['tip'][0]-210,HC['tip'][1]-220)
def handcig(im,x,y,L=40,lit=1.,crush=0.,tw=0.,t=0.):
    """x,y = where the paper leaves the fingers; L visible length"""
    a=math.radians(97+tw);ex,ey=x+math.cos(a)*L,y+math.sin(a)*L
    if L>4:
        m=((x+ex)/2+11*crush,(y+ey)/2);p=bez([(x-1,y-6),m,(ex,ey)],8);r=5.2;tube(im,p,r,PAP,bands=[(.80,1.01,EMB if lit>.3 else CHA)])
        if crush>.2:
            for j in(.35,.55,.7):q=p[int(j*7)];cv2.line(im,(int(q[0]-4),int(q[1]-1)),(int(q[0]+3),int(q[1]+2)),(130,122,134),1)
        if lit>.3:
            g=np.hypot(X-ex,Y-ey);k=(g<20+3*math.sin(t*30))&(TL<.42*lit);im[k]=np.clip(im[k].astype(int)+[90,36,4],0,255).astype(np.uint8)
    put(im,HC['im'],HC['m'],x-HO[0],y-HO[1],1.);return ex,ey
def sparks(im,x,y,q,n=22,seed=2):
    if not 0<=q<.6:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-math.pi,0);s=r.uniform(60,230);px,py=x+math.cos(a)*s*q,y+math.sin(a)*s*.75*q+330*q*q
BLR=bgd('0c2030 14384c 1e5468 2e7888 4ea2a8',8,(150,220,130))
def _clinic():
    im=np.zeros((H,W,3),np.uint8);pt(im,Y<330,'3a4a78 5870a0 7c98c0 a4bcd8 cadcec e8f2f8',.66+.05*n20+.03*n2-.0006*Y-.0008*X);pt(im,Y>=330,'2c3c64 465a86 6c82a8 94a8c6',.5+.04*n2)
    k=(X>176)&(X<292)&(Y>40)&(Y<206);q=SKY[120:286,60:176];im[41:205,177:292]=q[:164,:115];sea=(X>176)&(X<292)&(Y>=136)&(Y<206);pt(im,sea,'145a7a 1f7c94 3aa0aa 6cc4ba',.55+.14*np.sin(Y*1.1+n7));im[k&((np.abs(X-234)<3)|(np.abs(Y-40.5)<4)|(np.abs(Y-205)<5)|(X<181)|(X>288))]=(250,248,244);im[(np.abs(Y-211)<1.5)&(X>172)]=(96,110,150)
    I,d=ID_(im);d.rectangle((26,66,96,176),fill=(250,248,240),outline=(60,70,110),width=2);d.rectangle((26,66,96,82),fill=(46,170,150));d.polygon([(61,142),(40,116),(44,102),(54,100),(61,108),(68,100),(78,102),(82,116)],fill=(214,62,74))
    for y in(150,158,166):d.line((36,y,86,y),fill=(160,170,196),width=2)
    return gf(np.array(I).astype(float),(1.3,1.3,0)).astype(np.uint8)
CLIN=_clinic()
def btube(im,t,q):
    """blood sample with a pale fatty layer drawn in"""
    x0=150+lp(-120,0,ss(q,0,.18));xx=X-x0;k=(np.abs(xx)<30)&(Y>130)&(Y<350)|(np.hypot(xx,Y-350)<30);o=(np.abs(xx)<33)&(Y>128)&(Y<350)|(np.hypot(xx,Y-350)<33);s=np.roll(np.roll(o,10,0),12,1)&~o;shade(im,s,.5);im[o]=(14,20,34);u=xx/30;pt(im,k,'86a8b8 b0ccd6 d8eaee f8ffff',.62-.35*np.abs(u)**2);lv=lp(380,176,ss(q,.12,.45));r=((np.abs(xx)<26)&(Y<350)|(np.hypot(xx,Y-350)<26))&(Y>lv);pt(im,r,'8a5410 c88a1c f2bc38 ffe07a fff8d0',.60-.30*np.abs(u+.2)**1.4+.05*n2);z=r&(Y>252);pt(im,z,'3a0410 6a0c1a a01a26 d03034 f06a5a',.60-.30*np.abs(u+.2)**1.4+.05*n2);im[r&(np.abs(Y-252)<2)]=(255,236,200)
    k=(u>-.68)&(u<-.52)&(Y>140)&(Y<346);im[k]=(255,250,244);I,d=ID_(im);x=int(x0);d.rounded_rectangle((x-37,92,x+37,142),6,fill=(232,168,40),outline=(40,20,12),width=2);d.rectangle((x-32,97,x+32,103),fill=(255,228,140));im[:]=np.array(I)
    r=np.random.default_rng(2)
    for i in range(11):
        yy=lp(246,184,((t*.5+r.random())%1));
        if yy>lv+6 and q>.4:M.spr(im,LDL[6],x0+r.uniform(-17,17),yy)
HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))['point'];HIM=np.clip(HND['im']*np.array([.80,.68,.62]),0,255).astype(np.uint8)
def sugar(im,t,q):
    """finger, one drop, the meter"""
    f=HND['tip'];sc=1.25;x,y=132,190;put(im,HIM[:,::1],HND['m'],x+(150-f[0])*sc,y+(150-f[1])*sc,sc)
    I,d=ID_(im);mx,my=36,232;d.rounded_rectangle((mx+4,my+6,mx+96,my+142),16,fill=(10,20,34));d.rounded_rectangle((mx,my,mx+92,my+136),16,fill=(232,238,246),outline=(24,26,50),width=3);d.rectangle((mx+12,my+16,mx+80,my+66),fill=(18,40,52),outline=(90,104,140),width=2);d.ellipse((mx+32,my+82,mx+60,my+110),fill=(46,170,150),outline=(24,60,74),width=2);d.rectangle((mx+38,my-34,mx+54,my+2),fill=(250,246,232),outline=(50,50,84),width=1);d.rectangle((mx+41,my-33,mx+51,my-24),fill=(200,160,120));im[:]=np.array(I)
    tx,ty=int(x),int(y);dx=mx+46;r=int(6*ss(q,.02,.16))
    if q<.24 and r>1:cv2.circle(im,(tx-1,ty+7),r+1,(50,4,14),-1);cv2.circle(im,(tx-1,ty+7),r,(206,28,40),-1);cv2.circle(im,(tx-3,ty+5),1,(255,190,180),-1)
    elif q>=.24:
        k=cl((q-.24)/.1);cx,cy=int(lp(tx,dx,k)),int(lp(ty+7,my-28,k));cv2.circle(im,(cx,cy),5,(50,4,14),-1);cv2.circle(im,(cx,cy),4,(206,28,40),-1)
    for i in range(3):
        on=q>.34 and True;c=(120,240,170) if on else (40,80,84);h=int(8+22*(.5+.5*math.sin(t*14+i*2)) if q<.55 else (14,24,18)[i]);im[my+58-h:my+58,mx+22+i*17:mx+33+i*17]=c
RP=hx('30060c 5a0c18 8e1826 c42c36 ea5648 ff9a72 ffd8b0')
ICO=('cuff','fat','sugar','smoke')
def icon(v,n,x,y,r=16,on=True,tick=False):
    r=int(r)
    x,y=int(x),int(y)
    if not(r<x<VW-r and r<y<VH-r):return
    cv2.circle(v,(x+2,y+3),r+3,(6,6,14),-1);cv2.circle(v,(x,y),r+3,(18,16,30),-1);cv2.circle(v,(x,y),r+1,WH if on else (70,76,110),-1);cv2.circle(v,(x,y),r-1,(34,44,92) if on else (30,34,66),-1)
    if not on:return
    if n=='cuff':cv2.rectangle(v,(x-9,y-6),(x+3,y+6),(60,190,176),-1);cv2.rectangle(v,(x-9,y-1),(x+3,y+1),WH,-1);cv2.circle(v,(x+7,y+3),4,WH,-1);cv2.line(v,(x+7,y+3),(x+9,y+1),(200,30,44),1);cv2.line(v,(x+3,y-5),(x+7,y-2),WH,1)
    elif n=='fat':[M.spr(v,LDL[4],x+a,y+b) for a,b in((-5,3),(5,4),(0,-5))]
    elif n=='sugar':
        for a,b in((-4,2),(4,-2)):cv2.rectangle(v,(x+a-4,y+b-4),(x+a+4,y+b+4),(250,250,255),-1);cv2.rectangle(v,(x+a-4,y+b-4),(x+a+4,y+b+4),(130,150,200),1);cv2.line(v,(x+a-3,y+b+3),(x+a+3,y+b+3),(180,196,230),1)
    else:
        cv2.rectangle(v,(x-10,y+2),(x+4,y+6),(250,248,240),-1);cv2.rectangle(v,(x-10,y+2),(x-6,y+6),(226,150,70),-1);cv2.rectangle(v,(x+5,y+2),(x+8,y+6),(255,100,40),-1);cv2.polylines(v,[np.array([(x+7,y-1),(x+4,y-4),(x+8,y-7),(x+5,y-10)],np.int32)],False,(200,204,224),1)
    if tick:cv2.circle(v,(x+r-3,y+r-4),7,(10,40,30),-1);cv2.circle(v,(x+r-3,y+r-4),6,(40,200,130),-1);cv2.line(v,(x+r-6,y+r-4),(x+r-4,y+r-2),(255,255,255),2);cv2.line(v,(x+r-4,y+r-2),(x+r,y+r-7),(255,255,255),2)
def riskdial(v,cx,cy,R,val,t):
    """half-round dial, low to high"""
    cx,cy=int(cx),int(cy);D=np.hypot(XV-cx,YV-cy);A=np.degrees(np.arctan2(cy-YV,XV-cx));up=YV<cy+16;v[(np.hypot(XV-cx-4,YV-cy-6)<R+7)&(YV<cy+23)]=(6,6,20);v[(D<R+6)&up]=(18,16,30);k=(D<R+4)&(YV<cy+14);v[k]=np.where((TV<.5)[...,None],np.uint8([246,241,226]),np.uint8([236,228,212]))[k]
    f=1-A/180;z=(D>R*.62)&(D<R*.93)&(A>=0)&(A<=180)&(YV<=cy);c=np.zeros((VH,VW,3));C=np.array([(38,176,126),(150,196,70),(250,196,50),(240,130,44),(214,40,56)],float);g=np.clip(f*5-.5+(TV-.5)*.9,0,4).round().astype(int);v[z]=C[g][z];v[(np.abs(D-R*.93)<1)&(YV<=cy)]=INK;v[(np.abs(D-R*.62)<1)&(YV<=cy)]=INK
    for i in range(1,5):a=math.pi*(1-i/5);cv2.line(v,(int(cx+R*.62*math.cos(a)),int(cy-R*.62*math.sin(a))),(int(cx+R*.93*math.cos(a)),int(cy-R*.93*math.sin(a))),INK,2)
    a=math.pi*(1-cl(val+.006*math.sin(t*21)));u=np.array([math.cos(a),-math.sin(a)]);n=np.array([-u[1],u[0]]);c_=np.array([cx,cy]);P=np.array([c_+u*R*.84,c_+n*6,c_-n*6]).round().astype(np.int32);cv2.fillPoly(v,[P+[2,3]],(150,140,130));cv2.fillPoly(v,[P],(40,36,80));cv2.polylines(v,[P],True,INK,1);cv2.circle(v,(cx,cy),11,INK,-1);cv2.circle(v,(cx,cy),9,(90,96,150),-1);cv2.circle(v,(cx-3,cy-3),2,(230,236,255),-1)
