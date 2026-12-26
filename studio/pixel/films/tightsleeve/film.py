"""De Quervain: two thumb tendons in one tight sleeve."""
import sys,pickle,math;sys.dont_write_bytecode=True
sys.path[:0]=['/home/claude/px','/home/claude/px/vid/emptyroad']
from kit import *
import kit
from facepe import paint,LP
D='/home/claude/px/vid/tightsleeve/';A=D+'a/';pk=lambda n:pickle.load(open(A+n+'.pkl','rb'))
_X,_Y=X_,Y_;BT=np.tile(B8+.5,(66,38))[:H,:W];OL=(14,8,22);LB=kit.LB
ORA=(255,150,40);YEL=(255,226,110);RD=(255,74,88);MNT=(90,240,180);CRM=(250,240,220)
FK=pk('fink');SP=pk('splint');AN=pk('anat');FACE=pk('face')
def paste(im,a,m,x,y,shadow=0,clip=None,flip=False):
    """paste sprite a with mask m, its top-left at x,y"""
    if flip:a=a[:,::-1];m=m[:,::-1]
    x,y=int(round(x)),int(round(y));h,w=m.shape;x0,y0=max(0,x),max(0,y);x1,y1=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    a=a[y0-y:y1-y,x0-x:x1-x];m=m[y0-y:y1-y,x0-x:x1-x];d=im[y0:y1,x0:x1]
    if shadow:
        sm=np.zeros_like(m);sm[shadow:,shadow:]=m[:-shadow,:-shadow];k=sm&~m;d[k]=(d[k]*.55).astype(np.uint8)
    d[m]=a[m]
# ---------------- night cot, baby, her two hands
_v=.56+.09*np.sin((_X*.6+_Y*.8)/27+2.2*noise(H,W,5,3))+.03*noise(H,W,2,5)-.30*np.clip(np.hypot((_X-90)/230,(_Y-170)/300)-.3,0,1.2)
SHEET=ramp(np.clip(_v,0,.99),hx('101c44 1a2e62 26447e 345c98 4a78ae 6c96c2 94b6d4 bcd4e6'),.85).astype(np.uint8)
for _i,_y in enumerate(range(10,530,48)):
    for _x in range(-8+(_i%2)*28,320,58):
        cv2.circle(SHEET,(_x,_y),5,(244,212,130),-1);cv2.circle(SHEET,(_x+3,_y-2),4,tuple(int(q) for q in SHEET[min(H-1,_y+10),min(W-1,max(0,_x+10))]),-1)
_k=((_X*.8+_Y*.5)%170<50)&(BT<.45);SHEET[_k]=np.clip(SHEET[_k]*.72+np.array([255,196,120])*.28,0,255).astype(np.uint8)
def rails(im):
    for y in (0,496):
        im[y:y+24]=ramp(np.clip(.78-.022*np.abs(_Y-y-9),0,.99),hx('2a1414 5a3428 8a5a3c b8845a dcae80 f6d6a8'),.7)[y:y+24];im[y+23 if y==0 else y]=(20,10,16)
_o=pickle.load(open('/home/claude/px/vid/chalknappy/a/baby.pkl','rb'));_P=dict(_o['PAL'])
_P[42]=hx('4a2a08 744610 a0661a c88828 e6aa3c f8c85e fede8c');_P[43]=hx('0a332c 13574a 1f7a68 34a08a 68c8b0 b4ecd8 e8fff6')
def _bc(d):
    pid,v=d['pid'],d['v']/255.;im=np.zeros((H,W,3),np.uint8)
    for i,p in _P.items():
        k=pid==i
        if k.any():p=np.asarray(p);im[k]=p[np.clip(np.floor(np.clip(v[k],0,.999)*len(p)+(BT[k]-.5)*.75),0,len(p)-1).astype(int)]
    m=pid!=255;ys,xs=np.nonzero(m);return im[ys.min():ys.max()+1,xs.min():xs.max()+1],m[ys.min():ys.max()+1,xs.min():xs.max()+1]
BBY=[_bc(d) for d in _o['wide'][1::2]]
BH,BW=BBY[0][1].shape
def lit(a):return np.clip(a*np.array([1.1,1.09,1.07])+5,0,255).astype(np.uint8)
def cot(t):
    """the wrapped baby asleep in the cot, no hands"""
    im=SHEET.copy();a,m=BBY[int(t*2)%len(BBY)];sc=146/BW;bh,bw=int(BH*sc),146
    a=cv2.resize(a,(bw,bh),interpolation=0);m=cv2.resize(m.astype(np.uint8),(bw,bh),interpolation=0).astype(bool);bx=150-bw//2;by=112+int(1.5*math.sin(t*2.8))
    k=np.zeros((H,W),bool);paste(k,m,m,bx+10,by+16);im[k]=(im[k]*.52).astype(np.uint8);paste(im,a,m,bx,by);rails(im);return im
SH={k:pk('s_'+k) for k in('lift','near','close','safe','crad')};SYR=pk('syr');SCM=pk('scaph')
def mb(n,k,pain=0.,t=0.,r=26):
    """mother and baby: shot n at step k (0..1); returns picture and points (thumb base, thumb tip, first finger joint, baby's head, thumb root)"""
    L=SH[n];o=L[int(round(cl(k)*(len(L)-1)))];im=o['im'].copy();q=o['pt'];up=dict(close=15,near=7).get(n,5);pt=[(q[0][0]-2,q[0][1]-up)]+q[1:]      # the thumb edge of the wrist
    if pain>0:glow(im,*pt[0],pain,t,r)
    return im,pt
