import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
from kit import _X,_Y,_b
AD='/home/claude/px/vid/sockbowel/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
C,DUR=cues('sockbowel',dict(bow=('swallow',0,-.06),eight=('hes eight',0,-.08),scream=('he screams',0,-.06),knees=('and pulls',0,-.06),quiet=('then he',0,-.08),like=('like nothing',0,-.05),fift=('fifteen',0,-.06),again=('he screams',1,-.06),look=('look inside',0,-.08),cold=('he had',0,-.10),glands=('and the glands',0,-.05),swollen=('swollen',0,-.05),grab=('so the bowel',0,.10),push=('and tries',0,-.05),food=('like food',0,-.06),pull=('it pulls',0,-.06),bowel=('bowel inside',0,-.06),inside=('inside bowel',0,-.05),sock=('like a',0,-.08),fold=('folding',0,-.05),every=('every',0,-.08),deeper=('it deeper',0,-.05),thats=('thats the',0,-.08),ves=('and the vessels',0,-.08),drag=('dragged in',0,-.05),choke=('so the blood',0,-.06),xray=('his x',0,-.08),clear=('that doesnt',0,-.05),us=('do an',0,-.08),rings=('rings',0,-.05),ins2=('inside rings',0,-.05),target=('a target',0,-.05),stable=('if hes',0,-.08),knife=('need a',0,-.05),air=('he needs',0,-.08),gently=('gently',0,-.05),below=('from below',0,-.05),pushes=('it pushes',0,-.08),allw=('all the',0,-.05),out=('out',0,.02),perit=('peritonitis',0,-.10),shock=('or shock',0,-.05),surg=('then its',0,-.08),waves=('a baby',0,-.08),colic=('dont call',0,-.05),sock2=('look for',0,-.08)),tail=1.05)
c=C
# ------------------------------------------------ one palette table for every baked map
sys.path.insert(0,AD);import importlib.util
def _pal(f):   # take the palette dictionaries without running the bakes
    s=open(AD+f).read();g=dict(hx=hx,np=np);out=[];ns={}
    for ln in s.split('\n'):
        if ln.startswith(('SER,','KN,','SK,')) or ln.startswith(('PAL=','PAL[','DUS=','PALE=',' SERO:')) :out.append(ln)
    exec('\n'.join(out),g);return g
gT=_pal('bake_tele.py');gS=_pal('bake_sock.py');gB=_pal('bake_baby.py')
NL=16;TAB=np.zeros((256,NL,3));NN=np.ones(256);TA2=np.zeros((256,NL,3))
for P in(gT['PAL'],gS['PAL'],gB['PAL']):
    for i,p in P.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(NL),len(p)-1)]
TA2[:]=TAB
for P in(gT['DUS'],gB['PALE']):
    for i,p in P.items():TA2[i]=p[np.minimum((np.arange(NL)*len(p)/NN[i]).astype(int),len(p)-1)]
BAY=(np.tile(B8,(66,38))[:H,:W])*.75
def paint(im,pid,v,k2=None):
    """im gets the baked map ; k2 = weight (scalar or map) of the second palette (dusky / pale)"""
    m=pid!=255;n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+BAY),0,n-1).astype(np.intp);a=TAB[pid,l]
    if k2 is not None:
        b=TA2[pid,l];k=k2[...,None] if np.ndim(k2) else k2;a=a*(1-k)+b*k
    im[m]=a[m].astype(np.uint8);return m
# ------------------------------------------------ data
TE=_l('tele');SO=_l('sock');BA=_l('baby');MI=_l('misc');HN=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))
for L in SO.values():
    for d in L:
        for k in('y','s','part'):d.pop(k,None)
DS=np.array([d['D'] for d in TE]);CX,RIM=132.,170.
BGS=bgd('0e040a 1a0812 2a0e1a 3e1826 542636',7,(60,200,150))
def loops(im,pal,L):
    for pts,rad in L:
        d,u=polyd(_X,_Y,bez(pts,30));k=d<rad;v=.10+.62*np.sqrt(np.clip(1-(d/rad)**2,0,1))+.03*np.sin(u*70)+.05*noise(H,W,3,int(rad));im[k]=ramp(np.clip(v,0,.99),pal,.8)[k];im[(d>=rad)&(d<rad+1.8)]=(8,2,6)
