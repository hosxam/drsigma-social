from people import *
from secf import *
import micro as MI
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
ORG=_l('org');SECF=_l('sec');TUN=_l('tun');CTD=_l('ct');HND=_l('hands');PRP=_l('prop');SCN=_l('scan');TOR=_l('torsP');X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W]
INK=(14,8,22);n1,n2,n6,n20=[noise(H,W,s,i+60) for i,s in enumerate((1,2,6,20))];AMB=(240,170,40);CYA=(60,150,220);VIO=(150,110,210)
def dim(im,m,k=.5):im[m]=(im[m]*k).astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0)&(BB[:im.shape[0],:im.shape[1]]<.85);im[mm]=(im[mm]*k).astype(np.uint8)
def over(im,d,al=None):
    m=d['m'] if al is None else d['m']&(BB<al);im[m]=d['im'][m]
# ------------------------------------------------ cobalt tiles
def _tiles():
    s=30;i,j=np.floor(X/s),np.floor(Y/s);r=np.random.default_rng(4).uniform(-1,1,(40,40));t=r[(j.astype(int))%40,(i.astype(int))%40];u,w=X%s,Y%s;ed=np.minimum(np.minimum(u,s-1-u),np.minimum(w,s-1-w));v=.46+.085*t+.04*n20+.03*n2+.10*((u<5)|(w<5))-.10*((u>s-6)|(w>s-6))+.10*np.exp(-((u-9)**2+(w-8)**2)/18.)-.0004*(X+Y-300)
    im=ramp(np.clip(v,0,.99),hx('060c30 0c184e 142872 1e3c98 2c56bc 4678d6 74a0ea b0d0f8'),.8).astype(np.uint8);im[ed<1]=(8,12,40);return im
TILE=_tiles();SOFT=ramp(np.clip(.34+.06*n20+.02*n2+.30*np.exp(-(((X-110)/120)**2+((Y-150)/170)**2)),0,.99),hx('080a2a 101644 1a2662 263a80 38549c 5474b4 7c9acc'),.9).astype(np.uint8)
CLIN=ramp(np.clip(.36+.05*n20+.02*n2+.25*np.exp(-(((X-80)/90)**2+((Y-130)/160)**2))-.10*((X%74)<2),0,.99),hx('04181c 08282e 103c42 1a5458 2a6e6e 468c88 70aca4'),.9).astype(np.uint8)
NIGHT=ramp(np.clip(.26+.05*n20+.02*n2+.40*np.exp(-(((X-150)/120)**2+((Y-230)/170)**2)),0,.99),hx('04051c 080c30 0e1646 162260 20347c 304c98'),.9).astype(np.uint8)
GL_=((X-150)/(110.))**2+((Y-240)/(152.))**2
FR=PRP['frame'];FS=.93
GLASS=ramp(np.clip(.52+.05*n20+.02*n2-.0008*(Y-200)+.05*np.sin((X+Y)*.03),0,.99),hx('20305a 304678 446298 5e80b4 80a2cc a8c4e0 d0e2f0'),.9).astype(np.uint8)
MP={k:Man(*k) for k in(('bust','P'),('head','P'),('eyes','P'),('head','K'))}
def bust(im,M_,a,x,y,sc,rot=0.,clip=None):
    c=im.copy() if clip is not None else im;shadow(c,M_.m,x,y,sc,rot,8,.6);put(c,a,M_.m,x,y,sc,rot)
    if clip is not None:im[clip]=c[clip]
def mirror(t,yel=.0,wl=1.,smile=.8,look=0.,o=.95,his=0.):
    """the two of them in the round mirror"""
    im=TILE.copy();G=((X-150)/(300*.93*.4315*.89))**2+((Y-243)/(520*.93*.3555*.945))**2<1;c=GLASS.copy();M_=MP['bust','P'];wy=1.2*math.sin(t*1.5+1)
    wx=lp(420,226,wl);a=wife(o*blink(t,3.1,.4),smile,0.,(-.12,0));shadow(c,WF['m'],wx,300+wy,.62,0,6,.65);put(c,a,WF['m'],wx,300+wy,.62)
    a=M_.draw(yel=yel,open=(blink(t),)*2,gaze=(look,0),smile=his);bust(c,M_,a,112,318+1.3*math.sin(t*1.5),.72)
    k=((X*.9+Y*.5)%210<16)|(((X*.9+Y*.5)%210>24)&((X*.9+Y*.5)%210<28));q=k&(BB<.30);c[q]=np.minimum(255,c[q].astype(int)+54).astype(np.uint8);im[G]=c[G];shadow(im,FR['m'],150,247,FS,0,7,.55);im[G]=c[G];put(im,FR['im'],FR['m'],150,247,FS);return im
