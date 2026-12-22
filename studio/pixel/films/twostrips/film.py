"""Same racing strip, two men: one blows into a syringe, one gets a shock. The answer is in the bed."""
import sys;sys.path.insert(0,'/home/claude/px/vid/twostrips')
from sec import *
from sec import _f1,_f2,_f3
C,DUR=cues('twostrips',dict(gets=('one man',0,-.06),shk=('shock',0,.02),other=('the other',0,-.06),blow0=('blow into',0,-.05),why=('why',0,-.06),same=('its the same',0,-.08),short=('a short',0,-.07),mid=('middle of',0,-.02),beat=('and the beat',0,-.05),fill=('now a',0,-.08),speed=('at this',0,-.08),hardly=('theres hardly',0,-.05),so=('so every',0,-.08),
    first=('the first',0,-.08),warm=('hes warm',0,-.05),bird=('it feels',0,-.06),time=('he has',0,-.05),blow=('so he',0,-.08),flat=('then lies',0,-.08),legs=('with his',0,-.05),nerve=('that wakes',0,-.08),slows=('that slows',0,-.05),brk=('and it can',0,-.08),snap=('break the',0,.04),ifnot=('if it',0,-.06),
    second=('the second',0,-.08),grey=('hes grey',0,-.06),conf=('hes confused',0,-.05),press=('his pressure',0,-.06),drugs=('and some',0,-.08),drop=('drop it',0,-.03),pulse=('he still',0,-.08),sed=('so sedate',0,-.08),give=('and give',0,-.08),timed=('time to',0,-.07),num=('same number',0,-.08),line=('same line',0,-.05),answer=('the answer',0,-.06),bed=('it was in',0,-.08)),tail=1.15)
c=C;D_=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
MEN=D_('men');PT=MEN['PT'];SEC=allv();NODE=nodebg();GH=D_('ghost')
GRNC=(70,240,170);REDC=(255,74,88);AMB=(255,186,70);ORG=(255,166,60);CYN=(110,200,255)
# ------------------------------------------------------------------ rhythm
RR=60/190.;SHK=round((c['shk']+.02)/RR)*RR;SHK2=round((39.40)/RR)*RR
g_=lambda q,m,s,a:a*np.exp(-((q-m)/s)**2)
def wsvt(q):return g_(q,-.024,.009,-.09)+g_(q,0,.0125,1.)+g_(q,.026,.010,-.24)+g_(q,.150,.040,.20)
def wsin(q):return g_(q,-.16,.026,.13)+g_(q,-.026,.010,-.08)+g_(q,0,.0135,.95)+g_(q,.028,.011,-.20)+g_(q,.28,.052,.24)
svt=lambda t:('v',math.floor(t/RR)*RR)
def B_svt(a,b):return [(i*RR,wsvt) for i in range(int(a/RR)-2,int(b/RR)+2)]
def B_sin(hr,off=0.):r=60/hr;return lambda a,b:[(off+i*r,wsin) for i in range(int((a-off)/r)-2,int((b-off)/r)+2)]
def B_conv(tb,pause,hr=80):
    r=60/hr;return lambda a,b:[(q,f) for q,f in B_svt(a,b) if q<=tb+.001]+[(tb+pause+i*r,wsin) for i in range(0,12) if a-1<tb+pause+i*r<b+1]
def wave(B,ts):
    y=np.zeros_like(ts)
    for q,f in B(ts[0],ts[-1]):y+=f(ts-q)
    return y
def trace_(v,x,y,w,h,B,t,span,col,lw=1,base=.72,amp=.60,fut=False):
    """true trace: each pixel column spans its own time, so no tall beat is ever lost"""
    n=4;ts=t-span+np.arange(w*n+1)/(w*n)*span;q=wave(B,ts);q=np.where(ts>t-.004,q[-2] if 0 else q,q);yy=y+h*base-h*amp*q;yy=np.clip(yy,y+1,y+h-2);dk=tuple(int(k*.40) for k in col)
    P=[np.stack([x+np.arange(w*n+1)/n,yy],1).round().astype(np.int32)];cv2.polylines(v,P,False,dk,lw+2);cv2.polylines(v,P,False,col,lw);return yy
def panel(v,x,y,w,h,col,grid=8):
    """dark glass box; may slide in from above"""
    y1=max(0,y);b=y+h
    if b<=0:return False
    v[max(0,y+3):b+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):b+1,max(0,x-1):x+w+1]=(18,16,24);v[y1:b,x:x+w]=(6,18,22)
    if grid:
        for g in range(y,b,grid):
            if g>=0:v[g,x:x+w]=(10,38,42)
        for g in range(x,x+w,grid):v[y1:b,g]=(10,38,42)
    if y>=0:v[y:y+2,x:x+w]=col
    return True
def num(v,x,y,s,col,an='rm'):txt(v,(x+1,y+1),s,VT(48),(4,8,12),an);txt(v,(x,y),s,VT(48),col,an)
def sbox(v,t,x,y,w=125,B=B_svt,rate='190',col=GRNC,h=84,span=1.35):
    if y<=-h:return
    if not panel(v,x,y,w,h,col):return
    if y<0:return
    trace_(v,x+2,y+3,w-4,46,B,t,span,col);v[y+50,x:x+w]=(24,60,64)
    txt(v,(x+6,y+56),'HEART',SK,(150,200,200));txt(v,(x+6,y+67),'RATE',SK,(150,200,200));q=(t%RR)<.09
    if rate=='190' and q:cv2.circle(v,(x+42,y+67),4,(255,90,100),-1)
    else:cv2.circle(v,(x+42,y+67),2,(150,50,60),-1)
    if rate:num(v,x+w-6,y+66,rate,col)