def ell_(v,p,pt,q):
    """yellow L drawn along her thumb and first finger"""
    if q<=0:return
    a,b,c_=[np.array(p(*pt[i])) for i in(1,4,2)];I=lambda z:tuple(int(round(u)) for u in z);b=b+np.array([3,5]);a2=b+(a-b)*min(1,q*2);c2=b+(c_-b)*cl(q*2-1)
    for w,col in((8,(20,10,6)),(4,YEL)):
        cv2.line(v,I(b),I(a2),col,w)
        if q>.5:cv2.line(v,I(b),I(c2),col,w)
def glow(im,x,y,k,t,r=26):
    """orange ache: a soft dithered disc and short rays, no full-screen change"""
    if k<=0:return
    x,y=int(x),int(y);d=np.hypot(_X[:im.shape[0],:im.shape[1]]-x,_Y[:im.shape[0],:im.shape[1]]-y)
    rr=r*(.85+.15*math.sin(t*9));q=(BT<np.clip(1-d/rr,0,1)*1.5*k);im[q]=(im[q]*.35+np.array(ORA)*.65).astype(np.uint8)
    q=(d<rr*.32*k)&(BT<.6);im[q]=(255,214,90)
    for i in range(7):
        a=i*.9+.3;r0=rr*.95;r1=r0+9*k+2*math.sin(t*12+i)
        p=(int(x+r0*math.cos(a)),int(y+r0*math.sin(a)));q_=(int(x+r1*math.cos(a)),int(y+r1*math.sin(a)));cv2.line(im,p,q_,(60,16,6),4);cv2.line(im,p,q_,YEL,2)
# ---------------- her face
FBG=ramp(np.clip(.22+.05*noise(H,W,22,8)+.42*np.exp(-((_X-48)**2+(_Y-160)**2)/(2*96**2))-.05*((_X%58)<3),0,.99),hx('0b0a20 17163c 262458 3c3670 584e84 8a7490 c49c90 f0cc94'),.9).astype(np.uint8)
_fc={}
def face(t,eye=1.,worry=.8,o=0.,shake_=0):
    i=int(round(cl(o)*4));q=(i,round(eye,1),round(worry,1))
    if q not in _fc:
        d=FACE[i];P=d['P'];a=paint(d['im'],P,d['face'],eye,worry,(0,-.02),1.,0.,0.,0.,0.,0.);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045);mx,my=-.0075,.6985;u=(x-mx)/.0262
        if i>0:
            z_=i/4.;bot=my-.0004-.0100*z_*np.clip(1-np.abs(u)**2.3,0,1)**.65;z=sk&(np.abs(u)<.9)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y>my-.0034)&(np.abs(u)<.7)]=(238,230,218)
        _fc[q]=a
    a=_fc[q];m=FACE[i]['m'];im=FBG.copy();dx=shake_;s=np.roll(m,dx,1);a=np.roll(a,dx,1);ol=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(12,6,18);im[s]=a[s];return im