def eye(t,yel,lag,hand):
    """hand 0..1 finger up under the lid; lag = how far the lid is pulled"""
    M_=MP['eyes','P'];im=M_.draw(yel=yel,lag=round(lag*4)/4,open=(1.02,1.),gaze=(.35*math.sin(t*2.1),.3*math.sin(t*1.3)));im=im.copy()
    if hand>0:
        h=HND['pt'];cy=lp(840,428+3.0*lag*4.4*.6,hand)-0;cx=lp(80,126,hand);shadow(im,h['m'],cx,cy,1.,-7,9,.62);a=h['im']
        if yel>0:
            g=(a@np.array([.3,.59,.11]))[...,None]*np.array([1.16,1.,.34]);a=np.where((a[...,0]>a[...,2]+26)[...,None],np.clip(a*(1-.36*yel)+g*.36*yel,0,255),a).astype(np.uint8)
        put(im,a,h['m'],cx,cy,1.,-7)
    return im
# ------------------------------------------------ x-ray of the body, real organs
_g=(TOR['im']@np.array([.3,.59,.11]))/255.;XR=ramp(np.clip(_g*.60-.02,0,.99),hx('040726 081044 0e1c64 163088 2650ae 4680d0 84b4ec d0ecff'),.8).astype(np.uint8);_e=TOR['m']&(cv2.erode(TOR['m'].astype(np.uint8),np.ones((3,3)))==0);XR[_e]=(130,200,255)
def torso(t,wipe,glow=0.):
    im=TILE.copy();dy=0;shadow(im,TOR['m'],150,260,1.,0,10);a=TOR['im'].copy();yy=lp(-10,540,wipe);k=TOR['m'];im[k]=a[k];x=k&(Y<yy);im[x]=XR[x];b=ORG['body'];lv=Y<yy
    for d in(b['orgg'],b['liv'],b['gb'][0]):
        m=d['m']&lv;s=np.roll(np.roll(m,4,0),3,1)&lv&k&~m;dim(im,s,.6);im[m]=d['im'][m]
    if glow>0:
        m=b['liv']['m'];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m
        if int(t*7)%2:im[e]=(255,236,150)
    q=np.abs(Y-yy)<2;im[q]=(190,240,255);q=(yy-Y>0)&(yy-Y<22)&(BB<.34);im[q]=np.minimum(255,im[q].astype(int)+46).astype(np.uint8);return im
def _along(P,n):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return lambda u:(np.interp(u*l[-1],l,P[:,0]),np.interp(u*l[-1],l,P[:,1]))
def organs(t,view='far',glass=1.,k=0.,mg=-1.,flow=1.,leak=0.,drops=True,gx=0):
    o=ORG[view];im=NIGHT.copy();li=int(round(cl(k)*4));full=[o['liv'],o['org'],o['gb'][li]]
    m=np.zeros((H,W),bool)
    for d in(o['liv'],o['org'],o['gb'][li],o['duct'][li]):m|=d['m']
    s=np.roll(np.roll(m,11,0),8,1)&~m;dim(im,s,.45)
    over(im,o['liv']);over(im,o['org'])
    if glass>0:over(im,o['livg'],glass);over(im,o['orgg'],glass)
    if mg>=0:over(im,o['mass'][int(round(cl(mg)*4))])
    # the gold tree shines through the glass
    d=o['duct'][li];q=d['m']&((BB<max(glass,.0)*1.02)|(o['org']['m']&~o['liv']['m'])|~o['liv']['m'])
    e=(cv2.dilate(q.astype(np.uint8),np.ones((5,5)))>0)&~q&(BB<.34*glass);im[e]=(255,190,70);im[q]=d['im'][q];g=o['gb'][li];s=np.roll(np.roll(g['m'],5,0),4,1)&~g['m'];dim(im,s,.6);over(im,g)
    if mg>=0:   # growth sits beside the pipe : redraw its near half over the pipe edge
        d=o['mass'][int(round(cl(mg)*4))];q=d['m']&(X>o['p']['mc'][0]-(26 if view=='near' else 13));im[q]=d['im'][q]
    if drops:
        for i,(P,r) in enumerate(o['p']['tree']):
            if len(P)<3:continue
            f=_along(P[::-1],0);u=(t*.8*flow+i*.37)%1;x,y=f(u)
            if 1<x<W-3 and 1<y<H-3 and flow>0:im[int(y):int(y)+2,int(x):int(x)+2]=(255,252,214)
        f=_along(o['p']['cb'],0);n=9
        for i in range(n):
            u=(i/n+t*.55*flow)%1;x,y=f(u);r=3 if view=='near' else 2;cv2.circle(im,(int(x),int(y)),r+1,(120,60,8),-1);cv2.circle(im,(int(x),int(y)),r,(255,246,190),-1)
    return im
