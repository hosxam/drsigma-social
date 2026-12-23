import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import pickle
D_='/home/claude/px/vid/coldfeet/';_l=lambda n:pickle.load(open(D_+f'a/{n}.pkl','rb'))
Z=_l('pal');PAL,COLD=Z['PAL'],Z['COLD'];SKI,LIP,NAIL,SUIT,CUF,TRIM=[Z['ids'][k] for k in('SK','LIP','NAIL','SUIT','CUF','TRIM')]
hf=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
def bay(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def ramp2(v,p,q=.75):p=hf(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bay(*v.shape)*q),0,len(p)-1).astype(int)]
def color(pid,v,P=PAL,q=.75):
    im=np.zeros(pid.shape+(3,));b=bay(*pid.shape)
    for i in np.unique(pid):
        if i in P:k=pid==i;p=P[i];im[k]=p[np.clip(np.floor(np.clip(v[k],0,.999)*len(p)+b[k]*q),0,len(p)-1).astype(int)]
    return im
def tint(d,cold=0.,flush=.35):
    v=d['v']/255.;im=color(d['pid'],v)
    if cold>0:
        k=np.isin(d['pid'],(SKI,LIP,NAIL));ic=color(np.where(k,d['pid'],255),v,COLD);w=(cold*np.where(d['pid']==LIP,.75,.35+.65*d['ext']/255.)*k)[...,None];im=im*(1-w)+ic*w
    c=(d['cheek']/255.)[...,None]*flush*(1-.8*cold);im=im*(1-c)+np.array([226,70,66])*c*(im.mean(-1,keepdims=True)/255*.6+.5);return np.clip(im,0,255).astype(np.uint8),d['pid']!=255
