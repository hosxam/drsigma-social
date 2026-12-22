"""One needle low in her back. The pressure above decides whether it helps or kills."""
import sys;sys.path.insert(0,'/home/claude/px/vid/floorhole')
from world import *
from facepe import paint
import kit
C,DUR=cues('floorhole',dict(why=('so why',0,-.06),she=('shes 30',0,-.08),stiff=('a stiff',0,-.07),ache=('and a',0,-.05),inf=('the infection',0,-.08),arou=('around her',0,-.05),runs=('that fluid',0,-.08),few=('a few',0,-.08),name=('can name',0,-.06),safe=('in most',0,-.08),wake=('but shes',0,-.08),eye=('and one',0,-.08),skull=('her skull',0,-.08),box=('closed box',0,-.03),swell=('and the',0,-.06),hole=('theres one',0,-.08),floor=('in the floor',0,-.04),tap=('now open',0,-.08),low=('the pressure',0,-.08),drops=('drops',1,-.03),high=('the pressure',1,-.06),slide=('so the',0,-.05),into=('into the',0,-.05),brth=('right where',0,-.08),wait=('with danger',0,-.08),nw=('the needle',0,-.04),d1=('very drowsy',0,-.08),d2=('a stuck',0,-.07),d3=('a first',0,-.07),d4=('one weak',0,-.08),d5=('weak immunity',0,-.08),scan=('scan before',0,-.08),treat=('but treatment',0,-.08),blood=('take blood',0,-.08),abx=('give the',1,-.04),hour=('within the',0,-.05),no=('no danger',0,-.08),skip=('skip the',0,-.06),never=('the needle',1,-.08),was=('it was',0,-.07)),1.45)
c=C;LOOP=DUR-.50
pk=lambda n:pickle.load(open(D+n+'.pkl','rb'))
_br=lambda d,k:(d.__setitem__('im',np.clip(d['im']*k,0,255).astype(np.uint8)),d)[1]
FACE=pk('face');SIDE=pk('side');ARM=pk('arm');FLOOR=_br(pk('base'),1.22);CTI=pk('ct');BRS=asset('brain_side')
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];Yg,Xg=np.mgrid[0:H,0:W].astype(float)
HEAD=(300,214);LUM=(196,NP[1])
RD_=(224,30,50)
# ---------------------------------------------------------------- places
def _bay(seed,dim=1.):
    """curtained bay at night: apricot curtain, lamp up left"""
    f=np.sin(Xg/8.5+1.6*np.sin(Yg/150.+Xg/60.))+.45*np.sin(Xg/3.7+1.1);v=.40+.13*f-.05*np.sin(Xg/8.5+.9)+.30*np.exp(-((Xg-40)**2+(Yg-70)**2)/20000)-.18*Yg/H+.03*noise(H,W,1.3,seed);im=ramp(np.clip(v*dim,0,.99),hx('22100e 40201a 663626 8e5232 b67442 d89a5c f0c284'),.8).astype(np.uint8)
    im[18:24]=(60,66,84);im[18:20]=(150,160,178);im[24:26]=(20,14,18)
    for x in range(8,W,22):cv2.circle(im,(x,27),4,(20,14,18),-1);cv2.circle(im,(x,27),3,(170,180,196),1)
    return im
BAY=_bay(3);BAYD=(_bay(3,.72)*np.array([.72,.66,.92])).astype(np.uint8)
_face={}
def blink(t,o):p=(t*.53+.2)%1;return .05 if p>.955 else o
def face(t,i=0,o=.75,worry=.7,gaze=(0,0),flush=0.,pale=0.,bg=BAY,dy=0,smile=0.,sweat=0.):
    d=FACE[i];a=paint(d['im'],d['P'],d['face'],o,worry,gaze,1.,0.,smile,0.,flush,pale);im=bg.copy();m=d['m'];sh=np.roll(np.roll(m,12,1),8,0);im[sh]=(im[sh]*.5).astype(np.uint8)
    if dy:m=np.roll(m,dy,0);a=np.roll(a,dy,0)
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,8,22);im[m]=a[m]
    if sweat>0:
        r=np.random.default_rng(5);ys,xs=np.nonzero(d['face']&(d['P'][...,1]>.775)|(d['face']&(np.abs(d['P'][...,0]+.004)>.045)&(d['P'][...,1]>.72)))
        for j in range(16):
            k=r.integers(len(ys));p=(t*r.uniform(.25,.5)+r.uniform())%1;x,y=int(xs[k]),int(ys[k]+dy+18*max(0,p-.5));s=1+(p>.25);cv2.circle(im,(x,y),s+1,(150,90,70),-1);cv2.circle(im,(x,y),s,(210,240,252),-1);im[y-1,x-1 if s>1 else x]=(255,255,255)
    return im
def side(t,k):
    """she tries to bend the chin down; it stops"""
    a,m,pid,P=SIDE[int(round(cl(k)*5))];im=BAY.copy();sh=np.roll(np.roll(m,14,1),8,0);im[sh]=(im[sh]*.5).astype(np.uint8);e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,8,22);im[m]=a[m]
    # eye and brow in profile
    return im
def neckhot(v,q,t,p):
    x,y=p(118,212)
    for j in range(3):
        k=(t*1.6+j/3)%1;cv2.ellipse(v,(x,y),(int(10+30*k),int(16+44*k)),12,100,260,(255,230,150) if j%2 else (255,90,70),2)