def hud(v,t,B=B_svt,rate='190',bp=None,shown=True,y=26,col=GRNC,arrow=0):
    """one line: strip on the left, blood pressure on the right"""
    w=121 if bp is not None else 248;panel(v,11,y,w,44,col);trace_(v,13,y+3,w-(44 if rate else 6)-4,38,B,t,(w-48)/92.,col)
    if rate:txt(v,(11+w-5,y+24),rate,VT(32),col,'rm')
    if bp is not None:
        cc=GRNC if bp>=95 else AMB if bp>=80 else REDC;x=138;panel(v,x,y,121,44,cc,0);v[y+2:y+44,x:x+121]=(12,26,32);txt(v,(x+7,y+6),'BLOOD PRESSURE',SK,(150,200,200));n=int(round(cl((bp-46)/64)*(8 if shown else 13)))
        for i in range(8 if shown else 13):
            a=x+7+i*8;v[y+20:y+37,a:a+6]=cc if i<n else (34,52,60)
            if i<n:v[y+20:y+22,a:a+6]=np.minimum(255,np.array(cc)+50)
        if shown:txt(v,(x+116,y+28),str(int(round(bp))),VT(32),(255,226,226) if bp<80 and int(t*8)%2 else cc,'rm')
        if arrow:
            for k in range(3):
                yy=y+50+k*11+int((t*30)%11);cv2.fillPoly(v,[np.array([(x+50,yy),(x+72,yy),(x+61,yy+9)],np.int32)],(18,8,12) if 0 else REDC)
def scr(im,f,t,B=B_svt,col=GRNC,span=1.6):
    """the monitor on the wall, in its own perspective"""
    a,b,d=[f['scr'][i].astype(float) for i in(0,1,2)];q=lambda u,w:a+(b-a)*u+(d-a)*w;cv2.fillPoly(im,[np.array([q(0,0),q(1,0),q(1,1),q(0,1)]).round().astype(np.int32)],(6,20,24))
    for i in range(1,8):cv2.line(im,tuple(q(i/8,0).astype(int)),tuple(q(i/8,1).astype(int)),(10,42,46),1)
    for i in range(1,4):cv2.line(im,tuple(q(0,i/4).astype(int)),tuple(q(1,i/4).astype(int)),(10,42,46),1)
    ts=np.linspace(t-span,t,360);y=.70-.52*wave(B,ts);P=[np.stack([q(u,w) for u,w in zip(np.linspace(.02,.98,360),y)]).round().astype(np.int32)];cv2.polylines(im,P,False,tuple(int(k*.4) for k in col),3);cv2.polylines(im,P,False,col,1)
def fr(n,t,fps=7,B=B_svt,wall=True):
    L=MEN[n];f=L[int(t*fps)%len(L)];im=f['im'].copy()
    if wall and n in('sit','blow','slump','sed','jolt'):scr(im,f,t,B)
    return im
def leads(im,close=False,hot=0.):
    """the pad cables come out at the collar"""
    x,y=PT['neckC' if close else 'neckF'];k=1.9 if close else 1.
    for j,(dx,cc) in enumerate(((0,(206,54,58)),(5*k,(38,40,54)))):
        P=bez([(x+dx,y+2*k),(x-16*k+dx,y+36*k),(x-52*k+dx,y+44*k),(x-100*k,y+(118+10*j)*k)],26).round().astype(np.int32);w=5 if close else 3;cv2.polylines(im,[P],False,(14,10,18),w+2);cv2.polylines(im,[P],False,cc if hot<.5 else (255,244,190),w);cv2.polylines(im,[P-1],False,tuple(min(255,q+70) for q in cc),1)
def zig(im,a,b,t,n=9,s=11,w=1.):
    r=np.random.default_rng(int(t*30))
    for j in range(3):
        u=np.linspace(0,1,n)[:,None];p=np.array(a)*(1-u)+np.array(b)*u;p[1:-1]+=r.normal(0,s,(n-2,2));p=[p.astype(np.int32)];cv2.polylines(im,p,False,(60,120,255),int((6 if j==0 else 3)*w));cv2.polylines(im,p,False,(235,250,255),int((3 if j==0 else 1)))
def col(v,im,x0,x1,cx,cy,z):
    """one half of the split screen"""
    w=x1-x0;s,p=view(im,cx,cy,z);a=(VW-w)//2;v[:,x0:x1]=s[:,a:a+w];return lambda x,y:(p(x,y)[0]-a+x0,p(x,y)[1])
def split(v,D):v[:,max(0,D-3):D+3]=(14,12,20);v[:,D-1:D+1]=(246,241,226)
# ------------------------------------------------------------------ the heart that fills
def _pur(a):
    o=a.copy();o[...,:3]=np.clip(a[...,:3].astype(float)@np.array([[.55,.16,.50],[.06,.30,.28],[.06,.06,.34]])+np.array([6,0,26]),0,255).astype(np.uint8);return o
