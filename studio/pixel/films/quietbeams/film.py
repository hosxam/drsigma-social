"""She tripped on a rug. Inside the wrist: scaffolding, two crews, and years of quiet thinning."""
import sys;sys.path[:0]=['/home/claude/px/vid/quietbeams','/home/claude/px']
from kit import *
import kit
from old import paint
AD='/home/claude/px/vid/quietbeams/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
MA=_l('macro');FA=_l('fall');RO=_l('roll');EX=_l('exer');HE=_l('her');XR=_l('xr');AR=_l('arm');CE=_l('cells');SC=_l('scaf');HI=_l('hip');CA=_l('cast')
C,DUR=cues('quietbeams',dict(fell=('she put',0,-.52),hand=('out a hand',0,-.05),xr=('and her wrist',0,-.08),snap=('snapped',0,.02),since=('since when',0,-.10),open=('open that',0,-.10),lid=('bone up',0,.05),ins=('inside',0,-.04),solid=('it isnt solid',0,-.08),scaf=('its scaffolding',0,-.08),thou=('thousands',0,-.02),crews=('and two crews',0,-.10),takes=('one takes',0,-.08),builds=('the other builds',0,-.08),years=('for years they',0,-.10),then=('then came',0,-.10),her=('her oestrogen',0,-.10),drop=('fell and',0,-.10),hold=('and oestrogen',0,-.06),now=('now they',0,-.10),beams=('beams get',0,-.10),gone=('some are',0,-.05),felt=('and she felt',0,-.10),ache=('bone doesnt',0,-.08),bad=('a bad fall',0,-.10),x=('they said',0,-.10),but=('but a fall',0,.20),health=('shouldnt break',0,-.06),when=('when it does',0,-.10),dx=('diagnosis',0,-.02),ost=('osteoporosis',0,-.08),even=('even if',0,-.10),better=('looks better',0,-.05),fix=('so fix',0,-.10),hip=('and then protect',0,-.10),ex=('exercise',0,-.16),cal=('calcium',0,-.10),tab=('and usually',0,-.12),slow=('that slows',0,-.04),roll=('roll up',0,-.10),mess=('it was only the',0,-.10),end=('messenger',0,.42)),tail=1.25)
c=C;BMx=np.tile(B8+.5,(66,38))[:H,:W];RN=np.random.default_rng(12).random((300,4));TEA=(26,150,150);AMB=(236,150,30);MAG=(204,60,140)
def LBt(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b,s1,s2,ptr,acc,y)
def sp(im,s,x,y,sc=1.,rot=0,al=None,sh=0):
    h,w=s.shape[:2];R=int(math.hypot(h,w)*sc/2+4+sh);x0,x1,y0,y1=max(0,int(x)-R),min(im.shape[1],int(x)+R+1),max(0,int(y)-R),min(im.shape[0],int(y)+R+1)
    if x1<=x0 or y1<=y0:return
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-x0-w/2;A[1,2]+=y-y0-h/2;q=(x1-x0,y1-y0);a=cv2.warpAffine(s[...,:3],A,q,flags=0);m=cv2.warpAffine((s[...,3]>200).astype(np.uint8),A,q,flags=0)>0
    if al is not None and al<1:m&=BMx[y0:y1,x0:x1]<al
    v=im[y0:y1,x0:x1]
    if sh:z=np.roll(np.roll(m,sh,0),int(sh*.8),1)&~m;v[z]=(v[z]*.5).astype(np.uint8)
    v[m]=a[m]
def glow(im,x,y,r,col,a=.8):
    x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)),max(0,int(y-r)),min(H,int(y+r))
    if x1<=x0 or y1<=y0:return
    s=(slice(y0,y1),slice(x0,x1));d=np.hypot(X_[s]-x,Y_[s]-y)/r;k=BMx[s]<np.clip(1-d,0,1)**1.4*a;R=im[s];R[k]=np.clip(R[k]*.55+np.array(col)*.50,0,255).astype(np.uint8)
def fade(a,b,k):
    if k<=0:return a
    if k>=1:return b
    m=BMx<k;o=a.copy();o[m]=b[m];return o
def dust(im,t,n=16,y1=330,col=(255,226,170)):
    for i in range(n):
        a,b,e,f=RN[i];x=int((a*W+14*math.sin(t*.7+f*6))%(W-2));y=int((b*y1+t*(7+8*e))%y1)
        if BMx[y,x]<.6+.4*math.sin(t*3+i):im[y,x:x+1+(i%2)]=col
# ------------------------------------------------ gauges
def gauge(v,y,name,val,col,flat=None,t=0.,u=1.):
    x,w,h=14,242,32;y=int(lp(-44,y,u));
    if y<-30:return
    y0=max(0,y);v[y0:y+h+3,x+3:x+w+3]=(6,6,10);v[y0:y+h,x-1:x+w+1]=(12,14,22);v[y0:y+h,x:x+w]=(14,24,32);v[y0:max(y0,y+2),x:x+w]=col
    if y<0:return
    txt(v,(x+7,y+1),name,VT(32),(236,232,216));lw=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(name,font=VT(32)));a,b=x+lw+16,x+w-8
    if flat:
        v[y+6:y+27,a:b]=(8,16,20);v[y+16,a:b]=col;q=a+int((t*46)%(b-a));v[y+14:y+19,max(a,q-1):min(b,q+2)]=(236,250,244)
    else:
        n=(b-a)//8;k=val*n
        for i in range(n):
            on=i<k and not(i+1>k and int(t*8)%2 and val<.98);v[y+8:y+25,a+i*8:a+i*8+6]=col if on else (38,44,54)