# ---------------- under the skin
BG=ramp(np.clip(.30+.10*noise(H,W,20,11)+.05*noise(H,W,4,12)-.25*np.clip(np.hypot((_X-150)/220,(_Y-250)/300)-.3,0,1),0,.99),hx('07101c 0c1a2c 142a40 1e3c54 2c5266 3e6a78'),.9).astype(np.uint8)
_sk=AN['skin']['m'];_edge=_sk&~(cv2.erode(_sk.astype(np.uint8),np.ones((5,5)))>0)
_sd=cv2.distanceTransform(_sk.astype(np.uint8),cv2.DIST_L2,5)
GH=BG.copy();_k=_sk&(BT<np.clip(.72-_sd/34,.14,.72));GH[_k]=(GH[_k]*.35+np.array([214,120,100])*.65).astype(np.uint8);GH[_edge]=(248,190,160)
PX=AN['pts']
def anatomy(t,slide=0.,thick=0.,sore=0.,dissolve=1.,ten_in=1.,sl_in=1.,drag=False,open_=False,glide_mark=True):
    """slide: distance in cm that the tendons have travelled; thick 0..1"""
    im=GH.copy();b=AN['bone'];im[b['m']]=b['im'][b['m']]
    j=int(round(thick*3));tn=AN['ten'][j];s=AN['slv'][j] if not open_ else AN['open']
    k=tn['m']&(tn['z']>b['z']-.08)
    if ten_in<1:k&=(tn['y']<-9+ten_in*17)
    col=tn['im'].astype(float)
    ph=(tn['s']+slide)%1.15;stripe=(ph<.30)&~tn['e'];col[stripe]*=(.86,.77,.81)
    hi=(ph>=.30)&(ph<.42)&~tn['e'];col[hi]=np.minimum(255,col[hi]*1.18)
    fib=(np.abs(((tn['ang']*2.6)%1)-.5)<.09)&~tn['e'];col[fib]*=.86
    if sore>0:
        q=np.exp(-((tn['y']+.9)/2.3)**2)*sore;red=(BT[:520,:300]<q*.85)&~tn['e'];col[red]=col[red]*.35+np.array([236,70,40])*.65
    im[k]=col[k].astype(np.uint8)
    if sl_in>0:
        dy=int((1-sl_in)*-90);sm=np.roll(s['m'],dy,0);si=np.roll(s['im'],dy,0).astype(float);se=np.roll(s['e'],dy,0);yy=np.roll(s['y'],dy,0);zz=np.roll(s['zz'],dy,0)
        fr=sm&(np.roll(s['z'],dy,0)>b['z']-.08) if dy==0 else sm
        band=(((yy+.06*zz)%.36)<.09)&~se;si[band]*=.72
        rim=(yy<Y0+.2)|(yy>Y1-.2);si[rim&~se]=np.minimum(255,si[rim&~se]*1.25)
        if thick>0:
            q=(BT[:520,:300]<thick*.55)&~se&~rim;si[q]=si[q]*.45+np.array([170,120,190])*.55
        see=fr&k&~rim&~se&(BT[:520,:300]<lp(.56,.22,thick))     # the cords show through the wall
        sh=np.zeros_like(fr);sh[5:,4:]=fr[:-5,:-4];sh&=~fr;im[sh]=(im[sh]*.55).astype(np.uint8)
        solid=fr&~see;im[solid]=si[solid].astype(np.uint8)
        if not open_ and dy==0:        # the strap is anchored to the bone on its back edge
            L=np.where(fr.any(1),fr.argmax(1),999)
            for yv in (PX['hi'][1]+8,PX['lo'][1]-9):
                yv=int(yv);x=int(L[yv])
                if x<999:
                    cv2.line(im,(x-13,yv+2),(x+2,yv),(8,30,40),8);cv2.line(im,(x-13,yv+2),(x+2,yv),(96,200,184),4)
                    cv2.circle(im,(x-13,yv+2),5,(8,30,40),-1);cv2.circle(im,(x-13,yv+2),3,(214,248,236),-1)
    return im
Y0,Y1=-1.65,.35
def arrows(v,p,t,d,k=1.):
    """chevrons beside the cords showing which way they slide"""
    for i in range(3):
        q=(t*1.3+i/3)%1;u=q if d>0 else 1-q
        x,y=p(PX['mid'][0]+30,lp(PX['mid'][1]+60,PX['mid'][1]-80,u));x,y=int(x),int(y)
        pts=np.array([(x-9,y+7*d),(x,y-4*d),(x+9,y+7*d)],np.int32)
        cv2.polylines(v,[pts],False,(20,10,6),7);cv2.polylines(v,[pts],False,YEL,3)
def gauge(v,g,lifts,y=28):
    """GLIDE bar + lift counter, top left"""
    v[y-2:y+48,8:184]=(12,10,24);v[y-2:y,8:184]=CRM;v[y+48:y+50,8:186]=(4,4,8)
    txt(v,(14,y+12),'GLIDE',VT(32),CRM,'lm');txt(v,(178,y+12),f'LIFT {lifts}',VT(32),(160,200,220),'rm')
    col=MNT if g>.66 else (255,190,80) if g>.38 else RD
    v[y+28:y+42,14:178]=(40,30,56);n=int(round(g*20))
    for i in range(n):v[y+29:y+41,15+i*8:21+i*8]=col
def inset(v,t,thick,drag,x=200,y=108,r=52):
    """cross-section of the tunnel: bone below, two tendons, one wall"""
    s=4;n=r*2+10;c=n//2
    im=np.zeros((n,n,3),np.uint8);X,Yg=np.meshgrid(np.arange(n)-c,np.arange(n)-c);d=np.hypot(X,Yg);bt=BT[:n,:n]
    im[:]=(22,26,52);nz=noise(n,n,3,21)
    bone=Yg>22+X**2/150.;bv=np.clip(.72-(Yg-22)/90+.10*nz,0,.99);bb=ramp(bv,hx('5c4038 80604c a48262 c4a47e dcc49c eedcb8 f8ecd2'),.9).astype(np.uint8);im[bone]=bb[bone]
    edge=bone&~np.roll(bone,1,0);im[edge]=(30,14,20)
    cy=2;ro_x=33+11*thick;ro_y=26+10*thick;ri_x=25-6*thick;ri_y=18-5*thick
    out=(X/ro_x)**2+((Yg-cy)/ro_y)**2;inn=(X/ri_x)**2+((Yg-cy)/ri_y)**2
    wall=(out<1)&(inn>1)&(Yg<30)
    wv=np.clip(.55-.3*(X+Yg-cy)/80+.14*nz+.12*(((np.sqrt(out)*9)%1)<.3),0,.99);wc=ramp(wv,hx('0c3440 114c58 196872 26888c 3aa8a2 62c4b4 94dcc8 c4eedc'),.9).astype(np.uint8);im[wall]=wc[wall]
    if thick>0:
        q=wall&(bt<thick*.5);im[q]=(im[q]*.4+np.array([170,120,190])*.6).astype(np.uint8)
    lum=(inn<=1)&(Yg<30);im[lum]=(64,28,48)
    j=int(2*math.sin(t*26)) if drag and int(t*7)%2 else 0
    sw=1+.12*thick
    for tx,ty,tr,sh_ in ((-10+4*thick,4+j,11.5*sw*(1-.12*thick),0),(11-4*thick,3-j,9.5*sw*(1-.12*thick),1)):
        dd=np.hypot(X-tx,(Yg-ty)*1.05);k=dd<tr
        tv=np.clip(.82-.34*((X-tx)+(Yg-ty))/tr+.16*(noise(n,n,2,31+sh_)),0,.99);tc=ramp(tv,hx('4e2a38 784652 a46a6a c89088 e0b0a0 f0ccb8 f8e2d2 fff2e6'),.9).astype(np.uint8);im[k]=tc[k];im[(dd<tr+1.2)&~k]=(30,8,18)
    for o in (out,inn):
        m=o<1;e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1))&(Yg<30);im[e]=(6,24,30)
    cir=d<r;roi=v[y-c:y-c+n,x-c:x-c+n];roi[(d<r+5)]=(14,8,22);roi[(d<r+3)]=CRM;roi[cir]=im[cir]
    txt(v,(x,y+r+14),'CUT ACROSS',VT(32),CRM,'mm',(14,8,22))
