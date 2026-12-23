"""Bleeding at 32 weeks: the gloved hand is stopped, because the placenta may lie over the way out. Mother first, scan before finger."""
import sys;sys.path.insert(0,'/home/claude/px/vid/coveredexit')
from common import *
import kit
from facepe import paint
A_P='/home/claude/px/vid/coveredexit/a/';pk=lambda n:pickle.load(open(A_P+n+'.pkl','rb'))
C,DUR=cues('coveredexit',dict(blood=('and theres blood',0,-.08),glove=('the glove is',0,-.08),why=('so why',0,-.06),bec=('because of',0,-.10),plc=('the placenta might',0,-.05),us=('usually',0,-.08),out=('out of the way',0,-.05),but=('but sometimes',0,-.08),low=('settles low',0,-.05),over=('right over',0,-.06),then=('then the last',0,-.08),bot=('and the bottom',0,-.06),cant=('the placenta cant',0,-.08),edge=('so an edge',0,-.08),ves=('and the vessels',0,-.08),op=('open she',0,-.04),bleeds=('she bleeds',0,-.08),often=('often it',0,-.08),img=('now imagine',0,-.08),feel=('feeling for',0,-.05),goes=('it goes',0,-.06),nohead=('and there is',0,-.05),ispl=('theres placenta',0,-.06),push=('one push',0,-.06),flood=('and a bleed',0,-.05),so=('so first',0,-.08),look=('look after',0,-.08),drip=('a drip',0,-.08),tests=('blood tests',0,-.08),help=('help on',0,-.08),scan=('then an ultrasound',0,-.08),spec=('a speculum',0,-.08),allow=('allowed the',0,-.04),fing=('the finger waits',0,-.08),waits=('waits and',0,-.04),cov=('and if the',0,-.08),exitt=('covers the',0,-.04),baby=('the baby comes',0,-.08),way=('another way',0,-.04),cs=('a planned',0,-.08),nop=('no pain',0,-.08),nod=('no danger',0,-.04),put_=('put the',0,-.08),down=('down pick',0,-.05),pick=('pick up',0,-.08)),1.15)
LOOP=DUR-.40
WB=pk('womb');PP=pk('people');RM=pk('room');PR=pk('props');HN=pk('hands');SC=pk('scan');BG=WB['bg'];BUTT=pickle.load(open('/home/claude/px/vid/pph/assets_local/props.pkl','rb'))['but'];MIC=PR['micro']
TILT=math.radians(-9);_r=np.random.default_rng(5);MOT=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(3,11),_r.uniform(0,6.3),int(_r.integers(3))) for _ in range(46)]
# ---------------------------------------------------------------- instruments
def bld(t):
    """how full the BLOOD LOSS bar is, 0..1"""
    c=C
    if t<c['bec']:return .16+.02*math.sin(t*3)
    if t<c['img']:return .20*ss(t,c['op'],c['bleeds']+.5)
    if t<c['so']:return .24+.76*ss(t,c['flood']+.05,c['flood']+1.1)*(1-ss(t,c['so']-.52,c['so']-.08))
    return .26
def gauge(v,t,x=14,y=26,q=1.):
    if q<=0:return
    w,h=122,34;y=int(lp(-46,y,q));k=bld(t);hot=k>.5;c=(255,64,78) if hot else (230,84,84);
    if y<2:return
    if hot:x+=int(2*math.sin(t*70))
    v[y+3:y+h+3,x+3:x+w+3]=(8,4,10);v[y:y+h,x:x+w]=(30,10,20);v[y:y+2,x:x+w]=c;txt(v,(x+8,y+6),'BLOOD LOSS',SK,(240,206,206));n=int(round(k*12))
    for i in range(12):a=x+8+i*9;on=i<n;v[y+17:y+28,a:a+7]=((255,110,96) if i==n-1 and int(t*4)%2 else (220,40,58)) if on else (64,28,40);v[y+17:y+19,a:a+7]=(255,160,146) if on else (84,42,54)
def chips(v,t,a,b):
    """the order: 1 MOTHER, 2 SCAN"""
    for x,w,s,t0,done in((12,132,'1 MOTHER',a,t>C['scan']),(150,108,'2 SCAN',b,t>C['spec'])):
        q=ss(t,t0,t0+.16)
        if q<=0:continue
        y=int(lp(-40,26,q));act=not done;c=(40,190,164) if done else (244,184,60)
        if y<2:continue
        v[y+3:y+33,x+3:x+w+3]=(8,6,12);v[y-1:y+31,x-1:x+w+1]=OL;v[y:y+30,x:x+w]=c;v[y:y+2,x:x+w]=(255,255,240);txt(v,(x+7,y+1),s,VT(32),(16,14,30))
        if done:tick(v,x+w-21,y+15,cl((t-(C['scan'] if x<50 else C['spec']))/.25),(255,255,246),.8)
