import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/earlynumber')
from kit import *
import kit
from prop import *
HERE='/home/claude/px/vid/earlynumber/'
C,DUR=cues('earlynumber',dict(having=('and hes',0,-.05),attack=('heart attack',0,-.04),how=('how',0,-.05),forty=('40 minutes',0,-.08),heavy=('something heavy',0,-.05),sat=('sat down',0,.02),got=('it hasnt',0,-.05),go=('go into',0,-.08),crack=('a crack',0,-.06),clot=('a clot',0,-.03),beyond=('beyond it',0,-.05),
  cell=('now look',0,-.08),packed=('its packed',0,-.05),trop=('troponin',0,-.05),only=('only when',0,-.06),damaged=('damaged',0,-.02),leak=('leak out',0,-.03),into=('into the',1,-.06),time=('that takes',0,-.05),test=('so the',0,-.08),isnt=('there isnt',0,-.06),but=('but the',0,-.08),elec=('electricity',0,-.05),starve=('the muscle',1,-.30),signal=('and its',0,-.05),mins=('within minutes',0,0.),
  his=('on his',1,-.08),stretch=('one stretch',0,-.06),lifted=('lifted',0,-.04),st=('thats s',0,-.05),home=('so nobody',0,-.08),wait=('nobody waits',0,-.06),line=('that line',0,-.08),pain=('with that',0,-.05),open=('means open',0,-.05),wire=('a wire',0,-.08),ball=('a balloon',0,-.05),stent=('a stent',0,-.04),two=('cant be',0,-.08),drug=('then a',0,-.08),safe=('if its',0,-.05),
  night=('tonight',0,-.08),high=('high',0,0.),wasnt=('the test',0,-.08),early=('it was',0,-.05)),tail=1.05)
_b=kit._b;c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
BUST,WIDE,DROP,NIGHT=[A(n) for n in('bust','wide','drop','night')];PI=A('pipe');CE=A('cell');HR=pickle.load(open('/home/claude/px/vid/sofastairs/a/heart.pkl','rb'))
from cell import BEADS as BHOME,HOLES,mx,vx
TL=np.tile(B8+.5,(100,38))[:760,:W];X,Y=X_,Y_;MINT=(92,210,180);Yp=np.mgrid[0:760,0:W][0].astype(float);Xp=np.mgrid[0:760,0:W][1].astype(float);np7=noise(760,W,8,3)
END=DUR-.12                                                 # the last blink is the first picture again
# ---------------------------------------------- score
def score(t):
    f=lambda K:float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
    e=f([(0,0),(c['signal'],0),(c['signal']+.35,.10),(c['mins'],.45),(c['mins']+.42,1.),(DUR,1.)]);r=f([(0,0),(c['leak'],0),(c['time'],.02),(c['test'],.06),(c['but'],.08),(c['home'],.11),(c['two'],.14),(c['night'],.16),(c['night']+.35,.2),(c['high']+.10,1.),(DUR,1.)])
    m=f([(0,0),(c['time'],0),(c['test']-.2,40),(c['but']+.1,40),(c['elec'],0),(c['signal'],0),(c['mins']+.5,6),(c['his']+.4,6),(c['home'],40),(c['two'],46),(c['night'],50),(c['night']+.1,50),(c['high']+.1,50+360),(DUR,410)])
    return e,r,m/60
def bars(v,t,t0=None,moon=False):
    e,r,m=score(t);race(v,t,e,r,m,1. if t0 is None else ss(t,t0,t0+.2),moon)
# ---------------------------------------------- helpers
def glow(im,x,y,r,k,col=(255,40,50)):
    if k<=0:return
    f=np.exp(-((X-x)**2+(Y-y)**2)/(2.*r*r))*k;q=TL[:H]*.9<f;im[q]=np.clip(im[q]*.52+np.array(col)*.55,0,255).astype(np.uint8)
def rings(im,x,y,q,n=2,col=(255,90,90)):
    for i in range(n):
        r=(q-i*.12)*190
        if 3<r<110:cv2.circle(im,(int(x),int(y)),int(r),(60,6,20),4);cv2.circle(im,(int(x),int(y)),int(r),col,2)
def arrow(v,x,y,dx,dy,s=1.,col=(255,226,110)):
    P=np.array([(0,-3),(11,-3),(11,-9),(23,0),(11,9),(11,3),(0,3)],float)*s;a=math.atan2(dy,dx);P=[np.round(P@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+[x,y]).astype(np.int32)];cv2.fillPoly(v,P,col);cv2.polylines(v,P,True,(30,14,10),2)
def dither(a,b,k):
    m=TL[:a.shape[0],:a.shape[1]]<k;o=a.copy();o[m]=b[m];return o
def bounce(q,d=.17):
    """1 -> 0 drop with one small hop"""
    if q<=0:return 1.
    if q<d:return 1-(q/d)**2
    u=(q-d)/.16;return .07*4*u*(1-u) if u<1 else 0.
# ---------------------------------------------- him
def bust(t,night=False):
    d=(NIGHT[int(t*2.6)%4] if night else BUST[int(t*4.6)%6]);return d['im'].copy(),d['pts']