# ------------------------------------------------ the long cut
_r=np.random.default_rng(12);NP=150;PS=_r.uniform(0,1,NP);PL=_r.uniform(-.8,.8,NP);PF=_r.uniform(0,6.28,NP);PZ=_r.random(NP)
def section(t,cy,g,phase,ooze=1.):
    """slice of the long cut centred on cy ; returns canvas and y offset"""
    y0=int(cl(round(cy-H/2),0,TH-H));im=SECF[int(round(cl(g)*14))][y0:y0+H].copy();P,R=pipe(cl(g));ln=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];ln/=ln[-1];iM=ln[int(np.argmin(np.where((P[:,1]>400)&(P[:,1]<680),R,99)))]
    for i in range(NP):
        s=(PS[i]+phase*(.7+.6*PZ[i]))%1.
        if g>.5 and s>iM and PZ[i]<(g-.5)*2.1:s=s%iM*.98
        x=np.interp(s,ln,P[:,0]);y=np.interp(s,ln,P[:,1]);r=np.interp(s,ln,R);j=min(N_-2,int(np.searchsorted(ln,s)));d=P[j+1]-P[j];d=d/(np.hypot(*d)+1e-6);o=PL[i]*max(0,r-3);x+=-d[1]*o+1.6*math.sin(t*1.4+PF[i]);y+=d[0]*o+1.6*math.cos(t*1.2+PF[i])-y0;x,y=int(x),int(y)
        if 1<x<W-3 and 1<y<H-3:
            if PZ[i]>.5:im[y:y+2,x:x+2]=(255,240,160);im[y,x]=(255,255,232)
            else:im[y,x]=(255,214,110)
    # bile falling into the bowel
    q=1-cl((g-.55)/.4)
    for i in range(int(12*q*ooze)):
        u=(t*.8+i/12)%1;x=50-26*u+5*math.sin(i*2.1);y=708+160*u*u-y0
        if 2<y<H-4:cv2.circle(im,(int(x),int(y)),3,(120,60,6),-1);cv2.circle(im,(int(x),int(y)),2,(250,190,60),-1)
    return im,y0
def pages(im,x,y,w,h,q,seed=0):
    """a wall calendar whose top page tears off, q 0..1"""
    im[y+5:y+h+5,x+5:x+w+5]=(im[y+5:y+h+5,x+5:x+w+5]*.45).astype(np.uint8);im[y-2:y+h+2,x-2:x+w+2]=INK;im[y:y+h,x:x+w]=(246,240,224);im[y:y+15,x:x+w]=(208,60,70);im[y:y+3,x:x+w]=(240,120,110)
    for a in(.25,.75):cx=int(x+w*a);cv2.circle(im,(cx,y+1),3,INK,-1);im[y-6:y+3,cx-1:cx+1]=(220,224,230)
    for r in range(3):
        for c in range(7):
            xx=x+5+int(c*(w-9)/7);yy=y+21+r*int((h-24)/3);im[yy:yy+5,xx:xx+max(3,int((w-9)/7)-3)]=(190,180,168)
    if 0<q<1:
        pw,ph=w,h-15;A=np.full((ph,pw,3),(250,246,234),np.uint8);A[0:2]=(150,140,130);A[:, :1]=INK;A[:,-1:]=INK;A[-1:]=INK
        for r in range(3):
            for c in range(7):xx=5+int(c*(w-9)/7);yy=6+r*int((h-24)/3);A[yy:yy+5,xx:xx+max(3,int((w-9)/7)-3)]=(176,166,156)
        put(im,A,np.ones((ph,pw),bool),x+w/2+60*q*q,y+15+ph/2+150*q*q-24*math.sin(q*3.1),1.,-60*q)
