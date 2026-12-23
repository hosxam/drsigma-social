"""buffet, bowl, creamy landscape, bathroom, gut, side view, props"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
HERE='/home/claude/px/vid/buffetclock/';FA.LA=HERE+'a/'
pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'));X,Y=X_,Y_
BMW=np.tile(B8+.5,(66,38))[:H,:W]
FA.PAL['F']=dict(SK=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc'),LIP=hx('3a1014 6c2a2a 94443e b45e52 cc7a68 e09a86 f2bca8'),IR=hx('120804 28140a 442410 623818 805024 a07038 c49a5c'),BR=hx('0c0608 180e0c 281814 3a2620 503830'))
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def stamp(v,a,m,x,y):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x];q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def dith(im,k,col,a,s=.55):k=k&(BMW[:im.shape[0],:im.shape[1]]<a);im[k]=np.clip(im[k]*(1-s)+np.array(col)*s,0,255).astype(np.uint8)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def ballspr(r,pal,line):
    n=int(r)+3;z=np.zeros((2*n+1,2*n+1,3),np.uint8);k=z.copy()
    M.blob(z,n,n,r,r,hx(pal),line);yy,xx=np.mgrid[-n:n+1,-n:n+1];m=np.hypot(xx,yy)<=r+.9;return z,m
GOLDP='4a2604 8a4c08 c47c14 eaa628 fcca4c ffe68c fffbdc';PURP='2a0640 5a1090 8c28d0 b858f4 dc98ff f8e0ff'
COC={r:ballspr(r,GOLDP,(48,20,4)) for r in(3,4,5,6,7,8,9,11)};TOX={r:ballspr(r,PURP,(26,4,44)) for r in(2,3,4,5,6)}
def ball_(im,S_,r,x,y):a,m=S_[r];n=(m.shape[0]-1)//2;stamp(im,a,m,x-n,y-n)
def toxin(im,r,x,y,t,i=0):
    ball_(im,TOX,r,x,y)
    if r>2 and int(t*7+i*1.7)%9==0:x,y=int(x),int(y);cv2.line(im,(x-r-2,y),(x+r+2,y),(255,240,255),1);cv2.line(im,(x,y-r-2),(x,y+r+2),(255,240,255),1)
# ------------------------------------------------ food scenes lit by a moving patch of sun
class Lit:
    def __init__(s,n):
        d=pk(n);s.__dict__.update(d);nm=np.array(d['names']+['']);s.cl=nm[d['pid']]=='cloth';XX=d['X'].astype(float);s.x,s.y,s.z=XX[...,0],XX[...,1],XX[...,2];im=d['im'].astype(float);x,z=s.x,s.z
        l=(im@np.array([.3,.59,.11]))/255.;u=np.abs((x+.02)%.50-.25);w=np.abs((z+.05)%.50-.25);pal=np.full(im.shape,1.)*np.array([236,228,212])
        st=(np.abs(x-.02)<.30);run=st&s.cl;pal[run]=(36,118,132)                       # a woven teal runner under the bowl
        q=(np.abs((x-.02)/.10%1-.5)+np.abs(z/.14%1-.5));pal[run&(q<.24)]=(238,204,140);pal[run&(np.abs(q-.40)<.05)]=(24,84,104)
        e=np.abs(np.abs(x-.02)-.285)<.012;pal[e&s.cl]=(222,120,74);gr=(np.sin(x*520)*np.sin(z*520))*.05;pal2=pal*(np.clip(l/.93,0,1.05)**1.25+gr)[...,None];im[s.cl]=pal2[s.cl];s.base=im
        im2=np.where(s.cl[...,None],im*1.02+6,im*1.06+4);s.S=np.clip(im*np.array([.62,.66,.86]),0,255).astype(np.uint8);s.L=np.clip(im2*np.array([1.10,1.03,.86]),0,255).astype(np.uint8);s.C=np.clip(im*np.array([.93,.93,.95]),0,255).astype(np.uint8)
    def draw(s,sx=0.,warm=0.):
        """sx: where the window light lies on the table (metres), three panes"""
        o=s.S.copy();x=s.x-sx+.38*s.z+s.y*.5;k=(np.abs((x+.9)%.60-.30)<.255)&(np.abs(x)<.90)&s.sh&(np.abs((s.z+3.02)%.86-.43)<.40);k|=False;e=(np.abs(x)<.93)&s.sh&~k&(BMW<.25);o[k|e]=s.L[k|e]
        if warm:o=np.clip(o*np.array([1+.10*warm,1.,1-.16*warm]),0,255).astype(np.uint8)
        return o
BUF,BOWL,MAC=Lit('buffet'),Lit('bowl'),pk('macro');SPOON=pk('spoon');HANDC=pk('hand');PROP=pk('props')
_l=MAC['im'].astype(float);_k=~MAC['m'];_l[_k]=(238,226,204)
_f=MAC['m'].argmax(0);_nm=np.array(MAC['names']+[''])[MAC['pid']]
MB=np.clip(_l*np.array([.98,.95,.92]),0,255).astype(np.uint8)
_v=.45+.1*noise(H,W,16,4)-.25*np.clip((Y-20)/90,0,1);MB[_k]=ramp(np.clip(_v,0,.99),hx('0c2c3a 144858 1e6474 34828c 5ea4a4 94c6bc'),.9)[_k]
_fg=np.clip(1-(Y-52)/150,0,1)[...,None]*.45*(~_k)[...,None];MB=np.clip(MB*(1-_fg)+np.array([120,170,176])*_fg,0,255).astype(np.uint8)
# places on the cream where the bacteria sit
_r=np.random.default_rng(21);SITES=[]
_ok=(_nm=='mayo')&(cv2.erode((_nm=='mayo').astype(np.uint8),np.ones((7,7)))>0)&(Y>96)
FIRST=[(150,232),(104,300),(196,322)]
for x,y in FIRST:
    q=np.where(_ok,np.hypot(X-x,Y-y),1e9);j=np.unravel_index(q.argmin(),q.shape);SITES.append((int(j[1]),int(j[0])))
ys,xs=np.nonzero(_ok)
for i in _r.permutation(len(ys)):
    x,y=xs[i],ys[i]
    if 8<x<W-8 and all(np.hypot(x-a,(y-b)*1.15)>50 for a,b in SITES):SITES.append((int(x),int(y)))
    if len(SITES)>=26:break
def packing(n,seed):
    r=np.random.default_rng(seed);P=[np.zeros(3)];par=[0]
    while len(P)<n:
        c=[]
        for _ in range(26):
            j=r.integers(len(P));d=r.standard_normal(3);d/=np.linalg.norm(d);q=P[j]+d*1.72;q[1]=abs(q[1])
            if all(np.linalg.norm(q-p)>1.55 for p in P):c.append((np.hypot(*q*np.array([1,1.25,1.1]))[()] if False else np.linalg.norm(q*np.array([1,1.35,1.1])),j,q))
        if not c:continue
        _,j,q=min(c,key=lambda z:z[0]+r.uniform(0,.5));P.append(q);par.append(j)
    return np.array(P),np.array(par)
PACK=[packing(46,i) for i in range(6)]
def cluster(im,x,y,n,R,seed,t,dead=None):
    """n may be fractional: the last ball is still budding off its parent. dead 0..1 : bursts"""
    P,par=PACK[seed%6];m=int(min(len(P),math.ceil(n)));L=[]
    for i in range(m):
        q=P[i];g=cl((n-i)*1.3) if i else 1.;p=P[par[i]]*(1-g)+q*g;L.append((p[2]-p[1]*.2,p,i))
    r=max(3,int(round(R)));r=min(COC,key=lambda z:abs(z-r));wob=.35*math.sin(t*4+seed)
    if n>2 and (dead is None or dead<.45):kx=(np.hypot((X-x-3)/(R*(1.0+n**.42)),(Y-y-R*.6)/(R*(.55+n**.36*.6)))<1)&(BMW<.55);im[kx]=(im[kx]*.62).astype(np.uint8)
    for _,p,i in sorted(L,key=lambda z:z[0]):
        px,py=x+p[0]*R+wob,y+(p[2]*.62-p[1]*.80)*R
        if dead is not None:
            h=(i*37+seed*11)%50/50.;u=(dead-h*.84)/.16
            if u>=1:continue
            if u>0:
                rr=R*(1+1.6*u);cv2.circle(im,(int(px),int(py)),int(rr),(255,240,180),1)
                for a in range(6):b=a*1.05+i;cv2.circle(im,(int(px+math.cos(b)*rr*1.3),int(py+math.sin(b)*rr*1.1)),1,(220,150,50) if a%2 else (255,226,130),-1)
                continue
        ball_(im,COC,r,px,py)
def cream(t,num,tox,dead=None,heat=0.,R=6.,nsite=26):
    """the inside of the bowl. num(i) = bacteria at site i, tox = how many poison beads"""
    im=MB.copy()
    if heat:im=np.clip(im*np.array([1+.08*heat,1-.20*heat,1-.36*heat]),0,255).astype(np.uint8)
    o=sorted(range(min(nsite,len(SITES))),key=lambda i:SITES[i][1])
    for i in o:
        n=num(i)
        if n>0:x,y=SITES[i];cluster(im,x,y,n,R*(.72+.42*y/H),i,t,dead)
    r=np.random.default_rng(5)
    for i in range(int(tox)):
        s=SITES[r.integers(len(SITES))];a=r.uniform(0,6.28);d=r.uniform(18,46);g=ss(tox-i,0,9);x=s[0]+math.cos(a)*d*g+1.5*math.sin(t*1.8+i);y=s[1]+math.sin(a)*d*.8*g+1.3*math.cos(t*2.1+i*2)
        if y>84:toxin(im,3 if y<230 else 4 if i%3 else 5,x,y,t,i)
    return im
# ------------------------------------------------ the bathroom
_B=pk('bath');_n=np.array(_B[0]['names']+['']);_A=_B[0]['A'].astype(float)
def _tile(e):
    im=e['im'].astype(float);nm=_n[e['pid']];x=(X+.5-150)/206;return im
BRM=[]
import math as _m
def _bath():
    # plane coordinates of the wall and the floor straight from the camera, so the tiles stay put behind him
    yaw,pit=-14,15;sys.path.insert(0,'/home/claude/px/mesh')
    from organ import nview
    R=nview(yaw,pit);c=np.array([.06,-.18,0]);q=np.stack([(X+.5-150)/206,(260-Y-.5)/206,np.zeros((H,W))],-1);O_=q@R+c;D=R[2]
    kw=(-.55-O_[...,2])/D[2];Pw=O_+D*kw[...,None];kf=(-.86-O_[...,1])/D[1];Pf=O_+D*kf[...,None]
    for e in _B:
        im=e['im'].astype(float);nm=_n[e['pid']];l=(im@np.array([.3,.59,.11]))/236.;w=nm=='wall';f=(nm=='floor')|(e['pid']<0)
        hi=w&(Pw[...,1]>.08);lo=w&~hi;x,y=Pw[...,0],Pw[...,1];im[hi]=(np.array([250,226,190])*l[...,None]*(1+.02*noise(H,W,3,4))[...,None])[hi]
        gx=np.abs(x/.15-np.round(x/.15));gy=np.abs(y/.15-np.round(y/.15));ix=np.round(x/.15-.5);iy=np.round(y/.15-.5);v=.90+.10*np.sin(ix*12.9+iy*78.2);T_=np.array([74,164,168])*(l*v)[...,None]
        im[lo]=T_[lo];bv=lo&((x/.15%1>.86)|(y/.15%1<.14));im[bv]=(T_*.84)[bv];bv=lo&((x/.15%1<.12)|(y/.15%1>.88));im[bv]=(T_*1.16+10)[bv];g=lo&((gx<.035)|(gy<.035));im[g]=(np.array([206,226,218])*l[...,None])[g]
        x,z=Pf[...,0],Pf[...,2];ck=(np.floor(x/.21)+np.floor(z/.21))%2;l2=np.where(e['pid']<0,.93,l);F_=np.where(ck[...,None]>0,np.array([232,222,206]),np.array([176,196,196]))*l2[...,None];im[f]=F_[f];g=f&((np.abs(x/.21-np.round(x/.21))<.03)|(np.abs(z/.21-np.round(z/.21))<.03));im[g]=(im[g]*.80)
        gl=nm=='glass';im[gl]=(im*np.array([1.0,1.12,1.14]))[gl];s=gl&(((X+Y)%60)<9);im[s]=im[s]*1.0+36
        im=np.clip(im*np.array([.90,.92,1.0]),0,255).astype(np.uint8);BRM.append(im)
_bath()
BELLY=[e['belly'] for e in _B]
def bath(t,q=9.,warm=0.):
    """q seconds since he dropped to the floor"""
    i=0 if q<.10 else 1 if q<.20 else 2 if q<.30 else 3+int((q-.3)*5.2)%6;im=BRM[i].copy();return im,BELLY[i]
# ------------------------------------------------ restaurant behind his face
def _rest():
    v=.62+.05*noise(H,W,22,3)+.02*noise(H,W,2,5)-.10*np.abs(X-150)/150;im=ramp(np.clip(v,0,.99),hx('6a3020 9a4e2e c4744a e09a6a f0be90 fadcb8 fff0d8'),.9)
    def arch(cx,w,y0,y1):
        k=(np.abs(X-cx)<w)&(Y>y0)&(Y<y1)|(np.hypot(X-cx,Y-y0)<w);fr=(np.abs(X-cx)<w+6)&(Y>y0)&(Y<y1+6)|(np.hypot(X-cx,Y-y0)<w+6);im[fr]=ramp(np.clip(.75-.2*(X-cx)/w,0,.99),hx('3a1a14 74402c b47a54 e4b88c fbe6c8'),.8)[fr]
        s=.70-.35*(Y-y0+w)/(y1-y0+w)+.04*noise(H,W,14,9);im[k]=ramp(np.clip(s,0,.99),hx('8ad0dc a4e0e4 c0ecec dcf6f2 f4fcf6'),.9)[k];sea=k&(Y>y1-86);im[sea]=ramp(np.clip(.45+.18*np.sin(Y*.9+np.sin(X*.12)*2)+.1*noise(H,W,3,7),0,.99),hx('0e6a86 1a8aa0 34aabc 64c8d0 a4e6e4'),.8)[sea]
        for a in range(7):
            an=-2.9+a*.42;P=bez([(cx+w*.5,y0+70),(cx+w*.5+math.cos(an)*30,y0+48+math.sin(an)*30),(cx+w*.5+math.cos(an)*56,y0+76+math.sin(an)*30)],14);d,u=polyd(X,Y,P);g=k&(d<5*(1-u)+1);im[g]=np.where((np.sin(X*1.2+Y*.8)>0)[...,None],np.array([30,110,70]),np.array([70,160,92]))[g]
        im[k&(np.abs(X-cx)<2)]=(250,240,220)
    arch(24,46,96,300);arch(282,46,96,300)
    b=(Y>318)&(Y<352);d=np.abs((X/17)%1-.5)+np.abs(((Y-318)/17)%1-.5);im[b]=np.where((d<.32)[...,None],np.array([250,224,160]),np.where((np.abs(d-.5)<.10)[...,None],np.array([18,84,104]),np.array([44,146,156])))[b];im[(np.abs(Y-318)<2)|(np.abs(Y-352)<2)]=(110,50,34)
    return (cv2.GaussianBlur(im,(0,0),1.2)[::2,::2]).repeat(2,0).repeat(2,1)[:H,:W]
REST=_rest()
# ------------------------------------------------ his face
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'F');s.K={};X_q,Y_q=s.X,s.Y;b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w]+.5;ax=np.abs(X_q);n_=noise(s.h,s.w,.7,8);top=np.interp(ax,[0,10,22,29,38,48,58,66,74],[750,748,742,730,722,732,750,772,796]);low=688+17*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/28.)**2+((Y_q-729)/9.)**2<1;q=np.clip(np.minimum((top-Y_q)/7.,(Y_q-low)/4.),0,1);k=s.m&~mo&(q>.03)&(q*.62+.20*n_>b);s.im[k]=(s.im[k]*.50+np.array([14,8,12])).astype(np.uint8);col=655+1150*(ax/1000)**1.35-30*np.exp(-(X_q/30)**2);z=s.m&(Y_q<col-14)&(((Y_q+.0022*X_q**2)%26)<10);l=(s.im@np.array([.3,.59,.11]))/255.;s.im[z]=(np.array([44,66,128])*(.35+.85*l[...,None])).clip(0,255).astype(np.uint8)[z]
    def draw(s,o=0.,chew=0.,pale=0.,**k):
        """o: how wide the mouth is open 0..1 (jaw really drops); pale 0..1"""
        o=round(o*8)/8;chew=round(chew*4)/4;pale=round(pale*8)/8;key=(o,chew,pale,tuple(sorted((a,str(np.round(b,2))) for a,b in k.items())))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();Xq,Yq=s.X,s.Y;b=np.tile(B8,(s.h//8+1,s.w//8+1))[:s.h,:s.w];p=s.s/1000
        dr=17*o+4*chew
        if dr>0:
            w=1/(1+np.exp((Yq-726+dr*.5)/2.2))*np.clip((Yq-655)/32,0,1)*np.clip(1.30-np.abs(Xq)/80,0,1);dy=dr*w*p;q=cv2.remap(im,s.xx.astype(np.float32),(s.yy-dy).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);q[~s.m]=im[~s.m];im=q
        if pale>0:
            sk=s.m&(im[...,0]>im[...,2].astype(int)+18)&(Yq>655+1150*(np.abs(Xq)/1000)**1.35-30*np.exp(-(Xq/30)**2)+1);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([1.06,1.01,.84]);im[sk]=np.clip(im*(1-.44*pale)+g*.44*pale,0,255).astype(np.uint8)[sk]
        if o>0:
            LIP,SK=s.p['LIP'],s.p['SK'];TE=hx('7a7478 b8b0a8 e0d8c8 f6f0e2 ffffff');TN=hx('4a1020 7a2236 a83e50 cc6470 e6908e f8c0b4');x=Xq/(25.5-1.5*o);a=np.clip(1-np.abs(x)**2.3,0,1);tp=730+1.*o*a;bt=727.5-23*o*a**.62;ul=6.0*a**.75*(1-.2*np.exp(-(x/.13)**2));ll=7.2*a**.7;S=np.abs(x)<1
            K=S&(Yq<tp+ul)&(Yq>=tp);im[K]=FA.q_(.36+.05*(Yq-tp)-.12*x,LIP,b)[K];K=S&(Yq<=bt)&(Yq>bt-ll);im[K]=FA.q_(.64-.075*np.abs(Yq-bt+ll*.45)-.14*x+.05*np.sin(Xq*1.9),LIP,b)[K]
            O=S&(Yq<tp)&(Yq>bt);im[O]=FA.q_(.25+.02*(Yq-bt),hx('14020a 24060f 380c18 4e1420'),b)[O];K=O&(Yq>tp-5.4*min(1,o*1.6))&(np.abs(x)<.86);im[K]=FA.q_(.95-.35*np.abs(x)-.06*(tp-Yq),TE,b)[K];im[K&(np.abs((Xq+3.8)%7.6-3.8)<.36)]=(150,134,128)
            K=O&(((Xq)/(17.))**2+((Yq-bt-1)/(11*o+.1))**2<1);im[K]=FA.q_(.66-.02*np.abs(Xq)-.03*(Yq-bt),TN,b)[K];K=K&(np.abs(Xq)<.5);im[K]=(150,50,66)
        if len(s.K)>90:s.K.clear()
        s.K[key]=im;return im
HEAD=Man('head')
def face(t,dx=0,dy=0,sweat=0.,bg=None,shade=None,**k):
    """420 x 520 head pasted on the 300 x 520 canvas, his mouth lands on (150+dx, 357+dy)"""
    im=(REST if bg is None else bg).copy();a=HEAD.draw(**k);m=HEAD.m;br=int(round(1.3*math.sin(t*2.2)));x0,y0=-60+int(dx),int(dy)+br
    o=np.pad(dil(np.pad(m,2)),0);stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([16,8,14],np.uint8),o,x0-2,y0-2);stamp(im,a,m,x0,y0)
    if sweat>0:
        r=np.random.default_rng(6)
        for j in range(int(14*sweat)):
            x,y=int(r.uniform(80,216)+dx),int(r.uniform(172,216)+(t*r.uniform(3,10)+j*3)%18+dy);cv2.ellipse(im,(x,y),(2,3),0,0,360,(60,60,80),-1);im[y-2:y+2,x-1:x+1]=(214,236,244);im[y-1,x-1]=(255,255,255)
    if shade is not None:im=np.clip(im*np.array(shade),0,255).astype(np.uint8)
    return im
def spoon(im,kind,x,y,sc=1.,rot=0.,flip=False):
    """the bowl of the spoon lands on x,y"""
    d=SPOON[kind];a,m=d['im'],d['m'];h,w=m.shape;ox,oy=(d['c'][0]-w/2)*sc,(d['c'][1]-h/2)*sc
    if flip:a,m=a[:,::-1],m[:,::-1];ox=-ox
    an=math.radians(rot);ox,oy=ox*math.cos(an)+oy*math.sin(an),-ox*math.sin(an)+oy*math.cos(an);put(im,a*0+np.array([14,8,14],np.uint8),dil(m),x-ox,y-oy,sc,rot);put(im,a,m,x-ox,y-oy,sc,rot)
# ------------------------------------------------ gut lining
VI=pk('villi');_g=VI['im'].copy();TIPS=[(x+0,h) for x,h,P in VI['V']];LUM=VI['lum']
def rod(im,x,y,an,L=13,R=5.5,pinch=0.,al=1.):
    """an ordinary gut germ: a green rod with little hairs"""
    c,s=math.cos(an),math.sin(an)
    x0,x1,y0,y1=max(0,int(x-L-R-9)),min(W,int(x+L+R+9)),max(0,int(y-L-R-9)),min(H,int(y+L+R+9))
    if x1<=x0 or y1<=y0:return
    xx,yy=X[y0:y1,x0:x1]-x,Y[y0:y1,x0:x1]-y;u=xx*c+yy*s;v=-xx*s+yy*c;d=np.hypot(np.maximum(np.abs(u)-L*.6,0),v);Rv=R*(1-.75*pinch*np.exp(-(u/3.)**2));q=im[y0:y1,x0:x1];b=BMW[y0:y1,x0:x1]
    h=(d<Rv+4.5)&(d>Rv)&(np.sin(np.arctan2(v,u)*13)>.80);q[h]=(120,190,110);q[(d<Rv+1.3)]=(8,26,18);k=d<Rv;q[k]=ramp(np.clip(.62-.30*(yy*.8+xx*.3)/R-.10*(d/Rv),0,.99)[k][None],hx('0c3a26 1a6a40 34985a 66c47c a8e8a0 e4ffd8'),.6)[0] if False else hx('0c3a26 1a6a40 34985a 66c47c a8e8a0 e4ffd8')[np.clip(((.62-.30*(yy*.8+xx*.3)/R-.10*(d/Rv))*6+(b-.5)*.9).astype(int),0,5)][k]
    n=(np.abs(u)<L*.35)&(np.abs(v+.5)<1.2);q[n&k]=(20,80,60)
def gut(t,hot=0.,dark=0.):
    im=_g.copy()
    if hot>0:
        k=(~LUM)&(VI['d']<14*hot)&(BMW<.55*hot);im[k]=np.clip(im[k]*.45+np.array([255,96,70])*.6,0,255).astype(np.uint8)
    if dark:im=np.clip(im*np.array([1-.45*dark,1-.40*dark,1-.12*dark]),0,255).astype(np.uint8)
    r=np.random.default_rng(3)                       # specks drifting in the lumen
    for i in range(26):
        x=int((r.uniform(0,W)+t*r.uniform(4,12))%W);y=int(r.uniform(10,330)+5*math.sin(t+i))
        if LUM[min(H-2,y),x]:im[y:y+2,x:min(W,x+2)]=(190,130,150)
    return im
def nervepulse(im,t,sp=1.):
    N_=VI['nerve'];
    for j,q in enumerate(VI['tw']):
        for k_ in range(2):
            u=((t*1.6*sp+k_*.5+j*.21)%1);p=q[::-1][int(u*(len(q)-1))];cv2.circle(im,(int(p[0]),int(p[1])),4,(110,60,8),-1);cv2.circle(im,(int(p[0]),int(p[1])),3,(255,250,190),-1)
    for j in range(5):
        u=(t*.9*sp+j/5)%1;p=N_[int(u*(len(N_)-1))];cv2.circle(im,(int(p[0]),int(p[1])),6,(120,60,8),-1);cv2.circle(im,(int(p[0]),int(p[1])),4,(255,250,190),-1)
# ------------------------------------------------ side view
SD=pk('side')
def _sb():
    h,w=900,420;yy,xx=np.mgrid[0:h,0:w].astype(float);v=.34+.12*np.exp(-(((xx-230)/170)**2+((yy-420)/330)**2))+.04*noise(h,w,24,5)
    return v
def _ramp(v,pal):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+b*.9),0,len(pal)-1).astype(int)].astype(np.uint8)
def _side():
    im=_ramp(_sb()*1.1,hx('0a1026 101a3a 182650 223468 2e4480 3e5898'));g=SD['skin'];m=g['m'];l=(g['im']@np.array([.3,.59,.11]))/255.;im[m]=_ramp(l*.80+.04,hx('123048 1a4260 24587a 327294 4a90ae 70b0c4 a0d2da'))[m];e=dil(m)&~m;im[e]=(150,236,246)
    for n,f in(('cord',.75),('jej',.62),('gut',1.)):q=SD[n];im[dil(q['m'])]=(18,8,20);im[q['m']]=np.clip(q['im'][q['m']]*f+(0 if f==1 else np.array([6,14,30])),0,255).astype(np.uint8)
    q=SD['brain'];im[dil(q['m'])]=(18,8,20);im[q['m']]=q['im'][q['m']];return im
SIDE=_side();VG=SD['vagus'];SWL=SD['swallow'];STEM=VG[-1]
def side(t,p0,p1,hot=0.):
    """pulses run along the vagus from the stomach to the brainstem; the lit stretch is p0..p1"""
    im=SIDE.copy();q=np.round(VG).astype(np.int32)
    s=SD['stem'];k=s['m'];b=np.tile(B8+.5,(113,53))[:900,:420]
    if hot>0:im[dil(k)&(b<hot)]=(70,30,0);im[k&(b<hot)]=np.clip(s['im']*np.array([1.05,.95,.6]),0,255).astype(np.uint8)[k&(b<hot)]
    cv2.polylines(im,[q],False,(30,14,10),7);cv2.polylines(im,[q],False,(150,104,36),4);cv2.polylines(im,[q],False,(222,176,76),2)
    n=len(q);a,c=int(cl(p0)*n),int(cl(p1)*n)
    if c>a+1:cv2.polylines(im,[q[a:c]],False,(255,246,170),4)
    for j in range(7):
        u=(t*1.3+j/7)%1
        if p0<=u<=p1:p=q[int(u*(n-1))];cv2.circle(im,tuple(int(z) for z in p),6,(120,54,8),-1);cv2.circle(im,tuple(int(z) for z in p),4,(255,252,200),-1)
    if hot>0:
        for j in range(2):r=((t*1.5+j*.5)%1)*34;cv2.circle(im,(int(STEM[0]),int(STEM[1])),int(6+r),(255,220,110),2)
    return im
# ------------------------------------------------ clock, bars, props
def clock(v,x,y,r,h,glow=None,wedge=None):
    """h in hours"""
    x,y,r=int(x),int(y),int(r);cv2.circle(v,(x+3,y+4),r+4,(8,6,12),-1);cv2.circle(v,(x,y),r+4,(20,12,18),-1);cv2.circle(v,(x,y),r+3,(222,120,74) if glow is None else glow,-1);cv2.circle(v,(x,y),r,(20,12,18),-1);cv2.circle(v,(x,y),r-1,(250,242,222),-1)
    if wedge:
        a,b=wedge;P=[(x,y)]+[(x+(r-2)*math.sin(q*math.pi/6),y-(r-2)*math.cos(q*math.pi/6)) for q in np.linspace(a,b,30)];cv2.fillPoly(v,[np.array(P).astype(np.int32)],(244,150,120))
    for i in range(12):
        a=i*math.pi/6;r0=r*(.70 if i%3==0 else .80);cv2.line(v,(int(round(x+r0*math.sin(a))),int(round(y-r0*math.cos(a)))),(int(round(x+(r-3)*math.sin(a))),int(round(y-(r-3)*math.cos(a)))),(40,26,34),2 if i%3==0 and r>18 else 1)
    if r>44:
        for i in range(1,13):a=i*math.pi/6;txt(v,(x+r*.62*math.sin(a),y-r*.62*math.cos(a)+1),str(i),VT(32),(40,26,34),'mm') if r>60 or i%3==0 else None
    for a,l,w,c in((h%12*math.pi/6,.50,max(2,r//9),(30,20,30)),(h%1*2*math.pi,.76,max(1,r//14),(206,44,52))):cv2.line(v,(x,y),(int(round(x+r*l*math.sin(a))),int(round(y-r*l*math.cos(a)))),c,w)
    cv2.circle(v,(x,y),max(1,r//12),(30,20,30),-1)
def bars(v,g,p,t,y=24,x=10):
    w,h=192,56;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=(222,120,74)
    for j,(n,q,c,c2) in enumerate((('GERMS',g,(240,176,44),(255,232,150)),('POISON',p,(176,80,240),(232,190,255)))):
        yy=y+17+j*24;txt(v,(x+8,yy),n,VT(32),c2,'lm');k=int(round(cl(q)*12))
        for i in range(12):
            a=x+90+i*8;on=i<k;v[yy-7:yy+7,a:a+6]=c if on else (36,48,58)
            if on:v[yy-7:yy-5,a:a+6]=c2
def flames(im,t,x0,x1,y,h=34):
    for i,x in enumerate(np.linspace(x0,x1,11)):
        hh=h*(.72+.28*math.sin(t*13+i*2.3))*(.8+.2*math.sin(i*1.9));w=(x1-x0)/17.
        for s,c in((1.,(24,60,170)),(.74,(60,130,240)),(.46,(160,220,255))):
            P=bez([(x-w*s,y),(x-w*s*1.1,y-hh*s*.55),(x+2*math.sin(t*17+i),y-hh*s)],8);P=np.vstack([P,bez([(x+2*math.sin(t*17+i),y-hh*s),(x+w*s*1.1,y-hh*s*.55),(x+w*s,y)],8)]);cv2.fillPoly(im,[np.array(P).astype(np.int32)],c)
def steam(im,t,x,y,w=80,n=5,h=110):
    for i in range(n):
        for j in range(20):
            u=((t*.6+j/20+i*.17)%1);px=x+(i-(n-1)/2)*w/n+10*math.sin(u*7+i*2+t);py=y-u*h;r=2+6*u;k=np.hypot(X-px,(Y-py)*.7)<r;dith(im,k,(255,250,244),.20*(1-u),.6)
def _stove():
    n=noise(H,W,18,3);im=ramp(np.clip(.42+.06*n-.10*np.abs(X-150)/150,0,.99),hx('101c2a 182c40 243e56 34546e 4a6e88 6a90a6'),.9)
    gx,gy=(X%46),(Y%30);k=(Y<300);off=(np.floor(Y/30)%2)*23;gx=(X+off)%46;l=k&((gx<2)|(gy<2));im[k]=ramp(np.clip(.60+.05*n+.10*(gy<5)-.10*(gy>26)+.08*np.sin(np.floor((X+off)/46)*7+np.floor(Y/30)*3),0,.99),hx('5a2a1c 8a4630 b4684a d48c68 eab492 f8d8bc'),.9)[k];im[l]=(110,58,42)
    k=Y>=300;im[k]=ramp(np.clip(.60+.04*noise(H,W,2,4)-.0016*(Y-300),0,.99),hx('10141e 1c2430 2a3646 3e4e60 5a6c7e 8498a6'),.9)[k];im[(Y>=300)&(Y<304)]=(150,168,180);return im
STOVE=_stove()
def capsule(im,x,y,an,op=0.,L=30,R=13):
    c,s=math.cos(an),math.sin(an)
    for sd,pal in((-1,'5a0c1c 9c1c30 d83c4c f47a7a ffc4bc'),(1,'6a7488 a4b0c0 d4dce4 f4f8fa ffffff')):
        ox,oy=x+sd*c*op*16,y+sd*s*op*16;u=(X-ox)*c+(Y-oy)*s;v=-(X-ox)*s+(Y-oy)*c;d=np.hypot(np.maximum(np.abs(u)-L*.55,0),v);k=(d<R)&(u*sd>-1 if op<.05 else u*sd>1);o=(d<R+1.6)&(u*sd>-1);im[o]=(16,8,18);im[k]=ramp(np.clip(.72-.42*((Y-oy)*.75+(X-ox)*.35)/R*.8-.12*d/R,0,.99),hx(pal),.7)[k]
def tumbler(im,x,y,lv,t,sc=1.):
    """glass of water with a straw; lv 0..1 water level; the straw tip is returned"""
    h,wt,wb=150*sc,46*sc,36*sc;y0=y;u=np.clip((Y-y0)/h,0,1);w=wt+(wb-wt)*u;k=(np.abs(X-x)<w)&(Y>=y0)&(Y<=y0+h);yw=y0+h*(1-lv)*.86+10;tip=(x-10*sc,y0-74*sc)
    im[k]=np.clip(im[k]*.60+np.array([120,160,176])*.34,0,255).astype(np.uint8);wa=k&(Y>yw+1.2*np.sin(X*.2+t*5))&(np.abs(X-x)<w-4)&(Y<y0+h-7)
    im[wa]=ramp(np.clip(.60-.20*(X-x)/wt+.07*np.sin(Y*.18+X*.07+t*2)-.10*(Y-yw)/h,0,.99),hx('0e4e7a 1c78a4 3aa0c4 72c6de b4e8f0'),.8)[wa]
    e=(np.abs(((X-x)/(wt-4)))<1)&(np.abs(Y-yw-3*np.sqrt(np.clip(1-((X-x)/(wt-4))**2,0,1)))<1.2);im[e]=(230,252,255)
    P=np.array([tip,(tip[0]+4*sc,tip[1]+34*sc),(x+18*sc,y0+h-14)]);d,q=polyd(X,Y,P);s=(d<5)&((Y<y0+h-8));im[s]=(20,10,18);s=(d<3.6)&(Y<y0+h-9);st=np.where((np.sin((Y+X*.4)*.45)>0)[...,None],np.array([236,84,72]),np.array([255,246,234]));im[s&(Y<yw)]=st[s&(Y<yw)];z=s&(Y>=yw);im[z]=(st*.55+np.array([40,100,130])*.5).astype(np.uint8)[z]
    ed=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[dil(k)&~k]=(16,14,26);im[ed]=(224,244,250);im[k&(np.abs(X-x+w*.72)<2.5)&(Y>y0+12)&(Y<y0+h-22)]=(250,255,255);im[k&(Y>y0+h-7)]=(170,206,220);return tip