def pain(im,p,t,k,r=30):b=.62+.38*math.sin(t*8);glow(im,p['chest'][0],p['chest'][1],r*(1+.12*math.sin(t*8)),k*b)
def props(v,t,t0,k,n=2,glowk=0.,tk=True):
    """the two results land: tube on the bare wall, strip across the foot of the bed"""
    u=t-t0;a=bounce(u-.10);b=bounce(u-.27)
    if a<1:
        im,m,_=tube(n,t);x,y=222,int(104-a*300)
        stick(v,im,m,x,y,.60,8*a+3)
        if tk and u>.42:tick(v,x+16,y+62,14,True,.6+.4*ss(u,.42,.52)+.25*math.sin(math.pi*cl((u-.42)/.22)))
    if b<1:
        q=paper(238,96,[72],k,(t-t0)*34,92,52,glowk);x=135+int(b*290);strip(v,q,x,302,-2+7*b)
        if k>.4:tick(v,238,258,14,False,.7+.3*ss(k,.4,1.)+.2*math.sin(math.pi*cl((k-.4)/.6)))
# ---------------------------------------------- the 40 minutes
def _void():
    im=bgd('04161a 08242a 0e363c 164c50 226866',9,(150,150,130)).astype(np.uint8);yy=np.arange(H)[:,None];return im
VOID=_void()
def dropim(t):
    a=c['forty'];land=c['sat'];q=t-land;i=0 if q<-.27 else int((q+.27)/.27*7.99) if q<0 else 8+int(q/.05) if q<.2 else 12+int((q-.2)*5.5)%6;d=DROP[min(i,17)];im=VOID.copy()
    if t<c['heavy']:m=lp(0,-40,ss(t,a+.05,c['heavy']-.05))
    else:m=lp(-40,0,ss(t,c['sat']+.1,c['go']-.15))
    x,y,r=186,130,92;dial(im,x,y,r,m/60,(m/60,0) if m<-.5 else None,(226,150,60),hour=.62+m/720,face=(168,206,196));im[TL[:H]<.34]=(im[TL[:H]<.34]*.55).astype(np.uint8)
    k=d['m'];w=k
    if i<8:                                                   # the falling ball alone is hidden until its moment
        if q<-.27:bi=d['pid']==len(d['names'])
    o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o]=(6,10,16);im[k]=d['im'][k]
    if q<-.27:
        nm=np.array([n=='w8' for n in d['names']]+[False]);h=nm[d['pid']];h=cv2.dilate(h.astype(np.uint8),np.ones((5,5)))>0;g=VOID.copy();dial(g,x,y,r,m/60,(m/60,0) if m<-.5 else None,(226,150,60),hour=.62+m/720,face=(168,206,196));g[TL[:H]<.34]=(g[TL[:H]<.34]*.55).astype(np.uint8);im[h]=g[h]
    if 0<=q<.35:
        for j in range(10):
            s=q/.35;ang=-math.pi*(j+.5)/10;px,py=164+math.cos(ang)*(34+60*s),300+math.sin(ang)*(10+30*s);cv2.circle(im,(int(px),int(py)),max(1,int(4*(1-s))),(206,226,220),-1)
    return im
# ---------------------------------------------- his heart
_ct=pickle.load(open('/home/claude/px/vid/rvspray/a/torso.pkl','rb'))['cage']
def _backd():
    im=bgd('02161a 06262a 0c3a3e 145254 207070',5,(150,250,120)).astype(np.uint8);a,m=_ct['im'],_ct['m'];q=im.copy();g=(a@np.array([.3,.59,.11]));t=np.clip(g[...,None]/255*np.array([70,160,150])+np.array([4,24,26]),0,255).astype(np.uint8);put(q,t,m,150-(160-150)*2.1,262+(260-246)*2.1,2.1);k=TL[:H]<.72;im[k]=q[k];return im
BACK=_backd();_ds={}
def dusk_map(i,kind='beat'):
    if (i,kind) in _ds:return _ds[(i,kind)]
    im,m,mt,P=HR[kind][i];h,w=m.shape;y,x=np.mgrid[0:h,0:w];L=np.isin(mt,(7,8))&(x>w*.52)&(y>h*.50);d=cv2.distanceTransform((~L).astype(np.uint8),cv2.DIST_L2,5);f=np.clip(1.25-d/54,0,1)*(m&(mt<=1)|np.isin(mt,(1,)))*np.clip((y-h*.47)/(h*.07),0,1);fa=(im[...,1]>im[...,0]*.56)&(im[...,2]<im[...,1]*.70)&(im[...,0]>90);fa=cv2.morphologyEx(fa.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0;f=f*~fa;g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.62,.70,.92]);_ds[(i,kind)]=(f,np.clip(g+np.array([2,6,16]),0,255).astype(np.uint8),m&(mt<=1)&~fa);return _ds[(i,kind)]