# ---------------- calendar chip
def calendar(v,t,t0,x=182,y=28):
    a=ss(t,t0,t0+.2);x=int(lp(280,x,a))
    if x>=VW:return
    cv2.rectangle(v,(x+3,y+3),(x+79,y+71),(6,6,10),-1);cv2.rectangle(v,(x,y),(x+76,y+68),CRM,-1);cv2.rectangle(v,(x,y),(x+76,y+20),(200,52,66),-1)
    txt(v,(x+38,y+11),'WEEK',VT(32),(255,240,236),'mm');txt(v,(x+38,y+44),'6',VT(64),(30,20,40),'mm')
    for i in (14,62):cv2.rectangle(v,(x+i-2,y-5),(x+i+2,y+5),(120,120,140),-1)
    if t>t0+.3:
        q=cl((t-t0-.3)/.4);cv2.ellipse(v,(x+38,y+44),(19,19),-90,0,int(360*q),(214,40,50),3)
# ---------------- test
FKBG=ramp(np.clip(.40+.05*noise(H,W,16,41)-.25*np.clip(np.hypot((_X-150)/220,(_Y-250)/280)-.25,0,1)+.02*noise(H,W,2,42),0,.99),hx('08201e 10342e 1a4a40 286254 3a7c68 58987e 80b496'),.9).astype(np.uint8)
def finkel(t,k,pain=0.):
    im=FKBG.copy();i=int(round(cl(k)*3));o=FK[i];x,y=-22,0
    x=-44;paste(im,o['im'],o['m'],x,y,shadow=8)
    if pain>0:glow(im,o['sty'][0]+x,o['sty'][1]+y,pain,t,22)
    return im,(o['sty'][0]+x,o['sty'][1]+y),(o['tip'][0]+x,o['tip'][1]+y)
# ---------------- splint and night
def night(t,m_):
    im=ramp(np.clip(.30+.06*noise(H,W,18,51)+.30*np.exp(-((_X-68)**2+(_Y-70)**2)/(2*80**2)),0,.99),hx('060818 0c1230 141e48 1e2e62 2c427c 4a62a0'),.9).astype(np.uint8)
    for i in range(34):
        x=(i*83)%292+4;y=(i*47)%200+8
        if (int(t*2.5)+i)%6:im[y:y+2,x:x+2]=(236,240,255)
    mx,my=64,int(lp(230,78,m_));d=np.hypot(_X-mx,_Y-my);k=(d<23)&(np.hypot(_X-mx-11,_Y-my+7)>20);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=(40,40,70);im[k]=(250,236,170)
    q=k&(BT<.3);im[q]=(232,206,130)
    bl=_Y>lp(452,448,0)+6*np.sin(_X/40.);bv=np.clip(.55+.14*np.sin(_X/17.+_Y/29.)-(_Y-450)/220,0,.99);bb=ramp(bv,hx('1a1038 2c1c58 442e78 5e4496 7c62b0'),.9).astype(np.uint8);im[bl]=bb[bl]
    return im
def splinted(t,on,m_=1.):
    im=night(t,m_);o=SP['bare'];paste(im,o['im'],o['m'],0,0,shadow=7,flip=True)
    if on>0:
        a=SP['on'];diff=(a['im']!=o['im']).any(-1)&a['m'];lim=int(lp(520,0,on));k=diff.copy();k[:lim]=False
        paste(im,a['im'],k,0,0,flip=True)
        if 0<on<1:cv2.line(im,(60,max(lim,0)),(240,max(lim,0)),(230,248,255),2)
    return im
# ---------------- x-ray of a fall
def xr(t):
    b=AN['bone'];g=(b['im']@np.array([.3,.59,.11]))/255.
    im=ramp(np.clip(.05+.02*noise(H,W,3,61),0,.99),hx('04080c 08121a 102430'),.9).astype(np.uint8)
    s=AN['skin']['m'];im[s]=ramp(np.clip(.16+.04*noise(H,W,6,62),0,.99),hx('081018 0e1c28 162c3a 203c4c'),.9)[s]
    q=ramp(np.clip(g*.9+.06,0,.99),hx('12242e 1c3640 2a4c56 3c666e 54828a 72a0a4 94bcbc b8d6d2 dcece6 f8fffa'),.9);im[b['m']]=q[b['m']];im[b['m']&b['e']]=(150,206,206)
    return im