def motes(im,t,m=None):
    for x,y,s,p,k in MOT:
        yy=int((y-t*s)%H);xx=int(x+5*math.sin(t*.7+p))%W
        if m is None or m[yy,xx]:im[yy:yy+1+k//2,xx:xx+1+k//2]=((150,220,214),(206,250,240),(90,170,170))[k]
def cp(im,s,dx=0,dy=0):
    a,m=s;dx,dy=int(round(dx)),int(round(dy))
    if dx or dy:A=np.float32([[1,0,dx],[0,1,dy]]);a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    cv2.copyTo(a,m.astype(np.uint8),im)
def rcell(im,x,y,r,a=0.):
    x,y=int(x),int(y);r2=max(1,int(r*(.6+.4*abs(math.cos(a)))));cv2.ellipse(im,(x,y),(int(r)+1,r2+1),math.degrees(a),0,360,(50,4,16),-1);cv2.ellipse(im,(x,y),(int(r),r2),math.degrees(a),0,360,(210,34,48),-1)
    if r>2.5:cv2.ellipse(im,(x,y),(max(1,int(r*.42)),max(1,int(r2*.42))),math.degrees(a),0,360,(140,14,34),-1)
    im[np.clip(y-r2//2,0,H-1),np.clip(x-int(r)//2,0,W-1)]=(255,176,160)
# ---------------------------------------------------------------- the womb
def cord(im,t,hi):
    s=1.6*math.sin(t*1.7)
    if hi:P=spline([WB['navH'],(196,238+s),(228,206+s),(214,150-s),(168,126+s),(126,118),(100,100)],20)
    else:P=spline([WB['navL'],(196,196+s),(236,196-s),(246,244+s),(240,290)],20)
    rope(im,P,4.6,t*30)
def farv(t,o,hi,placenta=True,bdx=0,bdy=0):
    im=BG.copy();motes(im,t);cp(im,o['back']);m=o['back'][1]
    f=(WB['FH'] if hi else WB['FL'])[int(t*2.2)%4];b=im.copy();(cord(b,t,hi) if o is not WB['none'] else None);bob=1.4*math.sin(t*1.5);cp(b,f,bdx,bdy+bob);cv2.copyTo(b,m.astype(np.uint8),im);cp(im,o['front']);return im
OSN=WB['st'][0]['os'];ZN=1.95
def canp(v,u=0.):return OSN[0]+ZN*(u*math.cos(TILT)-v*math.sin(TILT)),OSN[1]+ZN*(u*math.sin(TILT)+v*math.cos(TILT))
def bleed(im,t,q,wd=2.4,gush=0.,seed=3):
    """q = seconds since it began. runs from the gap down the passage, falls away below"""
    if q<=0:return
    e=min(56,q*70);P=np.array([canp(v,.5*math.sin(v/6.)) for v in np.linspace(-3,e,24)]).round().astype(np.int32);w=int(round(wd*2));cv2.polylines(im,[P],False,(70,4,18),w+2);cv2.polylines(im,[P],False,(190,24,38),w);cv2.polylines(im,[P-[1,0]],False,(244,88,80),max(1,w//4))
    r=np.random.default_rng(seed);x0,y0=canp(52)
    for i in range(int(14+90*gush)):
        T=r.uniform(.5,1.0);s=r.uniform(0,T);g=(q-.7-s)
        if g<0:continue
        g%=T;vx=r.uniform(-1,1)*(6+70*gush);x=x0+r.uniform(-1,1)*wd*1.4+vx*g;y=y0+20*g+260*g*g;R=r.uniform(1.2,2.2+3.2*gush)
        if RIM[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]>(y-430)/90.:rcell(im,x,y,R,i+t*3)
    for i in range(int(5+16*gush)):u=(t*(.7+gush)+i/(5+16*gush))%1;x,y=canp(-3+u*56,.5*math.sin(u*9)+r.uniform(-.5,.5)*wd*.5);rcell(im,x,y,min(wd*.9,3.6),i+t) if u*56<e else None
def swirl(im,t,mask,n=26,seed=4):
    if mask is None:return
    ys,xs=np.nonzero(mask);r=np.random.default_rng(seed)
    if len(ys)<30:return
    for i in range(n):j=int((r.integers(len(ys))+t*140*r.uniform(.4,1))%len(ys));rcell(im,xs[j],ys[j],r.uniform(1.6,3.),i+t*2)
def nearv(t,o,bdy=0.,fing=None,q=0.,wd=2.4,gush=0.,pool=0.):
    """close to the way out. fing = how far up the passage the imagined fingertip is (canal units, 52 = below, 0 = at the opening)"""
    im=BG.copy();motes(im,t);cp(im,o['back']);b=im.copy();cp(b,WB['FN'][int(t*2.2)%4],0,bdy+1.5*math.sin(t*1.5));m=o['back'][1];cv2.copyTo(b,m.astype(np.uint8),im)
    if pool>0:                                                   # blood spreading in the water round the edge
        x0,y0=OSN[0]-62,OSN[1]-34;e=np.hypot((X-x0)/(118*pool+1),(Y-y0)/(82*pool+1))+.10*np.sin(X/13+t*3)+.10*np.sin(Y/9-t*4);k=m&(RIM<np.clip(1.25-e,0,.92));im[k]=(im[k]*.25+np.array([176,18,36])*.75).astype(np.uint8);r=np.random.default_rng(8)
        for i in range(int(80*pool)):a=r.uniform(-3.1,.1);d=((t*.9+r.uniform())%1);x,y=x0+math.cos(a)*d*120*pool+20,y0+math.sin(a)*d*90*pool+14;xi,yi=int(np.clip(x,0,W-1)),int(np.clip(y,0,H-1));rcell(im,x,y,r.uniform(1.8,4),i+t*3) if m[yi,xi] else None
    cp(im,o['front']);swirl(im,t,o['gap'],int(14+20*gush));bleed(im,t,q,wd,gush)
    if fing is not None:ghost(im,t,fing)
    return im
def ghost(im,t,v):
    """the imagined push: a plain flat blue arrow, pointing up the passage"""
    tx,ty=canp(v);c,s_=math.cos(TILT),math.sin(TILT);q=lambda u,l:(tx+u*c-l*s_,ty+u*s_+l*c);P=[np.array([q(*k) for k in((0,-1),(12,17),(3.5,17),(3.5,92),(-3.5,92),(-3.5,17),(-12,17))]).round().astype(np.int32)];cv2.polylines(im,P,True,(10,34,84),5);cv2.fillPoly(im,P,(64,156,250))
def oat(L,k):return L[int(round(cl(k)*(len(L)-1)))]
def micro(t,g,flow):
    """the edge lifting off the wall: g 0..1; flow = blood from the open mouths"""
    im=np.zeros((H,W,3),np.uint8);im[:]=ramp(np.clip(.34+.10*np.sin(X/9.+t*5)+.10*np.sin(Y/6.-t*6+X/21),0,.99),hx('4a0410 780a18 a81420 d02c2c ee5a48'),.85)
    a,m=MIC['wall'];im[m]=a[m]
    for i,x0 in enumerate(MIC['mouth']):                         # blood inside the vessels
        for j in range(7):u=((t*.9+j/7+i*.13)%1);y=lp(520,300,u);x=x0+np.interp(y,[296,328,352,376,402,440,520],[0,6,-6,6,-4,3,0]);rcell(im,x,y,4.6,j+t*2)
    r=np.random.default_rng(6)
    if g>.05:
        for i in range(70):
            x0=MIC['mouth'][i%4];o=1-cl((x0-20)/260*1.0)*.75;u=(t*r.uniform(1.0,1.7)+r.uniform())%1;h_=96*g*o;dx=r.uniform(-1,.55)*46*u;y=298-h_*math.sin(min(1,u*1.3)*1.57)*r.uniform(.5,1);x=x0+dx-34*u*flow
            if flow>r.uniform():rcell(im,x,y,r.uniform(3.4,5.6),i+t*4)
    lift=(104*g*np.clip(1-(X[0]-10)/285,0,1)**1.25).round().astype(np.float32);a,m=MIC['plc'];my=(Y+lift[None]).astype(np.float32);aa=cv2.remap(a,X.astype(np.float32),my,0);mm=cv2.remap(m.astype(np.uint8),X.astype(np.float32),my,0,borderValue=0)>0;mm&=(my<H-1);im[mm]=aa[mm]
    if g<.8:                                                      # anchoring threads that snap
        for i in range(16):
            x=10+i*18;l=104*g*max(0,1-(x-10)/285)**1.25;th=6+i*3.2
            if 1<l<th:cv2.line(im,(x,int(300-l)),(x+int(3*math.sin(i)),301),(40,6,16),4);cv2.line(im,(x,int(300-l)),(x+int(3*math.sin(i)),301),(240,176,160),2)
    return im
# ---------------------------------------------------------------- hands
HB_=RM['blur']
def sleeve(im,x,y,pal=hx('565e7c 7c86a2 a4aec4 ccd4e2 eaeff6 ffffff')):
    """white cuff and sleeve below the glove"""
    k=(np.abs(X-x-(Y-y)*-.10)<40+(Y-y)*.10)&(Y>y+3*np.cos((X-x)/18.));z=ramp(np.clip(.66-.006*(X-x)+.13*np.sin((X-x)/9+2.2*np.sin((Y-y)/21.)),0,.99),pal,.8);o=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[o]=OL;im[k]=z[k];e=k&(np.abs(Y-y-13-3*np.cos((X-x)/18.))<1);im[e]=(120,130,160)
def grabbed(t,push,grab,kind='open',x=150,y=316,rim=0.):
    """the gloved hand in the air; the other hand has its wrist"""
    im=HB_.copy();d=HN[kind];sc=lp(.62,1.0,push);j=1.3*math.sin(t*23)*grab*rim;y=y+lp(70,0,push)+j;dx=(1-grab)*0+2*math.sin(t*2.3);wx,wy=d['wr'];A=np.float32([[sc,0,x+dx-wx*sc],[0,sc,y-wy*sc]]);warp(im,d['im'],d['m'],A);k=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;sleeve(im,x+dx-6*sc,y+80*sc)
    if grab>0:
        g=HN['g1' if grab>.8 else 'g0'];a=g['im'][:,::-1];m=g['m'][:,::-1];s2=1.12;tx,ty=400-329,125;ox=lp(330,x+dx-47,grab);oy=y+30+lp(-40,0,grab);A=cv2.getRotationMatrix2D((tx,ty),lp(-22,-7,grab),s2);A[0,2]+=ox-tx;A[1,2]+=oy-ty;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
        if grab>.8:
            row=k&(np.abs(Y-oy)<60);edge_=np.full(H,-99.)
            for yy in range(int(max(0,oy-60)),int(min(H,oy+60))):
                q=np.nonzero(k[yy])[0]
                if len(q):edge_[yy]=q[0]
            mm&=(X>edge_[:,None]-3);sh=np.zeros((H,W),bool);sh[6:,4:]=mm[:-6,:-4];sh&=k&~mm;im[sh]=(im[sh]*.5).astype(np.uint8);dk=mm&(X<edge_[:,None]+5);aa[dk]=(aa[dk]*.55).astype(np.uint8)
        o=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0)&~mm;im[o]=OL;im[mm]=aa[mm]
        # green sleeve of the midwife
        ex,ey=A@np.array([400-70.,120,1]);k2=(X>ex)&(np.abs(Y-ey-(X-ex)*.12)<33+(X-ex)*.16);z=ramp(np.clip(.60-.010*(Y-ey)+.13*np.sin((Y-ey)/8+2*np.sin(X/13.)),0,.99),hx('06200e 0c3a1c 14562c 207240 388e58 5caa76 8cc49c bcdec4'),.8);o=(cv2.dilate(k2.astype(np.uint8),np.ones((3,3)))>0)&~k2;im[o]=OL;im[k2]=z[k2];im[k2&(X<ex+3)]=(188,222,196)
    return im
# ---------------------------------------------------------------- people
def standing(im,i,x,y,sc=.92):
    a,m=PP['mid'][i];h,w=m.shape;A=np.float32([[sc,0,x-w*sc/2],[0,sc,y-h*sc]]);b=cv2.warpAffine(a,A,(W,H),flags=0);k=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0]=OL;im[k]=b[k];q=k&(Y>y-33*sc);im[q]=(im[q]*.16+np.array([16,18,44])).astype(np.uint8)
def scene(t,i=5,x=210):
    im=RM['wall'].copy()
    for j in range(12):a,b,s,p,k=MOT[j];xx=int(100+(a*.6+t*s)%160);yy=int(120+(b*.5+t*s*.5)%200);im[yy,xx]=np.minimum(255,im[yy,xx].astype(int)+60)
    if i is not None:standing(im,i,x,470+int(round(.7*math.sin(t*1.9))))
    cp(im,RM['bed'][int(round(1+math.sin(t*1.8)))]);return im
_fc={};F_=PP['face'];FB=(cv2.resize(RM['wall'][60:320,70:220],(W,H),interpolation=0)*.6).astype(np.uint8)
def face(t,smile=0.,worry=0.,gaze=(0,0),eye=.92,dx=0,dy=0):
    e=.08 if (t%2.1)>1.98 else eye;key=(round(smile,1),round(worry,1),round(gaze[0],1),round(gaze[1],1),e)
    if key not in _fc:q=paint(F_['im'],F_['P'],F_['face'],e,key[1],(key[2],key[3]),1.,0.,key[0],0.,.12);fm=F_['face'];q=q.astype(float);q[fm]=np.clip(q[fm]*np.array([.98,1.0,1.02]),0,255);_fc[key]=q.astype(np.uint8)
    im=FB.copy();A=np.float32([[1,0,round(dx)],[0,1,round(dy+1.5*math.sin(t*1.8))]]);m=cv2.warpAffine(F_['m'].astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);a=cv2.warpAffine(_fc[key],A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);im[cv2.dilate(m,np.ones((3,3)))>0]=OL;cv2.copyTo(a,m,im);return im
# ---------------------------------------------------------------- first aid, scan, tools
def dripsc(t,q):
    im=HB_.copy();dx=3*math.sin(t*2.6);dy=lp(-120,0,ss(q,-.08,.18));cp(im,PR['drip'],dx,dy);x=150+dx;u=(t*2.6)%1;y=304+dy+44*u*u;cv2.ellipse(im,(int(x),int(y)),(3,5),0,0,360,(20,70,110),-1);cv2.ellipse(im,(int(x),int(y)),(2,4),0,0,360,(150,220,246),-1)
    for i in range(7):yy=int(385+dy+((t*90+i*20)%140));im[min(H-1,yy):min(H,yy+6),int(x)-1:int(x)+2]=(236,250,255)
    return im
def tubesc(t,q):
    im=HB_.copy();r=ss(q,-.08,.2)
    for i,(a,m) in enumerate(PR['tubes']):
        h,w=m.shape;sc=1.22;x=(104,196)[i];y=lp(560,272,ss(q,-.08+.12*i,.2+.12*i))+3*math.sin(t*3+i*2);A=cv2.getRotationMatrix2D((w/2,h/2),(-7,8)[i]+3*math.sin(t*4+i),sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=aa[mm]
    return im
_bt=[((b[...,:3],b[...,3]>0) if hasattr(b,'ndim') and b.shape[2]==4 else (b[0],b[1]) if not hasattr(b,'ndim') else (b,b.sum(-1)>0)) for b in BUTT]
def callb(t,q):
    im=(HB_*.8).astype(np.uint8);p=cl((q-.14)/.08)*(1-.5*ss(q,.42,.6));a,m=_bt[0] if p<.4 else _bt[-1]
    if q>.2:
        for i in range(3):r=((q-.2)*1.3+i/3)%1;cv2.circle(im,(150,232),int(70+130*r),(255,150,110),3 if r<.5 else 1)
    h,w=m.shape;x0,y0=150-w//2,238-h//2;xa,ya=max(0,x0),max(0,y0);s=im[ya:y0+h,xa:x0+w];mm=m[ya-y0:,xa-x0:][:s.shape[0],:s.shape[1]];s[mm]=a[ya-y0:,xa-x0:][:s.shape[0],:s.shape[1]][mm]
    d=HN['point'];tx,ty=93.,27.;A=cv2.getRotationMatrix2D((tx,ty),-34+0,1.2);dd=lp(110,0,ss(q,-.05,.15))+5*(1-p);A[0,2]+=150-dd*.8-tx;A[1,2]+=228+dd-ty;A2=A;M2=cv2.getRotationMatrix2D((tx,ty),24,1.2);M2[0,2]+=152+dd*.7-tx;M2[1,2]+=226+dd-ty;warp(im,d['im'],d['m'],M2)
    if q>.18 and int(q*7)%2==0:im[:]=np.clip(im.astype(int)+[34,-6,-6],0,255)
    return im
def scansc(t,q,mark=0.,exitq=0.):
    n=int(t*9)%len(SC['fr']);im=SC['fr'][n].copy()
    if q<.42:                                                     # the picture builds up as a sweep
        an=np.arctan2(X-150,Y+150);k=an>lp(-.38,.40,ss(q,.02,.42));im[k]=(4,8,14);e=np.abs(an-lp(-.38,.40,ss(q,.02,.42)))<.008;im[e&(Y>60)]=(120,250,220)
    if mark>0:k=SC['pl']&(RIM<.50*mark);im[k]=(im[k]*.4+np.array([240,60,76])*.6).astype(np.uint8);e=SC['edge'];im[e]=(255,214,110)
    im[56:58,24:44]=(90,220,200);[im.__setitem__((slice(70+i*26,71+i*26),slice(278,284 if i%2 else 288)),(120,150,170)) for i in range(15)];return im
def tool(t,q,kind):
    im=HB_.copy()
    if kind=='spec':a,m=PR['spec'];A=cv2.getRotationMatrix2D((150,250),lp(-30,-4,ss(q,-.08,.22))+3*math.sin(t*2.4),.92);A[0,2]+=lp(-240,0,ss(q,-.08,.2));A[1,2]+=-30+3*math.sin(t*3);warp(im,a,m,A)
    else:
        d=HN['point'];sc=1.02;y=lp(420,84,ss(q,-.08,.2))+3*math.sin(t*3);A=np.float32([[sc,0,150-125*sc],[0,sc,y]]);warp(im,d['im'],d['m'],A);sleeve(im,150+16,y+352*sc)
    return im
def glass(v,t,x,y,s=1.):
    """hourglass: wait"""
    w,h=int(26*s),int(36*s);P=np.array([(x-w,y-h),(x+w,y-h),(x+4,y),(x+w,y+h),(x-w,y+h),(x-4,y)],np.int32);cv2.polylines(v,[P],True,OL,7);cv2.fillPoly(v,[P],(206,232,240));u=(t*.8)%1;k=int(h*.75*(1-u));cv2.fillPoly(v,[np.array([(x-int(w*.75*(k/h)),y-k),(x+int(w*.75*(k/h)),y-k),(x,y-1)],np.int32)],(240,176,60));k=int(h*.7*u)+4;cv2.fillPoly(v,[np.array([(x-w+5,y+h-3),(x+w-5,y+h-3),(x,y+h-3-k)],np.int32)],(240,176,60));cv2.line(v,(x,y),(x,y+h-4),(240,176,60),2)
    for yy in(y-h,y+h):cv2.rectangle(v,(x-w-6,yy-4),(x+w+6,yy+4),OL,-1);cv2.rectangle(v,(x-w-5,yy-3),(x+w+5,yy+3),(196,130,60),-1)
def theat(t,q):
    im=PR['thea'].copy();a,m=PR['baby'][int(round(1+math.sin(t*2.0)))];cp(im,(a,m),0,lp(230,14,ss(q,-.08,.30))+2*math.sin(t*2));return im
_gl=HN['soft'];_g=_gl['im'].copy();_gm=_gl['m'].copy();_gm[296:]=False;_xs=np.nonzero(_gm[294])[0];_gx=(int(_xs[0]+_xs[-1])//2,295);_gr=int(_xs[-1]-_xs[0])//2+3;_e=np.zeros(_gm.shape,np.uint8);cv2.ellipse(_e,_gx,(_gr,11),0,0,360,1,-1);_gm|=_e>0;cv2.ellipse(_g,_gx,(_gr,11),0,0,360,(176,164,246),-1);cv2.ellipse(_g,_gx,(_gr-3,7),0,0,360,(36,20,96),-1);cv2.ellipse(_g,_gx,(_gr,11),0,20,160,(236,230,255),1)
def dropsc(t,q):
    """empty glove falls on the steel tray"""
    im=RM['tray'].copy();d=HN['soft'];T=.42;f=cl(q/T);b=max(0,q-T);y=lp(-170,262,f*f)-26*abs(math.sin(b*13))*math.exp(-b*9);sq=1-.10*math.exp(-b*10)*(b>0);rot=lp(70,112,f)+4*math.sin(b*20)*math.exp(-b*7);m=_gm;A=cv2.getRotationMatrix2D((132,160),rot,.80*sq);A[0,2]+=150-132;A[1,2]+=y-160
    if f>.5:s=cv2.warpAffine(m.astype(np.uint8),A+np.float32([[0,0,12],[0,0,14+60*(1-f)]]),(W,H),flags=0)>0;im[s]=(im[s]*.5).astype(np.uint8)
    warp(im,_g,m,A);return im
def probesc(t,q):
    im=HB_.copy();y=lp(330,0,ss(q,-.08,.26))+3*math.sin(t*3);a,m=PR['probe'];A=cv2.getRotationMatrix2D((150,230),lp(24,0,ss(q,-.05,.4)),1.22);A[1,2]+=y-14;warp(im,a,m,A)
    d=HN['bare'];sc=.84;A=cv2.getRotationMatrix2D((147.,140.),90,sc);A[0,2]+=156-147;A[1,2]+=252+y-140;warp(im,d['im'],d['m'],A);ex=150+150*sc+22;ey=254+y;k2=(X>ex-20)&(np.abs(Y-ey)<35+(X-ex)*.10);z=ramp(np.clip(.62-.009*(Y-ey)+.12*np.sin((Y-ey)/8+2*np.sin(X/13.)),0,.99),hx('565e7c 7c86a2 a4aec4 ccd4e2 eaeff6 ffffff'),.8);o=(cv2.dilate(k2.astype(np.uint8),np.ones((3,3)))>0)&~k2;im[o]=OL;im[k2]=z[k2]
    for i in range(3):                                            # sound waves from its face
        r=int(74+((q*1.5+i/3)%1)*62)
        if q>.25:cv2.ellipse(im,(150,int(142+y)),(r,r),0,228,312,(120,240,220),3 if r<100 else 2)
    return im
def nope(v,p,s=13):
    x,y=int(p[0]),int(p[1])
    for w,c in((10,OL),(6,(236,44,62)),(2,(255,150,150))):cv2.line(v,(x-s,y-s),(x+s,y+s),c,w);cv2.line(v,(x+s,y-s),(x-s,y+s),c,w)
def dashed(v,m,col,t):
    c=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
    for q in c:
        for i,(x,y) in enumerate(q[:,0]):
            if (i+int(t*30))%12<7:cv2.circle(v,(int(x),int(y)),1,col,-1)
def scrm(m,p):
    """a world mask as seen on screen"""
    x0,y0=p(0,0);x1,y1=p(100,100);A=np.float32([[(x1-x0)/100,0,x0],[0,(y1-y0)/100,y0]]);return cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0
# ---------------------------------------------------------------- the film
def frame(t):
    c=C;t=float(t);z=lambda K:keys(t,K)
    if t<c['blood'] or t>=LOOP:                                   # hook: the hand comes, the other hand stops it
        T=t if t<LOOP else 0.;sx,sy=shake(T-.28,8);im=grabbed(T,(ss(T,-.12,.28) if t<LOOP else .216*cl((t-LOOP)/(DUR-LOOP)))-.03*ss(T,.30,.42),ss(T,.10,.29),'open' if T<.3 else 'soft',rim=1);v,p=view(im,*[a+b for a,b in zip(keys(T,[(0,(150,240,1.12)),(.3,(150,232,1.18)),(c['blood'],(154,250,1.30))]),(sx,sy,0))])
        if t<LOOP:LB(v,t,.30,c['blood']-.04,'32 WEEKS','PREGNANT')
    elif t<c['glove']:
        a=c['blood'];q=t-a
        if t<a+.42:v,p=view(scene(t,2,214),*z([(a,(137,300,1.12)),(a+.42,(146,312,1.2))]))
        else:v,p=view(RM['pad'],*z([(a+.42,(148,262,1.25)),(c['glove'],(148,262,1.42))]));ring(v,p(153,261),30,t,HOT,24)
        gauge(v,t);LB(v,t,a+.02,c['glove']-.05,"AND THERE'S",'BLOOD')
    elif t<c['why']:
        a=c['glove'];im=grabbed(t,.97+.03*math.sin(t*4),1,'soft',rim=1);v,p=view(im,*z([(a,(150,200,1.62)),(c['why'],(150,214,1.45))]));LB(v,t,a+.05,c['why']-.05,'THE GLOVE IS','ALREADY ON',None,GOLD)
    elif t<c['bec']:
        a=c['why'];pu=math.sin(max(0,t-a-.1)*7.5)*.05*math.exp(-(t-a)*1.2);im=grabbed(t,.98+pu,1,'soft',rim=1);v,p=view(im,*z([(a,(150,316,1.75)),(a+.5,(150,270,1.3)),(c['bec'],(150,262,1.18))]));LB(v,t,a+.05,c['bec']-.05,'WHY SHOULD','THAT HAND STOP?',None,RED,366)
    elif t<c['us']:                                               # into her: where might it be?
        a=c['bec'];q=t-a;k=ss(t,a+.30,a+.85);im=scene(t,5,232);cx,cy=170,352
        if k>0:
            w=farv(t,WB['none'],False);s=lp(.12,1.0,k);A=np.float32([[s,0,cx-150*s],[0,s,cy-lp(230,112,0)*s+lp(0,-122,k)]]);w2=cv2.warpAffine(w,A,(W,H),flags=0,borderMode=cv2.BORDER_REFLECT);R=lp(4,420,k**1.6);d=np.hypot(X-cx,Y-cy);im[d<R+3]=(255,240,220);im[d<R]=w2[d<R]
        v,p=view(im,*z([(a,(138,320,1.11)),(a+.45,(152,336,1.3)),(a+.95,(150,250,1.12)),(c['us'],(150,250,1.16))]))
        if t>a+.95:
            on=int((t-a)*3.2)%2;m=scrm(WB['plhigh' if on else 'pllow'],p);kk=m&(BM[:VH,:VW]<.45);v[kk]=(230,70,90);dashed(v,m,(255,226,150),t);x,y=p(*((112,106) if on else (222,316)));[txt(v,(x+i,y+j),'?',VT(48),OL,'mm') for i in(-3,-2,0,2,3) for j in(-3,-2,0,2,3)];txt(v,(x,y),'?',VT(48),(255,250,230),'mm')
        LB(v,t,a+.05,c['us']-.05,'WHERE MIGHT THE','PLACENTA BE?',None,GOLD,366)
    elif t<c['but']:                                              # usual place
        a=c['us'];im=farv(t,WB['high'],True);v,p=view(im,*z([(a,(130,190,1.5)),(a+.7,(134,200,1.45)),(c['out'],(142,250,1.12)),(c['out']+.35,(141,262,1.10)),(c['but'],(141,262,1.12))]))
        if t<c['out']:LB(v,t,a+.05,c['out']-.04,'USUALLY IT SITS','HIGH UP',None,GRN);dashed(v,scrm(WB['plhigh'],p),(255,232,160),t)
        else:LB(v,t,c['out'],c['but']-.05,'THE WAY OUT','IS CLEAR',None,GRN);arr(v,*p(172,360+5*math.sin(t*10)),.12,1,1.2,TEAL);tick(v,*p(206,398),(t-c['out']-.1)/.15,TEAL,1.3)
    elif t<c['then']:                                             # hers
        a=c['but'];k=ss(t,c['low']-.05,c['low']+.35);im=farv(t,WB['none'],False)
        if k>0:lo=farv(t,WB['low'],False);m=RIM<k;im[m]=lo[m]
        if t<c['over']:v,p=view(im,*z([(a,(150,240,1.12)),(c['low'],(150,250,1.14)),(c['over'],(190,320,1.42))]));LB(v,t,a+.05,c['over']-.04,'SOMETIMES IT','SETTLES LOW',None)
        else:v,p=view(nearv(t,WB['st'][0]),*z([(c['over'],(160,270,1.14)),(c['then'],(152,290,1.36))]));LB(v,t,c['over'],c['then']-.05,'RIGHT OVER','THE WAY OUT',None);ring(v,p(OSN[0],OSN[1]+2),24,t,HOT);arr(v,*p(*canp(4+3*math.sin(t*9)+48)),0,-1,.01) if 0 else None
    elif t<c['cant']:                                             # it stretches
        a=c['then'];k=ss(t,c['bot'],c['cant']-.25);im=nearv(t,oat(WB['st'],k+.05*math.sin(t*5)*k));v,p=view(im,*z([(a,(150,262,1.12)),(c['bot'],(150,272,1.14)),(c['cant'],(150,290,1.22))]));LB(v,t,a+.05,c['bot']-.04,'THE LAST MONTHS','COME',None,GOLD);LB(v,t,c['bot'],c['cant']-.05,'THE BOTTOM','STRETCHES',None,GOLD,30)
        if t>c['bot']:w=8*k+4*math.sin(t*9);arr(v,*p(52-w,300+w*.3),-1,.35,1.2);arr(v,*p(252+w,300+w*.3),1,.35,1.2)
    elif t<c['edge']:                                             # the placenta can't
        a=c['cant'];k=ss(t,a,c['edge']);im=nearv(t,oat(WB['lift'],.22*k*(1+.5*math.sin(t*16))));v,p=view(im,*z([(a,(160,262,1.35)),(c['edge'],(150,270,1.5))]));m=scrm(WB['st'][-1]['front'][1],p) if 0 else None;w=4*math.sin(t*11);arr(v,*p(70-w,318),-1,.25,1.1);arr(v,*p(238+w,300),1,-.1,1.1);LB(v,t,a+.05,c['edge']-.05,"THE PLACENTA","CAN'T STRETCH",None,RED,30)
    elif t<c['ves']:
        a=c['edge'];k=ss(t,a+.1,c['ves']-.1);sx,sy=shake(t-a-.25,4);im=nearv(t,oat(WB['lift'],.2+.8*k));v,p=view(im,*[x+y for x,y in zip(z([(a,(146,268,1.5)),(c['ves'],(116,268,1.8))]),(sx,sy,0))]);LB(v,t,a+.05,c['ves']-.05,'AN EDGE LIFTS','',None,RED,30);arr(v,*p(92,232-5*math.sin(t*12)),-.15,-1,1.1)
    elif t<c['bleeds']:                                           # vessels open
        a=c['ves'];k=lp(.22,1,ss(t,a+.05,c['op']+.15));im=micro(t,k,ss(t,a+.3,c['op']+.2));sx,sy=shake(t-c['op'],5);v,p=view(im,*[x+y for x,y in zip(z([(a,(130,280,1.45)),(c['bleeds'],(140,262,1.15))]),(sx,sy,0))]);gauge(v,t,q=ss(t,c['op']-.1,c['op']+.1));LB(v,t,a+.05,c['bleeds']-.05,'VESSELS BEHIND','IT OPEN',None)
    elif t<c['often']:
        a=c['bleeds'];im=nearv(t,WB['lift'][-1],q=t-a+.35,wd=2.6);v,p=view(im,*z([(a,(150,300,1.2)),(c['often'],(154,336,1.36))]));gauge(v,t);LB(v,t,a+.02,c['often']-.05,'SHE BLEEDS','',None,RED,320 if 0 else 366)
    elif t<c['img']:                                              # and no pain
        a=c['often'];im=face(t+1.,.1,.25,(lp(.35,.0,ss(t,a+.2,a+.5)),-.02));v,p=view(im,*z([(a,(150,232,1.14)),(c['img'],(150,222,1.32))]));gauge(v,t);LB(v,t,a+.05,c['img']-.05,'OFTEN NO PAIN','AT ALL',None,GOLD)
    elif t<c['so']:                                               # what a finger would do (imagined)
        F=WB['fin'];a=c['img'];pq=ss(t,c['push']+.05,c['push']+.32);rw=ss(t,c['so']-.52,c['so']-.06);fl=ss(t,c['flood']+.05,c['flood']+.9)*(1-rw)
        ft=lp(96,56,ss(t,a+.1,c['goes']-.2));ft=lp(ft,5,ss(t,c['goes'],c['nohead']+.05));ft=lp(ft,-1,ss(t,c['ispl']-.05,c['ispl']+.15))-7*pq*(1-rw)+60*rw
        i=0 if t<c['goes']+.25 else (1 if t<c['goes']+.4 else 2 if t<c['ispl'] else 3);i=int(round(lp(i,6,pq))) if pq>0 else i;i=int(round(lp(i,0,rw))) if rw>0 else i
        sx,sy=shake(t-c['push']-.2,6);im=nearv(t,F[i],bdy=-3*pq,fing=ft+1.2*math.sin(t*5),q=t-a+2,wd=2.2+7*fl,gush=fl,pool=fl);
        if t<c['flood']:sh=(RIM<.22)&((X+Y+int(t*20))%24<2);im[sh]=(90,170,220)
        v,p=view(im,*[x+y for x,y in zip(z([(a,(154,316,1.12)),(c['goes'],(156,336,1.24)),(c['nohead'],(154,300,1.24)),(c['nohead']+.25,(152,230,1.12)),(c['ispl']-.2,(152,232,1.13)),(c['ispl'],(150,268,1.45)),(c['push'],(150,280,1.55)),(c['flood'],(146,262,1.16)),(c['so'],(146,262,1.12))]),(sx,sy,0))]);gauge(v,t)
        LB(v,t,a+.05,c['feel']-.03,'IMAGINE','A FINGER',None,BLU,72);LB(v,t,c['feel'],c['goes']-.03,"FEELING FOR THE","BABY'S HEAD",None,BLU,72);LB(v,t,c['goes'],c['nohead']-.03,'THROUGH THE','OPENING',None,BLU,72);LB(v,t,c['nohead'],c['ispl']-.03,'NO HEAD THERE','',None,GOLD);LB(v,t,c['ispl'],c['push']-.03,"THERE'S PLACENTA",'',None,RED,72);LB(v,t,c['push'],c['flood']-.03,'ONE PUSH...','',None,RED,72);LB(v,t,c['flood'],c['so']-.5,'A BLEED BECOMES','A FLOOD',None,RED,72)
        if c['nohead']<t<c['ispl']:ring(v,p(166,92),62,t)
        if fl>.3 and int(t*6)%2:edge(v,(230,24,44))
        if 0<rw<1:                                                # rewind lines
            for i in range(5):y=int((t*900+i*97)%VH);v[y:y+3]=np.roll(v[y:y+3],9,1);v[y:y+1]=(220,230,240)
            x=VW//2;[cv2.fillPoly(v,[np.array([(x-6+d,214),(x-6+d,250),(x-34+d,232)],np.int32)],(255,250,236)) for d in(0,30)]
    elif t<c['look']:                                             # the tempting thing, crossed out
        a=c['so'];im=grabbed(t,.97,1,'soft',rim=1);v,p=view(im,*z([(a,(150,240,1.2)),(c['look'],(150,250,1.3))]));bx=card(v,t-a+.2,'EXAMINE HER','NOW',150);cross(v,t-a-.12,*bx);gauge(v,t)
    elif t<c['drip']:
        a=c['look'];im=scene(t,2,214);v,p=view(im,*z([(a,(137,300,1.12)),(c['drip'],(130,312,1.2))]));chips(v,t,a+.05,99);LB(v,t,a+.05,c['drip']-.05,'LOOK AFTER HER','FIRST',None,GRN)
    elif t<c['tests']:v,p=view(dripsc(t,t-c['drip']),*z([(c['drip'],(150,250,1.12)),(c['tests'],(150,262,1.22))]));chips(v,t,0,99);LB(v,t,c['drip']+.03,c['tests']-.04,'A DRIP','',None,GRN)
    elif t<c['help']:v,p=view(tubesc(t,t-c['tests']),*z([(c['tests'],(150,250,1.12)),(c['help'],(150,262,1.22))]));chips(v,t,0,99);LB(v,t,c['tests']+.05,c['help']-.04,'BLOOD TESTS','',None,GRN)
    elif t<c['scan']:
        a=c['help'];sx,sy=shake(t-a-.15,4);v,p=view(callb(t,t-a),*[x+y for x,y in zip(z([(a,(150,250,1.12)),(c['scan'],(150,240,1.24))]),(sx,sy,0))]);chips(v,t,0,99);LB(v,t,a+.05,c['scan']-.04,'CALL FOR HELP','',None,GRN)
    elif t<c['spec']:
        a=c['scan'];im=scansc(t,t-a,ss(t,a+.6,a+.8));v,p=view(im,*z([(a,(150,250,1.10)),(a+.5,(150,250,1.12)),(c['spec'],(170,268,1.36))]));chips(v,t,0,a+.02);LB(v,t,a+.05,c['spec']-.05,'THEN SCAN','',None,GRN)
    elif t<c['fing']:
        a=c['spec'];v,p=view(tool(t,t-a,'spec'),*z([(a,(150,250,1.12)),(c['fing'],(150,244,1.24))]));chips(v,t,0,0);LB(v,t,a+.05,c['fing']-.04,'A SPECULUM','IS ALLOWED',None,GRN);tick(v,70,300,(t-c['allow'])/.2,TEAL,2.2)
    elif t<c['cov']:
        a=c['fing'];v,p=view(tool(t,t-a,'fing'),*z([(a,(150,250,1.12)),(c['cov'],(150,236,1.22))]));chips(v,t,0,0);LB(v,t,a+.05,c['cov']-.05,'THE FINGER','WAITS',None,GOLD)
        if t>c['waits']-.12:glass(v,t,212,int(lp(60,150,ss(t,c['waits']-.12,c['waits']+.05))),.9)
    elif t<c['baby']:                                             # on the scan: over the exit
        a=c['cov'];im=scansc(t,1,1);v,p=view(im,*z([(a,(160,262,1.25)),(c['baby'],(186,280,1.62))]));LB(v,t,a+.05,c['exitt']-.03,'IF THE PLACENTA','',None);LB(v,t,c['exitt'],c['baby']-.05,'COVERS THE EXIT','',None);ring(v,p(*SC['os']),22,t,HOT)
        if t>c['exitt']:q=ss(t,c['exitt'],c['exitt']+.2);n=SC['neck'];arr(v,*p(lp(n[0]+20,n[0]-26,q)+3*math.sin(t*10),lp(n[1]+6,n[1]-8,q)),-SC['e1'][0],-SC['e1'][1],1.) if 0 else None
    elif t<c['cs']:                                               # another way
        a=c['baby'];k=ss(t,a+.15,c['way']+.25);im=farv(t,WB['lowst'],False,bdy=-6*k);v,p=view(im,*z([(a,(128,240,1.12)),(c['cs'],(124,242,1.10))]));nope(v,p(178,398),13);LB(v,t,a+.05,c['cs']-.05,'ANOTHER','WAY OUT',None,GRN)
        P=np.array(bez([p(126,284),p(86,300),p(30,300)],20)).round().astype(int);n=max(2,int(20*k));
        for i in range(0,n-1):
            if i%3<2:cv2.line(v,tuple(int(x) for x in P[i]),tuple(int(x) for x in P[i+1]),OL,9)
        for i in range(0,n-1):
            if i%3<2:cv2.line(v,tuple(int(x) for x in P[i]),tuple(int(x) for x in P[i+1]),TEAL,5)
        e=P[n-1];d=P[n-1]-P[max(0,n-3)];arr(v,e[0]-9+2*math.sin(t*10),e[1],float(d[0])-.01,float(d[1]),1.2,TEAL)
    elif t<c['nop']:
        a=c['cs'];v,p=view(theat(t,t-a),*z([(a,(150,236,1.12)),(c['nop'],(150,246,1.24))]));LB(v,t,a+.05,c['nop']-.05,'A PLANNED','CAESAREAN',None,GRN)
    elif t<c['put_']:
        a=c['nop'];im=face(t,.2,.2,(.0,.0));v,p=view(im,*z([(a,(150,226,1.32)),(c['put_'],(150,236,1.14))]));gauge(v,t);LB(v,t,a+.05,c['put_']-.05,"NO PAIN DOESN'T",'MEAN NO DANGER',None,GOLD)
        if t>c['nod'] and int(t*6)%2:edge(v,(224,30,50))
    elif t<c['pick']:
        a=c['put_'];sx,sy=shake(t-a-.42,6);v,p=view(dropsc(t,t-a),*[x+y for x,y in zip(z([(a,(148,250,1.12)),(c['pick'],(148,262,1.24))]),(sx,sy,0))]);LB(v,t,a+.05,c['pick']-.05,'GLOVE DOWN','',None,RED,36)
    else:
        a=c['pick'];v,p=view(probesc(t,t-a),*z([(a,(150,240,1.12)),(LOOP,(150,216,1.26))]));LB(v,t,a+.05,LOOP-.05,'PROBE UP','',None,GRN)
    return cuts(v,t,C,['blood',c['blood']+.42,'glove','why','bec','us','over','then','cant','edge','ves','bleeds','often','img','so','look','drip','tests','help','scan','spec','fing','cov','baby','cs','nop','put_','pick',LOOP])
if __name__=='__main__':main('coveredexit',frame,DUR,sys.argv)