nz=lambda s,seed,h=H,w=W:cv2.resize(noise(260,230,s,seed).astype(np.float32),(w,h)) if (h,w)!=(H,W) else noise(H,W,s,seed)
def view2(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def poly(im,p,c):cv2.fillPoly(im,[np.round(np.array(p)).astype(np.int32)],c)
def pl(im,p,c,w=1):cv2.polylines(im,[np.round(np.array(p)).astype(np.int32)],False,c,w)
# ------------------------------------------------ ward (460 x 520)
CW=460
def boat(im,x,y,s,c1,c2):
    o=(16,40,52);h=[(x-12*s,y),(x+12*s,y),(x+7*s,y+7*s),(x-7*s,y+7*s)];a=[(x-8*s,y),(x,y-13*s),(x,y)];b=[(x,y),(x,y-13*s),(x+8*s,y)]
    for p,c in((h,c1),(a,c2),(b,c1)):poly(im,p,c);pl(im,list(p)+[p[0]],o)
def ward(night=0.):
    Y,X=np.mgrid[0:H,0:CW].astype(float);r=np.random.default_rng(3);n1=nz(40,3,H,CW);n2=nz(3,5,H,CW);gl=np.exp(-(((X-390)/150)**2+((Y-130)/140)**2))
    v=.46+.05*n1+.035*n2+.30*gl*(1-night)-.0004*Y-.10*night;im=ramp2(v,'06201f 0c3a38 145450 1f706a 338c82 55a89a 84c4b2 b8dfcd').astype(np.uint8)
    k=(Y>246)&(Y<262);im[k]=ramp2(.6+.05*n2-.012*(Y-246),'0a2c34 164a54 266a74 3e8c94 66b0b2 a0d4d0')[k];im[(np.abs(Y-246)<1)|(np.abs(Y-262)<1)]=(8,30,34);k=(Y>=262)&(Y<430);im[k]=ramp2(.40+.05*n1+.03*n2-.0006*(Y-262)+.10*gl-.08*night+.03*(np.abs((X%46)-1)<1.2),'04161c 08262e 0e3a44 18505a 286a72 408690 66a4aa')[k]
    for i,x in enumerate(range(24,470,62)):boat(im,x,226+4*(i%2),1.,[(236,196,96),(228,120,110),(244,240,222)][i%3],[(250,226,150),(246,160,146),(255,255,250)][i%3])
    # window
    x0,y0,x1,y1=338,30,446,172;im[y0-7:y1+9,x0-7:x1+8]=(30,40,46);im[y0-5:y1+7,x0-5:x1+6]=ramp2(np.full((y1-y0+12,x1-x0+11),.8)+n2[y0-5:y1+7,x0-5:x1+6]*.05,'6a5a4c a08c74 d0bc9c f0e2c4 fffaea').astype(np.uint8);im[y0:y1,x0:x1]=(10,16,40)
    # floor
    k=Y>=430;pr=(Y-430)/90.;tx=((X-230)/(1+1.2*np.maximum(pr,0)))%34;fl=((np.abs(tx)<1.2)|(np.abs(((np.maximum(pr,0)*5.5)**1.25)%1)<.06));im[k]=ramp2(.42+.05*n1+.03*n2+.10*pr-.10*night-.09*fl+.10*np.sin((X+Y*2)/40+n1*2),'0c1420 182634 283c4c 3c5668 587688 7e9cac acc6d0')[k];im[np.abs(Y-430)<1.5]=(6,14,20)
    # shadow under the cot
    d=np.exp(-(((X-230)/250)**4+((Y-462)/34)**4));im=np.clip(im*(1-.62*d[...,None]),0,255);im=im.astype(np.uint8)
    for x in(2,452):im[380:500,max(0,x-5):x+6]=(120,70,42);cv2.circle(im,(x,500),9,(20,20,30),-1);cv2.circle(im,(x,500),4,(150,160,170),-1)
    return im
WD=ward();WN=ward(1.)
def sky(im,p):
    """p 0..1 one whole day: dawn, noon, dusk, night"""
    x0,y0,x1,y1=338,30,446,172;Y,X=np.mgrid[y0:y1,x0:x1].astype(float);u=(Y-y0)/(y1-y0);d=max(0,math.sin(p*2*math.pi+.35));dk=max(0,1-abs(d-.22)*5)*.8
    day=np.array([70,150,214])*(1-u[...,None])+np.array([188,224,232])*u[...,None];ngt=np.array([8,12,40])*(1-u[...,None])+np.array([34,40,84])*u[...,None];w=np.array([250,150,80]);c=ngt*(1-min(1,d*2))+day*min(1,d*2);c=c*(1-dk*u[...,None])+w*dk*u[...,None];b=(bay(*Y.shape)[...,None])*14;c=np.clip(np.floor((c+b)/14)*14,0,255).astype(np.uint8)
    for rr,on in((((p+.055)%1)*2,1),(((p+.555)%1)*2,0)):
        if rr<1:
            a=math.pi*(1-rr);cx,cy=(x0+x1)/2+66*math.cos(a)-x0,y1-108*math.sin(a)-y0+10;g=np.hypot(X-x0-cx,Y-y0-cy);c[g<15]=(255,236,130) if on else (236,240,250);c[(g>=15)&(g<17)]=(255,180,80) if on else (150,160,200)
            if on:c[(g>=17)&(g<30)&(bay(*Y.shape)>.18)]=(255,214,140)
            else:q=np.hypot(X-x0-cx-6,Y-y0-cy+3);c[(q<12)&(g<15)]=(200,208,232)
    if d<.15:
        r=np.random.default_rng(2)
        for i in range(24):c[r.integers(0,120),r.integers(0,108)]=(240,240,255)
    c[:,53:56]=(214,196,164);c[70:73]=(214,196,164);im[y0:y1,x0:x1]=c;return min(1,d*2.2)
def dial(im,cx,cy,r,val,t,face=(12,26,34)):
    """val 0 empty .. .5 normal"""
    a=lambda q:math.radians(200-220*q);cv2.circle(im,(cx,cy),r+3,(8,10,16),-1);cv2.circle(im,(cx,cy),r+2,(120,136,150),1);cv2.circle(im,(cx,cy),r,face,-1);w=max(3,int(r*.16))
    for q in np.linspace(0,1,int(r*3)):
        c=(230,54,64) if q<.27 else (240,176,50) if q<.37 else (54,214,150) if q<.68 else (240,176,50);x,y=cx+(r-w)*math.cos(a(q)),cy-(r-w)*math.sin(a(q));cv2.circle(im,(int(round(x)),int(round(y))),w//2,c,-1)
    for q in np.linspace(0,1,11):cv2.line(im,(int(cx+(r-w*2)*math.cos(a(q))),int(cy-(r-w*2)*math.sin(a(q)))),(int(cx+(r-w*2.8)*math.cos(a(q))),int(cy-(r-w*2.8)*math.sin(a(q)))),(150,176,186),1)
    v=val+.008*math.sin(t*9);x,y=cx+(r-w*1.6)*math.cos(a(v)),cy-(r-w*1.6)*math.sin(a(v));cv2.line(im,(cx,cy),(int(x),int(y)),(10,10,16),max(3,r//10+2));cv2.line(im,(cx,cy),(int(x),int(y)),(255,244,220),max(1,r//14));cv2.circle(im,(cx,cy),max(3,r//8),(200,60,60),-1);cv2.circle(im,(cx-1,cy-1),max(1,r//16),(255,200,190),-1)
def word(v,xy,s,col,k=1,anchor='mm',f=None):
    """big pixel word, upscaled k times"""
    f=f or VT(48);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=f))+6;h=52;m=np.zeros((h,w,3),np.uint8);txt(m,(3,h//2),s,f,(255,255,255),'lm');m=cv2.resize(m,None,fx=k,fy=k,interpolation=0)[...,0]>0;h,w=m.shape;x,y=int(xy[0]-w/2),int(xy[1]-h/2);o=cv2.dilate(np.pad(m,4).astype(np.uint8),np.ones((5,5)))>0
    def pst(mm,x,y,c):
        a,b=max(0,-y),max(0,-x);e,g=min(mm.shape[0],v.shape[0]-y),min(mm.shape[1],v.shape[1]-x)
        if e>a and g>b:v[y+a:y+e,x+b:x+g][mm[a:e,b:g]]=c
    pst(o,x-4+2,y-4+3,(8,6,12));pst(o,x-4,y-4,(18,14,24));pst(m,x,y,col)
def ecgline(im,x0,y0,x1,y1,t,hz,col,span=2.2,dim=1.):
    w=x1-x0;p=[]
    for i in range(w):T=t-(w-i)/w*span;q=(T*hz)%1;g=lambda c,s,a:a*math.exp(-((q-c)**2)/(2*s*s));e=g(.18,.04,.13)+g(.30,.018,-.14)+g(.33,.018,1)+g(.37,.018,-.28)+g(.62,.07,.26);p.append((x0+i,(y0+y1)/2+ (y1-y0)*.22-(y1-y0)*.62*e))
    p=np.array(p).round().astype(np.int32);cv2.polylines(im,[p],False,tuple(int(c*.4) for c in col),3);cv2.polylines(im,[p],False,col,1);cv2.circle(im,tuple(int(z) for z in p[-1]),2,(255,255,255),-1)
def monitor(im,x,y,t,bp=.52,hz=2.3,flashw=True,arm=True):
    """bedside monitor 132 x 112, top-left x,y"""
    w,h=134,116
    if arm:cv2.rectangle(im,(x+w//2-5,0),(x+w//2+5,y),(30,40,50),-1);cv2.rectangle(im,(x+w//2-3,0),(x+w//2+1,y),(130,146,158),-1)
    cv2.rectangle(im,(x+5,y+7),(x+w+5,y+h+7),(6,20,24),-1);cv2.rectangle(im,(x-1,y-1),(x+w+1,y+h+1),(14,16,24),-1);cv2.rectangle(im,(x,y),(x+w,y+h),(196,208,214),-1);cv2.rectangle(im,(x,y),(x+w,y+3),(244,250,252),-1);cv2.rectangle(im,(x,y+h-8),(x+w,y+h),(130,146,158),-1);cv2.rectangle(im,(x+6,y+7),(x+w-6,y+h-12),(6,16,22),-1)
    ok=bp>.36;g=(60,240,160) if ok else (255,76,84);txt(im,(x+12,y+11),'BLOOD PRESSURE',SK,(150,200,206));dial(im,x+w//2,y+49,25,bp,t)
    on=not flashw or (t*2.2)%1<.72;cv2.rectangle(im,(x+22,y+78),(x+w-22,y+99),(10,70,56) if ok else (96,14,26),-1) if on else None;txt(im,(x+w//2,y+88),'NORMAL' if ok else 'FALLING',VT(32),(190,255,220) if ok and on else g,'mm')
    for i,c in enumerate(((60,240,160),(240,180,60),(90,170,240))):cv2.circle(im,(x+w-14-i*9,y+h-4),2,c,-1)
def hud(v,t,t0,bp,feet,side='both',y=26,t1=99):
    """two small gauges: pressure needle and feet thermometer (0 cold .. 1 warm)"""
    k=ss(t,t0,t0+.18)*(1-ss(t,t1-.12,t1))
    if k<=0:return
    y=int(lp(-60,y,k));w,h=126,46
    for i,x in enumerate((7,138)):
        if side=='bp' and i:continue
        a,b=max(0,y),max(0,y+h)
        if b<=3:return
        v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):b+1,x-1:x+w+1]=(120,136,150);v[a:b,x:x+w]=(10,24,32)
        if y<4:continue
        if i==0:
            ok=bp>.36;dial(v,x+22,y+27,15,bp,t);txt(v,(x+46,y+5),'PRESSURE',SK,(150,200,206));txt(v,(x+45,y+30),'NORMAL' if ok else 'FALLING'[:7] if bp<.36 else '',VT(32) if ok else VT(32),(70,240,170) if ok else (255,84,90),'lm') if ok else txt(v,(x+45,y+30),'LOW',VT(32),(255,84,90),'lm')
        else:
            c=[int(lp(p,q,feet)) for p,q in zip((96,176,255),(255,120,70))];txt(v,(x+46,y+5),'FEET',SK,(150,200,206));txt(v,(x+45,y+30),'WARM' if feet>.6 else 'COLD' if feet<.4 else '...',VT(32),tuple(c),'lm')
            cv2.rectangle(v,(x+17,y+5),(x+25,y+33),(210,224,230),-1);cv2.circle(v,(x+21,y+36),7,(210,224,230),-1);cv2.rectangle(v,(x+19,y+7),(x+23,y+33),(20,34,44),-1);cv2.circle(v,(x+21,y+36),5,tuple(c),-1);q=int(lp(29,8,feet));cv2.rectangle(v,(x+19,y+q),(x+23,y+34),tuple(c),-1);v[y+35:y+37,x+18:x+20]=(255,255,255)
def stamp(v,q,s,x,y,col=(226,34,52),rot=-9,k=1):
    if q<0:return
    sc=1+1.1*max(0,1-q/.10);f=VT(48);d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=f))+26;h=58;m=np.zeros((h,w),np.uint8);I=np.zeros((h,w,3),np.uint8);txt(I,(w//2,h//2),s,f,(255,255,255),'mm');m[I[...,0]>0]=1;m[1:5,1:-1]=1;m[-5:-1,1:-1]=1;m[1:-1,1:5]=1;m[1:-1,-5:-1]=1
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc*k);A[0,2]+=x-w/2;A[1,2]+=y-h/2;bk=cv2.warpAffine(np.ones((h,w),np.uint8),A,(v.shape[1],v.shape[0]),flags=0)>0;mm=cv2.warpAffine(m,A,(v.shape[1],v.shape[0]),flags=0)>0;e=cv2.dilate(bk.astype(np.uint8),np.ones((5,5)))>0;v[e]=(24,12,20);v[bk]=(250,240,224);v[mm]=col
# ------------------------------------------------ the cot
COT=[tint(d,.42) for d in _l('cot')];_u=_l('up');UP=[tint(d,.30*(1-i/3) if i<3 else 0,.5) for i,d in enumerate(_u)];_c=_l('cot');HANDP=[d['hand'] for d in _c];UHAND=[(CW-1-d['hand'][0],d['hand'][1]+22) for d in _u];CIDX=[0,.5,1,1.5,2,2.5,3,3.4,4]
def _br(d,a):
    im,m=a;s=np.isin(d['pid'],(SUIT,CUF));s[:,:150]=False;s[:,300:]=False;s2=np.zeros_like(s);s2[:-1]=s[1:];b=im.copy();b[s2]=np.roll(im,-1,0)[s2];return b,m|s2
CDY=22
def _fl(a):return tuple(np.roll(np.pad(q[:,::-1],((0,0),(0,0))+((0,0),)*(q.ndim-2)),CDY,0) for q in a)
COTB=_fl(_br(_c[8],COT[8]));UPB=[_fl(_br(_u[i],UP[i])) for i in(3,4)];COT0B=_fl(_br(_c[0],COT[0]));COT=[_fl(a) for a in COT];UP=[_fl(a) for a in UP]
def cot(im,a):im[a[1]]=a[0][a[1]]
FACE=[tint(d,.38 if i<3 else (.18 if i==3 else 0),.32 if i<4 else .5) for i,d in enumerate(_l('face'))];FACE=[(a[:,::-1],m[:,::-1]) for a,m in FACE]
# wall seen behind the close-up face
def _wall2():
    Y,X=np.mgrid[0:H,0:W].astype(float);v=.42+.06*noise(H,W,40,3)+.03*noise(H,W,3,4)+.30*np.exp(-(((X-280)/150)**2+((Y-60)/170)**2));im=ramp2(v,'06201f 0c3a38 145450 1f706a 338c82 55a89a 84c4b2').astype(np.uint8);boat(im,92,120,2.6,(228,120,110),(246,160,146));boat(im,232,150,2.6,(236,196,96),(250,226,150));return im
WALL2=_wall2()
# ------------------------------------------------ foot
F_=_l('foot');PT=F_['pt'];FCOLD={k:[tint(d,.50) for d in F_[k]] for k in('toe','press','touch')};FWARM={k:[tint(d,0) for d in F_[k]] for k in('toe','touch')}
SKF=np.isin(F_['toe'][0]['pid'],(SKI,NAIL))
def foot(kind,i,warm=0.):
    a,m=FCOLD[kind][i]
    if warm<=0:return a.copy()
    b=FWARM[kind][i][0].astype(float);k=np.isin(F_[kind][i]['pid'],(SKI,NAIL));Y,X=np.mgrid[0:H,0:W];w=np.clip(warm*1.8-(400-Y)/300.*.8,0,1);w=np.where(bay(H,W)+.5<w,1,0)[...,None]*k[...,None];g=b.copy();q=k[...,None]*.16*min(1,warm);g=g*(1-q)+np.array([250,96,90])*q;return np.clip(a*(1-w)+g*w,0,255).astype(np.uint8)
def patch(im,s,mask,r=17):
    """pressed spot: pale oval, s = how pale"""
    if s<=0:return
    Y,X=np.mgrid[0:H,0:W];d=np.hypot((X-PT[0])/1.15,(Y-PT[1])/1.0)+1.6*np.sin(np.arctan2(Y-PT[1],X-PT[0])*5);k=mask&(d<r);w=np.clip((r-d)/5.,0,1)*s;b=(bay(H,W)+.5);l=np.round((w+(b-.5)*.25)*5)/5;l=np.clip(l,0,1)[...,None]*k[...,None];im[:]=np.clip(im*(1-l)+(np.array([250,243,232]))*l,0,255).astype(np.uint8)
# ------------------------------------------------ iv hand
IV=_l('iv');IVC=tint(IV,.42)[0];IVW=tint(IV,.05)[0]
def _dress(im):
    Y,X=np.mgrid[0:H,0:W].astype(float);c=(IV['entry']+IV['hub'])/2;a=IV['hub']-IV['entry'];a=a/np.linalg.norm(a);u=(X-c[0]+4*a[0])*a[0]+(Y-c[1]+4*a[1])*a[1];w=-(X-c[0])*a[1]+(Y-c[1])*a[0];q=np.maximum(np.abs(u)/33,np.abs(w)/25);k=(q<1)&np.isin(IV['pt'],(2,80,81));im[k]=np.clip(im[k]*.66+np.array([232,244,250])*.34,0,255);e=(q<1)&(q>.93)&(IV['pt']==2);im[e]=(246,252,255);g=k&(np.abs(u+w*.6+14)<2);im[g]=np.clip(im[g].astype(int)+40,0,255);return im
IVC,IVW=_dress(IVC),_dress(IVW)
def ivhand(t,warm=0.,flow=1.,sp=3.):
    im=IVC.copy()
    if warm>0:k=bay(H,W)+.5<warm;im[k]=IVW[k]
    L=IV['line']
    if flow>0:
        n=len(L)
        for j in range(16):
            i=int((1-((t*sp*.5+j/16)%1))*(n-1));x,y=L[i];q=L[max(0,i-3)];cv2.line(im,(int(x),int(y)),(int(q[0]),int(q[1])),(60,170,230),3);cv2.line(im,(int(x),int(y)),(int(q[0]),int(q[1])),(240,252,255),1)
        e,h=IV['entry'],IV['hub'];d=(e-h)/np.linalg.norm(e-h)
        for j in range(4):   # wave travelling up the vein under the skin
            u=((t*sp*.6+j/4)%1);p=e+d*u*30;r=int(4+3*u);k=np.zeros((H,W),np.uint8);cv2.circle(k,(int(p[0]),int(p[1])),r,1,-1);k=(k>0)&(IV['pt']==2)&(bay(H,W)>-.05);im[k]=np.clip(im[k]*.55+np.array([96,176,226])*.45,0,255).astype(np.uint8)
    return im
# ------------------------------------------------ see-through girl
FG=_l('fig');_f=FG['fr']/255.;_Y,_X=np.mgrid[0:H,0:W].astype(float)
_BR=asset('brain_front');BRS=[cv2.resize(_BR['im'],(62,57),interpolation=0),cv2.resize(_BR['m'].astype(np.uint8),(62,57),interpolation=0)>0];HS=[(cv2.resize(a,(43,66),interpolation=0),cv2.resize(m.astype(np.uint8),(43,66),interpolation=0)>0) for a,m in HB]
def _fbg():
    v=.30+.10*noise(H,W,40,8)+.22*np.exp(-(((_X-150)/110)**2+((_Y-230)/190)**2));im=ramp2(v,'0a0620 140c34 20144c 301e66 443082 5e489c').astype(np.uint8);k=((_X%30)<1)|((_Y%30)<1);im[k]=np.clip(im[k].astype(int)+9,0,255);return im
FBG=_fbg();_ln=FG['ln']
def _holo(cold):
    p=hf('10244a 1a3c6e 285c96 3c84bc 62b2dc 9ce0f4 dcfaff');v=.10+.66*_f**1.1+.18*FG['lum']/255.;im=FBG.copy();m=FG['m'];im[m]=(ramp2(v,p)*.86+im*.14)[m];im[_ln&m]=(140,226,246);return im
HOL=_holo(0);ARTP=hf('3a040c 6a0c18 a01824 d02c34 ee5448 ff8a70 ffc4a8');PALP=hf('2a2a4a 44486e 666e94 8c98b8 b4c0d4 dce4ee f6faff')
ACH=[]
for _q in FG['lv']:
    _v=_q['v']/255.;ACH.append((ramp2(_v,ARTP),ramp2(_v,PALP)))
_pbk=[(cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0)&~q['m'] for q in FG['lv']]
def girl(t,lv,hz=2.3,vol=1.,fill=None,glow=None):
    """lv 0..1 pinch ; vol 0..1 how much blood ; fill: distance front (warm behind it)"""
    i=int(round(cl(lv)*6));q=FG['lv'][i];im=HOL.copy();p=q['p']/255.;d=q['d']/20.
    if fill is not None:
        i0=int(round(0));q0=FG['lv'][0];near=(q0['d']/20.)<fill;m=np.where(near,q0['m'],q['m']);R0,P0=ACH[0];R1,P1=ACH[6];qa=np.where(near[...,None],R0,P1*np.clip((p[...,None]-.2)*1.6,0,1)+R1*(1-np.clip((p[...,None]-.2)*1.6,0,1)));d=np.where(near,q0['d']/20.,d)
        front=q0['m']&(np.abs(q0['d']/20.-fill)<.45);o=_pbk[0]
    else:
        m=q['m'];w=np.clip((p-.25)*1.7,0,1)*lv;w=(w+bay(H,W)*.25*(w>0)).clip(0,1)[...,None];qa=ACH[i][0]*(1-w)+ACH[i][1]*w;front=None;o=_pbk[i]
    if vol<1:qa=qa*(1-.30*(1-vol))
    pu=.80+.34*np.maximum(0,np.sin(d*1.5-t*hz*2*np.pi))**4;im[o]=(im[o]*.35).astype(np.uint8);im[m]=np.clip(qa*pu[...,None],0,255)[m]
    if vol<1:
        k=m&(((d*2.1-t*3.0+7*np.sin(d*3))%1)<(1-vol)*.9)&(bay(H,W)>-.1);im[k]=(im[k]*.45+np.array([40,30,70])*.55).astype(np.uint8)
    if front is not None:im[front]=(255,236,200)
    bx,by=FG['brain'];put(im,*BRS,bx,by+4,1.,0);hx_,hy=FG['heart'];a,mm=HS[int(((t*hz)%1)*24)%24];s=1.+.10*max(0,math.sin((t*hz%1)*2*math.pi));put(im,a,mm,hx_+6,hy+8,s)
    return im
# ------------------------------------------------ skin block
SL=_l('slab');P_A=hf('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2');P_L=hf('2e2438 4c4060 72688c 9a94b4 c0bcd2 e0dee8 f8f6fa');P_V=hf('0a0c26 141a42 212c64 304488 4662a8 6484c2');P_M=hf('3a1408 6e2c14 a04e24 cc7a3c ecaa64 fcd8a0')
WSK,CSK=PAL[SKI],COLD[SKI]
def _slab(i):
    l=SL['lv'][i];k_=i/9.;im=SL['bg'].astype(float);b=bay(H,W);s=SL['sk'];sv=SL['sv']/255.;w=ramp2(sv,WSK);c=ramp2(sv,CSK);im[s]=(w*(1-.8*k_)+c*.8*k_)[s]
    a=SL['air'];im[a]=ramp2(.25+.10*noise(H,W,30,4)+.003*_Y,'0a0620 140c34 20144c 301e66 443082')[a]
    im[l['sh']]*=.5;v=l['v']/255.;p=l['p']
    for q,P,Q in((3,P_V,None),(0,P_A,None),(1,P_A,.55),(2,P_A,.95)):
        k=p==q;z=ramp2(v,P);
        if Q:z=z*(1-Q*k_)+ramp2(v,P_L)*Q*k_
        im[k]=z[k]
    k=p==7;im[k]=ramp2(v+.08*k_,P_M)[k];im[l['e']]=(26,6,14);return np.clip(im,0,255).astype(np.uint8)
SLB=[_slab(i) for i in range(10)]
def _cell(r,pale=0):
    n=2*r+3;y,x=np.mgrid[0:n,0:n]-n//2;d=np.hypot(x,y);im=np.zeros((n,n,3),np.uint8);m=d<=r+.6;im[m]=(70,4,14);im[d<=r-.2]=(196,24,36);im[(d<=r-.2)&(x+y<-r*.5)]=(255,120,104);im[(d<r*.42)]=(140,12,26);return im,m
CE=[_cell(5),_cell(4),_cell(3)]
def stampc(im,c,x,y,ban=None):
    a,m=c;h,w=m.shape;x,y=int(round(x))-w//2,int(round(y))-h//2
    if x<0 or y<0 or x+w>im.shape[1] or y+h>im.shape[0]:return
    k=m if ban is None else m&~ban[y:y+h,x:x+w];im[y:y+h,x:x+w][k]=a[k]
def slab(t,lv,ph=None):
    i=int(round(cl(lv)*9));im=SLB[i].copy();l=SL['lv'][i];ban=(l['p']==7)|(l['p']==3);ph=t if ph is None else ph;r=np.random.default_rng(3)
    for n,(C,kd) in enumerate(SL['paths']):
        if kd==3:continue
        num,sp,c=((16,.22,0),(int(6-3.5*lv),.42*(1-.55*lv),0 if lv<.3 else 1 if lv<.6 else 2),(int(round(4-3.2*lv)),.55*(1-.6*lv),2))[kd]
        for j in range(num):u=(ph*sp+j/max(1,num)+n*.137+.03*r.random())%1;x,y=C[int(u*(len(C)-1))];stampc(im,CE[c],x+(r.uniform(-7,7) if kd==0 else 0),y+(r.uniform(-8,8) if kd==0 else 0),ban)
    return im
# ------------------------------------------------ garden
GD=_l('garden')
def _garden():
    b=bay(H,W);n1=noise(H,W,40,3);n2=noise(H,W,3,4);bx=((_X+(np.floor(_Y/15)%2)*19)%38);v=.56+.06*n1+.05*n2+.10*np.exp(-((_X-60)/120)**2)-.0006*_Y;im=ramp2(v,'3a1410 5e2418 843824 a85034 c66e4a de9268 f0b890').astype(float);im[(bx<2)|((_Y%15)<2)]=(206,176,146);k=(bx>=2)&(bx<3.4)|(((_Y%15)>=2)&((_Y%15)<3.2));im[k]*=1.14
    g=_Y>236+5*np.sin(_X*.05);bl=np.sin(_X*1.7+3*n2)*np.sin(_Y*.42+_X*.3);im[g]=ramp2(.40+.10*n1+.16*bl+.0010*(_Y-236)+.05*n2,'0a2a12 124418 1e6420 34882a 58aa36 8cca4c c6e67c')[g];k=np.abs(_Y-(236+5*np.sin(_X*.05)))<6;im[k&(b>0)]=(24,80,30)
    r=np.random.default_rng(6)
    for i in range(46):
        x,y=int(r.integers(0,W)),int(r.integers(262,H-4));c=[(255,250,240),(255,214,80),(236,120,170)][i%3];im[y-1:y+2,x]=c;im[y,x-1:x+2]=c;im[y,x]=(255,190,40)
    sh=(np.sin((_X*.9+_Y*.55)/34.+2*n1)>.35)&(_Y<236);im[sh]*=.80;return np.clip(im,0,255).astype(np.uint8)
GBG=_garden();TAPS=[]
for p,v in GD['tap']:
    k=p!=255;a=GBG.copy();s=np.roll(np.roll(k,7,1),6,0)&~k;a[s]=(a[s]*.55).astype(np.uint8);a[k]=np.clip(color(p,v/255.,GD['PAL']),0,255).astype(np.uint8)[k];TAPS.append(a)
def _gar2():
    v=.55+.16*noise(H,W,34,8)+.05*noise(H,W,3,2);sk=ramp2(.40+.0016*_Y+.05*noise(H,W,50,3),'3c8ccc 62aade 8cc6ec b8e0f4 e2f4fa');hd=ramp2(v-.0004*(_Y-240),'0c3018 184c22 2c6e2e 48923c 74b450 a8d470');y0=200+22*np.sin(_X*.021+1)+9*np.sin(_X*.09);im=np.where((_Y>y0)[...,None],hd,sk).astype(np.uint8);k=_Y>350+6*np.sin(_X*.04);im[k]=ramp2(.50+.10*noise(H,W,30,4)+.14*np.sin(_X*1.3)*np.sin(_Y*.3+_X*.2),'124418 1e6420 34882a 58aa36 8cca4c c6e67c').astype(np.uint8)[k]
    r=np.random.default_rng(8)
    for i in range(26):
        x,y=r.integers(0,W),r.integers(230,350);c=[(250,120,150),(255,220,110),(250,250,244)][i%3];cv2.circle(im,(int(x),int(y)),int(r.integers(3,6)),c,-1);cv2.circle(im,(int(x),int(y)),2,(255,190,70),-1)
    return im
GB2=_gar2();GRIP=[]
for p,v in GD['grip']:GRIP.append((np.clip(color(p,v/255.,GD['PAL']),0,255).astype(np.uint8),p!=255))
def jet(im,x,y,vx,vy,g,t,w,n=60,fan=0.,dt=.02,seed=0,stop=520):
    """ballistic stream with foam and drops"""
    r=np.random.default_rng(seed);P=[]
    for i in range(n):u=i*dt;P.append((x+vx*u,y+vy*u+.5*g*u*u))
    P=np.array(P);P=P[P[:,1]<stop]
    if len(P)<2:return
    for th,c in((w+4,(30,86,140)),(w+2,(74,156,214)),(max(1,w),(150,214,244))):pl(im,P,c,int(th))
    for j in range(len(P)//2):
        u=((t*3.1+j*.137)%1)*(len(P)-2);i=int(u);a,b=P[i],P[i+1];o=((j*7)%5-2)*w*.16;cv2.line(im,(int(a[0]+o),int(a[1]+o)),(int(b[0]+o),int(b[1]+o)),(246,253,255),1)
    m=int(26+60*fan)
    for j in range(m):
        s=r.uniform(.75,1.12);a=r.normal(0,.05+.22*fan);u=((t*r.uniform(.8,1.4)+r.random())%1)*n*dt;ca,sa=math.cos(a),math.sin(a);X,Y=vx*s*ca-vy*s*sa,vx*s*sa+vy*s*ca;px,py=x+X*u,y+Y*u+.5*g*u*u
        if 1<px<im.shape[1]-2 and 1<py<min(stop+8,im.shape[0]-2):px,py=int(px),int(py);im[py-1:py+1,px:px+2]=(90,170,224);im[py-1,px]=(244,252,255)
    if P[-1,1]>stop-12:
        for j in range(12):a=r.uniform(0,math.pi);q=(t*3+r.random())%1;px,py=int(P[-1,0]+14*q*math.cos(a)),int(P[-1,1]-10*math.sin(a)*q*(1-q)*3);im[max(0,py-1):py+1,max(0,px):px+2]=(220,244,255)
# ------------------------------------------------ props
PR=_l('props')
def bag(t,lev,sq=0.):
    """lev 1 full .. 0 empty"""
    d=PR['bag'];p=d['part'];v=d['v']/255.;A=d['A'];im=BAGBG.copy();x,y=A[...,0],A[...,1];sh=np.roll(np.roll(d['m'],10,1),9,0)&~d['m'];im[sh]=(im[sh]*.6).astype(np.uint8);top=lp(-1.35,1.30,lev)+.02*np.sin(x*9+t*8);k=p==1;im[k]=np.clip(ramp2(v*.72+.30,'5a7c90 86a8b8 b4d0da dcecf0 f4fbfc ffffff')*.82+im*.18,0,255).astype(np.uint8)[k];k=(p==1)&(y<top);im[k]=ramp2(v*.80+.14,'0e4a7a 1a6ca6 2f92cc 5cb6e4 98d8f4 d4f2fc ffffff').astype(np.uint8)[k];k=(p==1)&(np.abs(y-top)<.025);im[k]=(240,252,255)
    for q,P in((2,'3a4a58 6a7e90 9ab0c0 ccdce4 f2f8fa'),(3,'2a3440 5a6a78 98a8b4 d8e2e8 ffffff'),(4,'3c6a80 6a9cb0 a0ccd8 d4eef2 ffffff'),(5,'3c6a80 6a9cb0 a0ccd8 d4eef2 ffffff')):k=p==q;im[k]=ramp2(v,P).astype(np.uint8)[k]
    im[d['e']]=(16,24,40);k=(p==4)&(y<-2.75);im[k]=ramp2(v*.8+.1,'0e4a7a 1a6ca6 2f92cc 5cb6e4 98d8f4').astype(np.uint8)[k]
    ys,xs=np.nonzero(p==4);cx=int(xs.mean());y0=ys.min();j=np.arange(y0,520)
    for w,c in((5,(50,140,200)),(3,(140,212,244)),(1,(255,255,255))):
        for yy in j:
            o=int(1.2*math.sin(yy*.5-t*40));im[yy,cx-w//2+(o if w==1 else 0):cx+w//2+1+(o if w==1 else 0)]=c
    r=np.random.default_rng(4)
    for i in range(16):   # bubbles rise
        u=(t*r.uniform(.5,1.1)+r.random())%1;xx,yy=int(r.uniform(66,205)),int(lp(345,60,u));
        if p[yy,xx]==1 and y[yy,xx]<top[yy,xx]-.05:cv2.circle(im,(xx,yy),2,(214,242,252),1)
    # printed label
    X0,Y0,X1,Y1=74,138,204,266;q=np.zeros((H,W),bool);q[Y0:Y1,X0:X1]=True;im[q]=(im[q]*.16+np.array([250,252,250])*.84).astype(np.uint8);im[Y0:Y0+14,X0:X1]=(28,96,160);txt(im,(139,Y0+38),'STERILE',VT(32),(28,96,160),'mm');txt(im,(139,Y0+70),'0.9%',VT(48),(20,34,60),'mm');txt(im,(139,Y0+104),'SALINE',VT(48),(20,34,60),'mm')
    for i in range(1,9):yy=int(lp(100,340,i/9));im[yy:yy+2,214:(226 if i%2 else 220)]=(40,90,140)
    return im
BAGBG=(lambda v:ramp2(v,'06201f 0c3a38 145450 1f706a 338c82 55a89a').astype(np.uint8))(.36+.08*noise(H,W,40,3)+.03*noise(H,W,3,4)+.26*np.exp(-(((_X-240)/130)**2+((_Y-120)/190)**2)))
def kilo(t,ml):
    d=PR['kg'];p=d['part'];v=d['v']/255.;A=d['A'];im=BAGBG.copy();y=A[...,1]
    k=p==3;im[k]=ramp2(v*.7+.08,'1a2434 2c3c50 465a72 6a8098 94aabe c2d2de eaf2f6').astype(np.uint8)[k];k=p==1;im[k]=ramp2(v,'2a1a06 5a3a0c 90621a c4902e e8b84c fae08a fff8d8').astype(np.uint8)[k];k=p==2;im[k]=np.clip(ramp2(v*.55+.40,'5a7c90 86a8b8 b4d0da dcecf0 f4fbfc ffffff')*.62+im*.38,0,255).astype(np.uint8)[k]
    top=.14+2.0*ml/20.+.012*math.sin(t*22);k=(p==2)&(y<top)&(y>.12);im[k]=ramp2(v*.75+.16,'0e4a7a 1a6ca6 2f92cc 5cb6e4 98d8f4 d4f2fc').astype(np.uint8)[k];k=(p==2)&(np.abs(y-top)<.022);im[k]=(240,252,255);im[d['e']]=(16,24,40)
    return im
def kiloxy(y):
    q=np.abs(PR['kg']['A'][...,1]-y)+(PR['kg']['part']!=2)*9;yy,xx=np.nonzero(q<.02);return int(xx.mean()),int(yy.mean())