C,DUR=cues('tightsleeve',dict(head=('he cant',0,-.05),how=('so how',0,-.08),fall=('she didnt',0,-.1),every=('every time',0,-.08),thumbs=('thumbs out',0,-.05),burn=('it burns',0,-.05),base=('right at',0,-.05),
 look=('look under',0,-.1),two=('two cords',0,-.08),slide=('they slide',0,-.05),one=('one short',0,-.1),strap=('strapped',0,-.05),lift=('lift him',0,-.1),put=('put him',0,-.08),
 sore=('the cords get',0,-.1),grows=('the sleeve grows',0,-.06),some=('and something',0,-.05),drag=('has to drag',0,-.1),check=('check',0,-.3),hold=('hold her',0,-.06),tip=('tip the',0,-.08),bites=('if it',0,-.06),dq=('thats',0,-.06),
 xray=('it usually',0,-.08),rest=('it needs',0,-.06),change=('change the',0,-.3),splint=('and splint',0,.18),night=('above all',0,-.05),still=('still sore',0,-.12),inj=('a steroid',0,-.06),surg=('surgery',0,-.08),fell=('but if',0,-.08),brk=('think of',0,-.05),heavy=('hell only',0,-.1),give=('give her',0,-.08)),tail=1.0)
c=C;LOOP=DUR-.40
def lifts(t):
    n=0
    for a in (c['lift']+.1,c['put']+.75,c['sore']+.5,c['grows']+.4,c['some']+.2,c['drag']):
        if t>=a:n+=1
    return n
def glide(t):return 1-.7*ss(t,c['grows'],c['drag']+.3)
def travel(t):
    """how far the cords have slid (cm)"""
    s=1.6*ss(t,c['two']+.4,c['slide'])-1.6*ss(t,c['slide'],c['slide']+.6)+1.2*ss(t,c['slide']+.6,c['one'])
    s+=1.7*ss(t,c['lift']+.1,c['lift']+.9)-1.7*ss(t,c['put']+.15,c['put']+1.0)
    if t>c['put']+1.0:s+=.9*math.sin((t-c['put']-1.0)*5)*(1-ss(t,c['sore']+.6,c['grows']))
    if t>c['grows']:                                     # catch and jerk
        u=(t-c['grows'])*2.2;s+=.8*(math.floor(u)+ss(u%1,.62,.95))
    return s
def mini(v,t,up,x=182,y=26):
    """little window: what she is doing"""
    w,_=mb('lift',up);q=cv2.resize(w[90:450,40:300],(78,108),interpolation=0)
    v[y-3:y+111,x-3:x+81]=(14,8,22);v[y-2:y+110,x-2:x+80]=CRM;v[y:y+108,x:x+78]=q
def anat_view(t,cam,**k):
    k.setdefault('slide',travel(t));im=anatomy(t,**k);return view(im,*cam)
def mouth_sparks(v,p,t,k):
    if k<=0:return
    for (x,y) in (PX['lo'],PX['hi']):
        X,Yv=p(x+14,y);ph=int(t*7)
        for i in range(5):
            if (i+ph)%2:continue
            a=-1.2+i*.6;r=8+5*((ph+i)%3);q0=(int(X+r*math.cos(a)),int(Yv+r*math.sin(a)));q1=(int(X+(r+9)*math.cos(a)),int(Yv+(r+9)*math.sin(a)))
            cv2.line(v,q0,q1,(60,16,6),4);cv2.line(v,q0,q1,ORA if i%2 else YEL,2)
def needle(v,p,t,q):
    """the syringe slides in, its needle tip rests at the sleeve, the plunger goes down"""
    tx,ty=p(PX['mid'][0]+8,PX['mid'][1]+2);off=lp(120,0,ss(q,0,.5));a,m=SYR['f'][int(9*ss(q,.55,1.25))];X0,Yo=int(tx+off*.72-SYR['tip'][0]),int(ty-off*.70-SYR['tip'][1])
    paste(v,a.astype(np.uint8),m,X0,Yo,shadow=4)
    if q>.55:
        for i in range(8):
            g_=i*2.4;r_=3+20*((q*1.3+i/8)%1);x,y=int(tx+r_*math.cos(g_)*.8),int(ty+r_*math.sin(g_)*1.3);cv2.circle(v,(x,y),3,(20,40,60),-1);cv2.circle(v,(x,y),2,(214,240,255),-1)
def crack():
    """thin jagged break across the waist of the scaphoid: points from edge to edge of the bone"""
    ys,xs=np.nonzero(SCM);P=np.stack([xs,ys],1).astype(float);c0=P.mean(0);u=np.linalg.svd(P-c0,full_matrices=False)[2][0];n=np.array([-u[1],u[0]]);k=np.abs((P-c0)@u)<2.;h=(P[k]-c0)@n;a,b=h.min(),h.max();w=np.array([0,1.8,-1.2,2.2,-.6,1.9,-1.4,1.2,0]);return np.array([c0+n*lp(a,b,i/8)+u*w[i] for i in range(9)]),c0