BPM=1.45
def heart(t,dusk=0.,wave=False,y=278):
    im=BACK.copy();ph=(t*BPM)%1;i=int(ph*16)%16;a,m=HR['beat'][i][:2];a=a.copy();f,g,mus=dusk_map(i);b=TL[:420,:270]
    dk=b<f*dusk*1.05;a[dk]=g[dk]
    if wave:                                                  # the electrical front rolls down the muscle, and dies where it starves
        yy,xx=np.mgrid[0:420,0:270];dd=np.hypot(xx-118,(yy-128)*.95);R=ph*330;q=np.exp(-((dd-R)/17.)**2)*(1-ss(ph,.62,.95))+.45*np.exp(-np.clip(R-dd,0,999)/26.)*(dd<R)*(1-ss(ph,.5,.85));q=q*mus*(1-f*dusk*1.05);k=b<q;a[k]=np.clip(a[k]*.35+np.array([255,226,96])*.72,0,255).astype(np.uint8);k=(q>.86)&(b<.8);a[k]=(255,255,226)
    x0,y0=15,y-210;q=im[y0:y0+420,x0:x0+270];fy=np.clip((np.arange(420)-350)/66,0,1)[:,None];k=m&(b>=fy);o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;q[o]=(4,10,14);q[k]=a[k];return im
def heartzoom(t):
    a,m=HR['zoom'][0][:2];im=BACK.copy();im[m]=a[m];return im
# ---------------------------------------------- the artery
def _sc(s,f):h,w=s.shape[:2];return cv2.resize(s,(max(3,int(round(w*f))),max(3,int(round(h*f)))),interpolation=0)
RC=[RB[0],[_sc(s,.80) for s in RB[0]],[_sc(s,.62) for s in RB[0]]]
_r=np.random.default_rng(5);CEL=[(_r.uniform(0,790),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28),_r.uniform(.85,1.2),int(_r.integers(3))) for _ in range(90)];CB=[(_r.uniform(),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28)) for _ in range(16)]
from pipe import BR,YP
import pipe as PP
def artery(t,o,tr,dusk=0.,n=74,down=1.,top=1.,extra=None,front=None):
    """o baked state, tr blood travel, dusk 0..1 grey front running down the muscle, down 0..1 share of cells below the block"""
    if dusk<=0:im=o['a'].copy()
    else:
        g=np.clip((dusk*620-(Yp-262)-10*np7)/70.,0,1)*(Yp>236+6*np7);k=TL<g;im=o['a'].copy();im[k]=o['b'][k]
    L=o['L'];mc,mh=o['mc'],o['mh']
    for i,(y0,u,k,ph,v,s) in enumerate(CEL[:n]):
        y=(y0+tr*v)%790-15;yi=int(cl(y,0,759))
        if y>YP+30 and (i*.618)%1>down:continue
        if y<=YP+30 and (i*.618)%1>top:continue
        h=mh[yi]-8;x=mc[yi]+u*max(0,h)*.94+1.3*math.sin(t*3+ph);xi=int(cl(x,0,299))
        if not L[yi,xi] or not L[int(cl(y+7,0,759)),xi]:continue
        M.spr(im,RC[0 if h>24 and s else 1][int(k+t*2.3+ph)%8],x,y)
    for i,(p,u,k,ph) in enumerate(CB):
        if (i*.618)%1>down:continue
        q=(p+tr/330.)%1;b=BR[int(q*39)]
        if b[0]<300:M.spr(im,RC[2][int(k+t*2.3+ph)%8],b[0]-u*5*.6,b[1]+u*5*.8)
    return im
def win(im,y0):y0=int(cl(y0,0,240));return im[y0:y0+520]
CK=(118+44,YP-28)                                           # where the cap split
def wire(im,k):
    """a steel guide wire creeps down the lumen"""
    if k<=0:return
    y1=int(lp(-10,470,cl(k)));o=PI['mid'];P=[(o['mc'][int(cl(y,0,759))]+2.0*math.sin(y/21.)+(7*math.sin((y-y1+26)/9.) if y>y1-26 else 0),y) for y in range(-4,y1+1,4)]
    if len(P)<2:return
    P=np.array(P).round().astype(np.int32);cv2.polylines(im,[P+[5,6]],False,(30,4,16),3)
    for w_,cc in((5,(10,14,24)),(3,(140,158,176)),(1,(244,250,255))):cv2.polylines(im,[P],False,cc,w_)
BO=PI['inf'][0];_bm=BO['dev'];_ys=np.flatnonzero(_bm.any(1))
def shaft(im,y1):
    o=PI['mid'];P=np.array([(o['mc'][int(cl(y,0,759))]+2.0*math.sin(y/21.),y) for y in range(-4,int(y1)+1,4)]).round().astype(np.int32)
    if len(P)<2:return
    for d,w_,cc in(((5,6),6,(30,4,16)),((0,0),8,(8,24,44)),((0,0),6,(46,120,186)),((-1,0),2,(176,220,250))):cv2.polylines(im,[P+list(d)],False,cc,w_)
def balloon(im,q):
    """the folded balloon with the stent on it rides down the wire, q 0..1"""
    dy=int(lp(-330,0,q));k=np.zeros_like(_bm);s=slice(max(0,_ys[0]+dy),max(0,_ys[-1]+1+dy));n=s.stop-s.start
    shaft(im,_ys[0]+dy+2)
    if n>0:a=_bm[_ys[-1]+1-n:_ys[-1]+1];sub=im[s];sub[a]=BO['a'][_ys[-1]+1-n:_ys[-1]+1][a]