def holdhead(im,dy):
    """the doctor's gloved hands behind her head: fingertips curl round both sides"""
    for sg in(-1,1):
        for y0,ln,an in((134,50,.10),(162,60,.02),(190,58,-.08),(217,44,-.20)):
            y0=y0+dy;xe=-24 if sg<0 else 324;ux,uy=-sg*math.cos(an),math.sin(-an);L_=ln+22;dx,dy_=Xg-xe,Yg-y0;u=dx*ux+dy_*uy;w=dx*-uy+dy_*ux;uc=np.clip(u,-40,L_);r=np.hypot(u-uc,w);R_=12.5-1.6*np.clip(u/L_,0,1);m=r<R_;s_=np.roll(np.roll(m,6,0),4,1);s_[:, :6]=False;im[s_&~m]=(im[s_&~m]*.62).astype(np.uint8);im[(r<R_+1.8)&~m]=(8,24,30);nx,ny=(dx-uc*ux)/R_,(dy_-uc*uy)/R_;v=.58-.24*nx-.34*ny+.02*N1-.10*(np.abs(u-L_*.52)<1.6);im[m]=ramp(np.clip(v,0,.99),hx('0c3a40 16585c 24807e 3caaa0 74d0c0 baf0e2'),.8)[m]
def necklines(v,t,p,dy):
    """tight neck: strain lines either side, under the jaw"""
    for sg in(-1,1):
        for j in range(3):
            q=(t*2.2+j/3)%1;x,y=p(150+sg*(74+13*j),306+dy);h=int(15+7*math.sin(t*16+j));c_=(255,96,70) if j%2 else (255,226,130);P=np.array([(x-sg*4,y-h),(x+sg*3,y-h//2),(x-sg*3,y),(x+sg*3,y+h//2),(x-sg*4,y+h)],np.int32);cv2.polylines(v,[P],False,(50,14,20),5);cv2.polylines(v,[P],False,c_,2)
def eyes(t,o,gR,gL,pale=.2):return face(t,2,o,.55,((gR,-.02),(gL,-.02)),0,pale,BAYD)
def finger(im,x,y):
    """gloved finger to follow"""
    q=lambda *a:np.array([(x+u,y+w) for u,w in a],np.int32)
    b=q((-13,14),(-11,3),(-5,-4),(5,-4),(11,3),(13,14),(15,90),(24,230),(-26,230),(-17,90));m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[b],1);m=m>0;s=np.roll(np.roll(m,8,1),6,0);im[s]=(im[s]*.6).astype(np.uint8);e=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[e]=(8,24,30);u=(Xg-x)/15.;v=.62-.30*u-.10*u*u+.08*np.sin((Yg-y)/5.)*(np.abs(Yg-y-44)<9)+.02*N1;im[m]=ramp(np.clip(v,0,.99),hx('0c3a40 16585c 24807e 3caaa0 74d0c0 baf0e2'),.8)[m]
# ---------------------------------------------------------------- germs, white cells
GB=ramp(np.clip(.34+.10*noise(H,W,20,5)+.05*noise(H,W,4,6)+.18*np.exp(-((Xg-150)**2+(Yg-200)**2)/22000),0,.99),hx('06142e 0a2450 10397a 1c58a4 3a80c8'),.9).astype(np.uint8)
_g=np.random.default_rng(4);GM=[(_g.uniform(14,286),_g.uniform(30,490),_g.uniform(0,6.3),_g.uniform(.6,1.4)) for _ in range(46)]
def wcell(sz=74):
    y,x=np.mgrid[0:sz,0:sz]-(sz-1)/2.;r=np.hypot(x,y);a=np.arctan2(y,x);R=30+2.2*np.sin(a*7)+1.4*np.sin(a*12+1);m=r<R;im=np.zeros((sz,sz,4),np.uint8);im[r<R+2]=(24,16,44,255);v=.60-.010*x-.014*y-.25*(r/R)**4+.06*noise(sz,sz,1.6,3);im[m,:3]=ramp(np.clip(v,0,.99),hx('4a4476 7670a4 a8a2cc d2cee8 eeecfa ffffff'),.7)[m]
    n=np.zeros((sz,sz),bool)
    for u,w,q in((-9,-7,9),(4,-11,8),(10,1,8),(1,10,9)):n|=np.hypot(x-u,y-w)<q
    e=cv2.dilate(n.astype(np.uint8),np.ones((3,3)))>0;im[e&m,:3]=(40,20,72);im[n&m,:3]=ramp(np.clip(.55-.016*x-.02*y,0,.99),hx('3a2070 5a3698 7c54ba a380d8 cdb4f0'),.7)[n&m];return im
WC=wcell()
def germs(t,n,cells=(),base=GB):
    im=base.copy()
    for i,(x,y,a,s) in enumerate(GM[:n]):dip(im,x+9*math.sin(t*s+i),y+7*math.cos(t*s*.8+i*2),a+.5*math.sin(t*.7+i),i%3==0)
    for x,y,al in cells:
        if al>0:put(im,WC[...,:3],(WC[...,3]>0),x,y,1.,0,al)
    return im
def onfluid(v,p,t,pts,fr=0.,sc=1):
    for i,(x,y) in enumerate(pts):
        a,b=p(x+2*math.sin(t*2+i),y+2*math.cos(t*1.7+i*2))
        if 0<a<VW and 16<b<VH-10:
            q=DIPs[int((i*5+t*3)%24)] if not sc else DIP[int((i*5+t*3)%24)];M.spr(v,q,a,b)
_im,_ys,_xs,_ed,_q=cst('L',0,0);_k=np.flatnonzero((_ys<190)&(_ed<.35));PTS=np.stack([_xs,_ys],1)[np.random.default_rng(3).choice(_k,60)]
# ---------------------------------------------------------------- the pieces
def split(t,inn,h,tap=0.,run=0.,dx=(0,0),s=.25,shift_=0):
    """top: the brain. bottom: the needle"""
    im=longw(t,s,h,0,9+20*run);needle(im,t,inn,tap,run);a,pa=cam(im,300+dx[0],262+dx[1],1.02);b,pb=cam(im,176,NP[1]+22,1.18);v=a.copy();y=256;b0=int(240-100);v[y:]=b[b0:b0+VH-y];v[y-3:y+3]=(10,14,22);v[y-1:y+1]=(134,220,255);return v,pa,(lambda x,yy:(pb(x,yy)[0],pb(x,yy)[1]-b0+y))
def danger(v,t,n,q):
    """five boxes that fill"""
    x,y,w,h=12,24,246,30;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,170,190);v[y:y+h,x:x+w]=(10,18,28);txt(v,(x+8,y+3),'DANGER',VT(32),(255,196,90))
    for i in range(5):
        a=x+100+i*29;on=i<n;v[y+5:y+25,a:a+22]=(56,66,82);v[y+7:y+23,a+2:a+20]=(224,44,58) if on and not(i==n-1 and q<.35 and int(q*16)%2) else (18,28,40)
        if on:v[y+7:y+10,a+2:a+20]=(255,130,120)
def eeg(v,t,t0,y=316,h=44):
    x0,w=14,242;v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-1:y+h+1,x0-1:x0+w+1]=(150,164,172);v[y:y+h,x0:x0+w]=(6,18,22);v[y:y+h:11,x0:x0+w]=(10,38,42);v[y:y+h,x0:x0+w:11]=(10,38,42);xs=np.arange(x0+3,x0+w-3);T=t-(x0+w-3-xs)*.0045;big=np.clip((T-t0)*8,0,1);yy=y+h/2-(big*(14*np.sin(T*44)+7*np.sin(T*97))*np.sign(np.sin(T*44)+.3)*.9+(1-big)*(3*np.sin(T*31)+2*np.sin(T*53)));cv2.polylines(v,[np.stack([xs,np.clip(yy,y+2,y+h-3)],1).astype(np.int32)],False,(255,214,90),1)