loops(BGS,hx('10040a 1e0912 300f1c 461a28 5c2836'),[([(-20,60),(30,20),(60,80),(10,140)],26),([(-30,230),(20,190),(50,250),(0,300)],28),([(-20,420),(30,360),(60,430),(20,520)],27),([(230,-20),(270,60),(330,80),(330,160)],26),([(320,260),(260,330),(290,420),(330,460)],27)])
bend=lambda y,t:3.5*np.sin(y/88.+.6)+1.1*np.sin(t*1.6+y/46.)
RO=107.
def sec(t,D,isch=0.,sq=(),glow=0.,flow=1.,air=None,jit=0.):
    """cut-away bowel. sq=[(y,depth,width)] squeezing rings ; air=y of the air front"""
    f=TE[int(np.argmin(np.abs(DS-D)))];Y=_Y;X=_X;g=np.zeros((H,1))
    yy=np.arange(H)[:,None].astype(float)
    for y0,k,w in sq:g+=k*np.exp(-((yy-y0)/w)**2)
    s=1-np.clip(g,0,.5);dx=X-CX-bend(yy,t);a=np.abs(dx);ri=RO*s;src=np.where(a<ri,a/s,RO+(a-ri)*(160-RO)/(160-ri));mx=(CX+np.sign(dx)*src).astype(np.float32);my=(Y+np.float32(jit)).astype(np.float32)
    r=lambda q,b:cv2.remap(q,mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=b)
    pid=r(f['pid'],255);v=r(f['v'],0);fo=r(f['fold'],0)/255.;im=BGS.copy()
    if glow>0:
        k=(pid==4);v=np.where(k,np.clip(v+glow*(26+22*math.sin(t*7)),0,255),v)
    fo=fo*np.clip((yy-(RIM-20))/70,0,1);m=paint(im,pid,v,np.clip(fo*isch,0,1) if isch>0 else None)
    fw=lambda x,y:(CX+bend(y,t)+(x-CX)*float(s[int(cl(y,0,H-1)),0]),y)
    if flow>0:
        P=f['path'];ins=f['ins']
        for i in range(len(P)):
            sl=1-.92*ins[i]*isch;n=2 if ins[i]<.5 else 1
            for j in range(n):
                u=((t*.55*flow*sl+i*.37+j/n)%1);q=P[i][int(u*(len(P[i])-1))];x,y=fw(q[0],q[1]-1.6)
                if 2<x<W-3 and 2<y<H-3 and ins[i]*isch<.75:x,y=int(x),int(y);im[y:y+2,x:x+2]=(255,206,186)
        for i in range(16):y=(t*70*flow+i*36)%560-20;x=292+4*math.sin(y/37.)+2*math.sin(y/13.);x,_=fw(x,y);cv2.circle(im,(int(x),int(y)),1,(255,190,170),-1)
    if air is not None:
        ap=RIM+D+24;L=(np.abs(dx)<(R3I:=88)*s-1)&(Y>air)&(Y>ap-10)&((pid==3)|(pid==4)|(pid==8));k=L&(BM<.40+.10*np.sin(Y/9-t*9));im[k]=np.clip(im[k]*.42+np.array([120,214,255])*.62,0,255).astype(np.uint8)
        fy=air+16*(dx/88)**2;e=(np.abs(Y-fy)<1.7)&(np.abs(dx)<88*s)&(Y>ap-10);im[e]=(226,250,255);e=(np.abs(Y-fy-7)<1.)&(np.abs(dx)<84*s)&(Y>ap-10)&(BM<.6);im[e]=(160,224,255)
        rr=np.random.default_rng(4)
        for i in range(30):
            x=CX+rr.uniform(-74,74);h_=max(20,540-air);y=540-((t*rr.uniform(170,250)+rr.uniform(0,900))%h_);r_=rr.integers(3,7);x,y=fw(x,y)
            if y>max(air,ap)+22 and y<H-10:chev(im,x,y,r_)
    return im,fw
def virus(im,t,a,n=16,al=1.,D=0.):
    pd=TE[0]['pid']
    r=np.random.default_rng(12)
    for i in range(n):
        x=CX+r.uniform(-34,34);y=(r.uniform(0,520)+(t-a)*r.uniform(22,48))%520;w=30 if y<150 else 74;x=CX+(x-CX)/34*w+4*math.sin(t*2+i);R=5+i%2
        if r.random()>al:continue
        iy,ix=int(cl(y,0,H-1)),int(cl(x,12,W-13))
        if pd[iy,ix-12]!=3 or pd[iy,ix+12]!=3:continue
        for j in range(8):
            an=j*math.pi/4+t*.8+i;cv2.line(im,(int(x+math.cos(an)*R),int(y+math.sin(an)*R)),(int(x+math.cos(an)*(R+3)),int(y+math.sin(an)*(R+3))),(150,236,150),1);px,py=int(x+math.cos(an)*(R+3)),int(y+math.sin(an)*(R+3))
            if 0<px<W-1 and 0<py<H-1:im[py,px]=(230,255,200)
        _b(im,x,y,R,hx('0c3a24 1a6a3e 38a45a 86d880 dcffc0'),(4,20,14))
FDP=hx('3a2408 6a4a14 a07a28 d0a844 f0d888')
def food(im,fw,t,y0,n=9,seed=3,sp=0.):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=fw(CX+r.uniform(-17,17),y0+r.uniform(-20,20)+sp*i);
        if 6<y<H-8:_b(im,x+1.5*math.sin(t*4+i),y,r.uniform(5,9),FDP,(30,14,6))