def drugs(im,t,u,n=34):
    """clot-busting drug: green grains wash down and bite the clot"""
    r=np.random.default_rng(6)
    for i in range(n):
        v=r.uniform(300,420);y=-20-r.uniform(0,300)+u*v;x0=r.uniform(-1,1);yi=int(cl(y,0,759));o=PI['cl'][-1];lim=lp(128,300,ss(u,.45,1.25))+r.uniform(-16,16)
        if u<1.25:y=min(y,lim+2*math.sin(t*20+i))
        if y<-8 or y>620:continue
        yi=int(cl(y,0,759));x=PI['mid']['mc'][yi]+x0*max(3,PI['mid']['mh'][yi]-7);M.spr(im,DRUG[i%3],x,y)
# ---------------------------------------------- the cell
def _plan():
    r=np.random.default_rng(12);B=[];
    for i,(x,y) in enumerate(BHOME):
        h=min(HOLES,key=lambda q:abs(q[0]-y)+.0*x);d=math.hypot(x-112,(y-h[0])*1.3);B.append([d+r.uniform(0,50),x,y,h[0]+r.uniform(-7,7),r.uniform(0,6.3),r.uniform(18,66)])
    B.sort();return B
BP=_plan()
def cellim(t,dam,out,grey=0.,speed=46.):
    """out(i) -> seconds since bead i let go (<0 still held)"""
    if dam<=0:im=CE['ok']['a'].copy()
    else:
        o=CE['dam'][min(2,int(dam*2.99))];im=dither(o['a'],o['b'],grey)
    for i in range(26):                                      # red cells in the little vessel
        x=8+((i*37)%56);y=(i*61+t*(58+(i*13)%18))%560-20;x=min(x,60);M.spr(im,RC[i%2][int(i+t*2)%8],x,y)
    for i,(d,x,y,hy,ph,bx) in enumerate(BP):
        s=out(i);k=2 if False else 1
        if s<0:px,py=x+.8*math.sin(t*5+ph),y+.8*math.cos(t*4+ph)
        else:
            m0=float(mx(hy));P=[(x,y),(lp(x,m0,.55),lp(y,hy,.8)),(m0,hy),(float(vx(hy))-4,hy+3),(bx,hy+22)];q=np.array(P);l=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];D=s*speed
            if D<l[-1]:px,py=np.interp(D,l,q[:,0])+1.6*math.sin(t*6+ph),np.interp(D,l,q[:,1])+1.6*math.cos(t*5+ph)
            else:px,py=bx+2*math.sin(t*3+ph),(hy+22+(D-l[-1])*1.35)
            if py>530:continue
        M.spr(im,BEAD[k],px,py)
    return im
# ---------------------------------------------- the lab
def _lab():
    im=bgd('0a1e2c 10303e 184856 246670 348a8c',21,(150,220,150)).astype(np.uint8);r=np.random.default_rng(2)
    a,m,_=tube(0,0.)
    for x in(6,60,240,294):
        q=im.copy();stick(q,a,m,x,250,.92,0,False);g=(q*.42+np.array([6,22,30])).astype(np.uint8);k=(q!=im).any(-1);im[k]=g[k]
    im[356:372]=(16,40,48);im[356:359]=(92,170,164);im[372:]=(im[372:]*.7).astype(np.uint8);im[172:186]=(20,50,58);im[172:175]=(92,170,164);return im
LAB=_lab()
def lab(t,n,sweep=None,x=150,y=262,sc=1.12,im=None):
    im=LAB.copy() if im is None else im;a,m,P=tube(n,t);stick(im,a,m,x,y,sc)
    P=[(x+(p-TW/2)*sc,y+(q-TH_/2)*sc) for p,q in P]
    if sweep is not None and 0<sweep<1:
        yy=int(lp(y-52,y+58,sweep));k=np.zeros((H,W),bool);k[yy-9:yy+10,int(x-34*sc):int(x+34*sc)]=True;k&=TL[:H]<.55;im[k]=np.clip(im[k]*.5+np.array([120,255,220])*.5,0,255).astype(np.uint8);im[yy-1:yy+1,int(x-40*sc):int(x+40*sc)]=(220,255,244)
    return im,P
# ---------------------------------------------- the trolley
def wide(t,dx=0.,run=0.,shx=0.,light=1.):
    im=np.roll(WIDE[0]['im'],-int(run)%300 if run else 0,1).copy()
    if run:
        for i in range(16):
            y=30+(i*53)%430;x=int((i*97-run*2.2)%420)-80;l=40+(i*17)%50;im[y:y+2,max(0,x):max(0,x+l)]=np.clip(im[y:y+2,max(0,x):max(0,x+l)].astype(int)+60,0,255).astype(np.uint8)
    d=WIDE[1+int(t*3.2)%4];x0=int(dx);sh=((X-150-x0)/118.)**2+((Y-442)/9.)**2<1;k=sh&(TL[:H]<.6);im[k]=(im[k]*.5).astype(np.uint8);m=np.roll(d['m'],x0,1);a=np.roll(d['im'],x0,1)
    if x0>0:m[:,:x0]=False
    elif x0<0:m[:,x0:]=False
    im[m]=a[m];return im,(d['pts']['chest'][0]+x0,d['pts']['chest'][1])