def breathbox(v,t,k,x=12,y=92,w=118,h=46):
    """breathing trace, dying down with k"""
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(6,18,22);v[y:y+h:9,x:x+w]=(10,38,42);txt(v,(x+5,y+3),'BREATHING',SK,(150,200,200));xs=np.arange(x+3,x+w-3);T=t-(x+w-3-xs)*.024;A=np.clip(1-k*1.35+(x+w-3-xs)/w*.7,0,1)*13;yy=y+30-A*np.sin(T*5.2);cv2.polylines(v,[np.stack([xs,yy],1).astype(np.int32)],False,(255,90,90) if k>.5 else (70,240,170),1)
def arrows(v,pts,t,col=(255,206,90)):
    for i,(x,y,a) in enumerate(pts):
        o=5*math.sin(t*9+i*.7);ca,sa=math.cos(a),math.sin(a);R=lambda u,w:(int(x+(u+o)*ca-w*sa),int(y+(u+o)*sa+w*ca));P=np.array([R(-13,-5),R(1,-5),R(1,-11),R(14,0),R(1,11),R(1,5),R(-13,5)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(40,20,10),2)
def armv(t,k,z=1.):
    a,m,pid,P=ARM[int(round(cl(k)*8))];im=np.zeros((H,W+44,3),np.uint8);im[:,:W]=BAY;im[:,W:]=BAY[:,:44];a=a.copy();x,y=P[...,0],P[...,1]
    # small painted face
    fc=m&(pid==0)&(y>.68)&(P[...,2]>-.05);ox=22
    for ex in(-.040,.030):a[fc&(np.abs(x-ex)<.0135)&(np.abs(y-.764)<.0052)]=(250,240,232);a[fc&(np.abs(x-ex)<.0055)&(np.abs(y-.764)<.0062)]=(34,16,14);a[fc&(np.abs(x-ex)<.017)&(np.abs(y-.7725)<.0028)]=(40,20,22);a[fc&(np.abs(x-ex)<.017)&(np.abs(y-.786)<.003)]=(64,36,32)
    a[fc&(np.abs(x+.006)<.020)&(np.abs(y-.699)<.0035)]=(120,40,44)
    yo=70;s=np.zeros((H,W+44),bool);s[yo:yo+420]=m[:H-yo];sh=np.roll(np.roll(s,10,1),8,0);im[sh]=(im[sh]*.55).astype(np.uint8);e=cv2.dilate(s.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,8,22);im[yo:yo+420][m]=a[m];return im
def storm(t,q):
    """a seizure: a storm of sparks runs over the brain"""
    im=ramp(np.clip(.30+.10*noise(H,W,22,3)+.30*np.exp(-((Xg-150)**2+(Yg-220)**2)/16000),0,.99),hx('0c0a1e 181434 2a2252 443876 6656a0'),.9).astype(np.uint8);m=put(im,BRS['im'],BRS['m'],150,232,1.0);d=np.hypot(Xg-176,(Yg-200));w=(np.sin(d/9.-t*26)>.45)&m&(d<40+330*q)&(RIM<.75);im[w]=np.clip(im[w]*.4+np.array([255,226,90])*.65,0,255).astype(np.uint8);r=np.random.default_rng(int(t*30));ys,xs=np.nonzero(m)
    for i in range(5):
        k=r.integers(len(ys));P=np.array([(xs[k],ys[k])]+[(xs[k]+r.integers(-34,34),ys[k]+r.integers(-30,30)) for _ in range(3)],np.int32);cv2.polylines(im,[P],False,(110,200,255),3);cv2.polylines(im,[P],False,(255,255,236),1)
    return im
def ctring(t,q):
    im=np.full((H,W,3),(6,9,16),np.uint8);cy=242;s=.80;a=cv2.resize(CTI,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];S_=np.zeros_like(im);y0=int(cy-262*s);S_[max(0,y0):y0+h,(W-w)//2:(W-w)//2+w]=a[max(0,-y0):];R=np.hypot(Xg-150,Yg-cy);th=(np.arctan2(Yg-cy,Xg-150)+math.pi)/(2*math.pi);k=(((th-.25)%1)<q)&(R<113);im[k]=S_[k];k=(R>=113)&(R<148);v=.45+.25*np.cos((th-.62)*2*np.pi)+.05*N2;im[k]=ramp(np.clip(v,0,.99),hx('3a4658 5c6c82 8a9cb2 b6c6d6 dfe8f0 fafcfc'),.8)[k];im[np.abs(R-113)<1.2]=(10,12,22);im[np.abs(R-148)<1.4]=(110,130,150)
    for i in range(24):b=i/24*2*math.pi+t*7;cv2.circle(im,(int(150+130*math.cos(b)),int(cy+130*math.sin(b))),3,(90,240,255) if i%8<3 else (60,74,98),-1)
    if q<1:b=(q+.25)*2*math.pi-math.pi;cv2.line(im,(150,cy),(int(150+112*math.cos(b)),int(cy+112*math.sin(b))),(120,230,255),2)
    return im
def floorv(t,g):
    im=ramp(np.clip(.28+.10*noise(H,W,22,7)+.0*Xg,0,.99),hx('050c12 08141c 0c1e28 122a36 1a3846'),.9).astype(np.uint8);d=FLOOR;put(im,d['im'],d['m'],150,232,1.);hx_,hy=d['hc'];hy=hy-28;hx_=int(hx_)
    k=((Xg-150)/25.)**2+((Yg-hy)/38.)**2
    if g>0:
        p=.5+.5*math.sin(t*10);z=(k>1.0)&(k<1.9)&(RIM<g*(.35+.5*p)*(1.9-k));im[z]=(255,226,110)
    return im,(150,int(hy))
def namegerm(t,q):
    """drops land in the tube, the lens finds the germ"""
    im=TBB.copy();cx=98;x0,x1,y0,y1=60,136,150,440;R=38.;u=(Xg-cx)/R;bot=y1-R*(1-np.sqrt(np.clip(1-u*u,0,1)))*.9;ins=(np.abs(u)<1)&(Yg>y0)&(Yg<bot);sh=np.roll(np.roll(ins,12,1),10,0);im[sh]=(im[sh]*.5).astype(np.uint8);im[ins]=ramp(np.clip(.34+.14*np.sqrt(np.clip(1-u*u,0,1))+.12*(u<0),0,.99),hx('16284a 24406a 3a5e8c 5a84ae 8cb4d0'),.8)[ins]
    lev=lp(396,318,cl(q))+1.5*np.sin(Xg*.12+t*9);b=ins&(Yg>lev)&(np.abs(u)<.9);im[b]=ramp(np.clip(.42+.3*np.sqrt(np.clip(1-u*u,0,1))-.2*u+.05*N2,0,.99),SICK,.8)[b]
    for i in range(3):
        p=(t*1.5+i/3)%1;y=int(60+270*p*p)
        if y<322:cv2.ellipse(im,(cx,y),(5,8),0,0,360,(30,40,10),-1);cv2.ellipse(im,(cx,y),(4,7),0,0,360,(214,220,110),-1);cv2.circle(im,(cx-1,y+1),1,(255,255,240),-1)
    k=ins&(np.abs(u+.62)<.07)&(Yg<y1-30)&(Yg>y0+8);im[k]=(236,248,255);e=(cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0)&~ins;im[e]=(14,10,24);cv2.rectangle(im,(x0-6,y0-6),(x1+6,y0+4),(14,10,24),-1);cv2.rectangle(im,(x0-4,y0-4),(x1+4,y0+2),(170,200,220),-1)
    r=int(74*ss(q,.05,.35));
    if r>8:
        X0,Y0=198,196;l=np.hypot(Xg-X0,Yg-Y0);g=germs(t,22);im[l<r+8]=(16,12,26);im[l<r+6]=(214,178,92);im[l<r+2]=(16,12,26);cv2.line(im,(X0-50,Y0+62),(124,336),(16,12,26),3) if 0 else None;im[l<r]=g[l<r]
        if q>.3:
            for i,(a,s) in enumerate(((.4,1.),)):A,Mk=BIGD;put(im,A,Mk,X0,Y0,1+.05*math.sin(t*5),20+10*math.sin(t*2))
    return im
_bd=cv2.resize(DIP[3],(108,108),interpolation=0);BIGD=(_bd[...,:3],_bd[...,3]>0)
def view2(im,x,y,z):v,p=cam(im,x,y,z);return v,p
FMz=SE.FM
# ---------------------------------------------------------------- the film
def frame(t):
    t=float(t);back=t>=LOOP
    if t<c['why'] or back:                                   # needle touches, brain drops
        T=t if not back else 0.
        i=lp(-.16,1,ss(T,.0,.34)) if not back else lp(-.5,-.16,ss(t,LOOP,DUR));h=.62*ss(T,.36,.52)+.05*math.sin((T-.5)*22)*math.exp(-(T-.5)*6)*(T>.5);h+=.18*ss(T,.6,c['why']);dx=shake(T-.38,9) if not back else (0,0)
        v,pa,pb=split(t,i,h if not back else 0,ss(T,.26,.40),ss(T,.36,.9),dx,.25+.6*ss(T,.36,.6))
        if not back:
            LB(v,t,.04,1.12,'ONE NEEDLE','IN HER BACK',None,GRN);LB(v,t,1.16,c['why']-.04,'COULD GIVE','THE ANSWER',None,GRN)
            if T>.38:
                arrows(v,[pa(240,150)+(1.3,),pa(330,130)+(math.pi/2,)],t)
                if int(T*7)%2==0:edge(v,RD_)
    elif t<c['she']:                                         # why could it kill her
        a=c['why'];im=longw(t,.9,.85+.05*math.sin(t*12));needle(im,t,1,1,1);v,p=cam(im,*keys(t,[(a,(270,NP[1]-90,1.05)),(a+.45,(300,560,.44)),(c['she'],(296,250,1.30))]));LB(v,t,a+.02,c['she']-.05,'SO WHY COULD IT','KILL HER?')
        if int(t*6)%2==0:edge(v,RD_)
    elif t<c['stiff']:                                       # she is thirty, fever
        a=c['she'];v,p=view(face(t,int(t*2.6)%2,blink(t,.62),.8,(0,.02),.95*ss(t,a,a+.5),0,sweat=1),*keys(t,[(a,(150,252,1.14)),(c['stiff'],(150,232,1.34))]));LB(v,t,a+.04,a+.70,"SHE'S 30",'',None,GOLD);LB(v,t,a+.74,c['stiff']-.04,'FEVER','',None,RED)
    elif t<c['ache']:                                        # stiff neck
        a=c['stiff'];q=t-a;k=ss(q,.05,.30)*(1+.22*math.sin(q*38)*math.exp(-max(0,q-.30)*5))-.40*ss(q,.55,.8);dy=int(round(11*k));strain=ss(q,.18,.34);im=face(t,1,.62-.42*strain,1.,(0,.05),.8,0,dy=dy,sweat=1);holdhead(im,dy);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['ache'],(150,272,1.26))]))
        if q>.24:necklines(v,t,p,dy)
        LB(v,t,a+.02,c['ache']-.04,'STIFF NECK',"IT WON'T BEND")
    elif t<c['inf']:                                         # headache
        a=c['ache'];u=max(0,math.sin((t-a)*8.4))**2;v,p=view(face(t,1,.30-.12*u,1.,(0,0),.8,0,dy=int(2*u),sweat=1),*keys(t,[(a,(150,214,1.22)),(c['inf'],(150,196,1.42))]));x,y=p(150,96)
        for j in range(3):
            q=((t-a)*1.34+j/3)%1;r=int(24+110*q);cv2.ellipse(v,(x,y),(r,int(r*.62)),0,185,355,(255,96,70) if j%2 else (255,214,120),3 if q<.5 else 2)
        LB(v,t,a+.02,c['inf']-.04,'A HEADACHE THAT',"WON'T LET GO")
    elif t<c['runs']:                                        # the fluid round the brain is infected
        a=c['inf'];sk=ss(t,a+.05,a+.9);v,p=cam(longw(t,.1,0,sk,9,0),*keys(t,[(a,(300,206,1.10)),(a+.5,(300,190,1.24)),(c['runs']-.25,(286,92,2.5)),(c['runs'],(292,110,2.0))]));onfluid(v,p,t,PTS[:int(60*sk)],sc=t>a+.7);LB(v,t,a+.05,c['arou']-.02,'THE INFECTION IS','IN THE FLUID');LB(v,t,c['arou']+.02,c['runs']-.05,'AROUND','HER BRAIN',None,BLU)
    elif t<c['few']:                                         # down the spine
        a=c['runs'];k=ss(t,a+.05,c['few']-.12);y=lp(230,960,k);im=longw(t,.1,0,.7,60,lp(0,.7,k));zz=float(SE.canz(np.clip(LG['yt']-y/LG['S'],.08,.76)));x=wpx(LG,zz,0)[0];v,p=cam(im,lp(300,x-6,ss(t,a,a+.4)),y,keys(t,[(a,(2.0,)),(a+.3,(1.35,)),(c['few'],(1.18,))])[0])
        for j in range(9):
            yy=y-150+((j*41+t*330)%330);zq=wpx(LG,float(SE.canz(np.clip(LG['yt']-yy/LG['S'],.09,.75)))+.0055*math.sin(j*2.4),0)[0];M.spr(v,DIP[int(j*5+t*9)%24],*p(zq,yy))
        LB(v,t,a+.05,c['few']-.05,'THAT FLUID RUNS','DOWN HER SPINE',None,BLU)
    elif t<c['name']:                                        # a few drops
        a=c['few'];i=lp(-.3,1,ss(t,a+.05,a+.52));im=longw(t,.1,0,.6,9);tp,m=needle(im,t,i,ss(t,a+.55,a+.7),ss(t,a+.62,a+1.1));v,p=cam(im,*keys(t,[(a,(206,NP[1]-6,1.18)),(a+.5,(200,NP[1]+4,1.24)),(c['name'],(150,NP[1]+44,1.42))]));LB(v,t,a+.04,a+.74,'A FEW DROPS','',None,BLU,300) if 0 else LB(v,t,a+.04,c['name']-.04,'A FEW DROPS','FROM LOW DOWN',None,BLU)
    elif t<c['safe']:                                        # name the germ
        a=c['name'];v,p=view(namegerm(t,cl((t-a)/.9+.12)),*keys(t,[(a,(150,250,1.14)),(c['safe'],(166,236,1.26))]));LB(v,t,a+.02,c['safe']-.04,'CAN NAME','THE GERM',None,GRN)
    elif t<c['wake']:                                        # most people: safe
        a=c['safe'];im=longw(t,0,0,.5,14);needle(im,t,1,1,1);v,p=cam(im,*keys(t,[(a,(284,760,.50)),(a+.4,(300,600,.402)),(c['wake'],(300,600,.41))]));k=.34-.03*ss(t,a+.2,a+.9);bars(v,t,k,k,ss(t,a,a+.16));LB(v,t,a+.04,c['wake']-.04,'IN MOST PATIENTS',"THAT'S SAFE",None,GRN)
        if t>a+.9:tick(v,196,300,1.7)
    elif t<c['eye']:                                         # hard to wake
        a=c['wake'];q=t-a;o=.30*max(0,math.sin(q*3.0+.4))**1.5;v,p=view(face(t,1,.13+o,.25,(0,-.12),.5,.35,BAYD,dy=int(4*ss(t,a+.3,a+.9))),*keys(t,[(a,(150,246,1.16)),(c['eye'],(150,220,1.4))]));LB(v,t,a+.03,c['eye']-.04,'BUT SHE IS','HARD TO WAKE',None,GOLD)
        for j,(x,y) in enumerate(((44,150),(226,150))):
            if (t*3.2)%1<.5:cv2.ellipse(v,(x,y),(10,22),0,100 if j==0 else -80,260 if j==0 else 80,(255,240,190),2)
    elif t<c['skull']:                                       # one eye won't follow
        a=c['eye'];k=ss(t,a+.18,a+.55)-.0;im=eyes(t,.80,-.02*k,-.46*k);finger(im,int(lp(150,46,k)),300);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['skull'],(136,250,1.20))]))
        if t>a+.5:
            x,y=p(76,238);r=int(30+3*math.sin(t*10));cv2.circle(v,(x,y),r,(30,8,14),4);cv2.circle(v,(x,y),r,(255,90,84),2)
        LB(v,t,a+.02,c['skull']-.04,'ONE EYE',"WON'T FOLLOW")
    elif t<c['hole']:                                        # closed box, swelling
        a=c['skull'];b=c['swell'];sw=ss(t,b,c['hole']-.35);im=longw(t,lp(.0,1,sw),0,.6);g=ss(t,c['box']-.35,c['box']+.15)*(1-.5*ss(t,b,b+.3))
        if g>0:
            ds=LG['ds'][:HR];e=(ds>.0075)&(ds<.0102)&(LG['Y'][:HR]>.775);ang=(np.arctan2(LG['Y'][:HR]-.84,LG['Z'][:HR])+math.pi)/(2*math.pi);e&=(((ang+.05)%1)<g*1.02);im[:HR][e]=(255,226,110) if int(t*8)%4 else (255,255,220)
        v,p=cam(im,*[x+y for x,y in zip(keys(t,[(a,(300,214,1.10)),(b,(300,206,1.16)),(c['hole'],(300,214,1.28))]),(0 if t<b else 1.2*math.sin(t*40)*sw,0,0))]);k=lp(.36,.92,sw);bars(v,t,k,k,ss(t,b-.05,b+.1))
        if t>b+.1:
            r=sw*8;arrows(v,[(p(300+int(80*math.cos(q)),150+int(56*math.sin(q)))+(q,)) for q in(-2.6,-1.57,-.55,.1,2.9)],t)
        LB(v,t,a+.04,b-.04,'HER SKULL IS','A CLOSED BOX',None,GOLD);LB(v,t,b,c['hole']-.05,'THE BRAIN','IS SWELLING')
    elif t<c['tap']:                                         # one big hole in the floor
        a=c['hole'];im,(hx_,hy)=floorv(t,ss(t,a+.3,a+.7));v,p=view(im,*keys(t,[(a,(150,226,1.12)),(a+.5,(150,236,1.18)),(c['tap']-.12,(150,hy+10,1.75)),(c['tap'],(150,hy,3.4))]));LB(v,t,a+.04,c['floor']-.02,'ONE BIG HOLE','',None,GOLD);LB(v,t,c['floor'],c['tap']-.05,'IN THE FLOOR','OF HER SKULL',None,GOLD)
    elif t<c['low']:                                         # open a tap at the bottom
        a=c['tap'];im=longw(t,1,0,.6,9+50*ss(t,a+.5,a+.9));tp,m=needle(im,t,1,ss(t,a+.32,a+.58),ss(t,a+.52,a+1.0));v,p=cam(im,*keys(t,[(a,(150,NP[1],1.25)),(a+.4,(126,NP[1]+22,1.62)),(c['low'],(128,NP[1]+34,1.5))]));LB(v,t,a+.04,c['low']-.04,'NOW OPEN A TAP','AT THE BOTTOM',None,BLU)
    elif t<c['slide']:                                       # below drops, above does not
        a=c['low'];k=ss(t,a+.25,c['high']-.1);im=longw(t,1,.10*ss(t,c['high'],c['slide']),.6,40);needle(im,t,1,1,1);hi=c['high'];v,p=cam(im,*keys(t,[(a,(236,900,.70)),(a+.5,(290,640,.42)),(hi-.1,(300,600,.402)),(hi+.35,(300,420,.60)),(c['slide'],(300,236,1.06))]));bars(v,t,.92,lp(.92,.16,k),1)
        LB(v,t,a+.04,hi-.04,'PRESSURE BELOW','DROPS',None,BLU);LB(v,t,hi,c['slide']-.04,'PRESSURE ABOVE',"DOESN'T")
        if t>hi and int(t*8)%2:cv2.rectangle(v,(9,21),(260,53),(255,90,84),2)
    elif t<c['wait']:                                        # it slides into the hole
        a=c['slide'];b=c['brth'];h=.10+.55*ss(t,a+.18,a+1.0)+.35*ss(t,c['into']-.05,c['into']+.55);dx,dy=shake(t-c['into']-.1,6);im=holew(t,1,h+.02*math.sin(t*14),.5,30);v,p=cam(im,*[x+y for x,y in zip(keys(t,[(a,(160,250,1.02)),(a+.9,(160,330,1.08)),(c['into']+.4,(150,404,1.45)),(b,(150,400,1.5)),(b+.4,(172,372,1.62)),(c['wait'],(172,372,1.74))]),(dx,dy,0))])
        if t<b:bars(v,t,.92,.16)
        if t<c['into']+.2:arrows(v,[p(100,250)+(1.35,),p(150,215)+(math.pi/2,),p(70,330)+(.9,)] if t<c['into'] else [p(96,360)+(.95,),p(128,352)+(1.3,)],t)
        if a+.3<t<b+.2:
            x0,y0=p(*wpx(HO,FMz[0],SE.YF-.001));x1,y1=p(*wpx(HO,FMz[1],SE.YF-.001));o=int(t*26)%12
            for x in range(x0-12+o,x1,12):
                l0,l1=max(x,x0),min(x+7,x1)
                if l1>l0:v[y0-2:y0+3,l0-1:l1+1]=(30,16,8);v[y0-1:y0+2,l0:l1]=(255,226,110)
        if t>=b:
            S_=HO['S'];x,y=wpx(HO,-.0058,.7665);r=int(44+4*math.sin(t*10));xx,yy=p(x,y+6);cv2.ellipse(v,(xx,yy),(int(r*.72),r+6),0,0,360,(20,6,12),4);cv2.ellipse(v,(xx,yy),(int(r*.72),r+6),0,0,360,(255,214,90),2);breathbox(v,t,cl((t-b)/1.1),12,30,150,46)
        LB(v,t,a+.04,c['into']-.04,'THE BRAIN','SLIDES DOWN');LB(v,t,c['into'],b-.04,'INTO THE HOLE','');LB(v,t,b,c['wait']-.04,'HER BREATHING','IS CONTROLLED HERE' if 0 else 'IS RUN FROM HERE',None,GOLD)
        if t>c['into'] and int(t*6)%2==0:edge(v,RD_)
    elif t<c['d1']:                                          # the needle waits
        a=c['wait'];n=c['nw'];im=longw(t,.9,0,.6);needle(im,t,lp(.15,-.42,ss(t,n-.1,n+.35)),0,0);v,p=cam(im,*keys(t,[(a,(190,NP[1]-4,1.30)),(c['d1'],(176,NP[1]-4,1.18))]));z=card(v,t-a-.02,'NEEDLE','FIRST',84);cross(v,t-n+.02,*z);LB(v,t,a+.06,n-.03,'DANGER SIGNS?','',None,GOLD);LB(v,t,n,c['d1']-.04,'THE NEEDLE','WAITS')
    elif t<c['d2']:
        a=c['d1'];v,p=view(face(t,0,.12+.10*max(0,math.sin((t-a)*6)),.2,(0,-.15),.3,.4,BAYD,dy=int(6*ss(t,a,a+.6))),*keys(t,[(a,(150,240,1.2)),(c['d2'],(150,232,1.3))]));danger(v,t,1,t-a);LB(v,t,a+.02,c['d2']-.04,'VERY DROWSY','')
    elif t<c['d3']:
        a=c['d2'];k=ss(t,a+.05,a+.32);im=eyes(t,.8,-.02*k,-.46*k);finger(im,int(lp(120,46,k)),306);v,p=view(im,*keys(t,[(a,(140,236,1.3)),(c['d3'],(134,232,1.42))]));danger(v,t,2,t-a);LB(v,t,a+.02,c['d3']-.04,'A STUCK EYE','',p(76,240))
    elif t<c['d4']:
        a=c['d3'];q=ss(t,a+.05,a+.6);dx,dy=shake(t-a-.05,5);v,p=view(storm(t,q),*[x+y for x,y in zip(keys(t,[(a,(150,250,1.14)),(c['d4'],(150,244,1.24))]),(dx,dy,0))]);eeg(v,t,a+.1);danger(v,t,3,t-a);LB(v,t,a+.02,c['d4']-.04,'A FIRST SEIZURE','')
    elif t<c['d5']:
        a=c['d4'];k=ss(t,a+.16,a+.62);im=armv(t,k);v,p=cam(im,*keys(t,[(a,(162,262,1.02)),(c['d5'],(158,262,1.10))]));danger(v,t,4,t-a);LB(v,t,a+.02,c['d5']-.04,'ONE WEAK SIDE','')
        if k>.05:arrows(v,[p(74,262)+(math.pi/2,)],t,(255,90,84))
    elif t<c['scan']:
        a=c['d5'];q=ss(t,a+.1,c['scan']-.1);v,p=view(germs(t,int(12+34*q),[(84,150,1-1.3*q),(206,210,1.25-1.2*q),(112,318,1.1-1.2*q)]),*keys(t,[(a,(150,240,1.12)),(c['scan'],(150,236,1.26))]));danger(v,t,5,t-a);LB(v,t,a+.02,c['scan']-.04,'WEAK IMMUNITY','')
    elif t<c['treat']:                                       # scan before you tap
        a=c['scan'];v,p=view(ctring(t,ss(t,a+.03,a+.55)),*keys(t,[(a,(150,246,1.12)),(c['treat'],(150,240,1.24))]));LB(v,t,a+.03,c['treat']-.04,'SCAN BEFORE','YOU TAP',None,CY)
    elif t<c['blood']:                                       # the order flips
        a=c['treat'];v=view(BAYD,150,250,1.12+.05*(t-a))[0].copy();v=(v*.62).astype(np.uint8);q=ss(t,a+.30,a+.72);O=[(0,1,0),(1,2,1),(2,3,2),(3,0,3)]
        for k,s0,s1 in O:
            if k!=3:rowt(v,t,0,k,s1+1 if q>.6 else None,True,yy=lp(82+s0*68,82+s1*68,q)-120*(1-ss(t,a-.02,a+.12))*0,hot=k<2 and q>.95 and int(t*6)%2==0)
        rowt(v,t,0,3,4 if q>.6 else None,q>.9,x=int(26+44*math.sin(math.pi*q)),yy=lp(82,82+204,q),hot=q<.1);clock(v,232,52,20,0+3*(t-a),t-a+.2);LB(v,t,a+.04,c['blood']-.04,'BUT TREATMENT',"DOESN'T WAIT")
    elif t<c['abx']:
        a=c['blood'];v,p=view(tube(t,cl((t-a)/.8+.15)),*keys(t,[(a,(150,250,1.14)),(c['abx'],(150,262,1.28))]));strip(v,t,0,q=(t-a)*2);clock(v,240,46,18,6,1);LB(v,t,a+.02,c['abx']-.04,'TAKE BLOOD','')
    elif t<c['no']:                                          # antibiotic inside the hour
        a=c['abx'];m=lp(8,52,ss(t,a+.1,c['no']-.2));b=c['hour'];v,p=view(drip(t),*keys(t,[(a,(150,214,1.14)),(b,(150,220,1.2)),(c['no'],(150,226,1.16))]));strip(v,t,1);R=int(lp(18,40,ss(t,b-.05,b+.15)));clock(v,int(lp(240,210,ss(t,b-.05,b+.15))),int(lp(52,122,ss(t,b-.05,b+.15))),R,m,1,(0,m,(94,206,150)));LB(v,t,a+.02,b-.03,'GIVE THE','ANTIBIOTIC',None,GRN);LB(v,t,b,c['no']-.04,'WITHIN THE HOUR','',None,GRN)
    elif t<c['never']:                                       # no danger signs: no scan
        a=c['no'];b=c['skip'];v=(view(BAY,150,250,1.12+.05*(t-a))[0]*.62).astype(np.uint8);danger(v,t,0,1);q=ss(t,b+.18,b+.45)
        rowt(v,t,0,3,None,True,yy=lp(226,150,q),hot=q>.9)
        if q>.95:tick(v,214,176,1.2)
        if q<1:
            X0=26+int(290*q);w=min(218,VW-X0)
            if w>90:
                z=np.zeros_like(v);rowt(z,t,0,2,None,True,x=26,yy=150);s_=z[146:214,20:250];n=min(230,VW-(X0-6));k_=s_[:,:n].any(-1);v[146:214,X0-6:X0-6+n][k_]=s_[:,:n][k_]
                if t>b:cross(v,t-b,X0,154,min(210,VW-X0-14),46)
        LB(v,t,a+.04,b-.04,'NO DANGER SIGNS?','',None,GRN);LB(v,t,b,c['never']-.04,'SKIP THE SCAN','',None,GRN)
    elif t<c['was']:                                         # never the needle
        a=c['never'];im=longw(t,.9,0,.4);needle(im,t,-.34+.05*math.sin(t*5),0,0);v,p=cam(im,*keys(t,[(a,(150,NP[1]-10,1.35)),(c['was']-.15,(170,NP[1]-10,1.2)),(c['was'],(200,NP[1]-90,1.1))]));LB(v,t,a+.04,c['was']-.04,'THE NEEDLE WAS',"N'T THE PROBLEM" if 0 else 'NEVER THE PROBLEM',None,GRN)
    else:                                                    # the pressure above it
        a=c['was'];s=1-ss(t,LOOP-.45,LOOP-.05);im=longw(t,s,0,.4*s);needle(im,t,-.34,0,0);v,p=cam(im,*keys(t,[(a,(220,820,1.0)),(a+.45,(300,240,1.02)),(LOOP,(300,208,1.12))]));k=lp(.34,.92+.05*math.sin(t*12),s);bars(v,t,k,k,ss(t,a,a+.15));(cv2.rectangle(v,(9,21),(260,53),(255,90,84),2) if s>.4 and t>a+.2 and int(t*7)%2 else None)
        if s>.4 and t>a+.4:arrows(v,[p(262,150)+(math.pi/2,),p(330,146)+(math.pi/2,),p(210,176)+(1.2,)],t)
        LB(v,t,a+.04,LOOP-.12,'IT WAS THE','PRESSURE ABOVE IT')
    return cuts(v,t,C,['why','she','stiff','ache','inf','few','name','safe','wake','eye','skull','hole','tap','low','slide','wait','d1','d2','d3','d4','d5','scan','treat','blood','abx','no','never',LOOP])
if __name__=='__main__':main('floorhole',frame,DUR,sys.argv)
