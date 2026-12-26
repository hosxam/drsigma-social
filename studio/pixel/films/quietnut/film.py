import sys;sys.path[:0]=['/home/claude/px/vid/quietnut','/home/claude/px']
from scen import *
C,DUR=cues('quietnut',dict(cough=('he coughed',0,0),red=('he went',0,0),stop=('and then he',0,-.02),play=('hes playing',0,-.10),but=('but nobody',0,-.05),two=('hes two',0,-.10),down=('go down',0,-.08),nut=('the nut slides',0,-.08),branch=('the branch',0,0),there=('and there',0,-.04),fits=('it fits',0,0),
 fights=('at first',0,-.06),thats=('thats the',0,-.04),used=('then it gets',0,-.04),quiet=('the alarm',0,-.04),hasnt=('the nut hasnt',0,-.05),inn=('when he breathes in',0,-.06),little=('a little air',0,-.05),out=('when he breathes out',0,-.05),closes=('it closes',0,0),so=('so that lung',0,-.08),str=('and struggles',0,-.04),
 listen=('listen',0,-.08),whis=('one side may whistle',0,-.05),less=('one side may be',0,-.05),xr=('his x',0,-.08),relax=('everyone',0,-.05),kids=('but in children',0,-.08),four=('four in',0,-.05),bel=('so believe',0,-.08),some=('somebody saw',0,-.05),team=('thats enough',0,0),scope=('looking inside',0,-.05),ifh=('and if',0,-.06),call=('call an',0,-.05),end=('quiet isnt',0,-.10)),tail=1.05)