# ------------------------------------------------ gauges
def hud(v,t,flow,pain,q=1.,which=3):
    """left: BILE FLOW, a gold pipe that narrows. right: PAIN, a line that stays flat"""
    y=int(lp(-60,22,q));hh=50
    if y<0:return
    def box(x,w):v[y+3:y+hh+3,x+3:x+w+3]=(6,6,14);v[y-1:y+hh+1,x-1:x+w+1]=(12,8,22);v[y:y+hh,x:x+w]=(18,20,46);v[y:y+2,x:x+w]=(230,180,76)
    if which&1:
        x,w=9,131;box(x,w);txt(v,(x+7,y+1),'BILE FLOW',VT(32),(250,216,130));cy=y+39;f=cl(flow)
        for i in range(w-12):
            u=i/(w-12);d=math.exp(-((u-.55)/.16)**2)*(1-f);r=int(round(6*(1-d)));c=(250,184,48) if (i-int(t*46*max(.0,f)))%12<8 else (255,228,130)
            if u>.55 and f<.25:c=(74,60,70)
            a=x+6+i;v[cy-8:cy+8,a]=(92,56,84);v[cy-7:cy+7,a]=(196,120,140);v[cy-6:cy+6,a]=(40,20,40)
            if d>0:v[cy-6:cy-r,a]=(150,146,158);v[cy+r:cy+6,a]=(196,120,140)
            if r>0:v[cy-r:cy+r,a]=c
    if which&2:
        x,w=147,114;box(x,w);hot=pain(t)>.25;col=(255,84,84) if hot else (96,226,190);txt(v,(x+7,y+1),'PAIN',VT(32),col);pts=[]
        for i in range(w-14):T=t-(w-14-i)/(w-14)*1.5;a=pain(T);pts.append((x+7+i,int(cl(y+43-a*18-a*4*math.sin(T*46)+.8*math.sin(T*5),y+(8 if x+7+i>x+66 else 28),y+46))))
        cv2.polylines(v,[np.array(pts,np.int32)],False,tuple(int(c*.4) for c in col),3);cv2.polylines(v,[np.array(pts,np.int32)],False,col,1);cv2.circle(v,pts[-1],2,(255,255,255),-1)