CRK,CR0=crack()
def fracture(v,p,q):
    """drawn on the enlarged picture, so the line stays thin"""
    if q<=0:return
    P=np.array([p(*z) for z in CRK]);u=np.linspace(0,8,60);u=u[u<=8*cl(q)];L=np.stack([np.interp(u,range(9),P[:,i]) for i in(0,1)],1).round().astype(np.int32)
    if len(L)>1:cv2.polylines(v,[L+np.array([2,2])],False,(226,246,246),2);cv2.polylines(v,[L],False,(4,10,16),3)
def tick(v,x,y,q):
    if q<=0:return
    r=int(18*min(1,q*5));cv2.circle(v,(x,y),r+2,(10,20,14),-1);cv2.circle(v,(x,y),r,(36,170,100),-1)
    if q>.15:cv2.polylines(v,[np.array([(x-9,y),(x-3,y+7),(x+9,y-7)])],False,(255,255,255),3)
def steps(v,n,y=30):
    for i,s in enumerate(('REST + SPLINT','INJECTION','SURGERY')):
        if i>=n:break
        yy=y+i*30;cur=i==n-1;cv2.rectangle(v,(11,yy+3),(211,yy+28),(6,6,10),-1);cv2.rectangle(v,(8,yy),(208,yy+25),CRM if cur else (150,150,160),-1)
        cv2.rectangle(v,(8,yy),(30,yy+25),(30,120,110) if cur else (80,80,96),-1);txt(v,(19,yy+13),str(i+1),VT(32),CRM,'mm');txt(v,(38,yy+13),s,VT(32),(24,16,34),'lm')
def arc_arrow(v,cx,cy,t):
    pts=[(int(cx+52*math.cos(a)),int(cy+52*math.sin(a))) for a in np.linspace(-.35,.75,14)]
    cv2.polylines(v,[np.array(pts)],False,(20,10,6),8);cv2.polylines(v,[np.array(pts)],False,YEL,4)
    (x0,y0),(x1,y1)=pts[-3],pts[-1];d=np.array([x1-x0,y1-y0],float);d/=np.linalg.norm(d);n=np.array([-d[1],d[0]])
    tri=np.array([np.array(pts[-1])+d*12,np.array(pts[-1])+n*9,np.array(pts[-1])-n*9]).astype(np.int32);cv2.fillPoly(v,[tri],YEL);cv2.polylines(v,[tri],True,(20,10,6),2)
def hook(t):
    k=.62*ss(t,.0,.55)-.25*ss(t,1.1,1.8)+.50*ss(t,c['head'],c['head']+1.0)+.13*ss(t,c['how']-.3,c['how'])
    return mb('lift',k,ss(t,.38,.5)*(1-ss(t,1.3,1.8)),t,17)