def _sm(a,k):h=int(round(a.shape[0]*k));return cv2.resize(a,(h,h),interpolation=0)
RED_=[_sm(a,.72) for a in RB[0]];RP=[_pur(a) for a in RED_]
_r=np.random.default_rng(12)
def seeds(m,n):ys,xs=np.nonzero(m);i=_r.permutation(len(ys));o=[]
def pick(m,n,gap):
    ys,xs=np.nonzero(cv2.erode(m.astype(np.uint8),np.ones((7,7)))>0);o=[]
    for i in _r.permutation(len(ys)):
        if all((xs[i]-a)**2+(ys[i]-b)**2>gap*gap for a,b in o):o.append((xs[i],ys[i]))
        if len(o)>=n:break
    return o
_C8=SEC[8,'fill'][1];SD=dict(L=pick(_C8['L'],34,13),R=pick(_C8['R'],30,14),LA=pick(SEC[0,'fill'][1]['LA'],14,14),RA=pick(SEC[0,'fill'][1]['RA'],16,14));AOC=cr(AOL,40,False)
def vol(tau,rr,ed,es,ts):
    q=tau-.04
    if q<0:return ed,'squeeze'
    if q<ts:return lp(ed,es,ss(q,0,ts)),'squeeze'
    k=.16;return es+(ed-es)*(1-math.exp(-(q-ts)/k))/(1-math.exp(-(rr-.04-ts)/k)),'fill'
def heartcut(t,mode,t0=0.):
    """mode slow (75) or fast (190); returns image, volume, share sent out per beat"""
    rr,ed,es,ts=(.80,1.,.10,.26) if mode=='slow' else (RR,.46,.14,.13);tau=(t-t0)%rr;n=math.floor((t-t0)/rr);V,ph=vol(tau,rr,ed,es,ts);i=int(round(V*(NV-1)));im,Cv=SEC[i,ph];im=im.copy();st=ed-es
    out=n*st+(st if ph=='fill' else cl((ed-V)/st)*st)
    for k,S_,sp in(('L',SD['L'],RED_),('R',SD['R'],RP),('LA',SD['LA'],RED_),('RA',SD['RA'],RP)):
        m=Cv[k];cx,cy=(208,400) if k=='L' else (170,396) if k=='R' else (218,216) if k=='LA' else (82,222);f=(.40+.60*V) if k in 'LR' else 1.
        for j,(x,y) in enumerate(S_):
            a=cx+(x-cx)*f+2*math.sin(t*3+j*1.7);b=cy+(y-cy)*(.70+.30*V if k in 'LR' else 1)+2*math.cos(t*2.6+j)
            if 0<=int(b)<H and 0<=int(a)<W and m[int(b),int(a)]:M.spr(im,sp[int(j+t*2)%8],a,b)
    if ph=='fill':                                       # rushing in through the open doors
        q=(tau-.04-ts)/(rr-.04-ts)
        for (x0,y0,x1,y1),sp in(((218,222,210,330),RED_),((86,226,104,330),RP)):
            for j in range(6):
                u=(q*1.3+j/6)%1;M.spr(im,sp[j%8],lp(x0,x1,u)+5*math.sin(j*2.4),lp(y0,y1,u))
    N_=int(26*st+2)
    for j in range(N_):
        u=(j/N_*.98+out*.55)%1;p=AOC[int(u*(len(AOC)-1))];M.spr(im,RED_[j%8],p[0]+6*math.sin(j*2.1),p[1]+3*math.cos(j*1.7))
    return im,V,st,ph
def gauge(v,t,val,y=26,x=138,w=121,name='SENT OUT PER BEAT'):
    cc=GRNC if val>.7 else AMB if val>.5 else REDC;panel(v,x,y,w,44,cc,0);v[y+2:y+44,x:x+w]=(12,26,32);txt(v,(x+7,y+6),name,SK,(150,200,200));n=int(round(13*val))
    for i in range(13):a=x+7+i*8;v[y+20:y+37,a:a+6]=cc if i<n else (34,52,60);v[y+20:y+22,a:a+6]=np.minimum(255,np.array(cc)+50) if i<n else (34,52,60)
def nodescene(t,live=1.,quiet=0.,dots=0.,once=None):
    """spark on the ring, a beat thrown down and up on every lap"""
    im=NODE.copy();u=(t/RR)%1
    if live>0:
        k=.5+.5*math.cos(2*math.pi*u);cv2.polylines(im,[RING.astype(np.int32)],True,(196,104,36),5);comet(im,RING,u,.62,r=6)
        d=((u+.0)%1);comet(im,DNW,d*1.25,.35,r=4,closed=False);q=d*1.1-.12
        for P in(LBB,RBB):comet(im,P,((d+.45)%1)*1.2-.1,.35,r=4,closed=False)
        for P in(UPW,UPW2):comet(im,P,((d+.5)%1)*1.15,.30,r=4,closed=False)
    if quiet>0:
        g=np.exp(-((X_-NC[0])**2/(95.**2)+(Y_-NC[1])**2/(80.**2)));m=(RIM_<g*quiet*1.25);im[m]=np.clip(im[m]*np.array([.42,.52,.62])+np.array([8,30,60]),0,255).astype(np.uint8)
    if dots>0:                                           # nerve endings and what they release
        for a,(P,e) in enumerate(((cr([(310,120),(270,150),(236,166),(214,186)],20,False),(214,186)),(cr([(-10,170),(30,186),(66,190),(88,204)],20,False),(88,204)))):
            P=P.astype(np.int32);cv2.polylines(im,[P],False,(40,26,6),11);cv2.polylines(im,[P],False,(214,170,50),7);cv2.polylines(im,[P-1],False,(255,236,150),2);kit._b(im,e[0],e[1],9,hx('5a3a08 a87412 e0ac30 fcd868 fff4bc'),(30,16,4));comet(im,P,(t*2.4+a*.3)%1.1,.3,((60,60,10),(255,220,60),(255,250,170),(255,255,255)),4,False)
            for j in range(9):
                q=(t*1.9+j/9)%1;tx,ty=ring((.12 if a==0 else .86)+.03*math.sin(j*2));
                if q<dots*1.3:cv2.circle(im,(int(lp(e[0],tx,q)+5*math.sin(j*2.2)),int(lp(e[1],ty,q)+5*math.cos(j*3.1))),2,(150,240,255),-1)
    return im