# ------------------------------------------------ colour tiles
def cards(t,ur,st,show2):
    im=TILE.copy();cd=[]
    def cardb(x,y,w,h):
        s=(X>x+6)&(X<x+w+6)&(Y>y+9)&(Y<y+h+9);dim(im,s,.45);k=(X>x-2)&(X<x+w+2)&(Y>y-2)&(Y<y+h+2);im[k]=INK;k=(X>x)&(X<x+w)&(Y>y)&(Y<y+h);im[k]=ramp(np.clip(.82+.03*n2-.0005*(Y-y),0,.99),hx('8a8070 c0b49c e4dac2 f6f0de fffcf0'),.6)[k]
    cardb(26,96,118,236);k=(X>35)&(X<135)&(Y>106)&(Y<286);lev=lp(290,118,ur)+3*np.sin(X*.11+t*5)+2*np.sin(X*.23-t*7);im[k]=ramp(np.clip(.50+.03*n2+.05*n6-.001*(X-60)+.12*(X<44),0,.99),hx('b89838 d8bc50 ecd66c f8e890 fff6be'),.7)[k];q=k&(Y>lev);im[q]=ramp(np.clip(.50+.04*n2+.07*n6-.0016*(X-60)+.14*(X<44),0,.99),hx('200c04 381806 562808 74380c 94500f b46c1c'),.8)[q];q=k&(np.abs(Y-lev)<1.6);im[q]=(250,206,110)
    for i in range(9):
        u=(t*.6+i/9)%1;x=44+(i*37)%84;y=284-160*u*ur
        if ur>.1 and y>lev[int(y),int(x)]+4:cv2.circle(im,(int(x),int(y)),2,(206,140,50),1)
    e=k^(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=INK;txt(im,(85,308),'URINE',VT(32),(40,26,36),'mm')
    if show2>0:
        x=int(lp(320,156,show2));cardb(x,96,118,236);k=(X>x+9)&(X<x+109)&(Y>106)&(Y<286);ln=lp(100,300,st)+6*np.sin(X*.09)+3*n6;tx=.50+.06*n2+.09*n6-.0014*(X-x-30)+.12*(X<x+17);im[k]=ramp(np.clip(tx,0,.99),hx('241008 3c1c0c 582c12 74401c 90562a ac7040'),.8)[k];q=k&(Y<ln);im[q]=ramp(np.clip(tx+.06,0,.99),hx('8a8274 a89e8c c2b8a4 d6ceba e6e0d0 f4f0e4'),.8)[q];q=k&(np.abs(Y-ln)<2);im[q]=(150,120,84);e=k^(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=INK;txt(im,(x+59,308),'STOOLS',VT(32),(40,26,36),'mm')
    return im
# ------------------------------------------------ blood stream
RBS=RB;_br=np.random.default_rng(5);BC=[(_br.uniform(0,W+40),_br.uniform(110,400),int(_br.integers(8)),_br.uniform(80,130),_br.uniform(.9,1.5)) for _ in range(58)];BC.sort(key=lambda c:c[4])
def blood(t,q):
    c1=np.array(ramp(np.clip(.34+.10*np.sin((Y-255)/150.*1.5+1.57)+.05*n6+.03*n2,0,.99),hx('200414 380a1e 5a1026 7e1a30 a42c3c c4484c'),.9),int);c2=np.array(ramp(np.clip(.42+.10*np.sin((Y-255)/150.*1.5+1.57)+.05*n6+.03*n2,0,.99),hx('3a1804 6a3208 9a540c c67c18 e8a42c fccc58'),.9),int)
    fr=lp(330,-30,q)+18*np.sin(Y*.05+t*3)+10*n6;im=np.where(((X>fr)&(BB<np.clip((X-fr)/70,0,1)))[...,None],c2,c1).astype(np.uint8)
    for x,y,k,v_,s in BC:
        x=(x+t*v_)%(W+44)-22;y=y+4*math.sin(t*1.7+x*.03);a=RBS[0][(k+int(t*3))%8];a=cv2.resize(a,None,fx=s*1.25,fy=s*1.25,interpolation=0) if a.ndim==3 else a;MI.spr(im,a,x,y)
    for s,y0 in((-1,96),(1,414)):
        yw=y0+5*np.sin(X*.04+s);d=(Y-yw)*s;k=d>0;v=.60+.16*np.sin(d*.55+.6*n6)+.05*n2-.006*d+.06*np.sin(X*.12+np.floor(d/8)*2);im[k]=ramp(np.clip(v,0,.99),hx('2a0a30 4c1a4a 742e60 a04a74 c87088 e8a0a0 fcd0bc'),.8)[k];k=np.abs(d)<1.6;im[k]=(24,4,16);k=(d>2)&(d<6);im[k]=ramp(np.clip(.72+.1*np.sin(X*.35),0,.99),hx('7a2c50 b45c74 e89c9c ffdcc8'),.6)[k]
    for i in range(46):   # bile drops spreading in the blood
        u=(i*.618)%1;x=W+20-(W+60)*min(1,q*1.15)*((i*.37)%1)+14*math.sin(t*3+i);y=112+u*286+5*math.sin(t*4+i*1.7)
        if q>.03 and 4<x<W-4:cv2.circle(im,(int(x),int(y)),4,(110,54,6),-1);cv2.circle(im,(int(x),int(y)),3,(252,184,44),-1);im[int(y)-1,int(x)-1]=(255,250,210)
    return im
# ------------------------------------------------ the itch
def itch(t,t0,yel=1.):
    im=SOFT.copy();q=t-t0;A=HND['arm'];tint=lambda a:np.where(((a[...,0].astype(int)>a[...,2]+26))[...,None],np.clip(a*.62+(a@np.array([.3,.59,.11]))[...,None]*np.array([1.16,1.,.34])*.38,0,255),a).astype(np.uint8)
    if 'arm' not in _tc:
        _tc['arm']=tint(A['im']);_tc['claw']=[tint(c['im']) for c in HND['claw']]
    shadow(im,A['m'],128,300,1.,66,12);m=put(im,_tc['arm'],A['m'],128,300,1.,66);s=.5-.5*math.cos(q*2*math.pi*2.7);x=lp(112,158,s);y=lp(262,284,s)
    for i in range(4):   # pink lines where the nails run
        a=(96+i*9,250+i*9-14);b=(int(a[0]+56*cl(q/.4)),int(a[1]+25*cl(q/.4)));z=np.zeros((H,W),np.uint8);cv2.line(z,a,b,1,2);k=(z>0)&m&(BB<.75);im[k]=(im[k]*.5+np.array([226,70,60])*.5).astype(np.uint8)
    c=HND['claw'][int(round(s*3))];shadow(im,c['m'],x+157,y-57,.88,50,10,.55);put(im,_tc['claw'][int(round(s*3))],c['m'],x+157,y-57,.88,50);return im
_tc={}
# ------------------------------------------------ the belt : black leather, steel buckle, ivory shirt
def _blt():
    fo=.10*np.sin(X*.05+1.5*np.sin(Y*.02))+.08*np.sin(X*.021-Y*.03);w=((X.astype(int)*2+Y.astype(int))%4==0)*.04;im=ramp(np.clip(.60+fo+.03*n2+.04*n6-w-.0008*(X-100),0,.99),hx('5c5058 847670 a89a88 c6b8a0 dccfb6 ebe1ca f5eedc'),.8).astype(np.uint8);tr=ramp(np.clip(.44+.10*np.sin(X*.04+.4*np.sin(Y*.03))+.03*n2+.04*n6-w-.0008*(X-100),0,.99),hx('0c1a18 142c28 1e423a 2c5a4e 407466 5c9080'),.8).astype(np.uint8);k=Y>250;im[k]=tr[k];k=(Y>232)&(Y<=250);dim(im,k,.6)
    # shirt bunches where the waist got smaller
    for i,x0 in enumerate((40,92,190,236,276)):k=(np.abs(X-x0-6*np.sin(Y*.05+i))<3)&(Y>120+i*8)&(Y<250)&(BB<.6);dim(im,k,.78)
    return im
BLT=_blt()
def belt(t,pull,punch):
    im=BLT.copy();y0,y1=246,302;yc=274;k=(Y>y0)&(Y<y1);s=(Y>=y1)&(Y<y1+10);dim(im,s,.5);v=.42+.20*np.exp(-((Y-y0-10)/7)**2)-.16*np.clip((Y-yc)/27,0,1)+.05*n2+.05*n6*.6;im[k]=ramp(np.clip(v,0,.99),hx('08070c 14121c 24202e 3a3444 5a5268 8c84a0'),.8)[k];im[(np.abs(Y-y0)<1.2)|(np.abs(Y-y1)<1.2)]=(4,3,8);dx=-44*pull;xu=X-dx
    for y in(y0+6,y1-6):q=k&(np.abs(Y-y)<1)&((xu%9)<5);im[q]=(150,140,160)
    def ho(x,r=1.):q=np.hypot(X-x,Y-yc)<7*r;im[q]=(186,196,210);q=np.hypot(X-x+1,Y-yc+1)<5.6*r;im[q]=(236,242,250);q=np.hypot(X-x,Y-yc)<4.4*r;im[q]=(4,3,6)
    for x in(166,190,214):ho(x+dx)
    if punch>0:
        x=238+dx;q=np.hypot(X-x,Y-yc)<4.8*min(1,punch*1.4);im[q]=(4,3,6);q=(np.abs(np.hypot(X-x,Y-yc)-6.4)<1.3)&(BB<.8);im[q]=(196,170,140)
    for x in(16,284):
        q=(np.abs(X-x)<8)&(Y>y0-10)&(Y<y1+10);im[q]=ramp(np.clip(.6-.04*(X-x)+.04*n2,0,.99),hx('0c1a18 142c28 1e423a 2c5a4e 407466 5c9080'),.8)[q];e=q&(cv2.erode(q.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK
    bx=92;o=(np.abs(X-bx)<30)&(np.abs(Y-yc)<40);i=(np.abs(X-bx)<18)&(np.abs(Y-yc)<28);s=np.roll(np.roll(o&~i,5,0),4,1)&~(o&~i);dim(im,s,.6);z=o&~i;im[z]=ramp(np.clip(.62-.010*(Y-yc)-.008*(X-bx)+.03*n2+.2*((np.abs(X-bx)>26)|(np.abs(Y-yc)>36))*((X<bx)|(Y<yc)),0,.99),hx('1a2434 3c4c60 66788e 98a8ba c8d4e0 f4f8fc'),.8)[z];e=z&(cv2.erode(z.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK
    q=(np.abs(Y-yc)<4.6)&(X>bx-26)&(X<bx+28);im[q]=INK;q=(np.abs(Y-yc)<3.2)&(X>bx-25)&(X<bx+27);im[q]=ramp(np.clip(.72-.09*(Y-yc),0,.99),hx('3c4c60 66788e 98a8ba c8d4e0 f4f8fc'),.7)[q];return im,(238+dx,yc)
def awl(im,x,y,q):
    d=lp(-130,0,ss(q,0,.4))+lp(0,-170,ss(q,.6,1.));y=y+d;P=np.array([(x-5,y-34),(x+5,y-34),(x+2,y+1),(x-2,y+1)],np.int32);cv2.fillPoly(im,[P],(196,208,222));cv2.polylines(im,[P],True,INK,2);k=(np.abs(X-x)<12-3*np.cos((Y-y+60)*.06))&(Y<y-33)&(Y>y-112);im[k]=ramp(np.clip(.6-.045*(X-x)+.05*np.sin(Y*.4),0,.99),hx('5a0c14 94182a d03a3c f47060 ffb49a'),.8)[k];e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK
# ------------------------------------------------ ultrasound of the swollen tree
UP=hx('020306 0a0e16 161c2a 262e40 3a445c 566280 7a88a6 a6b2ca d2daea f8faff')
_sp=lambda s,r:(lambda a:a/a.mean())(np.sqrt(gf(np.random.default_rng(s).standard_normal((H,W)),(.7,r))**2+gf(np.random.default_rng(s+50).standard_normal((H,W)),(.7,r))**2));SPK=[_sp(i,1.7) for i in range(5)]
def _us():
    o=ORG['far'];b=.36+.05*n20+.05*n6;D=np.full((H,W),99.)
    for P,r in o['p']['tree']:
        if r<.0012:continue
        d,_=polyd(X,Y,P);D=np.minimum(D,d-r*1733*1.55)
    d,_=polyd(X,Y,o['p']['cb'][:5]);D=np.minimum(D,d-9);d,_=polyd(X,Y,o['p']['cy']);D=np.minimum(D,d-4.5)
    g=np.hypot((X-100-.35*(Y-300))/25,(Y-306)/58)-1;D=np.minimum(D,g*25)
    b=np.where(D<0,.02,b)+.55*np.exp(-(np.abs(D-1.2)/1.6)**2)*(.5+.5*n6*.3+.3);m=np.hypot(X-188,(Y-322))-26*(1+.12*np.sin(5*np.arctan2(Y-322,X-188)));b=np.where((m<0)&(D>0),.15+.03*n6,b);b+=.10*np.exp(-(m/2.)**2);b+=.35*np.exp(-((Y-94-8*np.sin(X/50.))/2.)**2);return b
USB=_us()
def usview(t,on=1.):
    i=int(t*14);sp=.6*SPK[0]+.4*SPK[1+i%4];ax,ay=150,-30;an=np.arctan2(X-ax,Y-ay);ds=np.hypot(X-ax,Y-ay);fan=(np.abs(an)<.46)&(ds>84)&(ds<84+370*on);v=np.clip(USB,0,1.4)*(.30+.72*sp)*np.clip(1.14-.0010*(ds-84),.5,1.2)+.02*sp;im=np.zeros((H,W,3),np.uint8);im[:]=(8,8,24);g=(X%20<1)|(Y%20<1);im[g]=(16,18,44);im[fan]=ramp(np.clip(v,0,.99),UP,.7)[fan];e=(cv2.dilate(fan.astype(np.uint8),np.ones((3,3)))>0)&~fan;im[e]=(90,90,150);sw=84+((t*380)%370);k=fan&(np.abs(ds-sw)<1.5);im[k]=np.clip(im[k].astype(int)+40,0,255);return im
# ------------------------------------------------ CT
CTP=hx('020310 0a0e22 181e38 2a3250 424c6c 5e6a8a 7e8aa8 a2acc4 c8d0e0 e8ecf6 ffffff');_cn=[noise(VH,VW,.7,i) for i in range(6)]
def ctview(t,cx,cy,s,a='sick',b=None,mix_=0.,scan=1.,oy=205):
    A=np.float32([[s,0,VW/2-cx*s],[0,s,oy-cy*s]]);g=CTD[a]
    if b is not None:g=np.where(np.tile(B8+.5,(g.shape[0]//8+1,g.shape[1]//8+1))[:g.shape[0],:g.shape[1]]<mix_,CTD[b],g)
    if s<.75:g=cv2.GaussianBlur(g,(0,0),.35/s)
    q=cv2.warpAffine(g,A,(VW,VH),flags=cv2.INTER_LINEAR,borderValue=.02);n=_cn[int(t*15)%6];v=ramp(np.clip((q-.04)*1.08+.020*n,0,.99),CTP,.75).astype(np.uint8)
    if scan<1:y=int(VH*scan);v[y:]=(v[y:]*.10).astype(np.uint8);v[max(0,y-2):y+2]=(255,206,100)
    return v,lambda x,y:(int(x*s+VW/2-cx*s),int(y*s+oy-cy*s))
def scanner(t,u):
    im=SOFT.copy();k=Y>372+.0*X;im[k]=ramp(np.clip(.34+.04*n6+.02*n2-.0006*(Y-372)+.08*(((X+Y*1.4)%60)<2),0,.99),hx('0c0e2c 181c46 282e62 3c447e 565e9a'),.9)[k];d=SCN[int(round(cl(u)*11))];shadow(im,d['m'],136,300,.86,0,10);put(im,d['im'],d['m'],136,290,.86);return im
# ------------------------------------------------ order sheet
def orders(t,q1,q2,q3,lift=0.):
    im=ramp(np.clip(.40+.05*n20+.02*n2+.07*np.sin(Y*.16+1.6*n20)+.03*np.sin(Y*.9),0,.99),hx('10082a 1e1040 301a58 462a72 60408c 7e5ca8'),.9).astype(np.uint8);x,y,w,h=36,72,228,300;s=(X>x+9)&(X<x+w+9)&(Y>y+12)&(Y<y+h+12);dim(im,s,.45);k=(X>x-2)&(X<x+w+2)&(Y>y-2)&(Y<y+h+2);im[k]=INK;k=(X>x)&(X<x+w)&(Y>y)&(Y<y+h);im[k]=ramp(np.clip(.84+.03*n2,0,.99),hx('b0a48c d8ccb2 efe6d0 faf5e6 fffdf4'),.6)[k];q=(np.abs(X-150)<36)&(np.abs(Y-y)<10);im[q]=(150,160,176);e=q&(cv2.erode(q.astype(np.uint8),np.ones((3,3)))==0);im[e]=INK
    for i,(a,q,c) in enumerate((('ULTRASOUND',q1,(20,150,138)),('PANCREAS CT',q2,(60,130,230)),('ANY STENT',q3,(150,120,170)))):
        yy=126+i*84
        if i:im[yy-46:yy-44,x+14:x+w-14]=(206,196,176)
        if q<=0:continue
        r=int(17*min(1,q/.12)*(1+.25*max(0,1-q/.25)));cv2.circle(im,(x+30,yy),r+2,INK,-1);cv2.circle(im,(x+30,yy),r,c,-1);txt(im,(x+31,yy+1),str(i+1),VT(32),(255,255,250),'mm')
        if q>.1:txt(im,(x+58,yy+1),a[:int((q-.1)*60)],VT(32),(34,24,44),'lm')
    return im
def ring(v,x,y,r,q,col=(255,206,80),th=2):
    if q>0:rr=int(r+16*max(0,1-q/.18));cv2.circle(v,(x,y),rr,INK,th+2);cv2.circle(v,(x,y),rr,col,th)