def sharp(v,x,y,s,ok=True):
    """a shield: is it safe?"""
    P=np.array([(-15,-17),(0,-22),(15,-17),(15,0),(9,14),(0,21),(-9,14),(-15,0)])*s+[x,y];Q=[P.round().astype(np.int32)];cv2.fillPoly(v,[Q[0]+[2,4]],(8,10,14));cv2.fillPoly(v,Q,(38,186,120) if ok else (90,110,120));cv2.polylines(v,Q,True,(255,255,255),3);cv2.polylines(v,Q,True,(18,16,24),1);cv2.polylines(v,[np.array([(x-7*s,y),(x-2*s,y+6*s),(x+8*s,y-7*s)]).round().astype(np.int32)],False,(255,255,255),max(2,int(3*s)))
# ---------------------------------------------- the film
def hook(t):
    im,p=bust(t);k=ss(t,c['attack']-.12,c['attack']+.12);pain(im,p,t,.25+.75*k,30)
    if t>c['attack']:rings(im,*p['chest'],t-c['attack'])
    h=t-c['how'];sh=[a+b for a,b in zip(shake(t-.27,5),shake(t-c['attack'],6))]
    v,_=view(im,*[a+b for a,b in zip(keys(t,[(0,(140,258,1.12)),(c['how']-.02,(140,250,1.16)),(c['how']+.22,(112,205,1.72)),(c['forty'],(112,203,1.80))]),(*sh,0))]);return v,k
def frame(t):
    t=float(t)
    if t>=END:return cuts(frame0(t-END),t,C,[END])
    return frame0(t)