RIM_=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
# ------------------------------------------------------------------ the glass man
GPX=lambda x,y:(150+x*520/.86,260-(y-.545)*520/.86)
def glassbase():
    m=GH['skin']['m'];z=GH['skin']['z'];zf=G_(np.where(m,z,z[m].min()),1.2);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*605.**2);bg=ramp(np.clip(.32+.10*noise(H,W,28,4),0,.99),hx('060910 0a0f1a 101826 182234'),.9).astype(np.uint8)
    v=np.clip((1-nz)**1.5*.85+.10+.04*_f1*.5,0,.99);k=ramp(v,hx('0a1424 10203a 173152 21486e 3370a0 5aa6cc a4def0'),.9);im=bg.copy();im[m]=k[m]
    for n,a in(('lung',.34),('brain',.72)):q=GH[n]['m'];im[q]=(GH[n]['im'][q]*a+im[q]*(1-a)).astype(np.uint8)
    e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(120,200,226);return im
GB=glassbase()
VG=[cr([GPX(s*.010,.800),GPX(s*.026,.772),GPX(s*.036,.725),GPX(s*.033,.665),GPX(s*.030,.612),GPX(s*.026+.004,.560),GPX(s*.014+.004,.520),GPX(.004,.497)],30,False) for s in(-1,1)]
def ghost(t,hr=190,on=0.,run=0.,pads_=0.,zapq=-1.,still=False):
    im=GB.copy();ph=0 if still else int((t*hr/60%1)*8);a,m=GH['heart'][ph][:2]
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(16,4,12);im[m]=a[m]
    if on>0:
        kit._b(im,*GPX(0,.795),7,hx('5a3a08 a87412 e0ac30 fcd868 fff4bc'),(30,16,4))
        for i,P in enumerate(VG):
            n=max(2,int(len(P)*on));Q=P[:n].astype(np.int32);cv2.polylines(im,[Q],False,(40,26,6),6);cv2.polylines(im,[Q],False,(206,160,44),4);cv2.polylines(im,[Q-(1,0)],False,(255,240,160),1)
            if run:
                for j in range(3):comet(im,P[:n],(t*1.3+j/3+i*.12)%1,.10,((90,70,10),(255,220,70),(255,250,180),(255,255,255)),3,False)
    if pads_>0:
        for i,(x,y,r,q) in enumerate(((104,226,-28,((104,226),(60,190),(30,250),(-10,300)))  ,(226,322,-62,((226,322),(262,350),(280,420),(262,540))))):
            y0=lp(y-300,y,ss(pads_,.0+.3*i,.45+.3*i));P=bez(q,20).astype(np.int32)
            if y0>y-6:cv2.polylines(im,[P],False,(14,10,18),6);cv2.polylines(im,[P],False,(206,54,58) if i==0 else (60,64,84),4)
            pad(im,x,int(y0),r,1. if zapq>=0 else 0.)
    if 0<=zapq<.22:zig(im,(104,226),(226,322),t,11,12)
    return im
HX=GPX(.012,.487)
SW={(255,206,120):(120,226,226),(255,240,200):(224,255,252)};SW2={(255,206,120):(196,130,236),(255,240,200):(240,214,255)}
def syr_(im,x,y,p,sw):
    k=im.copy();syringe(im,x,y,p)
    for a,b in sw.items():m=(im==np.array(a)).all(-1)&(k!=im).any(-1);im[m]=b
def soft(a,k=.62):
    l=cv2.GaussianBlur(a,(0,0),5)[::3,::3].astype(float)*np.array([k,k*1.0,k*1.05]);l=np.floor((l+(RIM_[:l.shape[0],:l.shape[1],None]-.5)*28)/20)*20;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