def bcol(v):return (76,214,150) if v>.66 else (250,184,58) if v>.38 else (240,70,78)
bone=lambda t:float(np.interp(t,[c['now'],c['beams'],c['felt'],c['ache']+1.2],[1.,.80,.52,.28])) if t<c['bad'] else .28
# ------------------------------------------------ inside: working surface of one beam
FAR=(SC['fly'][15]*np.array([.42,.40,.46])).astype(np.uint8);FAR=cv2.resize(cv2.resize(FAR,(100,174),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
xs=np.arange(W).astype(float);Y0=304+5*np.sin(xs/41.)+3*np.sin(xs/17.+1);SS=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
_u=Y_-Y0[None];_n1=noise(H,W,3,5);_n2=noise(H,W,14,7);LAM=.60+.10*np.sin(_u*.42+_n2*1.6)+.05*_n1-.0010*np.clip(_u,0,300);BP=hx('3a1812 6a3622 96583a bc8256 d8a878 ecca9c f8e4c2 fff8e6');NP=hx('6a2c2a 9c5444 c88268 e6b092 f8d6b8 fff0de')
def lacu():
    r=np.random.default_rng(9);o=[]
    for i in range(46):o.append((r.uniform(4,296),r.uniform(22,205),r.uniform(3,4.6),r.uniform(1.4,2.0),r.uniform(-.4,.4)))
    return o
LAC=np.zeros((H,W));
for x,d,a,b,q in lacu():
    y=Y0[int(x)]+d;e=np.hypot(((X_-x)*math.cos(q)+(Y_-y)*math.sin(q))/a,(-(X_-x)*math.sin(q)+(Y_-y)*math.cos(q))/b);LAC=np.maximum(LAC,(e<1)*2.+((e>=1)&(e<1.7))*1.)
BONEIM=ramp(np.clip(LAM,0,.99),BP,.8);BONEIM[LAC==2]=(58,20,44);BONEIM[LAC==1]=(236,206,168);NEWIM=ramp(np.clip(.66+.10*np.sin(_u*.8)+.07*_n1,0,.99),NP,.8)
def surface(im,dep,fil):
    """dep: bone taken away, fil: new bone laid down (px per column)"""
    o=Y0+dep;s=o-fil;kb=Y_>=o[None];kn=(Y_>=s[None])&~kb;im[kb]=BONEIM[kb];im[kn]=NEWIM[kn];g=np.gradient(s);lg=np.clip(.72-.45*g,.1,1.)
    for i,cc in enumerate(((30,8,16),(255,246,220),(250,226,184),(236,200,150))):
        k=(np.floor(s)[None]+i==Y_);im[k]=(np.array(cc)*(lg[:,None] if i else 1.)).clip(0,255).astype(np.uint8)[np.nonzero(k)[1]] if i else cc
    j=(np.floor(o)[None]==Y_)&(fil[None]>2);im[j]=(150,74,62)
    sh=(Y_<s[None])&(Y_>s[None]-7)&(BMx<.4);im[sh]=(im[sh]*.6).astype(np.uint8);return s
RBCS=[(RN[i,0]*W,RN[i,1]*250,12+16*RN[i,2],i%8) for i in range(20)]
def marrow(t):
    im=FAR.copy()
    for i,(x,y,vv,k) in enumerate(RBCS):M.spr(im,RB[1 if i%3 else 0][int(k+t*1.3)%8],(x+vv*t)%(W+30)-15,y+4*math.sin(t*1.4+i))
    return im
def flakes(im,t,x,y,n=9,k=1.,seed=0):
    for i in range(n):
        a,b,e,f=RN[(i*5+seed)%300];u=(t*(.9+.7*e)+a)%1
        if u<k:px=int(x+(b-.5)*62+14*math.sin(u*5+f*6));py=int(y-u*74);s=1+(i%3>0);im[max(0,py):max(0,py+s),max(0,px):max(0,px+s+1)]=((255,232,190),(226,176,120),(248,206,150))[i%3]
def drops(im,t,x,y,n=4,seed=0):
    for i in range(n):
        a,b,e,f=RN[(i*7+seed)%300];u=(t*1.3+a)%1;px=int(x+(b-.5)*22);py=int(y+1+u*6)
        if px>=0:im[py:py+2,px:px+2]=(255,226,206)
def cl_(im,t,x,y,i=0,kind='clast',sc=1.,rot=0,sp_=1.):sp(im,CE[kind][int(t*7*sp_+i*3)%8],x,y,sc,rot,None,3)
def pace(t):
    """the crews in step: a travelling pit, dug in front and refilled behind"""
    im=marrow(t);D=36;t0=c['crews'];xc=float(np.interp(t,[t0,c['takes']+.1,c['builds'],c['then']],[70,86,150,236]));dg=ss(t,c['takes']-.05,c['takes']+.9);dep=D*dg*SS(xs,34,62)*SS(xc+34-xs,0,46);xb=float(np.interp(t,[t0,c['builds']-.05,c['years'],c['then']],[20,24,92,176]));fil=np.minimum(dep*1.0,D*SS(xb+16-xs,0,34))
    s=surface(im,dep,fil)
    for i in range(6):
        x=xb+4-24*i
        if x<-14:continue
        y=s[int(cl(x/W)*(W-1))]-18;cl_(im,t,x,y+1.2*math.sin(t*6+i*2),i,'blast')
        if t>c['builds']-.1:drops(im,t,x+4,y+18,4,i*9)
    y=s[int(xc)]-22+1.4*math.sin(t*9);cl_(im,t,xc,y,0,'clast',1.,6*dg)
    if dg>.1:flakes(im,t,xc-6,y+18,12)
    return im,(xc,y),(xb-6,s[int(cl((xb-6)/W)*(W-1))]-16)
HX=(52,150,246)
def gold(t):return float(np.interp(t,[c['drop'],c['drop']+.55,c['hold']+1.0,c['now']-.25,c['now']+.05],[1.,.56,.50,.40,0.]))
def loose(t):
    """oestrogen is a golden fence between the big cells and the bone; it fades, they get through"""
    im=marrow(t);q=t-c['now'];g=gold(t);d1=ss(q,.0,1.6);P=[(52,26,54),(150,30,66),(246,27,58)];dep=sum(a*d1*np.exp(-(np.abs(xs-x)/w)**3.4) for x,w,a in P);fil=np.where((xs>84)&(xs<112),dep*.55*ss(q,.6,1.6),0);s=surface(im,dep,fil)
    for i,x in enumerate(HX):
        up=lp(66,23,ss(q,-.16,.12+.07*i))-6*(1-g)*(q<0);y=s[x]-up+(2.2*math.sin(t*15+i*2) if t>c['hold'] and q<0 else 1.5*math.sin(t*4+i));cl_(im,t,x+(1.6*math.sin(t*23+i) if q>0 else 0),y,i,'clast')
        if q>.05:flakes(im,t*1.25,x,y+18,16,1,i*31)
    if q>.25:                                   # one more squeezes in from the marrow
        x=lp(330,200,ss(q,.25,.9));y=lp(110,Y0[200]-52,ss(q,.25,1.));cl_(im,t,x,y,5,'clast',.86,-8)
    for i in range(3):
        x=(98,16,284)[i];y=s[x]-18;cl_(im,t,x,y,i,'blast')
        if q>0 and i==0:drops(im,t,x,y+18,4)
    if g>.01:
        for r in range(2):
            for i in range(26):
                a=RN[i+r*26,3];x=6+i*11.6+3*math.sin(t*2+i);y=Y0[int(cl(x/W)*(W-1))]-15-11*r+2.2*math.sin(t*3.2+i*.9)
                k=ss(g,a*.9,a*.9+.10)
                if k<=.02:continue
                if i%3==0:glow(im,x,y,17,(255,196,60),.75*k)
                sp(im,CE['bead'][2-(i+r)%2],x,y-(1-k)*36,1.,0,k)
    return im,s
def quiet(t):
    """after the tablet: the big cells go slow and grey, the builders catch up"""
    im=marrow(t);q=t-c['slow'];k=ss(q,.0,.55);P=[(52,26,54),(150,30,66),(246,27,58)];dep=sum(a*np.exp(-(np.abs(xs-x)/w)**3.4) for x,w,a in P);fil=dep*(.14+.22*ss(q,.2,1.3));s=surface(im,dep,fil)
    for i in range(30):                          # drug settles on the bone surface
        x=5+i*10;kk=ss(q,-.25+.012*i,.05+.012*i);yy=lp(40,s[x]-1,kk);im[int(yy)-1:int(yy)+2,x-1:x+2]=(236,246,255);im[int(yy),x]=(150,190,240)
    for i,x in enumerate(HX):
        kd='clast' if k<.3 else 'slow' if k<.75 else 'sleep';y=s[x]-22-3*k+(1.6*math.sin(t*9+i)*(1-k)+.8*math.sin(t*2+i));cl_(im,t,x,y,i,kd,1.,0,lp(1,.25,k))
        if k<.6:flakes(im,t,x,y+18,8,.6*(1-k),i*31)
    for i,x in enumerate((100,196,14,286)):y=s[x]-18+1.5*math.sin(t*6+i);cl_(im,t,x,y,i,'blast');drops(im,t,x,y+18,5,i*11)
    return im,s
# ------------------------------------------------ hallway
def hook(t):
    i=int(cl((t-.02)/.62)*11.99);im=MA['m'][i].copy();dust(im,t);q=t-.10
    if 0<q<.45:
        for j in range(12):a=RN[j];x=175+(a[0]-.4)*110*(1+2*q);y=352-46*a[1]*math.sin(min(1,q*2.6)*math.pi);x=int(cl(x/W)*(W-3));im[int(y):int(y)+2,x:x+2]=(255,224,190)
    return im
def fallim(t,a,b,n=17,i0=3):
    u=cl((t-a)/(b-a));i=int(round(lp(i0,n,u**1.10)));im=FA['fall'][i].copy();dust(im,t,16,300);return im,i
FBG=(cv2.resize(FA['cradle'][0][30:290,120:270],(W,H),interpolation=0)*np.array([.80,.76,.74])).astype(np.uint8);_FC={}
def face(t,o=.62,worry=0.,smile=0.,gaze=(0,0),dy=0):
    if (t*.43)%1>.94:o=.10
    k=(round(o,1),round(worry,1),round(smile,1),round(gaze[0]*12),round(gaze[1]*12))
    if k not in _FC:_FC[k]=paint(HE['im'],HE['P'],HE['face'],o=k[0],worry=k[1],smile=k[2],gaze=(k[3]/12,k[4]/12))
    im=FBG.copy();dust(im,t,18,500);put(im,_FC[k],HE['m'],150,262+dy+1.8*math.sin(t*2.4));return im
# ------------------------------------------------ x-ray, open bone
pxr=lambda x,y,z=1.:(150+(x-.55)*40,260-(y+.4)*40)
CRK=pxr(.85,-2.0)
def _crk():
    from bones import YF,FRA,FRP,FRT
    a=XR['brk'];x=np.linspace(-.72,1.92,120);y=YF(x)+FRT[1]*.35+.02;p=np.array([pxr(q,r) for q,r in zip(x+.07,y)]);p=np.round(p).astype(np.int32);b=XR['v_brk'][p[:,1].clip(0,H-1),p[:,0].clip(0,W-1)];k=np.convolve(b,np.ones(5)/5,'same')>.30;p=p[k]
    cv2.polylines(a,[p+[0,2]],False,(196,232,238),1);cv2.polylines(a,[p-[0,2]],False,(176,216,226),1);cv2.polylines(a,[p],False,(5,12,26),2)
_crk()
def xr(a,b=None,k=0.):return XR[a].copy() if b is None else fade(XR[a],XR[b],k)
def ring(im,x,y,r,col,th=2):cv2.circle(im,(int(x),int(y)),int(r)+1,(10,8,16),th+2);cv2.circle(im,(int(x),int(y)),int(r),col,th)
def sweep(im,t,a,b,col=(120,240,240)):
    u=(t-a)/(b-a)
    if 0<u<1:y=int(u*H);im[max(0,y-1):y+2]=col;k=(Y_<y)&(Y_>y-26)&(BMx<.25);im[k]=np.clip(im[k]*.6+np.array(col)*.4,0,255).astype(np.uint8)
def lid(t):
    """the front of the bone wipes away from the broken end outwards"""
    im=AR['brk'].copy();u=ss(t,c['lid'],c['lid']+.55);m=AR['brk_m'];d=np.hypot((X_-CRK[0]),(Y_-CRK[1])*.72)+8*noise(H,W,9,3);k=m&(d<u*300);e=m&~k&(d<u*300+5)&(u>0);im[k]=AR['sec40'][k];im[e]=(255,240,200);return im
def scan(t):
    """bone-density picture of the hip, drawn line by line"""
    q=t-c['even'];im=np.zeros((H,W,3),np.uint8);im[:]=(8,10,16);u=cl(q/.85);n=int(u*H);im[:n]=HI['dx'][:n]
    if 0<u<1:im[max(0,n-3):n+1]=(150,240,255);k=(Y_>n)&(Y_<n+30)&(BMx<.18);im[k]=(40,90,120)
    if u>.55:
        b=np.array([[163,226],[190,194],[215,218],[188,250]],np.int32);cv2.polylines(im,[b],True,(10,20,30),4);cv2.polylines(im,[b],True,(110,240,230),2)
    return im
CST=bgd('0a2428 12383c 1c5054 2a6a6c 3e8684',5,(120,150,150))
def castim(t):
    im=CST.copy();u=ss(t,c['fix']+.02,c['fix']+.62);dy=0;S=CA['skin'];k=S[...,3]>0;z=np.roll(np.roll(k,9,0),7,1)&~k;im[z]=(im[z]*.45).astype(np.uint8);im[k]=S[k][:,:3];ph=CA['phase'];lo,hi=5.8,30.5;m=(CA['cast'][...,3]>0)&(ph>hi-(hi-lo)*u);im[m]=CA['cast'][m][:,:3];f=(CA['cast'][...,3]>0)&(np.abs(ph-(hi-(hi-lo)*u))<.13)&(u<1);im[f]=(150,166,190)
    if u<1:
        yy,xx=np.nonzero(f)
        if len(xx):x,y=xx.max()+10,yy[xx.argmax()]-4;cv2.circle(im,(int(x),int(y)),17,(30,34,52),-1);cv2.circle(im,(int(x),int(y)),15,(222,230,238),-1);[cv2.circle(im,(int(x),int(y)),r,(160,172,192),1) for r in(11,7,3)]
    return im
def _glass():
    S,B=HI['long']['skin'],HI['long']['bone'];h,w=S['m'].shape;bg=np.zeros((h,w,3),np.uint8);n=noise(h,w,24,4);D=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];P=hx('05070f 0a1020 101a32 182848 24406a 3a6490 5c90b4 90c0d4 d0f0f4');from scipy.ndimage import distance_transform_edt as E
    d=E(S['m'])*S['m'];e=E(~S['m']);v=.12+.03*n+np.where(S['m'],.12+.42*np.exp(-d/9.),.42*np.exp(-e/3.));bg=P[np.clip((v*9+(D-.5)*.8).astype(int),0,8)].astype(np.uint8);a,m=B['im'].copy(),B['m'].copy()
    y0,y1,y2=222,366,402;x0,x1=160,236;seg=slice(y0,y1);A=a[seg,x0:x1].copy();M_=m[seg,x0:x1].copy();m[y0:y2,x0:x1]&=False;A=cv2.resize(A,(x1-x0,y2-y0),interpolation=0);M_=cv2.resize(M_.astype(np.uint8),(x1-x0,y2-y0),interpolation=0)>0
    k=M_&~B['m'][y0:y2,x0:x1] | M_;a[y0:y2,x0:x1][k]=A[k];m[y0:y2,x0:x1]|=k;pv=B['m'][y0:y2,x0:x1]&(np.arange(y0,y2)[:,None]>y1);a[y0:y2,x0:x1][pv]=B['im'][y0:y2,x0:x1][pv];m[y0:y2,x0:x1]|=pv
    s=np.roll(np.roll(m,5,0),4,1)&~m;bg[s]=(bg[s]*.5).astype(np.uint8);bg[m]=a[m];return bg
GL=_glass()
def hipim(t):
    q=t-c['hip'];u=ss(q,.0,.72);y=int(lp(120,330,u));x=int(lp(60,140,u));im=GL[y:y+H,x:x+W].copy();s=[(312-x,545-y),(76+0-x,545-y)]
    hx_,hy=303-x,535-y
    if q>.45:
        r=26+5*math.sin(t*9);glow(im,hx_,hy,44,(90,240,220),.7);ring(im,hx_,hy,r+4,(120,250,230))
    return im,(hx_,hy)
WOOD=ramp(np.clip(.42+.08*noise(H,W,2,3)*0+.10*np.sin(Y_*.10+1.6*noise(H,W,40,4))+.05*noise(H,W,1.4,8),0,.99),hx('2a1410 42201a 5c3020 784228 945832 ae7244 c48e60 d8ac82'),.8)
def milkim(t):
    q=t-c['cal'];im=cv2.resize(FA['cradle'][0][20:240,10:137],(W,H),interpolation=0);im=(im*np.array([.94,.90,.88])).astype(np.uint8);im[352:]=WOOD[352:];im[350:353]=(38,18,16);sx,sy=226,92;glow(im,sx,sy,150,(255,220,120),.75);
    for i in range(12):
        a=i*math.pi/6+t*.5;r0,r1=46,60+5*math.sin(t*7+i*2);cv2.line(im,(int(sx+r0*math.cos(a)),int(sy+r0*math.sin(a))),(int(sx+r1*math.cos(a)),int(sy+r1*math.sin(a))),(120,60,10),5);cv2.line(im,(int(sx+r0*math.cos(a)),int(sy+r0*math.sin(a))),(int(sx+r1*math.cos(a)),int(sy+r1*math.sin(a))),(255,214,90),3)
    kit._b(im,sx,sy,38,hx('c47a14 f0ae2a ffd35a ffec9c fffbe0'),(110,52,8));sp(im,CE['milk'],112,lp(150,282,back(cl(q/.28))),1.12,0,None,8);dust(im,t,18,330);return im
def back(q,s=1.5):q=cl(q);return 1+(s+1)*(q-1)**3+s*(q-1)**2
TBG=bgd('1c1026 2c1a3a 40284e 583a66 74527e',8,(150,250,150))
def tabim(t):
    q=t-c['tab'];im=TBG.copy();u=cl(q/.30);y=lp(-60,262,u*u);b=0 if u<1 else -26*abs(math.sin(min(math.pi*2,(q-.30)*9)))*math.exp(-(q-.3)*4.5);z=(np.hypot((X_-150)/lp(40,96,u),(Y_-318)/lp(10,26,u))<1)&(BMx<.72);im[z]=(im[z]*.45).astype(np.uint8);sp(im,CE['tab'],150,y+b,1.35,-9+5*math.sin(q*3))
    if u>=1:
        for j in range(14):
            a=RN[j];r=(q-.3)*170*(.5+a[1]);x_,y_=150+r*math.cos(a[0]*6.28),300+r*.35*math.sin(a[0]*6.28);k=cl(1-(q-.3)*2)
            if a[2]<k and 0<x_<W-3:im[int(y_):int(y_)+2,int(x_):int(x_)+2]=(220,224,240)
    return im
# ------------------------------------------------ calendar pages
def pages(im,t,t0,n=11):
    for i in range(n):
        u=(t-t0-.055*i)/.55
        if not 0<u<1:continue
        a=RN[i+60];x=lp(300+30*a[0],-40,u);y=60+300*a[1]+60*math.sin(u*3+i)-40*u;r=30*math.sin(u*6+i);q=np.zeros((64,54,4),np.uint8);q[...,:3]=(244,238,220);q[...,3]=255;q[:13,:,:3]=(190,62,96);q[[0,-1],:,:3]=(40,20,30);q[:,[0,-1],:3]=(40,20,30)
        for yy in range(19,60,9):
            for xx in range(5,50,8):q[yy:yy+5,xx:xx+5,:3]=(170,160,150)
        sp(im,q,x,y,1.1,r,None,5)
# ------------------------------------------------ the film
POL=_l('poly')
UND=(SC['thin'][15]*np.array([1.0,.95,1.])).astype(np.uint8)
def rug(t):
    q=t-c['roll'];u=ss(q,.10,1.15);w=ss(t,c['end'],c['end']+.30);k=u*(1-w);f=k*11;i=int(f);im=RO[i].copy()
    if i>0:
        fr=np.zeros((H,W),np.uint8);cv2.fillPoly(fr,[np.round(POL[i]).astype(np.int32)],1);fr=fr>0;e=fr&~(cv2.erode(fr.astype(np.uint8),np.ones((5,5)))>0);S=cv2.resize(UND,(W*5//8,H*5//8),interpolation=0);S=np.tile(S,(2,2,1))[40:40+H,20:20+W];im[fr]=np.clip(S[fr]*1.12+6,0,255).astype(np.uint8);d=fr&~np.roll(fr,9,0);im[d]=(im[d]*.45).astype(np.uint8);im[e]=(34,10,20);j=e&np.roll(fr,-3,0);im[np.roll(e,2,0)&fr]=(196,120,90)
    dust(im,t,18,300);return im
CUT=['fell','xr','since','open','scaf','crews','then','her','beams','felt','ache','bad','but','health','when','ost','even','fix','hip','ex','cal','tab','slow','roll']
def frame(t):
    if t<c['fell']:
        im=hook(t);v,p=view(im,*keys(t,[(0,(168,300,1.42)),(c['fell'],(150,300,1.30))]));LBt(v,t,.0,c['fell'],'IT WAS ONLY','A RUG',None,RED)
        if t<.12:pass
    elif t<c['xr']:
        a=c['fell'];im,i=fallim(t,a+.02,c['hand']+.52);sx,sy=shake(t-c['hand']-.50,6);v,p=view(im,*[z+d for z,d in zip(keys(t,[(a,(196,250,1.12)),(c['hand']+.5,(112,330,1.62))]),(sx,sy,0))]);LBt(v,t,c['hand']-.18,c['xr'],'SHE PUT OUT','A HAND',None,RED)
    elif t<c['since']:
        q=t-c['snap'];im=xr('thin') if q<0 else xr('crack') if q<.10 else xr('brk')
        if q<0:sweep(im,t,c['xr'],c['snap'])
        if 0<=q<.5:
            for j in range(12):a=RN[j];r=8+q*120*(.4+a[1]);an=a[0]*6.28;x,y=CRK[0]+r*math.cos(an),CRK[1]+r*math.sin(an)*.6;im[int(y):int(y)+2,int(x):int(x)+2]=(255,250,230) if a[2]>q else (120,200,220)
        sx,sy=shake(q,9);z=lp(1.16,1.5,ss(t,c['xr'],c['snap']))+.10*ss(q,0,.8);v,p=view(im,168+sx,290+sy,z);flash(v,q)
        if q>.12:LBt(v,t,c['snap']+.10,c['since'],'HER WRIST','SNAPPED',p(*CRK),RED)
    elif t<c['open']:
        i=int((t-c['since'])*7)%6;im=FA['cradle'][i].copy();dust(im,t,20,320);v,p=view(im,*keys(t,[(c['since'],(190,210,1.25)),(c['open'],(196,235,1.62))]));LBt(v,t,c['since']+.02,c['open'],'SINCE WHEN DOES A','RUG BREAK BONES?',None,RED)
    elif t<c['scaf']:
        if t<c['solid']-.02:
            im=lid(t);sweep(im,t,c['open']-.1,c['lid']);z=keys(t,[(c['open'],(150,270,1.12)),(c['lid'],(156,300,1.45)),(c['solid'],(153,314,2.4))]);v,p=view(im,*z);LBt(v,t,c['open']+.05,c['ins']-.02,'OPEN THAT','BONE UP',None,TEA);LBt(v,t,c['ins']+.02,c['solid']+9,'INSIDE...',"",None,TEA)
        else:
            im=AR['sec'];u=ss(t,c['solid'],c['scaf']);v,p=view(im,lp(150,140,u),lp(260,215,u),lp(1.12,2.1,u**1.6));LBt(v,t,c['solid']+.0,c['scaf'],"IT ISN'T","SOLID",p(142,190),TEA)
    elif t<c['crews']:
        q=(t-c['scaf'])/(c['crews']-c['scaf']);f=cl(q*1.02)*15;im=SC['fly'][int(f)].copy();dust(im,t,26,500,(255,214,150));u=f-int(f);v,p=view(im,150+5*math.sin(t),260+4*math.cos(t*.8),1.12+.07*u*(15-int(f)>0)*.5)
        LBt(v,t,c['scaf']+.05,c['thou'],"IT'S","SCAFFOLDING",None,AMB);LBt(v,t,c['thou']+.04,c['crews'],'THOUSANDS','OF TINY BEAMS',None,AMB)
    elif t<c['then']:
        im,a,b=pace(t);k=keys(t,[(c['crews'],(118,250,1.22)),(c['takes'],(112,250,1.35)),(c['takes']+.5,(a[0]+8,268,1.62)),(c['builds']-.05,(a[0]+4,268,1.62)),(c['builds']+.3,(100,268,1.55)),(c['years'],(130,262,1.30)),(c['then'],(150,258,1.14))]);v,p=view(im,*k)
        LBt(v,t,c['crews']+.04,c['takes'],'TWO CREWS','WORK ON IT',None,AMB);LBt(v,t,c['takes']+.04,c['builds'],'ONE TAKES','OLD BONE AWAY',p(a[0],a[1]+6),MAG);LBt(v,t,c['builds']+.04,c['years'],'THE OTHER BUILDS','NEW BONE',p(*b),TEA);LBt(v,t,c['years']+.04,c['then'],'FOR YEARS THEY','KEPT PACE',None,TEA);gauge(v,30,'BONE',1.,bcol(1.),None,t,ss(t,c['years'],c['years']+.18))
    elif t<c['her']:
        im=face(t,.62,.0,.3,(-.1,0));pages(im,t,c['then']-.12);v,p=view(im,*keys(t,[(c['then'],(150,240,1.14)),(c['her'],(150,215,1.30))]));LBt(v,t,c['then']+.05,c['her'],'THEN CAME','MENOPAUSE',None,AMB)
    elif t<c['beams']:
        im,s=loose(t);sx,sy=shake(t-c['now'],4);k=keys(t,[(c['her'],(150,246,1.14)),(c['hold'],(150,262,1.28)),(c['now']-.1,(150,268,1.42)),(c['now']+.3,(150,275,1.30)),(c['beams'],(152,290,1.36))]);v,p=view(im,k[0]+sx,k[1]+sy,k[2])
        if t<c['now']:g=gold(t);gauge(v,30,'OESTROGEN',g,(255,200,60) if g>.6 else (236,130,40),None,t,ss(t,c['her'],c['her']+.18))
        else:gauge(v,30,'BONE',bone(t),bcol(bone(t)),None,t)
        LBt(v,t,c['her']+.05,c['hold'],'HER OESTROGEN','FELL',None,AMB);LBt(v,t,c['hold']+.04,c['now'],'IT HELD THIS','CREW BACK',p(150,Y0[150]-70),AMB);LBt(v,t,c['now']+.04,c['beams'],'MORE GOES OUT','THAN COMES IN',None,RED)
    elif t<c['felt']:
        q=(t-c['beams'])/(c['felt']-c['beams']);im=SC['thin'][int(cl(q)*10.9)].copy();dust(im,t,26,500,(255,214,150));v,p=view(im,150,260,lp(1.12,1.26,q));gauge(v,30,'BONE',bone(t),bcol(bone(t)),None,t);LBt(v,t,c['beams']+.04,c['gone'],'BEAMS GET','THINNER',None,RED);LBt(v,t,c['gone']+.03,c['felt'],'SOME ARE GONE','',None,RED)
    elif t<c['ache']:
        im=face(t,.64,0.,.5,(.0,0));v,p=view(im,*keys(t,[(c['felt'],(150,236,1.12)),(c['ache'],(150,226,1.22))]));gauge(v,30,'BONE',bone(t),bcol(bone(t)),None,t);gauge(v,68,'PAIN',0,(76,214,150),True,t,ss(t,c['felt'],c['felt']+.18));LBt(v,t,c['felt']+.05,c['ache'],'SHE FELT','NOTHING',None,TEA)
    elif t<c['bad']:
        q=(t-c['ache'])/(c['bad']-c['ache']);im=SC['thin'][int(lp(10.9,15.9,cl(q)))].copy();dust(im,t,26,500,(255,214,150));v,p=view(im,lp(140,160,q),262,1.26);gauge(v,30,'BONE',bone(t),bcol(bone(t)),None,t);gauge(v,68,'PAIN',0,(76,214,150),True,t);LBt(v,t,c['ache']+.04,c['bad'],"BONE DOESN'T ACHE",'WHILE IT THINS',None,TEA)
    elif t<c['but']:
        im,i=fallim(t,c['bad']-.05,c['but']+.05);v,p=view(im,150,272,1.14);v=film(v);perf(v,t);b=card(v,t-c['bad']-.05,'IT WAS JUST','A BAD FALL',40)
        if t>c['x']:cross(v,t-c['x']-.02,*b)
    elif t<c['health']:
        im=FA['fall'][min(5,int(max(0,t-c['but']-.55)*9))].copy();dust(im,t);u=ss(t,c['but']+.05,c['but']+.35);x,yt,yb=176,122,406;yy=int(lp(yb,yt,u))
        for y in range(yy,yb,10):im[y:y+6,x-1:x+2]=(255,244,214);im[y:y+6,x+2]=(30,12,16)
        for y in(yb,yy):im[y-1:y+2,x-12:x+13]=(255,244,214);im[y+2,x-12:x+13]=(30,12,16)
        v,p=view(im,170,275,1.16);LBt(v,t,c['but']+.03,c['health'],'A FALL FROM','STANDING',None,AMB)
    elif t<c['when']:
        q=t-c['health'];im=xr('dense');h=q-.12
        if 0<h<.6:ring(im,CRK[0]-6,CRK[1],14+h*150,(130,230,220) if h<.3 else (60,130,150),1)
        sx,sy=shake(h,4);v,p=view(im,164+sx,288+sy,1.42);LBt(v,t,c['health']+.03,c['when'],"SHOULDN'T BREAK",'A HEALTHY WRIST',None,TEA)
    elif t<c['ost']:
        q=t-c['when'];im=xr('thin') if q<.12 else xr('crack') if q<.2 else xr('brk');k=ss(t,c['dx']-.12,c['dx']+.08);sx,sy=shake(q-.12,6)
        if k>0:ring(im,CRK[0]-4,CRK[1],lp(90,40,k)+1.5*math.sin(t*8),(255,92,84),3)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['when'],(160,280,1.25)),(c['ost'],(164,300,1.62))]),(sx,sy,0))]);flash(v,q-.12);LBt(v,t,c['when']+.05,c['dx']-.06,'WHEN IT DOES...','',None,RED);LBt(v,t,c['dx']-.02,c['ost'],'THAT BREAK IS','THE DIAGNOSIS',None,RED)
    elif t<c['even']:
        q=t-c['ost'];im=SC['thin'][15].copy();dust(im,t,26,500,(255,214,150));v,p=view(im,150,262,lp(1.75,1.35,ss(q,0,.6)));LBt(v,t,c['ost']+.02,c['even'],'OSTEOPOROSIS','',None,RED,220)
    elif t<c['fix']:
        im=scan(t);v,p=view(im,*keys(t,[(c['even'],(150,250,1.12)),(c['fix'],(150,235,1.24))]));x,y0,h=232,120,150;v[y0-4:y0+h+4,x-4:x+20]=(10,12,18)
        for i,cc in enumerate(((60,190,130),(240,176,50),(222,66,70))):v[y0+i*h//3+1:y0+(i+1)*h//3-1,x:x+16]=cc
        u=ss(t,c['better']-.1,c['better']+.3);yy=int(y0+h*lp(.86,.50,u)+1.5*math.sin(t*5));tri=np.array([[x-3,yy],[x-17,yy-9],[x-17,yy+9]],np.int32);cv2.fillPoly(v,[tri],(250,246,230));cv2.polylines(v,[tri],True,(16,12,20),2);LBt(v,t,c['even']+.04,c['fix'],'EVEN IF THE SCAN','LOOKS BETTER',None,AMB)
    elif t<c['hip']:
        im=castim(t);v,p=view(im,*keys(t,[(c['fix'],(150,250,1.24)),(c['hip'],(150,268,1.14))]));LBt(v,t,c['fix']+.05,c['hip'],'FIX THE WRIST','',None,TEA)
    elif t<c['ex']:
        im,h=hipim(t);v,p=view(im,150,270,lp(1.14,1.34,ss(t,c['hip'],c['ex'])));LBt(v,t,c['hip']+.05,c['ex'],'THEN PROTECT','THE HIP',None,TEA)
    elif t<c['cal']:
        im=EX[int((t-c['ex'])*13)%8].copy();dust(im,t);v,p=view(im,140,240,1.24);LBt(v,t,c['ex']+.05,c['cal'],'EXERCISE','',None,TEA)
    elif t<c['tab']:
        im=milkim(t);v,p=view(im,150,240,lp(1.12,1.2,ss(t,c['cal'],c['tab'])));LBt(v,t,c['cal']+.05,c['tab'],'CALCIUM AND','VITAMIN D',None,AMB)
    elif t<c['slow']:
        im=tabim(t);v,p=view(im,150,250,1.16);LBt(v,t,c['tab']+.05,c['slow'],'USUALLY','A TABLET TOO',None,BLU)
    elif t<c['roll']:
        im,s=quiet(t);v,p=view(im,*keys(t,[(c['slow'],(150,285,1.42)),(c['roll'],(150,266,1.18))]));gauge(v,30,'BONE',.28+.07*ss(t,c['slow']+.3,c['roll']),(250,184,58) if t>c['slow']+.5 else (240,70,78),None,0.);LBt(v,t,c['slow']+.04,c['roll'],'IT SLOWS THE','DEMOLITION CREW',None,BLU)
    elif t<c['end']+.34:
        im=rug(t);v,p=view(im,*keys(t,[(c['roll'],(150,290,1.12)),(c['mess'],(128,316,1.26)),(c['end'],(112,322,1.38)),(c['end']+.34,(150,320,1.20))]));LBt(v,t,c['roll']+.05,c['mess'],'ROLL UP THE RUG,','IF YOU LIKE',None,AMB,40);LBt(v,t,c['mess']+.04,c['end']+.30,'IT WAS ONLY','THE MESSENGER',None,RED,40)
    else:
        q=(t-c['end']-.34)/(DUR-c['end']-.34);im=MA['come'][min(4,int(q*5.4))].copy() if q<.93 else MA['m'][0].copy();dust(im,t);v,p=view(im,168,300,1.42)
    v=cuts(v,t,c,CUT+[c['solid']-.02,c['end']+.34]);return v
if __name__=='__main__':main('quietbeams',frame,DUR,sys.argv)