def frame0(t):
    if t<c['forty']:                                          # 1 two results, one man
        v,k=hook(t)
        if t<c['how']+.1:
            o=v.copy();props(v,t,0.,k,2,k*(.62+.38*math.sin(t*8)))
        LB(v,t,.03,c['having']-.05,'HIS BLOOD TEST','IS NORMAL',None,GRN);LB(v,t,c['having'],c['how']-.05,"HE'S HAVING",'A HEART ATTACK',None,RED);LB(v,t,c['how'],c['forty']-.04,'HOW?','',None,RED)
        return v
    if t<c['go']:                                             # 2 something heavy
        a,s,g=c['forty'],c['sat'],c['got'];im=dropim(t);sh=shake(t-s,11);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(168,232,1.16)),(c['heavy'],(160,240,1.12)),(s+.1,(150,250,1.14)),(g,(150,256,1.26)),(c['go'],(140,258,1.40))]),(*sh,0))])
        LB(v,t,a+.05,c['heavy']-.04,'40 MINUTES AGO','',None,GOLD);LB(v,t,c['heavy'],g-.04,'SOMETHING HEAVY','SAT ON HIS CHEST');LB(v,t,g,c['go']-.05,"IT HASN'T",'GOT UP');return v
    if t<c['crack']-.0:                                       # 3 in
        a=c['go'];b=a+.46;d=b+.24
        if t<b:im=heart(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(170,250,1.5))]))
        elif t<d:im=heartzoom(t);v,p=view(im,*keys(t,[(b,(164,220,1.3)),(d,(172,200,5.2))]))
        else:im=win(artery(t,PI['ok'],t*110),0);v,p=view(im,*keys(t,[(d,(140,230,1.9)),(d+.3,(142,238,1.16)),(c['crack'],(146,236,1.2))]))
        LB(v,t,a+.02,c['crack']-.05,'GO INTO','THE ARTERY',None,BLU);return v
    if t<c['cell']:                                           # 4 crack, clot, the muscle beyond
        k,o,b=c['crack'],c['clot'],c['beyond'];q=(t-k-.06)/.055;l=ss(t,o+.05,b-.05)
        if q<0:S_=PI['ok']
        elif q<2:S_=PI['cr'][int(q)]
        else:S_=PI['cr'][2]
        if t>o+.05:S_=PI['cl'][min(7,int(l*7.99))]
        dn=1-ss(t,o+.4,b+.1)*.93;tr=lp(110*t,110*(o+.5)+40*(t-o-.5),ss(t,o+.4,b));du=ss(t,b-.1,c['cell']-.55);im=artery(t,S_,tr,du,74,dn)
        if .06<t-k<.7:
            for i in range(9):s=(t-k-.06);x=CK[0]-6-s*70*(.4+.6*abs(math.sin(i*2.3)));y=CK[1]+(i-4)*4+s*120*(.3+.1*i);_b(im,x,y,2.4,hx('845616 dcb658 fff6d0'),(60,34,8)) if S_['L'][int(cl(y,0,759)),int(cl(x,0,299))] else None
        y0=lp(0,240,ss(t,b-.02,b+.85));sh=shake(t-k-.06,8);v,p=view(win(im,y0),*[i+j for i,j in zip(keys(t,[(k,(148,236,1.25)),(k+.2,(150,206,2.0)),(o-.05,(150,208,2.08)),(o+.5,(142,226,1.45)),(b,(144,230,1.22)),(b+.8,(172,238,1.12)),(c['cell'],(196,250,1.5))]),(*sh,0))])
        if t>k+.06 and t-k<.36:
            x,y=p(CK[0]-4,CK[1])
            for g in np.arange(8)*.785+.3:s=t-k-.06;cv2.line(v,(int(x+math.cos(g)*(16+90*s)),int(y+math.sin(g)*(16+90*s))),(int(x+math.cos(g)*(28+130*s)),int(y+math.sin(g)*(28+130*s))),(255,236,170),2)
        LB(v,t,k,o-.04,'A CRACK','IN THE WALL',p(CK[0]-2,CK[1]) if t>k+.15 else None);LB(v,t,o,b-.04,'A CLOT','ON TOP',p(110,int(YP)-4) if t>o+.45 else None);LB(v,t,b,c['cell']-.05,'THE MUSCLE BEYOND','IS STARVING',p(236,520-y0) if t>b+.75 else None,BLU);return v
    if t<c['test']:                                           # 5 one cell, 6 the leak
        a,tr,o,dm,lk,i_,tm=[c[k] for k in('cell','trop','only','damaged','leak','into','time')];dam=ss(t,dm,dm+.30)
        out=lambda i:t-(lk+i*.17) if i<15 else -1
        im=cellim(t,dam if t>dm else 0,out,.80*ss(t,dm,dm+.6))
        v,p=view(im,*keys(t,[(a,(216,238,3.4)),(a+.45,(168,250,1.35)),(c['packed'],(160,250,1.14)),(tr,(196,226,1.6)),(tr+.4,(206,214,2.0)),(o,(206,214,2.05)),(o+.3,(150,250,1.16)),(dm,(138,240,1.26)),(lk+.1,(112,256,1.62)),(i_+.5,(96,262,1.62)),(tm,(100,262,1.45)),(c['test'],(110,258,1.22))]))
        if tr-.05<t<o:
            u=(t-tr)*1.6%1
            for (x,y) in [b for b in BHOME if 150<b[0]<250 and 130<b[1]<300]:
                X0,Y0=p(x,y);r=int(9+3*math.sin(t*7));cv2.circle(v,(X0,Y0),r+3,(255,236,150),1) if 0<X0<VW and 0<Y0<VH else None
        if t>tm:bars(v,t,tm)
        bx=p(162+float(0),218)
        LB(v,t,a+.02,c['packed']-.04,'ONE HEART','MUSCLE CELL',None,BLU);LB(v,t,c['packed'],tr-.04,'IT IS PACKED','WITH A PROTEIN',None,GOLD);LB(v,t,tr,o-.04,'TROPONIN','',p(190,194) if t>tr+.35 else None,GOLD);LB(v,t,o,lk-.04,'ONLY WHEN IT IS','DAMAGED');LB(v,t,lk,i_-.04,'DOES IT LEAK OUT','',None,GOLD);LB(v,t,i_,tm-.04,'INTO THE BLOOD','',p(48,300) if t>i_+.3 else None);LB(v,t,tm,c['test']-.05,'THAT TAKES TIME','',None,GOLD);return v
    if t<c['but']:                                            # 7 the blood test counts wreckage
        a,b=c['test'],c['isnt'];n=2;sw=((t-a-.15)/.75)%1.35;im,P=lab(t,n,sw);v,p=view(im,*keys(t,[(a,(150,262,1.45)),(a+.4,(150,250,1.14)),(b,(150,250,1.2)),(b+.35,(150,240,1.75)),(c['but'],(150,240,1.85))]))
        for i,(x,y) in enumerate(P):
            q=t-a-.55-.4*i
            if q>0:X0,Y0=p(x,y);cv2.circle(v,(X0,Y0),int(lp(34,14,ss(q,0,.18))),(18,60,60),4);cv2.circle(v,(X0,Y0),int(lp(34,14,ss(q,0,.18))),(236,255,240),2)
        bars(v,t);LB(v,t,a+.02,b-.04,'THE BLOOD TEST','COUNTS WRECKAGE',None,GOLD);LB(v,t,b,c['but']-.05,"THERE ISN'T MUCH",'TO COUNT YET',None,GRN);return v
    if t<c['his']:                                            # 8 electricity
        a,e,s,g,m=[c[k] for k in('but','elec','starve','signal','mins')];du=ss(t,s,s+1.0);k=ss(t,g+.25,m+.35);im=heart(t,du,True);v,p=view(im,*keys(t,[(a,(150,264,1.5)),(a+.4,(150,262,1.18)),(s,(154,270,1.22)),(s+.8,(166,282,1.42)),(c['his'],(160,276,1.30))]))
        u=ss(t,s+.2,s+.4)
        if u>0:                                               # live tracing under the heart
            q=paper(242,66,[52],k,t*92*BPM-.18*92,92,40,k);yy=int(lp(520,298,u));h_=min(66,VH-yy)
            if h_>0:v[max(0,yy-2):yy+h_+2,12:258]=(16,18,26);v[yy:yy+h_,14:256]=q[:h_]
        bars(v,t);LB(v,t,a+.02,e-.04,'THE HEART HAS','A FASTER ALARM',None,GOLD);LB(v,t,e,s-.04,'ELECTRICITY','',None,GOLD);LB(v,t,s,g-.04,'STARVE THE MUSCLE','',p(212,318) if s+.3<t and u<.05 else None,BLU);LB(v,t,g,m-.05,'ITS SIGNAL','CHANGES');LB(v,t,m,c['his']-.05,'WITHIN MINUTES','');return v
    if t<c['home']:                                           # 9 the paper: ST lifted
        a,s,l,st=c['his'],c['stretch'],c['lifted'],c['st'];k=ss(t,l-.05,l+.28);up=lp(70,320,ss(t,a-.1,s-.1));gl=ss(t,s+.35,s+.6)
        im=np.zeros((H,W,3),np.uint8);off=-30.;q=paper(W,H,[196,284,372],k,off,150.,62,gl*(.7+.3*math.sin(t*7)),up,None,3);im[:]=q
        z=keys(t,[(a,(150,262,1.12)),(s,(150,262,1.14)),(s+.45,(110,280,1.95)),(l,(110,280,2.0)),(st,(110,280,2.0)),(st+.4,(150,262,1.14)),(c['home'],(150,262,1.12))]);v,p=view(im,*z)
        if t<s:
            for i,n in enumerate(('V2','V3','V4')):txt(v,p(34,(196,284,372)[i]-66),n,VT(32),(24,92,90))
        if t>s+.35:                                           # the flat line it should have kept to
            for yb in(196,284,372):
                for x in range(16,300,12):
                    X0,Y0=p(x,yb+1);cv2.line(v,(X0,Y0),(X0+8,Y0),(40,120,210),2)
            if k>.1:
                for yb,am in((196,1.),(284,.82),(372,1.12)):
                    for x in(-off+0,):
                        for j in range(0,3):
                            xc=(j+.45)*150-off-180+0
                            xc=(j*150)+.455*150-off
                            if xc<300:X0,Y0=p(xc,yb-5);h=int((.50*62*am*k-7)*z[2]);arrow(v,X0,Y0,0,-1,max(.3,min(1.1,h/24)),(226,30,48)) if h>7 else None
        bars(v,t);LB(v,t,a+.02,s-.04,'ON HIS ECG','',None,GRN);LB(v,t,s,l-.04,'ONE STRETCH','OF THE LINE',None,GOLD);LB(v,t,l,st-.04,'HAS LIFTED','');LB(v,t,st,c['home']-.05,'ST ELEVATION','');return v
    if t<c['line']:                                           # 10 nobody goes home, nobody waits
        a,w=c['home'],c['wait'];im,_=wide(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(w,(150,246,1.17)),(c['line'],(150,248,1.12))]))
        if t<w:
            x_=card(v,t-a-.02,'NORMAL TROPONIN','SEND HIM HOME',100);cross(v,t-a-.62,*x_)
        else:
            u=ss(t,w,w+.13);tile(v,54,98,162,112,u)
            if u>.95:
                q,m,_=tube(2,t);stick(v,q,m,88,154,.33,8);txt(v,(66,95),'2',VT(32),(22,18,30)) if 0 else None;dial(v,160,144,31,(t-w)*1.9);txt(v,(160,193),'TEST 2',VT(32),(22,18,30),'mm')
                cross(v,t-c['wait']-.62,54,98,162,112)
        bars(v,t);LB(v,t,a+.10,w-.04,'NOBODY SENDS','HIM HOME');LB(v,t,w,c['line']-.05,'NOBODY WAITS FOR','A SECOND TEST');return v
    if t<c['wire']:                                           # 11 that line, that pain, go
        a,b,o=c['line'],c['pain'],c['open']
        if t<o:
            u=ss(t,b-.05,b+.14);im=paper(W,H,[250],1.,t*70,150.,96,.7+.3*math.sin(t*7),None,None,3);v,p=view(im,150,lp(236,262,u),1.2);im2,pt=bust(t);pain(im2,pt,t,1.,30);rings(im2,*pt['chest'],((t-b)*1.1)%1*.5) if t>b else None;v2,_=view(im2,136,214,1.13)
            if u>0:yy=np.arange(VH)[:,None];xx=np.arange(VW)[None];cut=lp(VH+40,204,u)+(xx-135)*.12;k=np.broadcast_to(yy>cut,(VH,VW));v=np.roll(v,int(-52*u),0);v[k]=np.roll(v2,98,0)[k];e=np.broadcast_to(np.abs(yy-cut)<4,(VH,VW));v[e]=(18,16,24);e=np.broadcast_to(np.abs(yy-cut)<2,(VH,VW));v[e]=(246,241,226)
        else:
            q=t-o;run=520*q*q*.5/1.0+120*q;im,_=wide(t,6*math.sin(t*9)*0,run);v,p=view(im,150+1.0*math.sin(t*40),lp(268,262,cl(q))+1.2*math.sin(t*31),1.12)
        bars(v,t);LB(v,t,a+.02,b-.04,'THAT LINE','');LB(v,t,b,o-.04,'WITH THAT PAIN','');LB(v,t,o,c['wire']-.05,'OPEN THE ARTERY','NOW',None,GRN);return v
    if t<c['two']:                                            # 12 wire, balloon, stent
        w,b,s=c['wire'],c['ball'],c['stent'];ww=ss(t,w+.04,w+.50);bq=ss(t,b-.30,b+.06);f=ss(t,b+.12,b+.52);out=ss(t,s+.02,s+.24);fl=ss(t,s+.12,s+.4)
        if f<=0:
            S_=PI['cl'][7] if ww<.55 else PI['cl'][4];im=artery(t,S_,t*14,1.,74,.05)
            wire(im,ww)
            if bq>0:balloon(im,bq)
        elif t<s+.04:S_=PI['inf'][min(5,int(f*5.99))];im=artery(t,S_,t*14,1.,74,.05);shaft(im,146);im[S_['dev']]=S_['a'][S_['dev']]
        else:
            S_=PI['st'];im=artery(t,S_,(t-s)*420,1-ss(t,s+.15,c['two']-.05),74,fl,fl)
            if out<1:balloon(im,1-1.*out) if out>0 else None
        v,p=view(win(im,lp(0,80,ss(t,s+.3,c['two']-.1))),*keys(t,[(w,(142,230,1.14)),(b,(142,226,1.42)),(b+.5,(142,224,1.62)),(s+.1,(142,224,1.62)),(s+.3,(150,226,1.14)),(c['two'],(150,244,1.12))]))
        bars(v,t);LB(v,t,w+.0,b-.04,'A WIRE','',None,BLU);LB(v,t,b,s-.04,'A BALLOON','',None,BLU);LB(v,t,s,c['two']-.05,'A STENT','',None,GRN);return v
    if t<c['night']:                                          # 13 too far: the drug
        a,d,s=c['two'],c['drug'],c['safe']
        if t<d:
            im,_=wide(t);im=(im*.80).astype(np.uint8);v,p=view(im,150,272,1.12);u=ss(t,a+.02,a+.16);tile(v,45,96,180,150,u);h=lp(0,2.55,ss(t,a+.18,d-.12))
            if u>.95:
                dial(v,135,160,44,h%1,((h if h<1 else 1)*0,h/12) if False else None,hour=.25+h/12);cv2.ellipse(v,(135,160),(36,36),-90,int(90),int(90+30*min(h,2)),(120,206,170),7)
                if h>2:cv2.ellipse(v,(135,160),(36,36),-90,150,int(90+30*h),(232,52,66),7)
                txt(v,(135,226),'OVER 2 HOURS' if h>2 else ('1 HOUR' if h>1 else '...'),VT(32),(206,30,48) if h>2 else (22,18,30),'mm')
        else:
            u=t-d;l=1-.92*ss(u,.55,1.70);j=max(0,int(round(l*7)));im=artery(t,PI['cl'][j],t*14+max(0,u-1.0)*90,1-.75*ss(u,1.1,2.),74,ss(u,1.0,1.7),1.);drugs(im,t,u);v,p=view(win(im,0),*keys(t,[(d,(142,196,1.3)),(s,(142,220,1.45)),(c['night'],(146,232,1.2))]))
            if t>s:k=ss(t,s,s+.14);sharp(v,216,136,1.25*k+.25*math.sin(math.pi*cl((t-s)/.24)))
        bars(v,t);LB(v,t,a+.02,d-.04,"CAN'T BE DONE",'WITHIN 2 HOURS?');LB(v,t,d,s-.04,'A CLOT BUSTING','DRUG',None,GRN);LB(v,t,s,c['night']-.05,"IF IT'S SAFE",'',None,GRN);return v
    if t<c['wasnt']:                                          # 14 tonight
        a,h=c['night'],c['high'];im,p_=bust(t,True);n=int(lp(3,46,ss(t,a+.35,h+.15)));q,m,_=tube(n,t);v,p=view(im,*keys(t,[(a,(140,250,1.12)),(c['wasnt'],(140,244,1.18))]))
        stick(v,q,m,210,205,.80,-3)
        cv2.circle(v,(152,118),15,(20,24,50),-1);cv2.circle(v,(152,118),13,(250,232,160),-1);cv2.circle(v,(158,114),11,(20,24,50),-1)
        bars(v,t,None,True);LB(v,t,a+.02,c['night']+.52,'TONIGHT','',None,GOLD);LB(v,t,c['night']+.56,c['wasnt']-.05,'HIS TROPONIN','WILL BE HIGH',None,GOLD);return v
    a,b=c['wasnt'],c['early'];im,P=lab(t,2,None);u=ss(t,b,b+.35);v,p=view(im,*keys(t,[(a,(150,250,1.3)),(b,(158,254,1.2)),(END,(164,252,1.14))]))   # 15 not wrong, early
    x,y=p(192,300);k=ss(t,a+.12,a+.26);tick(v,x,y,17,True,k+.2*math.sin(math.pi*cl((t-a-.12)/.24))) if k>0 else None
    if u>0:
        m=lp(400,40,ss(t,b+.05,b+.75));dial(v,int(lp(330,218,u)),132,38,m/60,(0,min(1,m/60)) if m<=60 else None,(255,206,120))
    LB(v,t,a+.02,b-.04,"THE TEST WASN'T",'WRONG',None,GRN);LB(v,t,b,END-.06,'IT WAS EARLY','',None,GOLD);return v
CUT=['forty','go','crack','cell','test','but','his','home','line','open','wire','two','drug','night','wasnt'];CUT.remove('crack');_f=frame
def frame(t):
    t=float(t);return cuts(_f(t),t,C,CUT+[END])
if __name__=='__main__':main('earlynumber',frame,DUR,sys.argv)