SOFT1=soft(MEN['talk'][0]['im'],.62);SOFT2=soft(MEN['slumpc'][0]['im'],.66)
BSM=[(150,300,'')]
def birdy(im,x,y,t):
    """a small bird beating in a round window on his chest: how it feels"""
    R=46;d=np.hypot(X_-x,Y_-y);k=d<R;q=ramp(np.clip(.25+.25*(1-d/R)+.06*_f2,0,.99),hx('200a10 3a1218 5a1c22 80282c'),.9);im[k]=q[k];cv2.circle(im,(int(x),int(y)),R+1,(20,8,10),2);cv2.circle(im,(int(x),int(y)),R-1,(255,214,120),1)
    f=math.sin(t*2*math.pi*7);jx=4*math.sin(t*23);jy=3*math.cos(t*29)+2*f;x+=jx;y+=jy;P=lambda a:[np.array([(x+u,y+v) for u,v in a]).round().astype(np.int32)]
    def sh(a,c0,c1):cv2.fillPoly(im,P(a),c0);cv2.polylines(im,P(a),True,c1,1)
    sh([(4,-2),(16,-26*f-4),(30,-30*f-2),(22,-12*f+2),(10,6)],(176,120,60),(40,16,10));sh([(-14,3),(-34,-3),(-31,5),(-34,10)],(150,96,46),(40,16,10));cv2.ellipse(im,(int(x),int(y+2)),(17,9),-8,0,360,(40,16,10),-1);cv2.ellipse(im,(int(x),int(y+1)),(15,8),-8,0,360,(226,168,86),-1);cv2.ellipse(im,(int(x+2),int(y+4)),(10,4),-8,0,360,(250,220,160),-1)
    cv2.circle(im,(int(x+15),int(y-6)),8,(40,16,10),-1);cv2.circle(im,(int(x+15),int(y-6)),6,(226,168,86),-1);sh([(20,-8),(28,-5),(20,-3)],(250,190,60),(40,16,10));im[int(y-9):int(y-7),int(x+16):int(x+18)]=(20,8,12)
    sh([(-2,0),(-10,-24*f-2),(-24,-30*f),(-20,-10*f+2),(-8,8)],(206,146,72),(40,16,10));return x
def sweat(im,t,x,y,n=9):
    r=np.random.default_rng(6)
    for i in range(n):
        a,b,s=r.uniform(-34,34),r.uniform(-34,6),r.uniform(.2,.5);q=(t*s+r.uniform())%1;xx,yy=int(x+a),int(y+b+q*22);im[yy:yy+3,xx:xx+2]=(190,220,240);im[yy,xx]=(255,255,255)