def frame(t):
    t=float(t)
    if t>=LOOP:
        im,pt=mb('lift',0);v,p=view(im,150,262,1.12);return cuts(v,t,C,[LOOP])
    if t<c['how']:
        im,pt=hook(t);dx,dy=shake(t-.40,4);cam=keys(t,[(0,(150,262,1.12)),(1.2,(168,252,1.26)),(c['head'],(176,246,1.32)),(c['how'],(196,196,1.62))]);v,p=view(im,cam[0]+dx,cam[1]+dy,cam[2])
        LB(v,t,.10,c['head']-.02,'HER BABY IS','6 WEEKS OLD',None,MNT,388);LB(v,t,c['head'],c['how']-.03,"HE CAN'T HOLD",'HIS HEAD UP',None,MNT,388)
        calendar(v,t,.7,x=12)
    elif t<c['fall']:
        a=c['how'];im,pt=mb('close',0,ss(t,a+.45,a+.65),t,30);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['fall'],(pt[0][0]+16,pt[0][1]+14,1.5))]));LB(v,t,a+.02,c['fall']-.03,'HOW DID HE','HURT HER WRIST?',None,RD,388)
    elif t<c['every']:
        a=c['fall'];im=face(t,1. if (t-a)%1.3>.12 else .2,.5);v,p=view(im,*keys(t,[(a,(150,214,1.14)),(c['every'],(150,206,1.30))]));LB(v,t,a+.04,c['every']-.03,"SHE DIDN'T FALL",'',None,MNT,388)
    elif t<c['burn']:
        a=c['every'];b=c['thumbs'];im,pt=mb('near',ss(t,a+.05,b-.05));x,y=pt[0]
        cam=keys(t,[(a,(150,268,1.12)),(b,(166,256,1.25)),(b+.4,(x+14,y+18,2.05)),(c['burn'],(x+14,y+16,2.2))]);v,p=view(im,*cam);ell_(v,p,pt,(t-b-.15)/.4)
        LB(v,t,a+.04,b-.03,'EVERY TIME SHE','SCOOPS HIM UP',None,MNT,388);LB(v,t,b,c['burn']-.03,'THUMBS OUT WIDE','',None,YEL,388)
    elif t<c['look']:
        a=c['burn'];b=c['base'];im,pt=mb('close',0,ss(t,a,a+.2)*(.8+.2*math.sin((t-a)*7)),t,30);x,y=pt[0];dx,dy=shake(t-a,4);cam=keys(t,[(a,(140,250,1.2)),(b,(x+10,y+16,1.65)),(c['look'],(x,y+8,2.5))]);v,p=view(im,cam[0]+dx,cam[1]+dy,cam[2])
        LB(v,t,a+.02,b-.03,'IT BURNS','',None,ORA,388);LB(v,t,b+.04,c['look']-.03,'AT THE BASE','OF THE THUMB',p(x-1,y+6),ORA,388)
    elif t<c['lift']:
        a=c['look'];tw=ss(t,c['two']-.2,c['two']+.6);sl=ss(t,c['one'],c['one']+.35)
        cam=keys(t,[(a,(150,252,1.14)),(c['two'],(152,258,1.16)),(c['slide'],(165,240,1.3)),(c['one'],(168,300,1.6)),(c['strap']+.2,(162,316,1.95)),(c['lift'],(162,314,2.05))])
        im=anatomy(t,slide=travel(t),ten_in=tw,sl_in=sl if t>=c['one'] else 0.)
        d=ss(t,a+.12,a+1.0)
        if d<1:
            sk=AN['skin'];k=sk['m']&(BT[:520,:300]>=d);im[k]=sk['im'][k]
        v,p=view(im,*cam)
        LB(v,t,a+.04,c['two']-.03,'LOOK UNDER','THE SKIN',None,MNT,388);LB(v,t,c['two'],c['slide']-.03,'2 CORDS PULL','THE THUMB OUT',p(*(AN['px']['epb'][int(len(AN['px']['epb'])*.62)])),MNT,388)
        LB(v,t,c['slide'],c['one']-.03,'THEY SLIDE...','',None,YEL,388);LB(v,t,c['one'],c['strap']-.03,'ONE SHORT SLEEVE','',p(PX['hi'][0]+8,PX['hi'][1]+14) if sl>.9 else None,(80,210,200),388);LB(v,t,c['strap'],c['lift']-.03,'STRAPPED','TO THE BONE',p(PX['sty'][0]-22,PX['lo'][1]-9),(80,210,200),388)
        if t>c['two']:gauge(v,1,0)
    elif t<c['sore']:
        a=c['lift'];b=c['put'];v,p=anat_view(t,keys(t,[(a,(166,300,1.62)),(b,(166,296,1.75)),(c['sore'],(166,292,1.66))]))
        up=ss(t,a+.05,a+.8)*(1-ss(t,b+.1,b+.95));d=1 if (a+.05<t<a+1.1) else -1 if (b+.1<t<b+1.1) else 0
        if d:arrows(v,p,t,d)
        gauge(v,1,lifts(t));mini(v,t,up)
        LB(v,t,a+.03,b-.03,'LIFT HIM:','THEY SLIDE',None,YEL,388);LB(v,t,b,c['sore']-.03,'PUT HIM DOWN:','THEY SLIDE BACK',None,MNT,388)
    elif t<c['check']:
        a=c['sore'];g=c['grows'];th=ss(t,g,g+1.2);so=ss(t,a+.15,a+.6);dr=t>c['some']
        cam=keys(t,[(a,(168,298,1.66)),(g,(166,300,1.8)),(c['some'],(164,305,1.95)),(c['check'],(164,300,2.15))])
        dx=(1.6 if int(t*9)%3==0 else 0) if t>c['drag']-.2 else 0
        v,p=anat_view(t,(cam[0]+dx,cam[1],cam[2]),thick=th,sore=so)
        if t>g:mouth_sparks(v,p,t,ss(t,g+.5,g+.9))
        gauge(v,glide(t),lifts(t));inset(v,t,th,dr,206,128,44)
        LB(v,t,a+.04,g-.03,'THE CORDS','GET SORE',p(PX['lo'][0]-4,PX['lo'][1]+34),ORA,388);LB(v,t,g,c['some']-.03,'THE SLEEVE','GROWS THICK',p(PX['hi'][0]+14,PX['hi'][1]+18),(80,210,200),388)
        LB(v,t,c['some'],c['drag']-.03,'WHAT USED','TO GLIDE...',None,MNT,388);LB(v,t,c['drag'],c['check']-.02,'...NOW DRAGS','',None,RD,388)
    elif t<c['xray']:
        a=c['check'];b=c['bites'];k=ss(t,c['tip'],c['tip']+1.1)+.06*math.sin((t-b)*9)*(t>b)
        im,sty,tip=finkel(t,k,ss(t,b+.2,b+.5));sx,sy=sty;cam=keys(t,[(a,(150,262,1.12)),(c['hold']+.4,(sx+62,sy-30,1.24)),(c['tip'],(150,262,1.12)),(b,(150,262,1.12)),(b+.5,(sx+44,sy,1.4)),(c['dq'],(sx+44,sy,1.45)),(c['dq']+.3,(150,262,1.12))]);v,p=view(im,*cam)
        if c['tip']-.1<t<b:arc_arrow(v,*p(sty[0]+62,sty[1]+8),t)
        LB(v,t,a+.02,c['hold']-.03,'WANT TO CHECK?','',None,MNT,388);LB(v,t,c['hold'],c['tip']-.03,'HOLD HER THUMB','',None,MNT,388);LB(v,t,c['tip'],b-.03,'TIP TOWARDS THE','LITTLE FINGER',None,YEL,388)
        LB(v,t,b,c['dq']-.03,'BITES ON THE','THUMB SIDE?',p(sty[0],sty[1]+6),ORA,388);LB(v,t,c['dq'],c['xray']-.03,"THAT'S",'DE QUERVAIN\'S',p(sty[0],sty[1]+6),RD,388)
    elif t<c['rest']:
        a=c['xray'];im=xr(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['rest'],(155,262,1.26))]));z=card(v,t-a-.05,'NEEDS AN','X-RAY?',120);cross(v,t-a-.75,*z);LB(v,t,a+.7,c['rest']-.03,'USUALLY NOT','',None,MNT,388)
    elif t<c['change']:
        a=c['rest'];im=cot(t);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['change'],(150,240,1.35))]));LB(v,t,a+.03,c['change']-.03,'IT NEEDS REST','',None,MNT,388)
    elif t<c['splint']:
        a=c['change'];im,pt=mb('safe',ss(t,a+.05,a+.8));v,p=view(im,*keys(t,[(a,(146,268,1.13)),(c['splint'],(152,262,1.24))]))
        w,_=mb('near',.75);q=cv2.resize(w[150:350,120:290],(85,100),interpolation=0);v[23:131,8:101]=(14,8,22);v[24:130,9:100]=CRM;v[27:127,12:97]=q;k_=cl((t-a-.15)/.25)
        for (x0,y0,x1,y1),z in(((14,29,95,125),cl(k_*2)),((95,29,14,125),cl(k_*2-1))):
            if z>0:
                e_=(int(lp(x0,x1,z)),int(lp(y0,y1,z)));cv2.line(v,(x0,y0),e_,(40,4,10),9);cv2.line(v,(x0,y0),e_,(226,40,56),5)
        tick(v,240,52,t-a-.5);LB(v,t,a+.03,c['splint']-.03,'CHANGE THE WAY','SHE LIFTS',None,MNT,388)
    elif t<c['still']:
        a=c['splint'];n=c['night'];im=splinted(t,ss(t,a+.12,a+.85),ss(t,n-.1,n+.7));v,p=view(im,*keys(t,[(a,(140,250,1.14)),(n,(140,262,1.28)),(c['still'],(142,248,1.18))]))
        LB(v,t,a+.03,n-.03,'SPLINT THE THUMB','',None,(90,160,230),388);LB(v,t,n,c['still']-.03,'ABOVE ALL','AT NIGHT',None,YEL,388)
    elif t<c['fell']:
        a=c['still'];s=c['surg'];op=t>s+.15
        v,p=anat_view(t,keys(t,[(a,(166,300,1.6)),(c['inj'],(168,300,1.75)),(s,(166,296,1.9)),(c['fell'],(166,296,1.72))]),slide=travel(c['still'])+(1.6*ss(t,s+.3,s+1.2)),thick=1. if not op else 0.,sore=.9 if not op else .35,open_=op)
        if c['inj']-.05<t<s:needle(v,p,t,t-c['inj']+.05)
        steps(v,1 if t<c['inj'] else 2 if t<s else 3)
        LB(v,t,a+.03,c['inj']-.03,'STILL SORE?','',None,ORA,388);LB(v,t,c['inj'],s-.03,'A STEROID','INJECTION',None,(150,200,255),388);LB(v,t,s,c['fell']-.03,'SURGERY ONLY IF','THAT FAILS',p(PX['hi'][0]+10,PX['hi'][1]+20) if op else None,RD,388)
    elif t<c['heavy']:
        a=c['fell'];b=c['brk'];im=xr(t);X0,Yo=CR0;v,p=view(im,*keys(t,[(a,(150,250,1.16)),(b,(X0+6,Yo+4,1.9)),(b+.5,(X0+4,Yo+12,2.9)),(c['heavy'],(X0+4,Yo+12,3.05))]))
        fracture(v,p,(t-b-.02)/.3)
        if t>b+.35:
            X,Yv=p(X0,Yo);X,Yv=int(X),int(Yv);cv2.ellipse(v,(X,Yv),(112,112),-90,0,int(360*cl((t-b-.35)/.3)),(20,10,6),6);cv2.ellipse(v,(X,Yv),(112,112),-90,0,int(360*cl((t-b-.35)/.3)),YEL,3)
        LB(v,t,a+.03,b-.03,'BUT IF SHE','FELL ON IT?',None,ORA,388);LB(v,t,b,c['heavy']-.03,'THINK OF','A BREAK',None,RD,388)
    elif t<c['give']:
        a=c['heavy'];im=SH['crad'][1 if (t-a)%1.6>1.45 else 0]['im'];v,p=view(im,*keys(t,[(a,(150,274,1.14)),(c['give'],(158,284,1.36))]));LB(v,t,a+.03,c['give']-.03,"HE'LL ONLY",'GET HEAVIER',None,MNT,388)
    else:
        a=c['give'];im=SH['crad'][2]['im'];v,p=view(im,*keys(t,[(a,(130,270,1.6)),(LOOP,(152,256,1.14))]));LB(v,t,a+.03,LOOP-.03,'GIVE HER THUMB','A NIGHT OFF',None,YEL,388)
    return cuts(v,t,C,['how','fall','every','burn','look','lift','check','xray','rest','change','splint','still','fell','heavy','give',LOOP])
if __name__=='__main__':main('tightsleeve',frame,DUR,sys.argv)