# ------------------------------------------------ baby in the cot
def cot():
    w=.55+.10*noise(H,W,34,3)+.05*noise(H,W,9,5);fo=np.sin((_X*.9+_Y*.5)/21+2.2*noise(H,W,60,8));w+=.07*fo-.10*np.clip(np.hypot((_X-150)/210,(_Y-250)/330)-.55,0,1);im=ramp(np.clip(w,0,.99),hx('2a4a68 3e6688 5a86a8 7ea8c4 a6c8dc cfe4ee eef7fa'),.8)
    k=((_X.astype(int)//1)%34<2)&False
    for x in range(-10,320,40):
        for y in range(6,520,44):
            X0=x+(20 if (y//44)%2 else 0);q=np.hypot(_X-X0,_Y-y);k=(q<4.2)&~(np.hypot(_X-X0-2,_Y-y+1.5)<3.6);im[k]=(248,236,176)
    wd=hx('3a1e0e 5e3418 864e26 ae7038 d0964e eabc78 f8dcaa')
    for x0,x1 in((-4,24),(276,304)):
        k=(_X>x0)&(_X<x1);u=(_X-x0)/(x1-x0);v=.30+.55*np.sin(np.clip(u,0,1)*math.pi)**.7-.25*u+.05*np.sin(_X*1.4+3*noise(H,W,30,4))+.03*noise(H,W,3,6);im[k]=ramp(np.clip(v,0,.99),wd,.7)[k];s=(_X>=x1)&(_X<x1+9) if x0<0 else (_X>=x1);im[s]=(im[s]*.62).astype(np.uint8)
        for e in(x0,x1):k=np.abs(_X-e)<1;im[k]=(30,14,8)
    return im
COT=cot();COTR=np.clip((COT@np.array([.3,.59,.11]))[...,None]*np.array([.86,.46,.52]),0,255).astype(np.uint8)
def baby(t,kind,i,k2=0.,sc=1.,dy=0.,bg=None):
    d=BA[kind][i%len(BA[kind])];im=(COT if bg is None else bg).copy();pid,v=d['pid'],d['v']
    if sc!=1. or dy:
        A=np.float32([[sc,0,150*(1-sc)],[0,sc,300*(1-sc)+dy]]);pid=cv2.warpAffine(pid,A,(W,H),flags=0,borderValue=255);v=cv2.warpAffine(v,A,(W,H),flags=0)
    m=pid!=255;s=np.roll(np.roll(m,9,0),6,1)&~m;im[s]=(im[s]*.60).astype(np.uint8);s=np.roll(np.roll(m,4,0),2,1)&~m;im[s]=(im[s]*.75).astype(np.uint8);paint(im,pid,v,k2 if k2>0 else None);return im
def calm(t,close=False,k2=0.):
    q=t%2.3;i=3 if q<.12 else 1 if .9<q<1.7 else 0;return baby(t,'calmc' if close else 'calmw',i,k2,1+.007*math.sin(t*3.6))
def cry(t,close=False,k2=.38):return baby(t,'cc' if close else 'cw',int(t*13),k2,1.,1.2*math.sin(t*33))
def tears(im,t,sc=1.):
    for s in(-1,1):
        for j in range(2):
            q=(t*1.5+j*.5+.2*s)%1;x=150+s*(54+9*q);y=207+50*q;_b(im,x,y,3.2,hx('2a78b0 6cbce6 c4ecff ffffff'),(20,60,100))
def painf(x):
    p=0
    for a,b in((c['scream'],c['quiet']-.10),(c['again'],c['look']+.2)):p=max(p,float(ss(x,a-.05,a+.25)*(1-ss(x,b-.3,b))))
    for a in SQT:p=max(p,math.exp(-((x-a-.12)/.17)**2))
    if x>c['waves']:p=max(p,max(0,math.sin((x-c['waves'])*2*math.pi/.78))**.8)
    return p
def strip(v,t,t0,t1,nm='PAIN',span=3.4,y0=28):
    if t<t0 or t>t1:return
    y=int(lp(-44,y0,ss(t,t0,t0+.16)));x0,x1,h=34,236,40;a=max(0,y)
    if y+h<2:return
    v[max(0,y-2):y+h+2,x0-2:x1+2]=(16,12,20);v[a:y+h,x0:x1]=(30,16,26)
    if y<4:return
    for i in range(0,x1-x0,12):v[y:y+h,x0+i]=(52,28,42)
    for i in range(0,h,10):v[y+i,x0:x1]=(52,28,42)
    n=x1-x0-58;P=[]
    for i in range(n):
        tt=t-(1-i/n)*span;z=painf(tt);z=z*(.86+.14*math.sin(tt*41));P.append((x0+54+i,int(y+h-6-z*(h-14))))
    q=np.array(P,np.int32);cv2.fillPoly(v,[np.r_[q,[[x0+54+n-1,y+h-3],[x0+54,y+h-3]]]],(110,22,40));cv2.polylines(v,[q],False,(255,92,92),2);cv2.circle(v,tuple(int(k) for k in q[-1]),3,(255,236,200),-1);v[y:y+h,x0:x0+50]=(224,60,70);txt(v,(x0+25,y+h//2+1),nm,VT(32),(255,240,236),'mm')
def clock(v,x,y,r_,k,txt_=True):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,20,30);d.ellipse((x-r_+1,y-r_+3,x+r_+5,y+r_+7),fill=(24,44,62));d.ellipse((x-r_-3,y-r_-3,x+r_+3,y+r_+3),fill=(224,60,70),outline=ol);d.ellipse((x-r_+1,y-r_+1,x+r_-1,y+r_-1),fill=(250,245,232),outline=ol);a=k*2*math.pi/4-math.pi/2
    if k>.02:d.polygon([(x,y)]+[(x+(r_-4)*math.cos(q),y+(r_-4)*math.sin(q)) for q in np.linspace(-math.pi/2,a,24)],fill=(255,196,110))
    for i in range(12):q=i/12*2*math.pi;kk=r_-(8 if i%3==0 else 5);d.line((x+kk*math.cos(q),y+kk*math.sin(q),x+(r_-3)*math.cos(q),y+(r_-3)*math.sin(q)),fill=ol,width=2 if i%3==0 else 1)
    d.line((x,y,x+(r_-8)*math.cos(a),y+(r_-8)*math.sin(a)),fill=(200,40,50),width=3);h=-1.1+k*.13;d.line((x,y,x+(r_*.5)*math.cos(h),y+(r_*.5)*math.sin(h)),fill=ol,width=3);d.ellipse((x-3,y-3,x+3,y+3),fill=ol);v[:]=np.array(I)
# ------------------------------------------------ sock and the same move in bowel
BGK=bgd('24140c 3a2212 58361c 7a5028 9a6c3a',5,(120,190,140));wd=np.clip(.34+.16*np.sin(_X/2.6+2.2*noise(H,W,70,2)+_Y/140)*.45+.06*noise(H,W,3,3)+.22*np.exp(-(((_X-110)/150)**2+((_Y-200)/200)**2)),0,.99);BGK=ramp(wd,hx('2a160c 472814 6a3e1e 8c582c ac7640 c8965a'),.8)
for x in(62,151,240):k=np.abs(_X-x)<1;BGK[k]=(24,12,6);k=np.abs(_X-x-2)<.8;BGK[k]=(176,124,72)
BGW=BGS.copy()
HF_=HN['flat'];PC,PS=math.cos(math.radians(20)),math.sin(math.radians(20))
def tube(t,D,sock=True,hand=True,wig=0.):
    im=(BGK if sock else BGW).copy();L=SO['sock' if sock else 'bow'];i=int(np.argmin([abs(d['D']-D) for d in L]));d=L[i];pid,v=d['pid'],d['v'];m=pid!=255
    s=np.roll(np.roll(m,10,0),9,1)&~m;im[s]=(im[s]*.50).astype(np.uint8)
    if sock and hand:
        cy=260-(260-d['cuff'])*PC;cx=137.;paint(im,pid,v);R=50.;xx=np.clip((_X-cx)/R,-1,1);front=_Y>cy+R*PS*np.sqrt(1-xx*xx)-.5
        A=cv2.getRotationMatrix2D((150,150),84,.80);A[0,2]+=cx-150+7;A[1,2]+=cy-32-150+wig;a=cv2.warpAffine(HF_['im'],A,(W,H),flags=0);hm=cv2.warpAffine(HF_['m'].astype(np.uint8),A,(W,H),flags=0)>0
        # forearm goes on past the edge of the sprite
        ys,xs=np.nonzero(hm);yt=ys.min();row=a[yt+3].copy();rm=hm[yt+3];hm[:yt+3]=rm;a[:yt+3]=row
        hm&=~front;sh=np.roll(np.roll(hm,5,0),4,1)&m&~front&~hm;im[sh]=(im[sh]*.55).astype(np.uint8);o=(cv2.dilate(hm.astype(np.uint8),np.ones((3,3)))>0)&~hm&~front;im[o]=(40,18,18);im[hm]=a[hm]
        r=(np.abs(_Y-(cy+R*PS*np.sqrt(1-xx*xx)))<1.2)&(np.abs(_X-cx)<R);im[r]=(70,14,20)
    else:paint(im,pid,v)
    return im
# ------------------------------------------------ belly window, colon with air
GU=MI['gut'];GW=GU['w'];CAV=bgd('12050c 200a16 341224 4c1e30 662e3e',8,(110,220,160))
GNZ=noise(H,W,5,3)
def chev(im,x,y,r,col=(214,246,255)):
    x,y,r=int(x),int(y),int(r);p=[np.array([(x-r,y+r),(x,y),(x+r,y+r)],np.int32)];cv2.polylines(im,p,False,(30,90,140),3);cv2.polylines(im,p,False,col,1)
def gutim(t,air=0.,dusk=1.):
    a=GU['im'].copy();m=GU['m'];k=m&(GW>.80)&(GW<2)
    if dusk>0:g=(a@np.array([.3,.59,.11]))[...,None];q=np.clip(g*np.array([.74,.50,.86]),0,255);kk=.72*dusk*np.clip((GW-.80)/.08,0,1)[...,None];a=np.where(k[...,None],a*(1-kk)+q*kk,a).astype(np.uint8)
    if air>0:
        k=m&(GW<air);z=((GW*26-t*3.2)%1);kk=k&(BM<.34+.30*(z<.4));a[kk]=np.clip(a[kk]*.45+np.array([120,214,255])*.62,0,255).astype(np.uint8);e=m&(np.abs(GW+.012*GNZ-air)<.006)&(BM<.6);a[e]=(236,252,255)
    return a,m
def window(im,t,k,x,y):
    """round opening on the belly showing the gut"""
    if k<=0:return im
    r=k*62;q=np.hypot((_X-x)*1.0,(_Y-y)*.92);w=q<r;a,m=gutim(t,0,0);S_=.40;A=np.float32([[S_,0,x-150*S_],[0,S_,y-225*S_]]);aa=cv2.warpAffine(a,A,(W,H),flags=cv2.INTER_AREA);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;J=CAV.copy();J[mm]=aa[mm];im[w]=J[w];sh=w&(q>r-5)&(_Y<y);im[sh]=(im[sh]*.5).astype(np.uint8);e=(q>=r)&(q<r+4);im[e]=ramp(np.clip(.75-.004*(_Y-y+_X-x),0,.99),hx('7a3426 cc7656 f2b48c ffe4c6'),.6)[e];e=np.abs(q-r-4.6)<.8;im[e]=(40,12,12);return im
# ------------------------------------------------ x-ray on a light box, scan screen
def lightbox():
    im=bgd('080c14 101a26 1a2a3a 28404e',3,(150,240,200));im[22:470,38:262]=(150,166,176);im[26:466,42:258]=(214,240,246);im[34:458,50:250]=(6,8,14);x=MI['xray'];s=cv2.resize(x[0:470,30:270],(200,424),interpolation=0);im[34:458,50:250]=s;return im
XB=lightbox()
for bx in(96,204):cv2.rectangle(XB,(bx-12,24),(bx+12,42),(70,82,92),-1);cv2.rectangle(XB,(bx-12,24),(bx+12,42),(20,24,30),1);XB[27,bx-10:bx+10]=(190,204,212)
US=MI['us'];USN=[noise(H,W,1.3,i) for i in range(6)];UPAL=hx('04070c 101a22 223038 3a4a52 5a6c74 82949a acbcc0 d4e0e2 f8fffe');UP2=hx('1a0a04 3a1a08 6a340c a05814 d08428 f0b04c ffd888 fff2c8 ffffff')
def scan(t,on=1.,hl=()):
    im=np.zeros((H,W,3),np.uint8);im[:]=(4,7,12);v=US['v']*(1+.28*USN[int(t*9)%6]);g=.03*math.sin(t*2.4);sw=US['A'];ph=-.66+1.32*((t*1.1)%1);v=v+.10*np.exp(-((sw-ph)/.05)**2);f=US['fan']&(US['R']<26+330*on);b=ramp(np.clip(v,0,.99),UPAL,.8);im[f]=b[f]
    for r0,w,k in hl:
        z=f&(np.abs(US['rg']-r0)<w)&(BM<k);q=ramp(np.clip(v+.22,0,.99),UP2,.8);im[z]=q[z]
    for i in range(12):y=84+i*26;im[y,270:276 if i%5 else 280]=(120,150,160)
    for i in range(24):im[90+i*4:94+i*4,24:30]=tuple(int(255*(1-i/24)*q) for q in(.92,1,1))
    return im
# ------------------------------------------------ theatre
def drape():v=.45+.13*np.sin((_X+_Y*.55)/19+2.3*noise(H,W,46,4))+.05*noise(H,W,2,5)+.14*np.exp(-(((_X-110)/120)**2+((_Y-170)/150)**2))+.03*(((_X.astype(int)+_Y.astype(int))%3)==0);return ramp(np.clip(v,0,.99),hx('06302e 0c4a46 146862 208a80 3cac9e 74cfc0 b4eadc'),.8)
DR=drape()
def scalpel(im,x,y,rot,sc=1.):
    a=np.zeros((120,300,3),np.uint8);I=Image.fromarray(a);d=ImageDraw.Draw(I);ol=(16,20,30);P=[(20,66),(34,48),(62,40),(100,42),(100,70),(48,72)];d.polygon(P,fill=(222,232,240),outline=ol);d.polygon([(22,66),(48,71),(98,69),(98,63),(50,65)],fill=(255,255,255));d.line((62,42,100,44),fill=(150,166,180),width=2);d.rectangle((94,44,112,68),fill=(150,164,178),outline=ol)
    d.polygon([(110,46),(150,42),(282,46),(288,56),(282,68),(150,72),(110,66)],fill=(166,182,196),outline=ol);d.polygon([(114,48),(150,45),(280,48),(284,53),(150,52),(114,54)],fill=(236,244,250));d.polygon([(114,64),(150,69),(280,66),(284,61),(150,63)],fill=(96,112,130))
    for i in range(9):d.line((124+i*7,50,124+i*7,66),fill=(70,84,100),width=2)
    a=np.array(I);m=a.sum(2)>0;k=np.zeros((H,W,3),np.uint8);A=cv2.getRotationMatrix2D((150,58),rot,sc);A[0,2]+=x-150;A[1,2]+=y-58;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,9,0),7,1)&~mm;im[s]=(im[s]*.5).astype(np.uint8);im[mm]=aa[mm]
GLV=ramp(np.clip((HA@np.array([.3,.59,.11]))/255*1.05-.08,0,.99),hx('0a2a4a 14467a 2468a8 4490cc 7cbce6 bfe2f6 f0fbff'),.8) if HA.shape[:2]==(520,300) else None
_hv=(HA@np.array([.3,.59,.11]))/255.;_hb=np.tile(B8,(HA.shape[0]//8+1,HA.shape[1]//8+1))[:HA.shape[0],:HA.shape[1]];_p=hx('0a2a4a 14467a 2468a8 4490cc 7cbce6 bfe2f6 f0fbff');GLV=_p[np.clip((np.clip(_hv*1.05-.1,0,.99)*7+_hb*.8).astype(int),0,6)].astype(np.uint8)
def handp(im,a,m,x,y,sc,rot,flip=False):
    if flip:a=a[:,::-1].copy();m=m[:,::-1].copy()
    A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=x-150;A[1,2]+=y-150;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,16,34);im[mm]=aa[mm]
LAMPBG=bgd('060c12 0c1820 14262e 1e3840 2c505a',6,(150,170,120))
def theatre(t,a):
    im=LAMPBG.copy();cx,cy=150,212;q=np.hypot(_X-cx,_Y-cy);S.tubeden  # lamp seen from the table
    k=(np.abs(_X-(cx+70+(_Y*-.2)))<13)&(_Y<120);im[k]=ramp(np.clip(.55-.03*np.abs(_X-(cx+66-_Y*.2)),0,.99),hx('26343e 50626e 8a9ca6 c4d2d8'),.7)[k]
    k=q<112;im[k]=ramp(np.clip(.60-.0022*(_X-cx+_Y-cy)-.18*(q/112)**4,0,.99),hx('2c3a44 4e606c 7c909a a8bac2 d2dee2 f2f8f8'),.8)[k];im[(q>=112)&(q<115)]=(10,14,20);im[(np.abs(q-104)<1)]=(60,76,88)
    L=[(0,0)]+[(66*math.cos(i*math.pi/3+.3),66*math.sin(i*math.pi/3+.3)) for i in range(6)];gl=np.zeros((H,W))
    for i,(x,y) in enumerate(L):
        on=ss(t,a+.04+i*.05,a+.12+i*.05);d=np.hypot(_X-cx-x,_Y-cy-y);k=d<27;v=np.where(d<27,.25+.10*np.sin(d*1.6)+on*(.92-(d/30)**2*.42),0);im[k]=ramp(np.clip(v,0,.99),hx('1c2a34 40545e 8a9c9a d8d4b0 fff2c4 fffdf0 ffffff'),.7)[k];im[(d>=27)&(d<29)]=(16,22,30);gl+=on*np.exp(-(d/52)**2)
    k=BM<np.clip(gl*.5,0,.6);k&=q>0;im[k]=np.clip(im[k]*.6+np.array([255,246,206])*.45,0,255).astype(np.uint8)
    u=ss(t,a+.1,a+.45);w=2*math.sin(t*3);handp(im,GLV,HMk,lp(360,262,u),lp(560,408,u)+w,.80,30);handp(im,GLV,HMk,lp(-60,40,u),lp(560,414,u)-w,.76,-30,True);return im
# ------------------------------------------------ squeezes that drive the fold
Le=c['thats']-c['every'];SQT=[c['every']+.12+i*(Le-.30)/2 for i in range(3)]
def depth(t):
    if t<c['push']:return 0.
    if t<c['pull']:return 8*ss(t,c['push']+.1,c['push']+.4)+8*ss(t,c['food'],c['food']+.3)+3*max(0,math.sin((t-c['push'])*9))
    if t<c['every']:return lp(16,128,ss(t,c['pull']+.02,c['inside']+.15))
    if t<c['pushes']:
        d=128.
        for a in SQT:d+=36*ss(t,a,a+.30)-5*ss(t,a+.3,a+.45)
        return min(236.,d+8*ss(t,c['ves'],c['choke']))
    a,b=c['pushes']+.12,c['out'];n=3;d=236.
    for i in range(n):x=a+i*(b-a)/n;d-=(236-60)/n*ss(t,x,x+(b-a)/n*.72)
    return max(0,d-60*ss(t,b-.02,b+.10))
def frame(t):
    t=float(t);G=(224,150,40);PUR=(130,92,190)
    if t<c['eight']:
        a=c['bow']
        if t<a:D=74*(.55*ss(t,.10,.34)+.45*ss(t,.40,.66));im=tube(t,D,True,True,2*math.sin(t*20))
        else:q=t-a;L=c['eight']-a;D=74*(.12+.45*ss(q,.02,.34)+.43*ss(q,.44,.44+.4*L));im=tube(t,D,False)
        dx,dy=shake(t-.12,3);v,p=view(im,*[x+y for x,y in zip(keys(t,[(0,(146,284,1.13)),(a,(146,278,1.17)),(a+.01,(150,276,1.17)),(c['eight'],(150,262,1.30))]),(dx,dy,0))]);LB(v,t,.04,c['eight']-.05,'HOW CAN A BOWEL','SWALLOW ITSELF?')
    elif t<c['look']:
        s1,s2=c['scream'],c['again']
        if t<s1:im=calm(t);cam=keys(t,[(c['eight'],(150,214,1.32)),(s1,(150,222,1.24))])
        elif t<c['knees']:im=cry(t,True);tears(im,t);cam=keys(t,[(s1,(150,214,1.12)),(c['knees'],(150,206,1.24))])
        elif t<c['quiet']:
            q=t-c['knees'];im=baby(t,'tw',min(5,int(q/.05)),.3) if q<.30 else cry(t);cam=keys(t,[(c['knees'],(150,226,1.12)),(c['knees']+.4,(150,232,1.17)),(c['quiet'],(150,238,1.22))])
        elif t<s2:im=calm(t,t<c['like'],.12);cam=keys(t,[(c['quiet'],(150,216,1.16)),(c['like'],(150,212,1.12)),(c['like']+.01,(150,236,1.12)),(s2,(150,230,1.18))])
        else:im=cry(t,t<s2+.52);cam=keys(t,[(s2,(150,212,1.14)),(s2+.52,(150,206,1.24)),(s2+.53,(150,232,1.14)),(c['look'],(150,246,1.24))]);(tears(im,t) if t<s2+.52 else 0)
        shk=1.6*math.sin(t*47) if (s1<=t<c['quiet'] or t>=s2) else 0;v,p=view(im,cam[0]+shk,cam[1],cam[2]);strip(v,t,s1-.02,c['look']-.02)
        if c['like']<=t<s2+.0:k=ss(t,c['fift']-.35,c['fift']+.65);clock(v,214,112,26,float(k))
        LB(v,t,c['eight']+.04,s1-.05,'8 MONTHS OLD','',None,GRN);LB(v,t,s1,c['knees']-.05,'HE SCREAMS','');LB(v,t,c['knees'],c['quiet']-.05,'KNEES PULLED UP','');LB(v,t,c['quiet'],c['fift']-.05,'THEN QUIET','LIKE NOTHING',None,GRN);LB(v,t,c['fift'],s2-.05,'15 MINUTES LATER','',None,G);LB(v,t,s2,c['look']-.05,'HE SCREAMS AGAIN','')
    elif t<c['cold']:
        a=c['look'];im=calm(t);im=window(im,t,ss(t,a+.05,a+.42),150,306);L=c['cold']-a;v,p=view(im,*keys(t,[(a,(150,262,1.2)),(a+.42,(150,300,1.55)),(c['cold'],(134,318,3.6))]));LB(v,t,a+.05,c['cold']-.10,'LOOK INSIDE','',None,GRN)
    elif t<c['pull']:
        gl=ss(t,c['glands'],c['glands']+.3)*(1-ss(t,c['grab']+.6,c['grab']+1));D=depth(t);y0=RIM-8+D;q=ss(t,c['grab']+.1,c['push']);ys=lp(40,y0-14,q) if t<c['push'] else y0-16+5*math.sin((t-c['push'])*9)
        amp=.42*ss(t,c['grab']-.1,c['grab']+.3)*(1+.18*math.sin((t-c['grab'])*9));idle=[((t*62)%700-60,.10,34)]
        im,fw=sec(t,D,0,([(ys,amp,24)] if t>c['grab']-.1 else [])+idle,gl)
        if t<c['grab']:virus(im,t,c['cold']-2,24,1-.7*gl)
        if t>=c['food']-.1:
            q=t-c['food']+.1;food(im,fw,t,lp(-30,300,q/1.0),9)
        v,p=view(im,*keys(t,[(c['cold'],(120,206,1.30)),(c['glands']-.05,(134,222,1.12)),(c['glands']+.4,(96,168,2.0)),(c['grab']-.15,(94,166,2.15)),(c['grab']+.5,(132,176,1.42)),(c['push']+.4,(128,190,1.55)),(c['food'],(134,196,1.40)),(c['pull'],(136,214,1.20))]))
        LB(v,t,c['cold']+.05,c['glands']-.05,'HE HAD A COLD','LAST WEEK',None,(60,150,80));LB(v,t,c['glands'],c['grab']-.05,'GLANDS IN HIS GUT','STILL SWOLLEN',p(*fw(74,166)),PUR);LB(v,t,c['grab'],c['push']-.05,'THE BOWEL','GRABS ONE',p(*fw(74,164)));LB(v,t,c['push'],c['food']-.05,'TRIES TO','PUSH IT ALONG',None,G);LB(v,t,c['food'],c['pull']-.05,'LIKE FOOD','',None,G)
    elif t<c['sock']:
        D=depth(t);q=t-c['pull'];im,fw=sec(t,D,0,[(RIM+D*.55-26,.20+.10*math.sin(q*11),30),(RIM+D+70,-.05,40)],0);v,p=view(im,*keys(t,[(c['pull'],(134,204,1.42)),(c['pull']+.7,(132,226,1.55)),(c['bowel'],(140,250,1.14)),(c['sock'],(138,240,1.24))]));LB(v,t,c['pull']+.02,c['bowel']-.05,'IT PULLS THE','WALL IN WITH IT');LB(v,t,c['bowel'],c['sock']-.05,'BOWEL','INSIDE BOWEL' if t>=c['inside']-.02 else '',p(*fw(132,RIM+D-6)) if t>c['inside'] else None)
        if t>c['inside']:
            for i,x in enumerate((CX,)):pass
    elif t<c['every']:
        a=c['sock'];L=c['every']-a;q=(t-a)/L;D=74*(.34*ss(q,.04,.26)+.33*ss(q,.36,.56)+.33*ss(q,.64,.84));im=tube(t,D,True,True,2*math.sin(t*14));v,p=view(im,*keys(t,[(a,(146,262,1.13)),(c['fold'],(142,236,1.32)),(c['every'],(142,252,1.50))]));LB(v,t,a+.02,c['fold']-.05,'LIKE A SOCK','',None,GRN);LB(v,t,c['fold'],c['every']-.05,'FOLDING IN','ON ITSELF',None,GRN)
    elif t<c['thats']:
        D=depth(t);sq=[]
        for x in SQT:
            u=(t-x)/.34
            if -.4<u<1.3:sq.append((lp(60,RIM+D+20,cl(u*.8+.1)),.40*math.exp(-((u-.4)/.42)**2),30))
        im,fw=sec(t,D,.12*ss(t,c['every'],c['thats']),sq);hit=min([abs(t-x-.12) for x in SQT]);dx,dy=shake(min([t-x-.05 for x in SQT if t>x+.05] or [9]),4);v,p=view(im,*[x+y for x,y in zip(keys(t,[(c['every'],(138,232,1.14)),(c['thats'],(138,262,1.22))]),(dx,dy,0))]);strip(v,t,c['every']-1,c['thats']+1);LB(v,t,c['every']+.02,c['thats']-.05,'EVERY SQUEEZE','DRAGS IT DEEPER',p(*fw(118,RIM+D+20)))
        if hit<.10:edge(v,RED)
    elif t<c['ves']:
        im=cry(t,True);tears(im,t);v,p=view(im,150+2*math.sin(t*47),212,lp(1.14,1.30,(t-c['thats'])/(c['ves']-c['thats'])));strip(v,t,0,c['ves']);LB(v,t,c['thats']+.02,c['ves']-.05,"THAT'S THE SCREAM",'')
    elif t<c['xray']:
        k=ss(t,c['choke'],c['choke']+1.0);D=depth(t);im,fw=sec(t,D,.12+.83*k,[(RIM-12,.10*k+.05+.03*math.sin(t*6),26)],0,1.);v,p=view(im,*keys(t,[(c['ves'],(204,120,1.75)),(c['drag']+.2,(192,200,1.85)),(c['choke'],(180,250,1.62)),(c['xray'],(140,262,1.14))]));LB(v,t,c['ves']+.02,c['choke']-.05,'THE VESSELS GET','DRAGGED IN TOO',p(*fw(178,RIM-6)));LB(v,t,c['choke'],c['xray']-.05,'BLOOD SUPPLY','STARTS TO CHOKE',p(*fw(177,RIM+D-60)),PUR)
        if k>.5 and int(t*5)%2:edge(v,(150,60,130))
    elif t<c['us']:
        a=c['xray'];im=XB.copy()
        if t-a<.22 and int((t-a)*30)%3==1:im=(im*.35).astype(np.uint8)
        k=np.abs(_Y-(60+((t-a)*230)%380))<14;k&=(_X>50)&(_X<250)&(BM<.22);im[k]=np.clip(im[k].astype(int)+34,0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,214,1.14)),(c['clear'],(150,250,1.24)),(c['us'],(150,256,1.30))]));LB(v,t,a+.02,c['clear']-.05,'X-RAY CAN','LOOK NORMAL',None,(50,140,200))
        if t>=c['clear']-.62:B=card(v,t-c['clear']+.62,'NORMAL X-RAY','ALL CLEAR?',150);cross(v,t-c['clear']-.22,*B)
        LB(v,t,c['clear'],c['us']-.05,"THAT DOESN'T",'CLEAR HIM')
    elif t<c['stable']:
        a=c['us'];hl=[];p_=.75+.2*math.sin(t*9)
        if t>c['rings']:hl.append((80,5,p_))
        if t>c['rings']+.22:hl.append((66,6,p_))
        if t>c['ins2']:hl.append((50,6,p_))
        if t>c['ins2']+.2:hl.append((33,6,p_))
        im=scan(t,.30+.70*ss(t,a+.02,a+.35),hl);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['rings'],(150,238,1.22)),(c['ins2'],(150,252,1.32)),(c['target'],(150,268,1.40)),(c['stable'],(150,272,1.47))]))
        LB(v,t,a+.02,c['rings']-.05,'DO AN','ULTRASOUND',None,GRN);LB(v,t,c['rings'],c['ins2']-.05,'RINGS','',None,G);LB(v,t,c['ins2'],c['target']-.05,'INSIDE RINGS','',None,G);LB(v,t,c['target'],c['stable']-.05,'A TARGET','')
        if t>=c['target']:
            k=ss(t,c['target'],c['target']+.16);x,y=p(150,262);r=int(lp(190,121,k))
            for sx in(-1,1):
                for sy in(-1,1):X0,Y0=int(x+sx*r),int(y+sy*r);cv2.line(v,(X0,Y0),(X0-sx*24,Y0),(255,80,80),4);cv2.line(v,(X0,Y0),(X0,Y0-sy*24),(255,80,80),4)
    elif t<c['air']:
        a=c['stable'];q=t-a;im=DR.copy();u=ss(q,0,.28);scalpel(im,lp(330,150,u),lp(60,214,u),lp(-60,-38,u)+1.2*math.sin(t*3),.96);gx=int((t*160)%420)-60;k=(np.abs(_X-_Y*.4-gx)<9)&(im.sum(2)>560);im[k]=255;v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['air'],(150,220,1.26))]));LB(v,t,a+.02,c['knife']-.35,"IF HE'S STABLE",'',None,GRN);LB(v,t,c['knife']-.32,c['air']-.05,'NO KNIFE NEEDED','',None,GRN);cross(v,t-c['knife']-.05,40,120,190,150)
    elif t<c['pushes']:
        a=c['air'];k=(t-a-.25)/(c['pushes']-a-.35);aw=.02+.86*cl(k)**.85 if k>0 else 0;s_=1+.012*math.sin(t*3);im=CAV.copy();g_,m=gutim(t,aw,1.);sh=np.roll(np.roll(m,6,0),5,1)&~m;im[sh]=(im[sh]*.5).astype(np.uint8);im[m]=g_[m]
        r=np.random.default_rng(3)
        for i in range(26):
            u=(t*1.6+i/26)%1;x=153+4*math.sin(i*2+u*8);y=lp(520,410,u)
            if t>a+.1:chev(im,x,y,3+i%2) if i%2 else None
        v,p=view(im,*keys(t,[(a,(150,300,1.13)),(c['gently'],(154,346,1.42)),(c['below']+.2,(160,270,1.16)),(c['pushes'],(110,200,1.5))]));LB(v,t,a+.02,c['gently']-.05,'HE NEEDS AIR','',None,CY,30);LB(v,t,c['gently'],c['pushes']-.05,'GENTLY','FROM BELOW' if t>=c['below'] else '',None,CY,30)
    elif t<c['perit']:
        a=c['pushes'];D=depth(t);b=c['out'];isc=.95*(1-ss(t,b-.25,b+.45));ap=RIM+D+24;fr=lp(500,ap,ss(t,a,a+.24));fr=max(fr,ap-(0 if t<b else (t-b)*400));im,fw=sec(t,D,isc,[(RIM+D+60,-.06-.03*math.sin(t*16),50)],0,1.,fr);q=t-b
        if 0<q<.5:
            R=q*420;k=(np.abs(np.hypot(_X-CX,(_Y-RIM)*1.1)-R)<5)&(BM<.7-q);im[k]=(236,252,255)
        dx,dy=shake(q,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(138,300,1.16)),(a+.4,(138,280,1.16)),(b,(138,214,1.18)),(c['perit'],(138,214,1.26))]),(dx,dy,0))]);LB(v,t,a+.02,c['allw']-.05,'AIR PUSHES','THE BOWEL BACK',None,CY);LB(v,t,c['allw'],c['perit']-.05,'ALL THE WAY OUT','',None,GRN)
    elif t<c['surg']:
        a=c['perit'];im=baby(t,'calmw',3,.55,1+.012*math.sin(t*9),0,COTR);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['shock']-.02,(150,262,1.26)),(c['shock'],(150,200,1.42)),(c['surg'],(150,196,1.52))]));LB(v,t,a+.02,c['surg']-.05,'PERITONITIS' if t<c['shock']+9 else '','OR SHOCK?' if t>=c['shock'] else '')
        if int(t*6)%2:edge(v,RED)
    elif t<c['waves']:
        a=c['surg'];im=theatre(t,a);v,p=view(im,*keys(t,[(a,(150,240,1.13)),(c['waves'],(150,244,1.2))]));LB(v,t,a+.02,c['waves']-.05,"THEN IT'S",'SURGERY',None,RED,28)
    elif t<c['sock2']:
        a=c['waves'];on=painf(t)>.35;im=cry(t,False) if on else calm(t,False,.1);v,p=view(im,150+(1.6*math.sin(t*47) if on else 0),236,lp(1.14,1.30,(t-a)/(c['sock2']-a)));strip(v,t,a,c['sock2']+1);LB(v,t,a+.02,c['colic']-.05,'SCREAMS IN WAVES?','')
        if t>=c['colic']-.1:B=card(v,t-c['colic']+.1,"IT'S JUST",'COLIC?',250);cross(v,t-c['colic']-.38,*B)
        LB(v,t,c['colic'],c['sock2']-.05,"DON'T CALL IT",'COLIC')
    else:
        a=c['sock2'];q=t-a;L=DUR-a;D=74*(.40+.60*ss(q,.05,.40))*(1-ss(q,L-.62,L-.12));im=tube(t,D,True,True,2*math.sin(t*20)*(1-ss(q,L-.4,L)));v,p=view(im,*keys(t,[(a,(142,240,1.42)),(a+.6,(144,262,1.25)),(DUR-.05,(146,284,1.13))]));LB(v,t,a+.02,DUR-.22,'LOOK FOR','THE SOCK',None,GRN)
    return cuts(v,t,c,['bow','eight','scream','knees','quiet','like','again','look','cold','sock','every','thats','ves','xray','us','stable','air','pushes','perit','surg','waves','sock2'])
if __name__=='__main__':main('sockbowel',frame,DUR,sys.argv)