def frame(t):
    t=float(t);c=C;v=np.zeros((VH,VW,3),np.uint8)
    if t<c['same']:                                      # two men, one strip
        g,o,w=c['gets'],c['other'],c['why'];D=int(round(keys(t,[(g-.05,(135,)),(g+.28,(92,)),(o-.05,(92,)),(o+.28,(182,)),(w-.05,(182,)),(w+.22,(135,))])[0]));q=t-SHK
        hs=t<g+.0;jl=0<=q<.62;B2=B_svt if q<0 else B_conv(SHK,.75)
        if t<c['blow0']-.10:L=fr('sit',t,7)
        elif t<w:L=fr('blow',t,9)
        else:L=fr('blow',t,9)
        n=min(3,int(q/.09)) if jl else 0;f=MEN['jolt'][n if q<.36 else 3] if jl else None
        if jl:Rr=f['im'].copy();scr(Rr,f,t,B2)
        else:Rr=fr('slump',t,5,B2)
        leads(Rr,False,1. if 0<=q<.14 else 0.)
        if 0<=q<.2:zig(Rr,(118,300),(204,352),t,9,9)
        dx,dy=shake(q,7) if q>=0 else (0,0);z=keys(t,[(0,(1.12,)),(g,(1.17,)),(g+.3,(1.26,)),(o,(1.24,)),(o+.3,(1.30,)),(w,(1.34,)),(w+.25,(1.14,))])[0]
        cy=keys(t,[(0,(286,)),(g,(288,)),(o+.3,(272,)),(w+.2,(284,))])[0];col(v,L,0,D,158,cy,z);col(v,Rr,D,VW,172+dx,cy+dy,z);split(v,D);y=int(lp(-90,24,ss(t,.03,.17)));y+=int(7*math.exp(-(t-.17)*14)*math.cos((t-.17)*50)) if .17<t<.6 else 0
        sbox(v,t,6,y,125);sbox(v,t,139,y,125,B2,'190' if q<.2 else '',GRNC if q<.0 or q>.9 else AMB)
        LB(v,t,.16,g-.04,'TWO HEARTS','BOTH AT 190',None,GRN);LB(v,t,g,o-.04,'ONE MAN','GETS A SHOCK');LB(v,t,o,w-.04,'THE OTHER BLOWS','INTO A SYRINGE',None,GOLD);LB(v,t,w,c['same']-.04,'WHY?','')
        flash(v[:,D:],q) if 0<=q<.2 else 0
    elif t<c['short']:                                   # lay one on the other
        a=c['same'];k=ss(t,a+.28,a+.72);col(v,fr('blow',t,9),0,135,158,272,1.14);col(v,fr('slump',t,5),135,VW,172,272,1.14);v[:]=(v*.20).astype(np.uint8)+np.array([2,10,14],np.uint8);v[::12]=(8,40,44);v[:,::12]=(8,40,44);y1,y2=int(lp(70,120,k)),int(lp(222,120,k));sp=1.25
        for y0,cc,nm in((y1,ORG,'MAN 1'),(y2,CYN,'MAN 2')):
            if k<1:txt(v,(12,y0+2),nm,VT(32),cc,'lm') if k<.4 else 0;trace_(v,0,y0,VW,int(lp(140,220,k)),B_svt,t,sp,cc,2)
        if k>=1:trace_(v,0,120,VW,220,B_svt,t,sp,(236,255,246) if t<a+.80 else GRNC,2)
        LB(v,t,a+.02,c['short']-.04,"IT'S THE","SAME RHYTHM",None,GRN)
        if a+.72<t<a+.80:v[:]=np.clip(v.astype(int)+50,0,255)
    elif t<c['fill']:                                    # the ring in the middle
        a,m,b=c['short'],c['mid'],c['beat']
        if t<m:
            im,*_=heartcut(t,'fast');x,y=131,263;u=t/RR*2*math.pi;cv2.circle(im,(x,y),9,(40,14,8),4);cv2.circle(im,(x,y),9,(255,170,50),2);cv2.circle(im,(int(x+9*math.cos(u)),int(y+9*math.sin(u))),3,(255,255,220),-1);r=int(14+((t*2)%1)*22);cv2.circle(im,(x,y),r,(255,226,140),1)
            v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.35,(146,262,1.25)),(m,(131,262,3.2))]))
        else:
            im=nodescene(t);v,p=view(im,*keys(t,[(m,(150,240,1.9)),(b,(150,240,1.42)),(c['fill'],(150,262,1.13))]))
        hud(v,t);LB(v,t,a+.02,b-.04,'A SHORT CIRCUIT','IN THE HEART',None,GOLD);LB(v,t,b,c['fill']-.04,'THE BEAT KEEPS','RUNNING ROUND IT',None,GOLD)
    elif t<c['first']:                                   # filling
        a,s,h,o=c['fill'],c['speed'],c['hardly'],c['so']
        if t<s:
            im,V,st,ph=heartcut(t,'slow',a+.02);v,p=view(im,*keys(t,[(a,(170,310,1.45)),(s,(186,314,1.32))]));hud(v,t,B_sin(75,a+.02),None,None);LB(v,t,a+.03,s-.04,'A HEART FILLS','BETWEEN BEATS',None,GRN)
            if ph=='fill':
                for k in range(3):yy=232+k*13+int((t*60)%13);q=p(216,yy);cv2.fillPoly(v,[np.array([(q[0]-7,q[1]),(q[0]+7,q[1]),(q[0],q[1]+8)],np.int32)],(255,240,170))
        else:
            im,V,st,ph=heartcut(t,'fast');v,p=view(im,*keys(t,[(s,(196,316,1.32)),(h,(202,322,1.62)),(o-.05,(204,322,1.72)),(o+.4,(176,196,1.42)),(c['first'],(178,186,1.55))]))
            if t<o:hud(v,t)
            else:hud(v,t,B_svt,'190',1);gauge(v,t,lp(.95,.34,ss(t,o+.1,o+.9)))
            LB(v,t,s,h-.04,'AT THIS SPEED','',None,GOLD);LB(v,t,h,o-.04,'HARDLY ANY','TIME TO FILL',p(210,330),RED);LB(v,t,o,c['first']-.04,'EACH SQUEEZE','SENDS OUT LESS',p(150,190) if t>o+.4 else None,RED)
    elif t<c['blow']:                                    # the first man copes
        a,w,b,ti=c['first'],c['warm'],c['bird'],c['time']
        if t<w:im=fr('sit',t,8);v,p=view(im,*keys(t,[(a,(160,280,1.14)),(w,(156,262,1.42))]))
        else:
            im=fr('talk',t,8);X0,Y0=PT['chC']
            if t>b:birdy(im,X0-10,Y0+8,t)
            v,p=view(im,*keys(t,[(w,(160,236,1.42)),(b-.05,(162,232,1.52)),(b+.3,(162,284,1.22)),(ti,(162,286,1.26)),(ti+.25,(160,240,1.16)),(c['blow'],(160,240,1.12))]))
        hud(v,t,B_svt,'190',110,False);LB(v,t,a+.02,w-.04,'THE FIRST MAN','COPES',None,GRN);LB(v,t,w,b-.04,"HE'S WARM","HE'S TALKING",None,GRN);LB(v,t,b,ti-.04,'LIKE A BIRD','IN HIS CHEST',None,GOLD);LB(v,t,ti,c['blow']-.04,'HE HAS TIME','',None,GRN)
    elif t<c['nerve']:                                   # blow, flat, legs up
        a,f_,l=c['blow'],c['flat'],c['legs']
        if t<f_:
            im=fr('blowc',t,11);r=np.random.default_rng(int(t*12))
            for i in range(5):y=int(205+i*9);x=int(216+r.uniform(0,26));cv2.line(im,(x,y),(x+int(10+r.uniform(0,16)),y+int((i-2)*2)),(255,244,214),1) if t>a+.3 else 0
            dx,dy=1.2*math.sin(t*70)*(t>a+.35),.8*math.cos(t*61)*(t>a+.35);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,210,1.16)),(f_,(152,204,1.52))]),(dx,dy,0))])
        else:
            i=int(round(3*ss(t,f_+.05,f_+.55)+4*ss(t,l+.05,l+.62)));
            if t>l+.64:i=8+int((t*3)%2)
            f=MEN['legs'][i];im=f['im'].copy();scr(im,f,t);v,p=view(im,*keys(t,[(f_,(140,236,1.14)),(l,(142,250,1.11)),(l+.6,(150,244,1.11)),(c['nerve'],(150,236,1.12))]))
        hud(v,t,B_svt,'190',110,False);LB(v,t,a+.02,f_-.04,'BLOW HARD','',None,GOLD);LB(v,t,f_,l-.04,'THEN LIE FLAT','',None,GOLD);LB(v,t,l,c['nerve']-.04,'LEGS UP','',None,GOLD)
    elif t<c['ifnot']:                                   # the nerve, the ring breaks
        a,s,b,k=c['nerve'],c['slows'],c['brk'],c['snap']
        if t<b:
            im=ghost(t,190,ss(t,a-.05,a+.72),1.);v,p=view(im,*keys(t,[(a,(150,130,1.7)),(a+.35,(150,150,1.62)),(s+.1,(152,262,1.62)),(b,(154,282,2.0))]));hud(v,t);LB(v,t,a+.02,s-.04,'THIS WAKES','A NERVE',p(*VG[1][100]) if t>a+.35 else None,GOLD);LB(v,t,s,b-.04,'IT SLOWS','THE HEART',p(HX[0]-6,HX[1]-14),GOLD)
        else:
            q=t-k;im=nodescene(t,1. if q<0 else 0.,ss(t,b,k+.12),1.);v,p=view(im,*keys(t,[(b,(150,236,1.3)),(k,(150,236,1.42)),(c['ifnot'],(150,238,1.2))]));hud(v,t,B_conv(math.floor(k/RR)*RR,2.),'190' if q<.1 else '')
            if 0<=q<.5:
                for j in(0,.12):
                    r=(q-j)*230
                    if r>2:cv2.circle(v,p(*NC),int(r),(190,240,255),2)
            LB(v,t,b+.02,c['ifnot']-.04,'IT CAN BREAK','THE CIRCUIT',None,GRN)
    elif t<c['second']:                                  # step two
        a=c['ifnot'];im=SOFT1.copy();q=t-a-.42;p_=ss(q,0,.34);P=bez([(88,300),(40,302),(20,240),(-20,200)],30);cv2.polylines(im,[P.astype(np.int32)],False,(20,20,32),9);cv2.polylines(im,[P.astype(np.int32)],False,(190,214,226),6);cv2.polylines(im,[P.astype(np.int32)],False,(120,226,226) if q>.05 else (226,240,246),3)
        x=lp(210,132,ss(t,a-.05,a+.28));syr_(im,x,300,p_*.86,SW)
        if q>0:comet(im,P,(q*2.6)%1.2,.4,((20,90,90),(120,226,226),(224,255,252),(255,255,255)),4,False)
        v,p=view(im,*keys(t,[(a,(150,290,1.3)),(c['second'],(140,292,1.14))]));hud(v,t,B_svt,'190',110,False);LB(v,t,a+.02,c['second']-.04,'IF NOT:','ADENOSINE',None,CY)
    elif t<c['drugs']:                                   # the second man
        a,g,k,pr=c['second'],c['grey'],c['conf'],c['press'];bp=lp(96,70,ss(t,pr-.05,pr+.62)) if t>g else 96
        if t<g:im=fr('slump',t,5);v,p=view(im,*keys(t,[(a,(172,284,1.14)),(g,(174,256,1.46))]))
        else:
            im=fr('slumpc',t,4);sweat(im,t,216,170);v,p=view(im,*keys(t,[(g,(196,232,1.42)),(k,(200,226,1.62)),(pr,(198,228,1.56)),(c['drugs'],(180,256,1.2))]))
            if k<t<pr:                                   # the picture swims
                v2=v.copy();s_=int(5*math.sin(t*9));v2[:,abs(s_):]=v[:,:VW-abs(s_)] if s_ else v;v=np.where(RIM_[:VH,:VW,None]<.42,v2,v)
        hud(v,t,B_svt,'190',max(70,bp) if t>pr-.05 else 96 if 0 else 88,t>pr-.05);LB(v,t,a+.02,g-.04,'THE SECOND MAN',"ISN'T COPING");LB(v,t,g,k-.04,"HE'S GREY",'',None,(120,130,160));LB(v,t,k,pr-.04,"HE'S CONFUSED",'',None,(120,130,160));LB(v,t,pr,c['drugs']-.04,'HIS PRESSURE','IS 70')
        if t>pr and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['pulse']:                                   # drugs that would drop it further
        a,d=c['drugs'],c['drop'];im=SOFT2.copy();x=lp(260,92,ss(t,a-.05,a+.30));syr_(im,x,250+2*math.sin(t*5),.05,SW2);v,p=view(im,*keys(t,[(a,(150,262,1.2)),(c['pulse'],(150,256,1.14))]));hud(v,t,B_svt,'190',70,True,arrow=t>d-.25)
        cross(v,t-d-.22,30,176,206,96);LB(v,t,a+.02,c['pulse']-.04,'SOME DRUGS WOULD','DROP IT FURTHER')
        if int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['give']:                                    # pulse, sedate
        a,s=c['pulse'],c['sed']
        if t<s:
            im=fr('slumpc',t,3);x,y=PT['carC'];x-=32;y-=5;q=(t/RR)%1
            for j in(0,.5):r=int(4+22*((q+j)%1));cv2.circle(im,(int(x),int(y)),r,(255,110,110),1 if (q+j)%1>.5 else 2)
            cv2.circle(im,(int(x),int(y)),3,(255,220,210),-1);v,p=view(im,*keys(t,[(a,(190,244,1.5)),(s,(196,254,1.95))]));LB(v,t,a+.02,s-.04,'HE STILL HAS','A PULSE',p(x,y),GRN)
        else:
            i=min(3,int((t-s)/.30));im=MEN['sedc'][i]['im'].copy();leads(im,True);q=ss(t,s+.25,s+.95);xx=lp(300,150,ss(t,s-.05,s+.25));P=bez([(xx-44,388),(80,392),(40,430),(-10,420)],24).astype(np.int32);cv2.polylines(im,[P],False,(20,20,32),8);cv2.polylines(im,[P],False,(214,228,238),5);syr_(im,xx,388,q*.8,{(255,206,120):(240,240,244),(255,240,200):(255,255,255)});v,p=view(im,*keys(t,[(s,(180,262,1.3)),(c['give'],(176,284,1.18))]));LB(v,t,s,c['give']-.04,"SEDATE HIM","IF HE'S AWAKE",None,CY,300)
        hud(v,t,B_svt,'190',70)
    elif t<c['num']:                                     # the shock, on his own beat
        a,b=c['give'],c['timed'];q=t-SHK2
        if t<b:im=ghost(t,190,0,0,cl((t-a+.05)/.55));v,p=view(im,*keys(t,[(a,(150,250,1.25)),(b,(162,276,1.36))]));hud(v,t,B_svt,'190',70);LB(v,t,a+.02,b-.04,'GIVE A SHOCK','')
        else:
            gh,_=view(ghost(t if q<0 else t,190 if q<.0 else 85,0,0,1.,q if 0<=q<.22 else -1.),160,284,1.32);v[:]=np.clip(gh*(.26 if q<0 or q>.22 else .8),0,255).astype(np.uint8);v[::12]=np.maximum(v[::12],np.array([8,34,38],np.uint8));v[:,::12]=np.maximum(v[:,::12],np.array([8,34,38],np.uint8));sp=1.05;B=B_svt if q<0 else B_conv(SHK2,.36,85);xt=lambda r:int(VW*(1-(t+.10-r)/sp));ts=t+.0
            # the pen runs a little inside the right edge
            trace_(v,0,120,VW-26,210,B,t,sp,GRNC if q<0 else (236,255,246),2,.76,.62);PX_=lambda r:int((VW-26)*(1-(t-r)/sp));txt(v,(12,36),'SYNC ON',VT(32),AMB)
            for r_,fn in B(t-sp,t):
                x=PX_(r_)
                if r_<=min(t,SHK2+.001) and 6<x<VW-20:hit=abs(r_-SHK2)<.01;cc=(255,255,255) if hit else AMB;cv2.fillPoly(v,[np.array([(x-8,112),(x+8,112),(x,126)],np.int32)],(20,10,6));cv2.fillPoly(v,[np.array([(x-6,113),(x+6,113),(x,123)],np.int32)],cc)
            if q>=0:
                x=PX_(SHK2)
                if q<.26:zig(v,(x,20),(x,132),t,8,7,1.4)
                cv2.line(v,(x,128),(x,330),(120,190,255),1)
            else:cv2.circle(v,(VW-26,int(120+210*.76-210*.62*wave(B,np.array([t-.001,t]))[1])),3,(236,255,246),-1)
            if q>=0:dx,dy=shake(q,8);v=np.roll(v,(int(dy),int(dx)),(0,1))
            LB(v,t,b,c['num']-.04,'TIMED TO','HIS OWN BEAT',None,GOLD);v=flash(v,q) if q>=0 else v
    else:                                                # same line, different men
        a,l,w,b=c['num'],c['line'],c['answer'],c['bed'];L=fr('sit',t if t<DUR-.4 else t-DUR+60/7.,7);Rr=fr('slump',t if t<DUR-.4 else t-DUR+60/5.,5);k=ss(t,b-.02,b+.45);cy=lp(180,286,k);z=lp(1.12,1.30,k)-.18*ss(t,b+.7,DUR-.05);leads(Rr)
        col(v,L,0,135,158,cy,z);col(v,Rr,135,VW,172,cy,z);split(v,135);y=int(lp(56,-190,ss(t,b-.04,b+.26)));gy=ss(t,w+.05,w+.35)
        if y>-170:
            for x,cc in((6,GRNC),(139,GRNC)):
                cc=tuple(int(lp(q,120,gy)) for q in cc);h=168;y1=max(0,y-6);v[y1:max(0,y+h+8),x-3:x+128]=(20,22,32);v[max(0,y-4):max(0,y+h+5),x-1:x+126]=(108,120,136);v[max(0,y-1):max(0,y+h+1),x+1:x+124]=(16,18,26)
                if panel(v,x+2,y,121,h,cc) and y>=0:trace_(v,x+4,y+6,117,96,B_svt,t,1.15,cc,2 if a+.0<t<w and (t-l>0) else 1);v[y+108,x+2:x+123]=(24,60,64);num(v,x+63,y+138,'190',(255,255,255) if t<l and int(t*8)%2 else cc,'mm')
        LB(v,t,a+.02,l-.04,'SAME NUMBER','',None,GRN);LB(v,t,l,w-.04,'SAME LINE','ON THE SCREEN',None,GRN);LB(v,t,b,DUR-.36,'IT WAS','IN THE BED',None,GOLD)
        if w<t<b:z_=card(v,t-w-.08,'TREAT THE','MONITOR',270);cross(v,t-w-.62,*z_)
    return cuts(v,t,C,['same','short','mid','fill','speed','first','warm','blow','flat','nerve','brk','ifnot','second','grey','drugs','pulse','sed','give','timed','num'])
if __name__=='__main__':main('twostrips',frame,DUR,sys.argv)