c=C;RED,AM,GR,BLU=(226,34,52),(255,190,60),(60,214,150),(80,190,240)
key=lambda t,ks:float(np.interp(t,[a for a,_ in ks],[b for _,b in ks]))
LTOP=34;COU=[.42,.95,1.55,2.0,2.5]
def vE(im,cx,cy,z):
    eh,ew=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,ew-w/2);cy=cl(cy,h/2,eh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ---------------- living room
def _room():
    im=wall();window(im,150,70,84,112);rug(im,456,156,54)
    k=(Y_>=322)&(Y_<334)&(X_>186);im[k]=rp(.55+.05*N1+.04*np.sin(X_*.5+3*N2),'2c1410 6a3420 a0582c d08a48 f0bc78 fce0b0')[k];im[322:324,186:]=(255,226,170);im[334,186:]=(40,16,20);im[322:335,185]=(40,16,20)
    for x in(194,284):im[335:404,x:x+9]=(128,66,34);im[335:404,x:x+3]=(196,122,66);im[335:404,x-1]=im[335:404,x+9]=(40,16,20)
    k=(Y_>335)&(Y_<342)&(X_>186);im[k]=u8(im[k]*.6);return im
ROOM=_room();r_=np.random.default_rng(12)
SP=[(r_.uniform(.16,.42),r_.uniform(-150,-6),r_.uniform(-170,-20),r_.uniform(398,486),r_.uniform(0,360),[0,1,0,2][i%4],r_.uniform(9,12)) for i in range(26)]
def spill(t):
    o=[]
    for t0,vx,vy,fl,ro,kd,r in SP:
        q=t-t0
        if q<0:continue
        x0,y0=214,318;g=900;h=fl-y0;tl=(-vy+math.sqrt(vy*vy+2*g*h))/g
        if q<tl:o.append((fl,x0+vx*q,y0+vy*q+.5*g*q*q,ro+q*500*np.sign(vx),kd,r))
        else:
            e=q-tl;b=.30;u=cl(e/b);o.append((fl,x0+vx*(tl+.22*min(e,b)),fl-22*4*u*(1-u),ro+tl*500*np.sign(vx)+90*u,kd,r))
    return sorted(o)
def home(t,k,flush=0.,tilt=0.,sp=None,blocks=2,held=None,dy=0):
    im=ROOM.copy();bowl(im,240,321,.62,tilt)
    boyat(im,k,122,322,flush,dy)
    for i in range(blocks):block(im,238,414-28*i,27,[(240,180,60),(222,72,60),(64,150,220),(150,96,210)][i%4])
    if held:block(im,int(held[0]),int(held[1]),25,(150,96,210))
    for _,x,y,ro,kd,r in(spill(sp) if sp is not None else []):paste(im,nut(r,ro,kd),x,y,sh=3)
    r=np.random.default_rng(4)
    for j in range(16):x=(r.uniform(0,W)-t*r.uniform(6,16))%W;y=(r.uniform(0,H)+t*r.uniform(5,12))%H;im[int(y):int(y)+2,int(x):int(x)+2]=(236,240,255)
    return im
def hook(t):
    k,dy,z,sx='c0',0,1.18,0
    for a in COU:
        if 0<=t-a<.24:k='c1';dy=int(3*math.exp(-(t-a)*9)*cos((t-a)*40))
    if t>c['stop']+.1:k='p0'
    fl=ss(t,c['red'],c['red']+.35)*(1-ss(t,c['stop']+.1,c['play']+.2))
    im=home(t,k,fl,-key(t,[(0.05,0),(.22,30),(.42,82),(.50,74),(.60,80)]),t,2,None,dy)
    for a in COU:
        q=(t-a)/.4
        if 0<=q<1:
            for i in range(7):an=-.5+i*.17;r0=16+46*q**.6;x,y=180+r0*cos(an),282+r0*sin(an)+4;im[int(y):int(y)+3,int(x):int(x)+3]=(255,255,255) if DM[int(y)%8,int(x)%8]>q*.8 else im[int(y),int(x)]
    return vE(im,*[key(t,[(0,a),(.6,b),(3.6,d)]) for a,b,d in((158,160,146),(292,300,304),(1.14,1.20,1.34))])
def toys(t):
    q=t-c['play'];n=2+int(q>.75);u=(q*1.33)%1
    if t<c['but']+.05:
        up=.5-.5*cos(2*np.pi*u);k='p1' if up>.5 else 'p0';held=(lp(206,238,ss(q,.2,.65)),lp(372,358,ss(q,.2,.65))-10*sin(np.pi*cl(q/.7))) if q<.75 else None
        return vE(home(t,k,0,-80,9,n,held),lp(150,162,cl(q/1.2)),322,1.36)
    q=t-c['but'];im=home(t,'p0' if int(t*2)%2 else 'p1',0,-80,9,3)
    v,p=vE(im,lp(160,140,ss(q,0,.7)),lp(322,430,ss(q,0,.7)),lp(1.36,1.75,ss(q,0,.7)))
    return v,p
def lens(v,x,y,r,src,cx,cy,z):
    """round window onto a canvas"""
    s,_=vE(src,cx,cy,z);yy,xx=np.mgrid[:VH,:VW];d=np.hypot(xx-x,yy-y);k=d<r;s=np.roll(np.roll(s,int(y-VH/2),0),int(x-VW/2),1);v[k]=s[k];k=(d>=r)&(d<r+4);v[k]=(250,226,150);k=(d>=r+4)&(d<r+5.5)|(np.abs(d-r)<.7);v[k]=(24,12,24)
def front(t):
    q=t-c['two'];im=ROOM.copy();boyat(im,'f0c' if .30<q<.40 else 'f0',150,330,dy=int(round(1.2*sin(t*2.4))));return vE(im,150,lp(300,330,ss(q,.2,.8)),lp(1.22,1.5,ss(q,.2,.8)))
# ---------------- down the real windpipe
def _tall():
    h,w=LU['ttr']['m'].shape;im=np.tile(bgd('0a0a24 14143e 22205c 34307c',3),(3,2,1))[:h,:w].copy();d=LU['tlu'];im[d['m']]=u8(d['im'][d['m']]*np.array([.62,.55,.72]));return im
TALL=_tall();TP=arcp(np.array(bez([(176,360),(166,470),(158,640),(154,760),(148,930),(140,990)],50),float));DT=np.tile(B8+.5,(150,60))[:1120,:360]
def travel(t):
    q=cl((t-c['down'])/(c['nut']-c['down']));im=TALL.copy();u=lp(0,630,.12*q+.88*q**1.5);x,y=TP(u)
    a=LU['ttr'];b=LU['tlar'];im[a['m']]=a['im'][a['m']];im[b['m']]=b['im'][b['m']]
    n=nut(24,t*260,1);bx=im.copy();yy,xx=np.mgrid[:1120,:360];g=np.hypot(xx-x,yy-y);k=(g<46)&(DT<.55*(1-g/46));bx[k]=(255,220,120);paste(bx,n,x,y);m=(a['m']&(DT<.30))|(b['m']&(DT<.62));bx[m]=im[m]
    return vE(bx,164,y+40,1.18)
# ---------------- the score
def hud(v,a,b,t,t0=0.):
    s=ss(t,t0,t0+.2);y=int(lp(-70,22,s))
    if y<-60:return
    y0=max(0,y);v[y0:y+56,14:256]=(14,12,34);cv2.rectangle(v,(13,y),(256,y+56),(120,130,190),1)
    if y<10:return
    txt(v,(VW//2,y+12),'AIR LEFT INSIDE',VT(32),(236,240,255),'mm')
    for i,(q,n) in enumerate(((a,'NUT SIDE'),(b,'OTHER SIDE'))):
        x=20+i*118;txt(v,(x+1,y+27),n,SK,(255,206,110) if i==0 else (150,220,250),'lm');v[y+35:y+49,x:x+112]=(44,44,82);w=int(108*cl(q));col=(80,190,240) if q<.74 else (250,170,60) if q<.88 else (240,80,70);v[y+37:y+47,x+2:x+2+w]=col;v[y+37:y+39,x+2:x+2+w]=u8(np.array(col)*.5+127)
        for j in range(1,8):v[y+37:y+47,x+2+j*13]=(14,12,34)
# breathing: one slow breath told by the voice, quiet ones elsewhere
def kbr(t):
    if t<c['inn']:return .5+.42*sin((t-c['inn'])*2*np.pi/1.7-np.pi/2)+.0
    if t<c['so']:return key(t,[(c['inn'],.08),(c['inn']+.45,.10),(c['inn']+1.5,1),(c['out']+.15,1),(c['closes']+.35,0),(c['so'],0)])
    return .5+.5*sin((t-c['so'])*2*np.pi/1.5-np.pi/2)
def lev(t):
    k=kbr(t);b=.26+.46*k
    if t>c['scope']+.70:z=ss(t,c['scope']+.70,c['scope']+1.0);return lp(.93,b,z),b
    base=key(t,[(c['fits'],0),(c['inn'],.12),(c['inn']+1.5,.55),(c['out'],.80),(c['so'],.86),(c['str'],.95),(99,1)]);a=lp(b,.90+.05*k,base);return a,b
# ---------------- fork scenes
def beacon(v,x,y,on,ph):
    g=.55+.45*cos(ph);cv2.rectangle(v,(x-24,y+13),(x+24,y+22),(18,14,30),-1);cv2.rectangle(v,(x-22,y+14),(x+22,y+20),(120,126,150),-1);yy,xx=np.mgrid[:VH,:VW];d=np.hypot((xx-x)/17.,(yy-y-13)/24.);k=(d<1)&(yy<y+13);o=(d<1.09)&(yy<y+14);v[o]=(24,8,16)
    t_=.5-.35*(xx-x)/17.-.2*(yy-y)/24.;p='3a0a10 8a1420 d42c30 ff6848 ffc090 fff4d0' if on>.1 else '1a1a26 34343e 565664 80808e b0b0bc'
    v[k]=rp((t_*(.55+.6*on*g))[k][None],p)[0]
    if on>.05:
        r=np.hypot(xx-x,yy-y-4);z=(r>26)&(r<26+34*on)&(np.tile(B8+.5,(61,35))[:VH,:VW]<.30*on*g*(1-(r-26)/36.));v[z]=(255,110,80)
    cv2.rectangle(v,(x-32,y+25),(x+32,y+37),(14,12,34),-1);txt(v,(x,y+31),'COUGH',SK,(255,170,150) if on>.1 else (150,150,170),'mm')
def slide(t):
    s=key(t,[(c['nut']-.1,-10),(c['branch']-.35,ST_-40),(c['branch']+.4,ST_+44),(c['there']+.1,SN_-34),(c['fits']+.02,SN_-10),(c['fits']+.14,SN_+3),(c['fits']+.25,SN_),(99,SN_)]);sp=ss(t,c['fits']+.1,c['nut'])
    ro=lp(20-300,20,ss(t,c['nut'],c['fits']));k=.55+.25*sin(t*3.4) if t<c['fits'] else .30
    im=fork(t,k,ns=s if t<c['fits']+.25 else None,rot=ro if t<c['fits']+.1 else NROT,flowL=.8,flowR=.5,pL=t*70,pR=t*70);z=t-c['fits'];sh=shake(z,5) if 0<z<.4 else (0,0);x,y=PR_(s)
    return view(im,150+sh[0],key(t,[(c['nut'],190),(c['there'],262),(c['fits'],284)])+sh[1],key(t,[(c['nut'],1.12),(c['there'],1.14),(c['fits']+.1,1.32),(99,1.32)]))
FC=[.15,.60,1.05,1.75,2.15,2.55]
def fight(t):
    q=t-c['fights'];on=1-ss(t,c['used']+.3,c['quiet']+.75);kick=0
    for a in FC:
        if 0<=q-a<.4:kick=max(kick,math.exp(-(q-a)*9))
    k=.45+.10*sin(t*3)-.42*kick;up=sum(ss(q,a,a+.3) for a in FC)
    im=fork(t,k,flowL=.9,flowR=.25,pL=-300*up-(t*30),pR=-260*up,jig=(3*kick*sin(q*60),-5*kick),trap=.25)
    if on>0 and kick>.05:k_=(DM<.10*kick);im[k_]=(255,170,140)
    z=t-c['hasnt'];v,p=view(im,lp(150,128,ss(z,0,.5))+2*kick*sin(q*50),lp(280,292,ss(z,0,.5)),lp(1.14,1.5,ss(z,0,.5)))
    if z<.1:beacon(v,214,104,on,(t-c['fights'])*2*np.pi*1.3)
    if z>0:x,y=p(*NS);r=int(76+3*sin(t*4));cv2.circle(v,(x,y),r+1,(24,10,20),4);cv2.circle(v,(x,y),r,(255,214,80),2)
    return v,p
def breathe(t):
    k=kbr(t)
    if t<c['out']:ph=70*max(0,t-c['inn']-.3);im=fork(t,k,flowL=1,flowR=.25+.75*ss(k,.3,.8),pL=ph*1.5,pR=ph,trap=.15+.45*ss(t,c['little'],c['out']))
    else:ph=t-c['out'];im=fork(t,k,flowL=1,flowR=0,pL=-150*ph,pR=0,trap=1.)
    z=key(t,[(c['inn'],1.14),(c['inn']+.7,1.42),(c['out'],1.42),(c['closes']+.4,1.34),(99,1.34)]);v,p=view(im,104,292,z)
    kd=1 if t<c['out'] else -1;a=ss(t,c['inn']+.35,c['inn']+.6)*(1-ss(t,c['out'],c['out']+.1)) if kd>0 else ss(t,c['closes']-.2,c['closes']+.1)
    if a>.2:                                         # walls: arrows outward on the breath in, inward on the breath out
        for s in(-1,1):
            x,y=p(NS[0]+s*(66 if kd>0 else 70),NS[1]+s*22);o=int(4*sin(t*7));d=s*kd;x+=d*o;P=np.array([(x-12*d,y-5),(x,y-5),(x,y-13),(x+15*d,y),(x,y+13),(x,y+5),(x-12*d,y+5)]);cv2.fillPoly(v,[P],(255,226,96) if kd>0 else (255,120,90));cv2.polylines(v,[P],True,(24,8,12),2)
    return v,p
BGL=bgd('08142c 0e2448 163a68 24548a',4,(150,250,130));BGS=bgd('0c2024 123a3e 1c585a 2e7c78',6,(150,250,130))
def puffed(t):
    a,b=lev(t);im=lungs(t,.55+.45*ss(t,c['so'],c['str']+.4)-.05*(1-kbr(t)),kbr(t)*.9,BGL);q=t-c['so'];return view(im,150,274,lp(1.10,1.16,cl(q/2.4)))
def steth(v,x,y,press):
    P=np.array(bez([(x,y+4),(x+16,y+60),(x+4,y+130),(x+40,y+240)],40)).astype(np.int32)
    for w,col in((11,(10,8,22)),(8,(40,70,140)),(3,(110,150,220))):cv2.polylines(v,[P],False,col,w)
    for r,col in((25,(12,10,24)),(23,(120,132,156)),(19,(214,224,236)),(15,(158,172,192)),(5,(230,238,246))):cv2.circle(v,(x,y),int(r-press),col,-1)
    cv2.ellipse(v,(x,y),(17,17),0,190,280,(255,255,255),2)
def wave(v,x,y,w,h,amp,t,mode,name):
    v[y:y+h,x:x+w]=(8,20,28);cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(120,190,190),1);xx=np.arange(w-4);u=xx/40.+t*1.6;env=np.clip(np.sin(u*2.2),0,1)**.6
    y_=(np.sin(xx*.75+t*20)*env if mode=='w' else np.sin(xx*2.1+np.sin(xx*1.3)*3+t*31)*env)*amp*(h/2-9)
    pts=np.stack([x+2+xx,y+h//2+4+y_],1).astype(np.int32);cv2.polylines(v,[pts],False,(255,206,90) if mode=='w' else (120,240,210),1);txt(v,(x+5,y+7),name,SK,(200,230,230),'lm')
def listen(t):
    im=lungs(t,.95+.05*kbr(t),kbr(t)*.9,BGS);v,p=view(im,150,268,1.13);q=t-c['less'];z=ss(q,.0,.35)-ss(q,.75,1.05)
    x,y=p(lp(66,234,z),306);steth(v,x,y,2*ss(t,c['listen']+.2,c['listen']+.3))
    if t>=c['whis'] and q<0:wave(v,22,316,226,42,1.,t,'w','NUT SIDE')
    if q>=0:wave(v,16,316,115,42,.28,t,'b','NUT SIDE');wave(v,139,316,115,42,1.,t,'b','OTHER SIDE')
    return v,p
# ---------------- the film
def _xr():
    q=pickle.load(open(VD+'loudfilm/a/xrayv.pkl','rb'))['clear'][74:412,3:297];w,h=196,225;q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA);q=np.clip(q+(q-gaussian_filter(q,1.))*.5,0,1);n=len(hx('020408 060d16'))
    P=hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc');b=np.tile(B8+.5,(40,40))[:h,:w];a=P[np.clip(np.floor(np.clip(q,0,.999)*12+(b-.5)*.85),0,11).astype(int)].astype(np.uint8);a[:4]=a[-4:]=(6,9,14);a[:,:4]=a[:,-4:]=(6,9,14);return a
XR=_xr()
def _box():
    im=rp(.42+.06*N3+.04*N1-.0006*np.hypot(X_-150,Y_-200),'1a0c34 30185a 4c2a82 6e48aa 9a74cc c8a8ea');im[92:362,34:266]=(30,26,46);im[96:358,38:262]=(176,186,204);im[96:99,38:262]=(236,242,250);im[106:348,46:254]=rp(.86+.03*N1,'8cb8c8 b8dce4 dcf2f4 f4ffff')[106:348,46:254];im[114:339,52:248]=XR
    for x in(90,210):im[100:118,x-8:x+8]=(60,66,84);im[101:104,x-7:x+7]=(220,228,240)
    im[366:374,34:266]=u8(im[366:374,34:266]*.6);return im
BOX=_box()
def film(t):
    q=t-c['xr'];im=BOX
    if q<.28:im=im.copy();im[114:339,52:248]=BOX[106:348,46:254][0:225,0:196];o=int(lp(-190,0,ss(q,0,.26)));a=max(0,-o);im[114:339-a,52:248]=XR[a:] if a else XR
    return view(im,150,lp(248,240,cl(q/2)),lp(1.12,1.2,cl(q/2.2)))
def _kid():
    d=BOY['f0'];im=rp(.55+.05*N1,'1c4c74 2c74a0 4aa0c8 84ccdf')[:58,:42].copy();yy=slice(84,274);s=.21;a=cv2.resize(d['im'][yy,50:250],(42,40),interpolation=cv2.INTER_AREA);m=cv2.resize(d['m'][yy,50:250].astype(np.uint8)*255,(42,40),interpolation=cv2.INTER_AREA)>127;q=im[18:58];q[m]=a[m];return im
KD=_kid()
def _hue(a,h):
    q=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);k=(q[...,0]>48)&(q[...,0]<90)&(q[...,1]>70);q[...,0]=np.where(k,(q[...,0].astype(int)+h)%180,q[...,0]);return cv2.cvtColor(q,cv2.COLOR_HSV2RGB)
KDS=[_hue(KD,h) for h in(0,110,60,140,90,75,0,100,130,55)];MX=cv2.resize(XR,(42,42),interpolation=cv2.INTER_AREA);BGT=bgd('240a2e 3e1450 5c2272 7e3a92',8,(150,220,150))
def ten(t):
    v=view(BGT,150,260,1.11)[0].copy();q=t-c['kids'];NRM=(1,3,5,8)
    for i in range(10):
        x=12+(i%5)*50;y=48+(i//5)*144;z=ss(q,.05*i,.05*i+.15)
        if z<=.05:continue
        hit=ss(t,c['four']+.10+.13*(NRM.index(i) if i in NRM else 9),c['four']+.2+.13*(NRM.index(i) if i in NRM else 9)) if i in NRM else 0;o=int((1-z)*14)-int(3*sin(np.pi*hit));bob=int(round(.8*sin(t*2.6+i*1.7)))
        v[y+o-2:y+o+124,x-2:x+46]=(18,8,26);v[y+o-1:y+o+123,x-1:x+45]=(74,240,160) if hit>.5 else (150,120,176);K_=KDS[i];k=K_.copy();k[14:]=np.roll(K_,bob,0)[14:];v[y+o+1:y+o+59,x+1:x+43]=k;b=MX.copy()
        if i not in NRM:                             # something shows on this film: one side too full, too dark
            yy,xx=np.mgrid[:42,:42];e=((xx-13)/9.)**2+((yy-22)/14.)**2<1;b[e]=u8(b[e]*.35);cv2.circle(b,(13,22),12,(255,176,70),1)
        v[y+o+62:y+o+104,x+1:x+43]=b;v[y+o+106:y+o+122,x+1:x+43]=(26,60,56) if hit>.5 else (52,34,66)
        txt(v,(x+22,y+o+114),'NORMAL' if hit>.5 else '. . .' if i in NRM else 'SEEN',SK,(140,255,200) if hit>.5 else (255,190,110),'mm')
    return v,None
# ---------------- clinic
def _cl():
    o=[]
    for a in CLN['im']:
        a=a.copy();h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);k=(X_>158)&(Y_>150)&(Y_<330)&~((X_>192)&(X_<258)&(Y_<240))&(h[...,0]>108)&(h[...,0]<135)&(h[...,1]<95)&(h[...,2]>70);g=a[k].mean(1,keepdims=True);a[k]=u8(g*np.array([1.28,1.30,1.32])+14);o.append(a)
    return o
CL_=_cl();_mini=None
def clinic(t):
    q=t-c['bel'];im=CL_[(0,1)[int(t*3.2)%2] if t<c['team'] else 0].copy();v,p=view(im,150,lp(206,200,cl(q/2.6)),lp(1.14,1.24,cl(q/2.6)))
    s=ss(t,c['bel']+.3,c['bel']+.55)
    if s>.1:                                         # what she saw, told in a bubble
        k=int(t*3.4)%2;b=home(t,'c1' if k else 'c0',.5,-80,9,1);x,y=96,int(84+2*sin(t*2));yy,xx=np.mgrid[:VH,:VW];e=lambda g:((xx-x)/(80.*s+g))**2+((yy-y)/(58.*s+g))**2<1
        for cx,cy,r in((74,155,6),(72,168,4)):cv2.circle(v,(cx,cy),r+2,(24,14,30),-1);cv2.circle(v,(cx,cy),r,(255,250,236),-1)
        v[e(5)]=(24,14,30);v[e(3)]=(255,250,236);w=e(-1);g,_=vE(b,150,312,.95);g=np.roll(np.roll(g,y-VH//2,0),x-VW//2,1);v[w]=g[w]
    return v,p
# ---------------- the scope
def scoped(t):
    q=t-c['team']-.75;tip=key(t,[(c['team']+.75,-30),(c['scope']-.35,ST_+14),(c['scope']+.05,ST_+38),(c['scope']+.45,ST_+38),(c['scope']+1.05,-60),(99,-60)]);grab=ss(t,c['scope']+.05,c['scope']+.3);lift=t>c['scope']+.45
    ns=None if not lift else SN_-(ST_+38-tip)
    def sc(im):
        x,y=PR_(tip);x2,y2=PR_(tip-12);a=math.atan2(y-y2,x-x2);u=(X_-x)*cos(a)+(Y_-y)*sin(a);w=-(X_-x)*sin(a)+(Y_-y)*cos(a);ins=FK[4]['ins']
        k=ins&(u>0)&(np.abs(w)<9+u*.42)&(DM<.62*np.exp(-np.clip(u,0,None)/90.));im[k]=u8(im[k]*.55+np.array([255,244,190])*.45);k&=DM<.12;im[k]=(255,250,220)
        P=np.array([PR_(s) for s in np.linspace(tip-240,tip,60)]);P=np.stack([gaussian_filter(P[:,j],7,mode='nearest') for j in(0,1)],1);P=(P+np.array([x,y])-P[-1]).astype(np.int32)
        for r,col in((21,(14,12,24)),(18,(84,96,120)),(12,(150,164,186)),(5,(226,234,244))):
            cv2.polylines(im,[P-np.array([3 if r==5 else 0,0])],False,col,r)
        cv2.circle(im,(int(x),int(y)),9,(20,18,32),-1);cv2.circle(im,(int(x),int(y)),6,(255,250,206),-1)
        # grasper
        nx,ny=PR_((SN_ if ns is None else ns)-26);gx,gy=lp(x,nx,.25+.75*max(grab,.35)),lp(y,ny,.25+.75*max(grab,.35));cv2.line(im,(int(x),int(y)),(int(gx),int(gy)),(20,18,32),6);cv2.line(im,(int(x),int(y)),(int(gx),int(gy)),(196,206,220),3)
    k=.5+.35*sin(t*4);im=fork(t,k,ns=ns,scope=sc,flowL=.7,flowR=1. if t>c['scope']+.9 else 0.,pL=70*sin(t*3.),pR=90*(t-c['scope']),trap=1-ss(t,c['scope']+.5,c['scope']+1.2),nuton=t<c['scope']+1.05)
    if t<c['scope']+1.05:                            # jaws in front of the nut
        x,y=PR_(SN_ if ns is None else ns);x2,y2=PR_((SN_ if ns is None else ns)-30);o=lp(36,25,grab)
        for s in(-1,1):
            P=np.array(bez([(x2,y2),(x2+s*o*.95+4,y2+9),(x+s*o+2,y-10),(x+s*(o-5),y+6)],16)).astype(np.int32)
            for w,col in((7,(16,14,26)),(4,(180,192,210)),(1,(244,250,255))):cv2.polylines(im,[P],False,col,w)
    return view(im,144,lp(262,274,cl(q/2)),1.16)
# ---------------- ambulance
def _street():
    im=rp(.80-.0022*Y_+.05*N3+.02*N1,'141040 2c1c66 5a2c84 a04486 e46c78 fcaa78 ffe0a0'[::1]);im=rp(.12+.0026*Y_+.04*N3+.02*N1,'0e0e38 1c1a58 3c2a7c 74408e b85c8c f08c80 ffc890');r=np.random.default_rng(3);x=-8
    while x<W:
        w=int(r.integers(34,62));y=int(r.integers(150,262));q=np.zeros((H,W),bool);q[y:372,max(0,x):x+w]=True;im[q]=rp(.35+.05*N1-.004*(X_-x),'0a0c26 141a40 20305e 34487c')[q];im[y,max(0,x):x+w]=(110,120,180)
        for yy in range(y+10,360,17):
            for xx in range(x+7,x+w-8,13):
                if 0<=xx<W-7:im[yy:yy+8,xx:xx+6]=(255,220,130) if r.uniform()<.45 else (40,54,96)
        x+=w+3
    k=Y_>=372;im[k]=rp(.34+.07*N1-.0006*(Y_-372),'0c0e1c 1a1e30 2c3248 444c66 68728c')[k];im[372:380]=(150,150,170);im[380]=(20,20,34);return im
STR=_street()
def street(t):
    q=t-c['ifh'];im=STR.copy()
    for i in range(6):x=int((i*64+q*(180 if q<1.7 else 0)+(1.7*180 if q>=1.7 else 0))%384-60);cv2.rectangle(im,(x,440),(x+34,445),(236,226,170),-1)
    x=int(lp(250,56,1-(1-cl(q/1.6))**2));a,m=AMB;a=cv2.resize(a,None,fx=.96,fy=.96,interpolation=0);m=cv2.resize(m.astype(np.uint8),None,fx=.96,fy=.96,interpolation=0)>0;h,w=m.shape;y=330+int(1.2*sin(t*17)*(q<1.6));cv2.ellipse(im,(x+w//2,y+h-8),(98,9),0,0,360,(10,12,22),-1)
    paste(im,dict(im=a,m=m),x+w/2,y+h/2);b=.5+.5*sin(t*2*np.pi*1.2)
    for s,col in((0,(90,150,255)),(1,(255,80,80))):
        lx,ly=x+w*.44+s*w*.12,y+8;g=b if s else 1-b;d=np.hypot(X_-lx,Y_-ly);k=(d<6+26*g)&(DM<.62*g*(1-d/34.));im[k]=col;cv2.rectangle(im,(int(lx)-9,int(ly)-3),(int(lx)+9,int(ly)+4),tuple(int(v_*(.45+.55*g)) for v_ in col),-1)
    return view(im,150,lp(300,310,cl(q/2)),1.16)
def ending(t):
    q=t-c['end'];k='p1' if int(t*2.2)%2 else 'p0';wb=3*sin(q*9)*ss(q,1.2,1.9);im=home(t,k,0,-abs(wb)*1.3,None,2);v,p=vE(im,*[lp(a,b,ss(q,1.2,2.0)) for a,b in((150,158),(306,292),(1.30,1.14))]);z=ss(q,.45,.7)*(1-ss(q,1.55,1.8))
    if z>.1:
        x,y=p(106,318);lens(v,x,y,int(44*z),lungs(t,1,kbr(t)*.8,BGL),132,262,1.05)
    return v,p
def frame(t):
    a,b=lev(t)
    if t<c['play']:v,p=hook(t);LB(v,t,.02,1.45,'HE CHOKED','ON A PEANUT',None,RED,LTOP);LB(v,t,1.5,2.75,'HE COUGHED','HE WENT RED',None,RED,LTOP);LB(v,t,2.8,c['play']-.03,'THEN HE STOPPED','',None,AM,LTOP)
    elif t<c['two']:v,p=toys(t);LB(v,t,c['play']+.05,c['but']-.02,"HE'S PLAYING",'AGAIN',None,GR,LTOP);LB(v,t,c['but']+.02,c['two']-.03,'NOBODY SAW','IT COME OUT',None,RED,LTOP)
    elif t<c['down']:v,p=front(t);LB(v,t,c['two']+.03,c['down']-.02,"HE'S TWO",'',None,AM,LTOP)
    elif t<c['nut']:v,p=travel(t);LB(v,t,c['down']+.03,c['nut']-.03,'GO DOWN PAST','HIS VOICE BOX',None,BLU)
    elif t<c['fights']:v,p=slide(t);hud(v,a,b,t,c['nut']);LB(v,t,c['nut']+.05,c['there']-.03,'THE NUT SLIDES','INTO ONE BRANCH',None,AM);LB(v,t,c['there'],c['fights']-.03,'AND THERE','IT FITS',None,RED)
    elif t<c['inn']:
        v,p=fight(t);hud(v,a,b,t);LB(v,t,c['fights']+.05,c['thats']-.03,'THE AIRWAY','FIGHTS IT',None,RED);LB(v,t,c['thats'],c['used']-.03,"THAT'S THE",'COUGHING',None,RED);LB(v,t,c['used'],c['quiet']-.03,'IT GETS USED','TO THE NUT',None,AM);LB(v,t,c['quiet'],c['hasnt']-.03,'THE ALARM','GOES QUIET',None,BLU);LB(v,t,c['hasnt'],c['inn']-.03,'THE NUT',"HASN'T MOVED",None,RED)
    elif t<c['so']:v,p=breathe(t);hud(v,a,b,t);LB(v,t,c['inn']+.05,c['little']-.03,'BREATHING IN:','IT WIDENS',None,BLU);LB(v,t,c['little'],c['out']-.03,'A LITTLE AIR','SQUEEZES PAST',None,BLU);LB(v,t,c['out'],c['so']-.03,'BREATHING OUT:','IT CLOSES',None,RED)
    elif t<c['listen']:v,p=puffed(t);hud(v,a,b,t);LB(v,t,c['so']+.05,c['str']-.03,'SO THAT LUNG','FILLS',p(64,330),AM);LB(v,t,c['str'],c['listen']-.03,'AND STRUGGLES','TO EMPTY',p(64,330),RED)
    elif t<c['xr']:v,p=listen(t);hud(v,a,b,t);LB(v,t,c['listen']+.04,c['whis']-.03,'LISTEN','',None,GR);LB(v,t,c['whis'],c['less']-.03,'ONE SIDE','MAY WHISTLE',None,AM);LB(v,t,c['less'],c['xr']-.03,'ONE SIDE','MAY BE QUIETER',None,BLU)
    elif t<c['kids']:
        v,p=film(t);LB(v,t,c['xr']+.05,c['relax']+.05,'HIS X-RAY','IS NORMAL',None,GR);q=t-c['relax']-.08
        if q>0:B=card(v,q,'X-RAY NORMAL:','GO HOME?',190);cross(v,t-c['kids']+.42,*B)
    elif t<c['bel']:v,p=ten(t);LB(v,t,c['kids']+.05,c['four']-.03,'10 CHILDREN WITH','SOMETHING STUCK',None,AM);LB(v,t,c['four'],c['bel']-.03,'4 IN 10 HAD','A NORMAL FILM',None,GR)
    elif t<c['team']+.75:v,p=clinic(t);LB(v,t,c['bel']+.05,c['some']-.03,'BELIEVE','THE STORY',None,GR);LB(v,t,c['some'],c['team']-.03,'SOMEBODY SAW','HIM CHOKE',None,RED);LB(v,t,c['team'],c['team']+.72,"THAT'S ENOUGH",'',None,GR)
    elif t<c['ifh']:v,p=scoped(t);hud(v,a,b,t);LB(v,t,c['team']+.80,c['scope']-.03,'ASK THE AIRWAY','TEAM TODAY',None,GR);LB(v,t,c['scope'],c['ifh']-.03,'ABOUT A LOOK','WITH A SCOPE',None,GR)
    elif t<c['end']:v,p=street(t);LB(v,t,c['ifh']+.05,c['call']-.03,'FIGHTING TO','BREATHE? BLUE?',None,RED,60);LB(v,t,c['call'],c['end']-.03,'CALL AN','AMBULANCE',None,RED,60)
    else:v,p=ending(t);LB(v,t,c['end']+.05,DUR-.25,"QUIET ISN'T",'THE SAME AS CLEAR',None,RED,LTOP)
    return cuts(v,t,C,['play','two','down','nut','fights','inn','so','listen','xr','kids','bel',c['team']+.75,'ifh','end'])
if __name__=='__main__':main('quietnut',frame,DUR,sys.argv)
