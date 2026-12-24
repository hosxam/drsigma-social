"""Measles years ago, and a brain that forgets later (SSPE): a night city of brain cells whose windows go dark."""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepvirus','/home/claude/px']
from util import *
D_='/home/claude/px/vid/sleepvirus/';L_=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'));os.chdir('/home/claude/px')
C,DUR=cues('sleepvirus',dict(now=('now he',0,-.08),what=('what he',0,-.05),why=('why would',0,-.08),ask=('ask about',0,0),rash=('a rash',0,-.06),baby=('baby',0,-.10),bec=('because that',0,-.08),meas=('measles',0,-.05),got=('he got',0,-.06),better=('better',0,0),every=('everybody',0,-.08),but=('but look',0,-.10),little=('a little',0,-.05),gotin=('got in',0,-.02),never=('it never',0,-.04),hid=('it hid',0,-.08),ins=('inside',0,0),crept=('and crept',0,-.05),one=('from one',0,-.05),next=('the next',0,0),nof=('no fever',0,-.08),nor=('no rash',0,-.05),yrs=('for years',0,-.08),then=('then often',0,-.08),sev=('seven to',0,-.03),ten=('ten years',0,-.03),dmg=('the damage',0,-.10),shows=('shows',0,0),marks=('his marks',0,-.10),fall=('fall',0,-.05),temper=('he loses',0,-.10),sleep=('he cant',0,-.10),people=('and people',0,-.08),diff=('hes being',0,-.05),arms=('then his',0,-.10),begin=('begin',0,0),jerk=('jerk',0,-.10),isnt=('that isnt',0,-.08),bad=('bad',0,0),thats=('thats his',0,-.08),called=('its called',0,-.05),rare=('its rare',0,-.08),cure=('and there',0,-.05),so=('so if',0,-.10),losing=('losing',0,0),had=('he already',0,0),dont=('dont punish',0,-.10),get=('get his',0,-.08),chk=('checked',0,0),prev=('but we',0,-.10),prv=('prevent',0,0),nom=('no measles',0,-.05),noss=('no s',0,-.05),uae=('in the u',0,-.10),vac=('the vaccine',0,-.03),m12=('12 months',0,-.02),again=('and again',0,-.02),m18=('18',0,-.04),two=('two small',0,-.10),cls=('and a whole',0,-.08),that=('that remembers',0,0)),tail=1.05)
c=C;GRN=(30,160,110);AMB=(230,150,40);PNK=(226,60,120);BLU=(60,130,230);VIO=(130,80,200)
def LB(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):label(v,t,a,b,s1,s2,26,(366 if s2 else 390) if y is None else y,ptr,acc)
FR,BK_,KL,CL,EG,HD,BD,SH,SY_,CT,VI,BB=[L_(n) for n in('front','back','klass','clinic','eeg','head','bed','shelf','syr','city','virus','baby')]
blk=lambda t,a,b,per=2.3:b if (t%per)<.11 else a
LOOP=DUR-.50
rp2=lambda v,p,d=.8:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(TL[:v.shape[0],:v.shape[1]]-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
# ------------------------------------------------ words that leave the page
PG=FR['page'];TXT='THECITYSLEEPSEVERYWINDOWISLITONEBYONELIGHTSGOOUT'
_g={}
def glyph(ch,col=(52,24,96)):
    if (ch,col) not in _g:
        a=np.zeros((34,22,3),np.uint8);txt(a,(11,17),ch,VT(32),(255,255,255),'mm');k=a[...,0]>127;o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im=np.zeros((34,22,3),np.uint8);im[o]=(255,250,226);im[k]=col;_g[ch,col]=dict(im=im,m=o)
    return _g[ch,col]
RL=np.random.default_rng(11);LET=[(TXT[i],RL.uniform(0,1),RL.uniform(0,1),RL.uniform(-1,1),RL.uniform(0,6.28),i) for i in range(len(TXT))]
def rise(im,t,t0=-.35,rate=.045,back=False):
    """letters lift off the open book, drift up and thin out"""
    for ch,u,w_,s,p,i in LET:
        q=(t-t0-i*rate)/1.7
        if back:q=1-(t-t0-i*rate*.12)/.36
        if not 0<q<1:continue
        x0=lp(PG[0][0]+8,PG[1][0]-8,u);y0=lp(PG[0][1]+4,PG[2][1]-4,w_);x=x0+s*62*q+9*math.sin(p+q*7);y=y0-235*q**.85;st(im,glyph(ch),x,y,.55+.75*min(1,q*2.2),rot=22*math.sin(p+q*5),al=cl((1-q)*2.2))
def desk(t,k,dx=0,dy=0):im=FR['bg'].copy();paste(im,FR[k],dx,dy);return im
def dust(im,t,n=20,col=(255,250,220),seed=6):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((r.uniform(0,300)+9*math.sin(t*.7+i))%300);y=int((r.uniform(0,420)-t*r.uniform(3,9))%420)
        if math.sin(t*1.3+i*2)>-.2:im[y,x]=dclip(im[y,x]*.4+np.array(col)*.6)
PQ=BK_['q'].astype(np.float32);PW,PH=222,163
LINES=['THE CITY SLEEPS.','EVERY WINDOW IS','LIT. ONE BY ONE,','THE LIGHTS GO','OUT.']
PAP=ramp(np.clip(.86+.03*noise(PH,PW,8,2)+.02*noise(PH,PW,1,3),0,.99),hx('c8bfa8 e2dac6 f2ecdc fbf7ec fffdf6'),.8);PAP=PAP.copy();[PAP.__setitem__((slice(28+i*30,29+i*30),slice(6,PW-6)),(176,200,226)) for i in range(5)];PAP[:,24:25]=(236,160,160)
def backv(t,gone=(),pen=None):
    """over his shoulder. gone(i) 0..1 = how much of the line has faded"""
    a=PAP.copy()
    if pen is None:
        ink=np.zeros((PH,PW,3),np.uint8);[txt(ink,(14,2+i*30),s,VT(32),(255,255,255)) for i,s in enumerate(LINES)];k=ink[...,0]>127
        for i in range(5):
            q=gone[i] if i<len(gone) else 0;y0,y1=2+i*30,min(PH,32+i*30);xs=np.arange(PW)/PW;g_=np.clip(q*1.7-xs*.7,0,1);keep=TL[y0:y1,:PW]>g_[None];kk=k[y0:y1]&keep;off=(g_*0).astype(int);a[y0:y1][kk]=(40,30,84)
    else:pen(a)
    im=BK_['bg'].copy();A=cv2.getAffineTransform(np.float32([[0,0],[PW,0],[0,PH]]),PQ[:3]);w_=cv2.warpAffine(a,A,(W,H),flags=0);k=BK_['pg'];ok=k&(w_.any(-1));im[ok]=w_[ok];paste(im,BK_['a' if math.sin(t*2.2)>0 else 'b']);return im
def loose(v,p,t,gone):
    """letters of the fading line float off"""
    for i,s in enumerate(LINES):
        for j,ch in enumerate(s):
            if ch==' ' or (i+j)%2:continue
            u=(14+13*j+6)/PW;q=(gone(i)*1.7-u*.7-.55)/1.1
            if 0<q<1:
                x=PQ[0]+(PQ[1]-PQ[0])*u+(PQ[2]-PQ[0])*((17+i*30)/PH);x,y=p(*x);st(v,glyph(ch),x+18*math.sin(q*5+j)*q,y-70*q,1.1,rot=30*q*math.sin(j),al=1-q)
# ------------------------------------------------ the night city
CW,CH=640,1120;CT['id'][~CT['m']]=-1
def _small(a,m):f=a.astype(np.float32)*m[...,None];w_=cv2.resize(m.astype(np.float32),(CW//2,CH//2),interpolation=cv2.INTER_AREA);r=cv2.resize(f,(CW//2,CH//2),interpolation=cv2.INTER_AREA)/np.maximum(w_,.01)[...,None];return r.clip(0,255).astype(np.uint8),w_>.42
CS=[None]*2;CS[0]=(CT['lit'],CT['dead'],CT['m'],CT['id']);_a,_m=_small(CT['lit'],CT['m']);CS[1]=(_a,_small(CT['dead'],CT['m'])[0],_m,CT['id'][::2,::2].copy())
def _hole(I,m):
    z=I.copy();z[~m]=-1;b=m&(z<0)
    if b.any():
        from scipy.ndimage import distance_transform_edt as E;ix=E(z<0,return_distances=False,return_indices=True);z[b]=I[tuple(ix)][b] if 0 else z[tuple(ix)][b]
    return z
CS[1]=CS[1][:3]+(_hole(CS[1][3],CS[1][2]),)
def _far():
    """the same city further away: small, dim, with pin-prick lights"""
    b=ramp(np.clip(.28+.12*noise(CH,CW,60,3)+.05*noise(CH,CW,9,4)+.10*(np.arange(CH)[:,None]/CH),0,.99),hx('05061a 080a26 0c1034 121844 1a2256'),.9).astype(np.uint8).copy();lt=np.zeros((CH,CW),bool);a,m=CS[1][0],CS[1][2]
    for s,dk,sh in((.40,.26,1),(.66,.40,2)):
        w_,h_=int(CW//2*s),int(CH//2*s);q=cv2.resize(a,(w_,h_),interpolation=cv2.INTER_AREA);k=cv2.resize(m.astype(np.float32),(w_,h_),interpolation=cv2.INTER_AREA)>.45;hot=k&(q[...,0].astype(int)-q[...,2]>70);col=dclip((q@np.array([.3,.59,.11]))[...,None]/255*np.array([90,116,220])*dk*2.4+np.array([6,8,30]))
        for y in range(-20*sh,CH,h_-6):
            for x in range(-26*sh,CW,w_-4):
                y0,x0,y1,x1=max(0,y),max(0,x),min(CH,y+h_),min(CW,x+w_);u=(slice(y0-y,y1-y),slice(x0-x,x1-x));k_=k[u];b[y0:y1,x0:x1][k_]=col[u][k_];lt[y0:y1,x0:x1][k_]=hot[u][k_]
    return b,lt
FB_,FL_=_far()
NR=np.random.default_rng(5).random((CH,CW))[::8,::8].repeat(8,0).repeat(8,1)[:CH,:CW]
SOM=CT['so'];AXD={(i,j):a for i,j,a in CT['ax']};ROUTE=[0,1,2,3,4,10]
def city(t,cx,cy,z,lit,far=1.):
    i=0 if z>.72 else 1;s=1 if i==0 else .5;a,b,m,I=CS[i];h,w_=m.shape;xs=((cx+(np.arange(VW)+.5-VW/2)/z)*s).astype(int);ys=((cy+(np.arange(VH)+.5-VH/2)/z)*s).astype(int);inx=(xs>=0)&(xs<w_);iny=(ys>=0)&(ys<h);X_c,Y_c=np.clip(xs,0,w_-1),np.clip(ys,0,h-1)
    zz=lp(1.,z,.35);fx=((cx*.45+150+(np.arange(VW)-VW/2)/zz).astype(int))%CW;fy=((cy*.45+120+(np.arange(VH)-VH/2)/zz).astype(int))%CH;v=FB_[fy][:,fx].copy();l=FL_[fy][:,fx]&(NR[fy][:,fx]<far);v[l]=(236,150,60)
    M_=m[Y_c][:,X_c]&inx[None]&iny[:,None];ID=I[Y_c][:,X_c];lv=np.array([lit(k) for k in range(len(SOM))]+[0.]);g=lv[ID];on=TL[:VH,:VW]<g;p=lambda x,y:((x-cx)*z+VW/2,(y-cy)*z+VH/2)
    for k,(x,y,R) in enumerate(SOM):
        if lv[k]>.1:
            X_,Y__=p(x,y)
            if -80<X_<VW+80 and -80<Y__<VH+80:glow(v,X_,Y__,R*z*2.5,(255,150,60),.50*lv[k]*(1+.05*math.sin(t*2+k)))
    A,B=a[Y_c][:,X_c],b[Y_c][:,X_c];v[M_]=np.where(on[...,None],A,B)[M_];return v,p
_SY,_SX=np.mgrid[0:VH,0:VW].astype(float)
def glow(v,x,y,R,col,al=.8):
    R=int(R);y0,y1,x0,x1=max(0,int(y)-R),min(VH,int(y)+R),max(0,int(x)-R),min(VW,int(x)+R)
    if y0>=y1 or x0>=x1:return
    q=v[y0:y1,x0:x1];d=np.hypot(_SX[y0:y1,x0:x1]-x,_SY[y0:y1,x0:x1]-y)/R;l=np.floor(np.clip(1-d,0,1)**1.6*al*7+TL[y0:y1,x0:x1])/7;q[:]=dclip(q*(1+.5*l[...,None])+l[...,None]*np.array(col)*.75)
def virus(v,x,y,d,t,al=1.,gl=True):
    """one measles particle, d px across"""
    K='big' if d>50 else 'mid' if d>25 else 'sm';L=VI[K];im,m=L[int(t*5)%len(L)];s=d/max(m.shape);
    if gl:glow(v,x,y,d*1.15,(255,40,110),.55*al)
    st(v,dict(im=im,m=m),x,y,s,al=al)
def along(i,j,q):
    a=AXD[i,j];b=np.concatenate([[SOM[i][:2]],a,[SOM[j][:2]]]);L=np.r_[0,np.cumsum(np.hypot(*np.diff(b,axis=0).T))];return np.interp(q*L[-1],L,b[:,0]),np.interp(q*L[-1],L,b[:,1])
def creep(t,ks):
    """ks: [(t0,t1,leg index)] -> canvas position of the particle"""
    for t0,t1,n in ks:
        if t<t0:return SOM[ROUTE[n]][:2]
        if t<t1:return along(ROUTE[n],ROUTE[n+1],ss(t,t0,t1))
    return SOM[ROUTE[ks[-1][2]+1]][:2]
def years(v,t,val,t0,big=False,x=10,y=24):
    """the counter everybody can follow"""
    if t<t0:return
    w,h=(150,42) if len(val)<3 else (236,42);y=int(lp(-50,y,ss(t,t0,t0+.18)));Y0=max(0,y)
    if y+h<4:return
    v[Y0+4:y+h+4,x+4:x+w+4]=(v[Y0+4:y+h+4,x+4:x+w+4]*.35).astype(np.uint8);v[max(0,y-2):y+h+2,x-2:x+w+2]=(16,8,30);v[Y0:y+h,x:x+w]=(44,30,84);v[Y0:max(0,y+2),x:x+w]=(150,120,230)
    if y>0:txt(v,(x+9,y+22),'YEARS',VT(32),(206,190,250),'lm');txt(v,(x+w-10,y+22),val,VT(48),(255,214,98),'rm')
# ------------------------------------------------ glass head
BGH=bgd('04181c 06262a 0a363a 104a4c 186060',4,glow=(140,250,110));BGH2=cv2.resize(BGH,(600,1040),interpolation=0)
BN=np.random.default_rng(2)
def headc(t,sick=0.,s=2):
    im=(BGH2 if s==2 else BGH).copy();a,m,e=HD['skin%d'%s];im[m]=a[m];b,k=HD['skull%d'%s];im[k]=b[k];b,k=HD['br%d'%s];b=b.copy()
    if sick>0:
        n=NB[s];q=k&(n<sick);g=(b.astype(float)@np.array([.3,.59,.11]))[...,None]/255;b[q]=dclip(g*np.array([150,140,186])*.95+np.array([10,8,24]))[q];e2=q&(n>sick-.012);b[e2]=(196,120,140)
    im[k]=b[k];im[e]=a[e];return im
_n=noise(520,300,7,9)+.5*noise(520,300,3,4);_n=(_n-_n.min())/np.ptp(_n);NB={1:_n,2:cv2.resize(_n.astype(np.float32),(600,1040),interpolation=1)}
def hv(t,cx,cy,z,sick=0.):
    """camera in 1x units"""
    s=2 if z>1.05 else 1;im=headc(t,sick,s);v,p=vw(im,cx*s,cy*s,z/s);return v,(lambda x,y:p(x*s,y*s))
BC=HD['bc1']
# ------------------------------------------------ baby
def _cot():
    n=noise(H,W,12,3);n2=noise(H,W,3,6);v=.62+.10*n+.03*n2+.10*np.sin((X*.5+Y)*.045+1.5*n)-.10*(X/W);im=rp(v,hx('4a5a94 6a80b8 8ea6d6 b0c6ea cfe0f6 e8f2fc'));d=np.hypot((X-150)/160,(Y-190)/150);k=d<1;w=.84-.32*np.clip(d-.45,0,1)-.16*(X-150)/300-.10*(Y-190)/300+.03*n+.02*n2;im[k]=rp(w,hx('6a6a96 9494bc bcbcd8 dadaea f0f0f8 ffffff'))[k];e=(d>1)&(d<1.018);im[e]=(60,60,110)
    for i in range(9):
        x,y=int(24+31*(i%9)+7*(i%2)),int(400+34*((i*2)%4));cv2.circle(im,(x,y),3,(255,226,140),-1)
    return im
COT=_cot()
def rashy(im,q,den):
    """soft red spots that run together, painted by fix.py; den 1..0 fades them"""
    if den<=0:return
    f=q['f'];a=np.clip((f-(1-.62*den))/.34,0,1);a=np.floor(a*4+(TL[:520,:300])*.9)/4*.70*min(1,den*1.4);im[:]=dclip(im*(1-a[...,None]*np.array([.02,.52,.50]))+a[...,None]*np.array([26,2,6]))
def babyf(t,key,den=0.,dy=0,hx_=None,bg=None):
    im=(COT if bg is None else bg).copy();q=BB[key];a=q['im'].copy();rashy(a,q,den);m=q['m'];y=max(0,int(dy+1))
    if y>=0:im[y:][m[:520-y]]=a[:520-y][m[:520-y]]
    return im
def photo(v,key,x,y,w,h,den=0.,rot=0.,s=.62,cy=215,sc=1.):
    """a printed photo with a white rim, centre x,y"""
    q=BB[key];a=q['im'].copy();rashy(a,q,den);bg=rp(.55+.3*(Y/H),hx('3a70a8 5a94c8 86b8e0 b4d8f0'));bg[q['m']]=a[q['m']];hh,ww=int(h/s),int(w/s);c_=bg[max(0,cy-hh//2):cy-hh//2+hh,150-ww//2:150-ww//2+ww];c_=cv2.resize(c_,(w,h),interpolation=0);P=np.full((h+26,w+14,3),(250,246,234),np.uint8);P[7:7+h,7:7+w]=c_;P[:2]=P[-2:]=(120,104,110);P[:,:2]=P[:,-2:]=(120,104,110);st(v,dict(im=P,m=np.ones(P.shape[:2],bool)),x+4,y+5,sc,rot=rot,tint=(.15,.12,.2),al=.6);st(v,dict(im=P,m=np.ones(P.shape[:2],bool)),x,y,sc,rot=rot)
def _hall():
    im=np.zeros((520,760,3),np.uint8);yy,xx=np.mgrid[0:520,0:760];s=((xx//26)%2)*.05;im[:]=ramp(np.clip(.52+s+.05*noise(520,760,8,3)-.12*(yy/520),0,.99),hx('1e3a4a 2a5264 386c7e 4c8898 6aa6b2'),.8);im[404:410]=(240,234,220);im[410:]=ramp(np.clip(.6-.1*noise(110,760,6,5)*.3,0,.99),hx('5a2440 7a3454 98486c'),.8)
    for i,k in enumerate(('p0','p1','p2')):
        q=BB[k];x,y=(150,390,620)[i],214;w,h=150,190;cv2.rectangle(im,(x-w//2-6,y-h//2+2),(x+w//2+22,y+h//2+26),(24,46,60),-1);cv2.rectangle(im,(x-w//2-14,y-h//2-14),(x+w//2+13,y+h//2+13),(50,26,12),-1);cv2.rectangle(im,(x-w//2-12,y-h//2-12),(x+w//2+11,y+h//2+11),(224,164,70),-1);cv2.rectangle(im,(x-w//2-12,y-h//2-12),(x+w//2+11,y-h//2-9),(255,222,140),-1);cv2.rectangle(im,(x-w//2-4,y-h//2-4),(x+w//2+3,y+h//2+3),(110,66,20),-1)
        bg=rp(.45+.4*(Y/H),(hx('8a4a7c b87098 dc9cb4 f4c8cc'),hx('2c6a5a 4a9078 7cb898 b4dcbc'),hx('9a6a1c c8942c e8bc54 f8dc90'))[i]);bg[q['m']]=q['im'][q['m']];c_=bg[86:86+int(h/.78),150-int(w/.78)//2:150-int(w/.78)//2+int(w/.78)];im[y-h//2:y+h//2,x-w//2:x+w//2]=cv2.resize(c_,(w,h),interpolation=0)
    return im
HALL=_hall()
# ------------------------------------------------ small props
def thermo(v,x,y,s=1.):
    x,y=int(x),int(y);cv2.line(v,(x,y),(x,y+56),(30,24,50),15);cv2.circle(v,(x,y+64),13,(30,24,50),-1);cv2.line(v,(x,y),(x,y+56),(236,242,250),10);cv2.circle(v,(x,y+64),10,(226,60,70),-1);cv2.line(v,(x,y+40),(x,y+60),(226,60,70),4);cv2.circle(v,(x-3,y+61),2,(255,190,190),-1)
    for i in range(5):v[y+4+i*9,x+1:x+5]=(90,90,120)
def board(v,x,y,w,h,q=1.,head=None):
    hh=max(3,int(h*q));y0=y+(h-hh)//2;v[y0+5:y0+hh+5,x+5:x+w+5]=(v[y0+5:y0+hh+5,x+5:x+w+5]*.4).astype(np.uint8);v[y0-2:y0+hh+2,x-2:x+w+2]=(24,18,40);v[y0:y0+hh,x:x+w]=CREAM[y0:y0+hh,x:x+w]
    if head and q>.95:v[y:y+30,x:x+w]=(66,92,176);v[y:y+2,x:x+w]=(150,180,240);txt(v,(x+w//2,y+16),head,VT(32),(255,252,240),'mm')
def soft(b,k=1.):
    a=cv2.GaussianBlur(b.astype(np.float32),(0,0),3.);return dclip(np.floor(a/14+TL[:b.shape[0],:b.shape[1],None]*.9)*14*k)
SFR=soft(FR['bg'],.86);SCL=soft(CL['bg'],.95)
def plaster(v,x,y,s=1.,rot=-28,al=1.):
    a=np.zeros((40,96,3),np.uint8);m=np.zeros((40,96),np.uint8);cv2.rectangle(m,(18,6),(77,33),1,-1);cv2.circle(m,(18,20),14,1,-1);cv2.circle(m,(77,20),14,1,-1);m=m>0;a[:]=(244,150,170);a[6:12]=(255,190,200);a[28:]=(214,110,140);a[9:31,34:62]=(255,226,226)
    for i in range(4):
        for x_ in(12,20,28,68,76,84):a[13+i*5:15+i*5,x_:x_+2]=(200,96,124)
    st(v,dict(im=a,m=m),x,y,s,rot=rot,al=al,line=(70,20,46))
def shield(v,x,y,R,t,k):
    """hexagon dome over a cell"""
    if k<=.02:return
    R=int(R*(.7+.3*k));y0,y1,x0,x1=max(0,int(y-R)),min(VH,int(y+R)+1),max(0,int(x-R)),min(VW,int(x+R)+1)
    if y0>=y1 or x0>=x1:return
    X_,Y__=_SX[y0:y1,x0:x1]-x,_SY[y0:y1,x0:x1]-y;s=max(7,R*.17);d=np.hypot(X_,Y__)/R;cx=np.round(X_/s/1.5);ux=np.abs(X_/s-cx*1.5);o=(cx%2)*.866;uy=np.abs(Y__/s-o-np.round((Y__/s-o)/1.732)*1.732);h=np.maximum(uy/.866,ux+uy*.577);e=h>.86;T_=TL[y0:y1,x0:x1];w=v[y0:y1,x0:x1];m=(d<1)&e&(T_<(.10+.95*d**2.2)*k);w[m]=dclip(w[m]*.4+np.array([90,240,220])*.7);m=(d<1)&(T_<.16*k*(.4+d));w[m]=dclip(w[m]*.7+np.array([60,200,200])*.4);m=(np.abs(d-.97)<.03)&(T_<k*1.1);w[m]=(200,255,244)
def hit(v,x,y,q):
    if 0<=q<.4:r=int(8+90*q);k=1-q/.4;cv2.circle(v,(int(x),int(y)),r,(190,255,240),2 if k>.4 else 1)
# ------------------------------------------------ the film
CUTL=['now','why','bec','every','but','gotin','marks','temper','sleep','people','arms','isnt','thats','rare','so','dont','get','prev','uae','two','cls']
JB=c['jerk']-.42
def frame(t):
    t=float(t)
    if t<c['now'] or t>=LOOP:                                      # words lift off his page
        q=t if t<c['now'] else t-DUR
        k='d' if (q*1.1)%2<1 else 'd2';k='db' if 1.05<q<1.15 else k;im=desk(t,k)
        if q>=0:rise(im,q)
        else:rise(im,q,-.48,back=True)
        dust(im,q);v,p=vw(im,*keys(q,[(-.5,(150,262,1.22)),(0,(150,250,1.14)),(c['now'],(146,232,1.36))]));LB(v,t,.06,c['now']-.03,'LAST YEAR: TOP','OF HIS CLASS',AMB)
        if q>=0:x,y=p(216,60)
    elif t<c['why']:                                               # over his shoulder: line after line is gone
        a,b=c['now'],c['why'];g=[ss(t,a+.10+i*.24,a+.62+i*.24) for i in range(5)];im=backv(t,g);v,p=vw(im,*keys(t,[(a,(152,214,1.14)),(b,(154,196,1.24))]));loose(v,p,t,lambda i:g[i]);LB(v,t,a+.03,b-.03,'NOW HE FORGETS','WHAT HE JUST READ')
    elif t<c['bec']:                                               # the odd question
        a,r,b=c['why'],c['rash'],c['baby'];im=CL['bg'].copy();paste(im,CL['w%d'%(int(t*2.6)%2)]);paste(im,CL[blk(t,'g0','gb')]);v,p=vw(im,*keys(t,[(a,(158,240,1.20)),(r-.1,(150,236,1.14)),(c['bec'],(150,230,1.18))]))
        if t>r:
            k=ss(t,r,r+.18);z=lp(1,2.6,ss(t,c['bec']-.26,c['bec']));photo(v,'n0',lp(96,135,ss(t,c['bec']-.26,c['bec'])),lp(112,200,ss(t,c['bec']-.26,c['bec'])),104,118,1.,-7*(2-k),sc=k*z)
        LB(v,t,a+.03,c['bec']-.24,'WHY ASK ABOUT','A RASH AS A BABY?')
    elif t<c['every']:                                             # measles, his mother's hand; then it fades
        a,g_=c['bec'],c['got'];den=1.-ss(t,g_+.05,g_+.62);out=ss(t,g_-.05,g_+.35)
        if t<g_+.1:im=babyf(t,'h%d'%int(1.5+1.49*math.sin(t*3.2)),den,1.2*math.sin(t*2))
        else:im=babyf(t,'s' if t>g_+.32 else 'n0',den,1.2*math.sin(t*2))
        v,p=vw(im,*keys(t,[(a,(150,214,1.62)),(g_,(150,222,1.24)),(c['every'],(150,216,1.18))]));LB(v,t,a+.03,g_-.03,'THAT RASH','WAS MEASLES',PNK);LB(v,t,g_+.02,c['every']-.03,'HE GOT BETTER','',GRN)
    elif t<c['but']:                                               # the wall of photos: years pass
        a,b=c['every'],c['but'];v,p=vw(HALL,lp(150,618,ss(t,a+.05,b-.12)),236,1.14);LB(v,t,a+.03,b-.03,'EVERYBODY','MOVED ON',BLU)
    elif t<c['gotin']:                                             # into his brain
        a,l,b=c['but'],c['little'],c['gotin'];z=keys(t,[(a,(140,262,1.0)),(l,(BC[0],BC[1]+16,1.30)),(b-.05,(BC[0]-10,BC[1],1.9)),(b+.1,(BC[0]-10,BC[1],3.))]);v,p=hv(t,*z)
        for i in range(5):
            q=cl((t-l-.02-i*.10)/.62)
            if 0<q<1:x,y=p(lp(-10,BC[0]-30+i*13,q),lp(250+i*22,BC[1]-22+i*9,q)-26*math.sin(q*3.1));virus(v,x,y,34 if i==2 else 23,t+i,al=1 if q<.85 else (1-q)/.15)
        LB(v,t,a+.03,l-.03,'BUT LOOK','IN HIS BRAIN',BLU);LB(v,t,l,c['hid']+9,'A LITTLE VIRUS','GOT IN',PNK)
    elif t<c['marks']:                                             # one quiet night after another
        a,h,cr,nx,nf,nr,fy,th,sv,tn,dm=[c[k] for k in('gotin','hid','crept','next','nof','nor','yrs','then','sev','ten','dmg')]
        LEG=[(cr+.12,nx+.10,0),(nx+.62,nx+1.70,1),(fy-.1,fy+.75,2),(th+.05,th+.55,3)];s0=SOM[0];ent=ss(t,a+.05,a+.62)
        if t<a+.62:px,py=lp(s0[0]-150,s0[0],ent),lp(s0[1]-190,s0[1],ent)+14*math.sin(ent*9)
        else:px,py=creep(t,LEG)
        ORD=[0,1,2,12,3,6,5,4,8,7,10,9,11];T0=[th-.75+i*.215 for i in range(13)]
        def lit(k):return 1-.94*ss(t,T0[ORD.index(k)],T0[ORD.index(k)]+.34)
        cam=keys(t,[(a,(s0[0]-30,s0[1]-20,1.15)),(h,(s0[0],s0[1]+16,1.9)),(cr,(s0[0]+4,s0[1]+18,2.0)),(cr+.5,(310,330,1.30)),(nx+.25,(420,410,1.45)),(nx+1.2,(330,480,1.14)),(fy,(330,560,.86)),(th+.3,(330,560,.60)),(c['marks'],(322,560,.475))]);fr=1-.86*ss(t,th-.3,dm+.6);v,p=city(t,*cam,lit,fr);z=cam[2]
        for n,k in enumerate(ROUTE[:5]):                            # it stays in every cell it has reached
            t1=LEG[n-1][1] if n else 99
            if n and t>t1:virus(v,*p(*SOM[k][:2]),max(9,22*z),t+n,al=.9)
        if t>LEG[0][0]:virus(v,*p(*s0[:2]),max(9,22*z),t,al=.9)
        x,y=p(px,py);breathe=1+.06*math.sin(t*3);virus(v,x,y,max(12,27*z*breathe),t*.6)
        if a+.62<t<cr:                                              # behind the window bars
            X0,Y0=p(*s0[:2]);R=s0[2]*z*.52;k=(np.hypot(_SX-X0,_SY-Y0)<R)&((np.abs(_SX-X0)<1.6)|(np.abs(_SY-Y0)<1.6));v[k]=(70,30,24)
        if nf<=t<fy-.02:                                            # and nobody can see it: a well child
            q=ss(t,nf,nf+.16)*(1-ss(t,fy-.14,fy-.02));w,hh=196,int(168*q);x0,y0=37,78+(168-hh)//2
            if hh>4:
                g=BB['p1'];bgc=rp(.5+.35*(Y/H),hx('2c6a5a 4a9078 7cb898 b4dcbc'));m=g['m'];d_=int(1.5*math.sin(t*3));bgc[m]=g['im'][m];s_=.80 if t<nr else .80+.35*ss(t,nr,nr+.25);w0,h0=int(w/s_),int(168/s_);cy=212;c_=cv2.resize(bgc[cy-h0//2+d_:cy-h0//2+d_+h0,150-w0//2-24+int(10*ss(t,nr,nr+.25)):150-w0//2-24+int(10*ss(t,nr,nr+.25))+w0],(w,168),interpolation=0);v[y0+5:y0+hh+5,x0+5:x0+w+5]=(v[y0+5:y0+hh+5,x0+5:x0+w+5]*.4).astype(np.uint8);v[y0-3:y0+hh+3,x0-3:x0+w+3]=(250,246,232);v[y0-4:y0-3,x0-4:x0+w+4]=(20,16,40);o=(168-hh)//2;v[y0:y0+hh,x0:x0+w]=c_[o:o+hh]
                if q>.95 and t<nr:thermo(v,206,104);tick(v,208,206,t-nf-.18,1.1)
                if q>.95 and t>=nr:tick(v,208,206,t-nr-.12,1.3)
        n_=int(np.interp(t,[a+.6,h+.4,cr+.4,nx+.4,nf+.3,nr+.4,fy+.4,sv],[0,1,2,3,4,5,6,7]));years(v,t,'7 TO 10' if t>tn else str(n_ if t<sv else 7),a+.35)
        LB(v,t,c['little'],c['never']-.03,'A LITTLE VIRUS','GOT IN',PNK);LB(v,t,c['never'],h-.03,'IT NEVER LEFT','',PNK);LB(v,t,h+.03,cr-.03,'IT HID','INSIDE THE CELLS',PNK);LB(v,t,cr+.03,nf-.03,'AND CREPT FROM','ONE TO THE NEXT',PNK);LB(v,t,nf+.03,nr-.03,'NO FEVER','',GRN);LB(v,t,nr+.0,fy-.03,'NO RASH','',GRN);LB(v,t,fy+.02,th-.03,'FOR YEARS','',VIO);LB(v,t,th+.05,dm-.03,'OFTEN 7 TO 10','YEARS LATER',VIO);LB(v,t,dm+.02,c['marks']-.03,'THE DAMAGE','SHOWS')
    elif t<c['temper']:                                            # marks slide
        a,b=c['marks'],c['temper'];v,p=vw(SFR,150,250,1.13);board(v,22,60,226,262,ss(t,a-.05,a+.12),'HIS MARKS');k=ss(t,a+.10,c['fall']+.12)
        if t>a+.10:
            for i,s in enumerate(('READING','WRITING','MATHS')):
                y=112+i*68;q=lp(.95,(.26,.20,.30)[i],cl(k*1.25-i*.12));txt(v,(38,y),s,VT(32),(40,30,70));v[y+32:y+48,38:232]=(196,186,170);x1=38+int(194*q);col=(40,176,110) if q>.7 else (236,168,50) if q>.42 else (226,66,70);v[y+32:y+48,38:x1]=col;v[y+32:y+35,38:x1]=tuple(min(255,c_+50) for c_ in col);v[y+30:y+50,x1-2:x1+2]=(40,30,60)
        LB(v,t,a+.04,b-.03,'HIS MARKS','FALL')
    elif t<c['sleep']:
        a,b=c['temper'],c['sleep'];im=desk(t,'x' if int(t*2.4)%2 else 'x2',1.2*math.sin(t*9)*ss(t,a,a+.2));q=(t-a-.10)/.8
        if 0<q<1.2:                                                # the page he can't read any more
            x,y=lp(196,330,q),276-190*q+190*q*q;an=np.arange(9)*.7+t*8;rr=13+3.5*np.sin(np.arange(9)*2.3);P=np.stack([x+rr*np.cos(an),y+rr*np.sin(an)],1).astype(np.int32);cv2.fillPoly(im,[P],(244,242,232));cv2.polylines(im,[P],True,(40,30,60),2)
            for j_ in(0,2,5):cv2.line(im,tuple(int(z_) for z_ in P[j_]),(int(x),int(y)),(170,170,190),1)
        v,p=vw(im,*keys(t,[(a,(152,214,1.30)),(b,(154,196,1.62))]));LB(v,t,a+.04,b-.03,'HE LOSES','HIS TEMPER')
    elif t<c['people']:                                            # awake at night
        a,b=c['sleep'],c['people'];k=(t-a)/(b-a);im=BD[blk(t+.4,'a','b',1.0) if k<.5 else 'c'].astype(float)*np.array([.40,.46,.82]);u=X-Y*.42-60+30*k;win=(np.mod(u,58)<50)&(u>0)&(u<116)&(np.mod(Y-30,96)<88)&(Y>30)&(Y<414);im[win]=im[win]*1.75+np.array([16,20,30]);im=dclip(im);R=cv2.getRotationMatrix2D((150,220),-9+2*k,1.12);im=cv2.warpAffine(im,R,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);v,p=vw(im,150,218,1.20+.08*k);LB(v,t,a+.04,b-.03,"HE CAN'T SLEEP",'',BLU)
    elif t<c['arms']:                                              # what people say
        a,b,d=c['people'],c['arms'],c['diff'];im=desk(t,blk(t,'u','ub'));v,p=vw(im,*keys(t,[(a,(150,226,1.20)),(b,(150,206,1.46))]))
        if t>d-.05:card(v,t-d+.05,"HE'S BEING",'DIFFICULT',300)
        LB(v,t,a+.02,d-.07,'AND PEOPLE SAY','')
    elif t<c['isnt']:                                              # gentle jerks: the line leaves its row, then his arms
        a,j,b=c['arms'],c['jerk'],c['isnt']
        if t<JB:
            k=(t-a)/(JB-a)
            def pen(pa):
                s_='EVERY WINDOW';n=int(1+k*11.5);txt(pa,(14,2),'THE CITY SLEEPS.',VT(32),(40,30,84));txt(pa,(14,62),s_[:n],VT(32),(40,30,84));x1,y1=16+13*n,80
                for m_,P in((4,[(66,78),(80,46),(96,30),(84,58),(74,84)]),(8,[(118,82),(140,60),(168,34),(150,96),(196,122)])):      # the pencil skids off the line
                    q=cl((k*11.5+1-m_)/1.6)
                    if q>0:
                        P=np.array(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,q*L[-1],24);Q_=np.stack([np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])],1).astype(np.int32);cv2.polylines(pa,[Q_],False,(64,54,100),2)
                        if q<1:x1,y1=Q_[-1]
                x1,y1=int(x1),int(y1);cv2.line(pa,(x1+3,y1+5),(x1+20,y1+34),(60,20,30),8);cv2.line(pa,(x1+3,y1+5),(x1+20,y1+34),(214,60,50),5);cv2.line(pa,(x1,y1),(x1+4,y1+7),(240,214,170),4);pa[max(0,y1-1):y1+1,x1-1:x1+1]=(30,20,40)
            im=backv(t,pen=pen);v,p=vw(im,152,206,1.18+.06*k)
        else:
            def bump(t0):return cl(1-abs(t-t0)/.13)
            e=max(bump(JB+.22),bump(j+.36));im=desk(t,'j1' if e>.55 else 'j2' if e>.05 else 'j0');v,p=vw(im,150,208,1.40)
        LB(v,t,a+.04,b-.03,'THEN HIS ARMS','BEGIN TO JERK')
    elif t<c['thats']:
        a,b=c['isnt'],c['bad'];im=desk(t,blk(t,'j0','db',9));v,p=vw(im,*keys(t,[(a,(150,208,1.40)),(c['thats'],(150,190,1.70))]));bx=card(v,1,'BAD','BEHAVIOUR',300)
        if t>b-.12:cross(v,t-b+.12,*bx)
    elif t<c['rare']:                                              # the real reason, and its name
        a,s,b=c['thats'],c['called'],c['rare'];z=keys(t,[(a,(140,262,1.02)),(a+.5,(BC[0],BC[1]+4,1.30)),(b,(BC[0],BC[1]-4,1.42))]);v,p=hv(t,*z,sick=.36+.14*ss(t,a,b));x,y=p(*BC);LB(v,t,a+.04,s-.03,"THAT'S","HIS BRAIN",BLU);LB(v,t,s+.02,b-.03,"IT'S CALLED",'',PNK,40)
        if t>c['called']+.40:
            q=ss(t,s+.40,s+.55);w,h=150,int(58*q);y0=80+(58-h)//2;x0=26;v[y0+4:y0+h+4,x0+4:x0+w+4]=(10,8,24);v[y0-2:y0+h+2,x0-2:x0+w+2]=(255,250,236);v[y0:y0+h,x0:x0+w]=(196,34,92)
            if q>.95:
                big=np.zeros((40,120,3),np.uint8);txt(big,(60,20),'SSPE'[:1+int((t-s-.5)*12)],VT(48),(255,255,255),'mm');k=cv2.resize((big[...,0]>127).astype(np.uint8),None,fx=1.4,fy=1.4,interpolation=0)>0;w_=v[81:81+k.shape[0],17:17+k.shape[1]];w_[k]=(255,250,240)
    elif t<c['so']:                                                # rare, and an empty place on the shelf
        a,k_,b=c['rare'],c['cure'],c['so'];v,p=vw(SH['bg'],*keys(t,[(a,(150,250,1.14)),(k_,(150,252,1.2)),(b,(146,262,1.55))]));P=np.array([p(*q) for q in SH['gap']]);d=int(t*14)
        for i in range(4):
            u,w=P[i],P[(i+1)%4];n=max(2,int(np.hypot(*(w-u))/9))
            for j in range(n):
                if (j+d//2)%2:a_,b_=u+(w-u)*j/n,u+(w-u)*(j+.8)/n;ln(v,a_,b_,(40,20,70),4);ln(v,a_,b_,(255,210,96),2)
        LB(v,t,a+.04,k_-.02,"IT'S RARE",'',VIO);LB(v,t,k_+.03,b-.03,"THERE'S NO CURE",'YET')
    elif t<c['dont']:                                              # skills he had
        a,l,h,b=c['so'],c['losing'],c['had'],c['dont'];im=desk(t,blk(t,'u','ub'));v,p=vw(im,*keys(t,[(a,(150,207,1.16)),(b,(150,197,1.24))]))
        for i,s in enumerate(('READ','WRITE','COUNT','DRAW')):
            q=ss(t,l-.10+i*.36,l+.16+i*.36);x,y=(18,142)[i%2],(306,354)[i//2];dy=int(26*q*q);w=110;col=np.array([246,241,226])*(1-q)+np.array([112,110,132])*q;y+=0;v[y+4:y+42,x+4:x+w+4]=(v[y+4:y+42,x+4:x+w+4]*.45).astype(np.uint8);v[y-2:y+40,x-2:x+w+2]=(24,18,40);v[y:y+38,x:x+w]=col.astype(np.uint8);txt(v,(x+36,y+20),s,VT(32),(34,26,60) if q<.5 else (70,68,90),'lm')
            if q<.5:P=[(x+10,y+20),(x+16,y+27),(x+28,y+11)];cv2.polylines(v,[np.array(P,np.int32)],False,(30,160,100),4)
            else:cv2.line(v,(x+11,y+20),(x+27,y+20),(70,68,90),4)
        LB(v,t,a+.04,b-.03,'LOSING SKILLS','HE ALREADY HAD',y=28)
    elif t<c['get']:                                               # the doctor comes down to his height
        a,b=c['dont'],c['get'];im=CL['bg'].copy();q=ss(t,a-.05,a+.35);k='k%d'%(int(t*2.4)%2);paste(im,CL[k],0,lp(-60,0,q));paste(im,CL[blk(t,'g1' if t<a+.45 else 'gs','gb' if t<a+.45 else 'gsb')]);v,p=vw(im,*keys(t,[(a,(142,268,1.14)),(b,(136,300,1.24))]));LB(v,t,a+.04,b-.03,"DON'T PUNISH HIM",'',GRN,40)
    elif t<c['prev']:                                              # brain wave test
        a,b=c['get'],c['prev'];im=EG['bg'].copy();P=[]
        for i,(x,y) in enumerate(EG['pts']):
            q=bez([(x,y),(x+(x-110)*.25,y-34),(196+3*i,196),(206+2*i,160)],16).astype(np.int32);P.append((q,[(240,90,90),(250,190,70),(90,210,140),(90,170,240),(200,120,230)][i%5]))
        paste(im,EG[blk(t,'e','eb',1.4)])
        for q,co in P:cv2.polylines(im,[q],False,(26,16,50),3);cv2.polylines(im,[q],False,co,1)
        x0,y0,x1,y1=58,40,240,168;im[y0-6:y1+7,x0-6:x1+7]=(26,16,50);im[y0-4:y1+5,x0-4:x1+5]=(212,216,232);im[y0:y1,x0:x1]=(6,22,30);im[y0:y1:14,x0:x1]=(12,44,52);im[y0:y1,x0:x1:16]=(12,44,52)
        for r in range(5):
            xs=np.arange(x0+3,x1-3);T_=t-(x1-xs)/90.;y=y0+16+r*24+3.2*np.sin(T_*(21+r*2)+r)+2.4*np.sin(T_*34+r*2)-9*np.exp(-(((T_*1.05)%1-.5)/.045)**2)*(1 if r%2 else -.8);cv2.polylines(im,[np.stack([xs,y],1).astype(np.int32)],False,[(110,240,190),(250,210,110),(130,200,255)][r%3],1)
        v,p=vw(im,*keys(t,[(a,(150,232,1.14)),(b,(148,226,1.22))]));LB(v,t,a+.03,b-.03,'GET HIS BRAIN','CHECKED',GRN);tick(v,226,300,t-c['chk']-.02,1.4)
    elif t<c['uae']:                                               # the shield: it never gets in
        a,m_,n_,b=c['prev'],c['nom'],c['noss'],c['uae'];cam=keys(t,[(a,(322,560,.60)),(m_,(300,470,.86)),(b,(322,560,.52))]);k=ss(t,a+.12,c['prv']+.25);v,p=city(t,*cam,lambda q:1.);z=cam[2]
        for i,s in enumerate(SOM):shield(v,*p(*s[:2]),s[2]*z*2.05,t,k)
        for i,(t0,j,an) in enumerate(((c['prv']+.05,1,-2.5),(m_-.12,2,3.0),(m_+.30,3,-.5),(n_-.05,1,-.9),(n_+.35,4,2.5))):
            q=(t-t0)/.36;s=SOM[j];x1,y1=p(*s[:2]);R=s[2]*z*2.05;hx_,hy=x1+R*math.cos(an),y1+R*math.sin(an);dx,dy=math.cos(an),math.sin(an)
            if 0<q<1:virus(v,hx_+dx*170*(1-q)+20*(1-q),hy+dy*170*(1-q),26,t+i)
            elif 1<=q<3:w=q-1;virus(v,hx_+dx*70*w-dy*34*w,hy+dy*70*w+dx*34*w+16*w*w,26*(1-.25*w),t*2+i,al=1-w/2);hit(v,hx_,hy,(q-1)*.36)
        LB(v,t,a+.04,m_-.03,'BUT WE CAN','PREVENT IT',GRN);LB(v,t,m_+.0,n_-.02,'NO MEASLES','',GRN);LB(v,t,n_+.0,b-.03,'NO MEASLES','NO SSPE',GRN)
    elif t<c['two']:                                               # twelve months, eighteen months
        a,b=c['uae'],c['two'];bg=VB;im=bg.copy();q=BB['p0'];y=int(74+2*math.sin(t*2.2));m=q['m'][:520-y];im[y:][m]=q['im'][:520-y][m];v,p=vw(im,*keys(t,[(a,(150,262,1.13)),(b,(150,258,1.18))]))
        for i,(n,t0) in enumerate((('12',c['m12']),('18',c['m18']))):
            u=ss(t,c['vac']-.05+i*.12,c['vac']+.12+i*.12)
            if u<=0:continue
            x,yy=(16,140)[i],int(lp(-120,28,u));w,h=114,96;on=t>=t0;k=1 if on else 0;y0=max(0,yy)
            if yy+h>4:
                v[y0+5:yy+h+5,x+5:x+w+5]=(v[y0+5:yy+h+5,x+5:x+w+5]*.45).astype(np.uint8);v[max(0,yy-2):yy+h+2,x-2:x+w+2]=(24,18,40);v[y0:yy+h,x:x+w]=(250,244,228);
                if yy>=0:
                    v[yy:yy+22,x:x+w]=(30,160,130) if on else (150,146,170)
                    for r_ in(24,w-24):v[yy-5:yy+7,x+r_-2:x+r_+2]=(60,60,90)
                    if on:e=1+.25*math.exp(-(t-t0)*14);txt(v,(x+w//2,yy+44),n,VT(48),(30,26,60),'mm');txt(v,(x+w//2,yy+76),'MONTHS',VT(32),(90,70,110),'mm')
                    else:txt(v,(x+w//2,yy+58),'...',VT(48),(170,160,176),'mm')
            if on:tick(v,x+w-14,yy+h-2,t-t0-.08,1.25)
        LB(v,t,a+.04,b-.03,'IN THE UAE','THE VACCINE COMES',GRN)
    elif t<c['cls']:                                               # two small injections
        a,b=c['two'],c['cls'];v,p=vw(VB,150,250,1.14)
        for i in range(2):
            t0=a+.02+i*.24;u=ss(t,t0,t0+.18);d=1-.10*ss(t,t0+.24,t0+.5);x=(88,184)[i];y=lp(-160,196,u)+3*math.sin(t*4+i);st(v,SY_,x+5,y+6,.80,rot=(-9,9)[i],tint=(.15,.1,.2),al=.4);st(v,SY_,x,y,.80,rot=(-9,9)[i]);
            if t>t0+.30:plaster(v,x+(-10,10)[i],330,.62*(1+.3*math.exp(-(t-t0-.30)*12)),rot=(-18,18)[i])
        LB(v,t,a+.04,b-.03,'TWO SMALL','INJECTIONS',GRN)
    else:                                                          # everybody remembers
        a,b=c['cls'],LOOP;im=KL['bg'].copy()
        for n,(x,z,i,S_) in enumerate(KL['seat']):
            t0=a+.06+(.0 if i==0 else .05+.055*((n*5)%11));s=0 if t<t0 else (1 if int(t*3.4+n*.7)%2 else 2);paste(im,S_[s],0,-3 if t0<t<t0+.12 else 0)
        dust(im,t);v,p=vw(im,*keys(t,[(a,(150,262,1.14)),(b,(146,300,1.34))]));LB(v,t,a+.04,b-.03,'A WHOLE CLASS','THAT REMEMBERS',GRN)
    if any(abs(t-c[k])<.14 for k in CUTL) or abs(t-LOOP)<.14:v=cuts(v,t,C,CUTL+[LOOP])
    return np.ascontiguousarray(v)
def _vb():
    """nursery wall for the vaccine: mint stripes, bunting shapes"""
    n=noise(H,W,10,7);v=.56+.05*n+.07*((np.floor(X/25)%2))-.12*(Y/H);return rp(v,hx('1c5a5c 2f7c78 4e9e92 7cc0ae aedcc8 dcf2e4'))
VB=_vb()
if __name__=='__main__':main('sleepvirus',frame,DUR,sys.argv)
