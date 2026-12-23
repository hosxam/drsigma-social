import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
HERE='/home/claude/px/vid/biggerdoor/';_b=kit._b
C,DUR=cues('biggerdoor',dict(stops=('the fear stops',0,-.03),why=('so why',0,-.08),lift1=('lift scarier',0,0),scar=('scarier',0,0),evs=('every single',0,0),week=('week',0,0),meet=('meet his',0,-.10),deep=('deep in',0,-.05),sees=('it sees',0,-.08),rings=('it rings',0,.0),heart=('heart pounding',0,-.08),hands=('hands wet',0,-.08),away=('so he turns',0,-.08),sil=('silence',0,-.04),won=('it feels',0,-.08),
 but=('but the alarm',0,-.08),ran=('we ran',0,-.07),lived=('we lived',0,-.02),must=('so that lift',0,-.03),dang=('dangerous',0,.02),next=('next time',0,-.08),louder=('louder',0,-.05),lobby=('soon its',0,-.08),build=('then the whole',0,-.04),every=('every escape',0,-.08),world=('and his world',0,-.08),ppl=('people say',0,-.08),card=('just stay',0,-.06),kind=('its kind',0,-.0),feeds=('but it feeds',0,-.05),
 what=('what the alarm',0,-.08),end=('the end of',0,-.06),never=('the one he',0,-.05),noth=('nothing happens',0,-.08),slow=('so he goes',0,-.08),ther=('with a therapist',0,-.02),plan=('and a plan',0,-.07),near=('today',0,-.08),nw=('next week',0,-.07),open=('the doors',0,-.0),one=('then one floor',0,-.07),stays=('he stays',0,-.07),ring2=('it rings',2,-.07),bored=('and then it',0,-.04),expo=('thats exposure',0,-.08),forf=('and for a fear',0,-.05),best=('works best',0,0),lift=('the lift was',0,-.08),same=('always the',0,-.03)),tail=1.0)
c=C;A=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
BG,LF,LM,LOW_,HK,MD,DD,EX,BU,HDS,TW,TH=[A(n) for n in('bg','lift','liftm','low','hook','mid','dad','expo','bust','head','town','ther')]
S_,BL,DK,MW,MW2=[A(n) for n in('c_set','c_bell','c_desk','c_men','c_men2')]
TL=np.tile(B8+.5,(80,70));tl=lambda im:TL[:im.shape[0],:im.shape[1]];dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
SZ=sorted({k[0] for k in LF});CYD=0
# the lobby camera of the big canvas, repeated here so that nothing heavy is imported
def _nv(yaw,pitch):y,p=np.radians([yaw,pitch]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
FL=-.915;_R=_nv(-11,8);_c=np.array([.38,FL+1.80,-.4]);pjl=lambda q:(lambda v:(v[0]*118+235,280-v[1]*118))(_R@(np.array(q,float)-_c))
def vw(im,cx,cy,z):
    """camera on a canvas of any size"""
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,max(w/2,w_-w/2));cy=cl(cy,h/2,max(h/2,h_-h/2));M_=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,M_,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ------------------------------------------------ fear: one number runs the dials, the light and the bell
c_=c
F_=[(0,3.),(.12,3.),(.35,8.2),(1.1,7.6),(c['stops']+.35,2.),(c['why'],2.2),(c['scar'],4.6),(c['evs'],6.),(c['week'],8.6),(c['meet'],7.),(c['sees'],3.),(c['rings'],3.4),(c['rings']+.25,7.6),(c['hands'],8.),(c['away']+.4,7.8),(c['sil'],6.2),(c['sil']+.32,1.),(c['but'],1.),(c['must'],2.),(c['dang']+.1,4.2),(c['next'],4.4),(c['next']+.55,7.8),(c['louder']+.2,9.),(c['build']+.5,9.4),(c['every'],8.4),(c['every']+.32,4.),(c['every']+.50,8.9),(c['every']+.84,5.),(c['every']+1.02,9.4),(c['world'],6.),(c['world']+.9,8.),
 (c['ppl'],6.6),(c['feeds'],6.6),(c['feeds']+.7,9.7),(c['what'],8.),(c['noth'],7.),(c['noth']+.5,4.5),(c['slow'],6.),(c['plan'],6.),(c['near'],6.4),(c['near']+.45,8.2),(c['nw']-.05,4.4),(c['open']+.2,4.6),(c['open']+.5,7.4),(c['one'],4.),(c['one']+.4,6.6),(c['stays']+.3,6.2),(c['ring2']+.2,6.6),(c['bored'],5.4),(c['bored']+.8,1.8),(c['expo'],1.6),(c['lift'],1.2),(DUR-.2,1.6),(DUR,3.)]
fear=lambda t:float(np.interp(t,[a for a,_ in F_],[b for _,b in F_]))
def needle(im,x,y,r,f,w=2,col=(30,16,24)):
    a=math.pi*(1-cl(f/10,.03,.97));e=(int(round(x+r*math.cos(a))),int(round(y-r*math.sin(a))));cv2.line(im,(int(round(x)),int(round(y))),e,col,w);cv2.circle(im,(int(round(x)),int(round(y))),max(2,w),(150,30,30),-1)
_gy,_gx=np.mgrid[0:VH,0:VW].astype(float)
def gauge(v,t,t0=.12,x=10,y=24):
    u=ss(t,t0,t0+.2)
    if u<=0:return
    y=int(lp(-60,y,u));f=fear(t);w,h=134,46;hot=f>6.8;cx,cy,r=x+38,y+39,32;a0,b0=max(0,y),max(0,y+h)
    q=v[max(0,y+3):y+h+3,x+3:x+w+3];q[:]=(q*.35).astype(np.uint8);v[max(0,y-2):y+h+2,x-2:x+w+2]=(20,12,14);v[max(0,y-1):y+h+1,x-1:x+w+1]=(238,196,100);v[a0:b0,x:x+w]=(10,30,28) if not hot or int(t*7)%2 else (52,10,16)
    d=np.hypot(_gx-cx,_gy-cy);an=np.degrees(np.arctan2(cy-_gy,_gx-cx));k=(d<r)&(_gy<=cy);s=(slice(max(0,cy-r-2),cy+4),slice(cx-r-2,cx+r+3));V=v[s];D,N,K=d[s],an[s],k[s];V[K]=(250,244,226);g=1-N/180
    for lo,hi,cc in((0,.34,(60,164,120)),(.34,.67,(236,170,46)),(.67,1.01,(216,50,46))):V[K&(D>r*.66)&(D<r*.92)&(g>=lo)&(g<hi)]=cc
    V[K&(D>r*.92)]=(120,72,24);V[K&(D>r*.62)&(np.abs((N%30)-15)>13.6)]=(40,26,30);needle(v,cx,cy,r*.86,f+.18*math.sin(t*23)*(f>5),3)
    txt(v,(x+77,y+22),'FEAR',VT(32),(255,96,84) if hot else (250,240,214),'lm')
# ------------------------------------------------ the lobby
def tint(im,k,col=(1.25,.42,.40)):
    if k<=.01:return im
    return np.clip(im*(1-k*(1-np.array(col))),0,255).astype(np.uint8)
def motes(im,t,n=22,seed=2,col=(255,226,160)):
    r=np.random.default_rng(seed);h,w=im.shape[:2]
    for i in range(n):
        x=(r.uniform(0,w)+9*math.sin(t*.7+i)+t*r.uniform(-8,8))%w;y=(r.uniform(0,h)-t*r.uniform(3,10))%h
        if math.sin(t*2+i*1.7)>-.3:im[int(y),int(x)]=col
def stamp(im,a,m,x,y):
    h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def man(im,p,dx=0,dy=0,shadow=True):
    h,w=p['m'].shape;x,y=int(round(p['at'][0]+dx-w/2)),int(round(p['at'][1]+dy-h/2))
    if shadow and 'foot' in p:
        fx,fy=p['foot'][0]+dx,p['foot'][1]+dy+3;H_,W_=im.shape[:2];s=(slice(max(0,int(fy-14)),min(H_,int(fy+15))),slice(max(0,int(fx-48)),min(W_,int(fx+49))))
        if s[0].stop>s[0].start and s[1].stop>s[1].start:yy,xx=np.mgrid[s];k=((xx-fx)/46)**2+((yy-fy)/12)**2;q=im[s];z=(k<1)&(tl(q)<1.05-k*.9);q[z]=(q[z]*.42).astype(np.uint8)
    stamp(im,p['im'],p['m'],x,y);return x,y
def liftq(im,s,o,f,D=LF,key=None,front=None):
    """lift of height s with the leaves o open; a wipe stands in for the sizes that were not baked half open"""
    if key is None:
        s=min(SZ,key=lambda a:abs(a-s))
        if s==1:o_=min((0,.2,.4,.6,.8,1),key=lambda a:abs(a-o));L=D[(1,o_)] if (1,o_) in D else D[(1.,o_)];L2=None
        else:L=D[(s,0)];L2=D[(s,1)] if o>0 else None
    else:L=D[key];L2=None
    k=L['m'] if front is None else L[front];stamp(im,L['im'],k,L['x'],L['y'])
    if L2 is not None:
        w=L2['m'].shape[1];g=np.abs(np.arange(w)[None]+L2['x']-L2['mid'][0])<o*w*.40;top=(np.arange(L2['m'].shape[0])[:,None]>L2['dr']*1.45);stamp(im,L2['im'],L2['m']&g&top,L2['x'],L2['y'])
    if front!='cab':needle(im,*L['dial'],L['dr']*.80,f,2 if L['dr']<40 else 3)
    return L
def lobby(t,s=1.,o=0.,f=None):
    im=BG['CL'].copy();L=liftq(im,s,o,fear(t) if f is None else f);return im,L
def rings(im,x,y,q,R=120,n=3,col=(255,90,80),w=3):
    for i in range(n):
        p=q-i*.16
        if 0<p<1:cv2.circle(im,(int(x),int(y)),int(8+R*p),(70,6,16),w+2);cv2.circle(im,(int(x),int(y)),int(8+R*p),col,w)
def rrect(v,x0,y0,x1,y1,r,col):
    I=Image.fromarray(v);ImageDraw.Draw(I).rounded_rectangle((x0,y0,x1,y1),r,fill=col);v[:]=np.array(I)
STEP=lambda t,ks:sum(ss(t,k,k+.12) for k in ks)
def grow(t,ks,vals):
    """jumps with a small overshoot"""
    o=vals[0]
    for k,a in zip(ks,vals[1:]):
        if t>=k:q=t-k;o=lp(o,a,min(1,q/.10))+(.09*math.exp(-q*14)*math.sin(q*40) if q>.1 else 0)
    return o
def hook(t):
    s=grow(t,(.95,1.25,1.55),(1.,1.18,1.38,1.6));im,_=lobby(t,s,ss(t,.03,.26) if s<1.05 else 1.)
    if t<.14:p=HK['rec'][0];man(im,p)
    elif t<.50:man(im,HK['rec'][min(5,int((t-.14)/.36*6))])
    elif t<1.02:
        q=(t-.50)/.52;p=HK['run'][int((q*1.6+.15)*10)%10];a=np.array(pjl((lp(-.14,.78,q),0,lp(.48,-.42,q))))-np.array(pjl((0,0,0)));man(im,p,a[0],a[1])
    else:i=min(32,int((t-1.02)*2.3*8));man(im,HK['climb'][i],shadow=False)
    return im
# ------------------------------------------------ see-through head
def headbase(q):
    im=bgd('04141a 08222a 0e343c 164a50 226468',7,(150,190,150));g=ramp(np.clip(q['g']*1.15,0,.99),hx('061a20 0c3038 164c54 26707a 429aa0 74c4c2 b8e8de'),.9);m=q['gm'];im[m]=(im[m]*.2+g[m]*.62).astype(np.uint8);o=dil(m)&~m;im[o]=(130,232,214);b=q['cord'];im[dil(b['m'])]=(6,14,20);im[b['m']]=(b['im'][b['m']]*.6).astype(np.uint8);b=q['brain'];im[dil(b['m'])]=(6,10,18);im[b['m']]=ramp(np.clip((b['im']@np.array([.3,.59,.11]))/255*.86,0,.99),hx('140a22 2c163c 4a2656 6c3c70 94588a ba7ea2 dcaabc'),.9)[b['m']];b=q['hip'];im[b['m']]=(b['im'][b['m']]*np.array([.62,.45,.55])).astype(np.uint8);return im
HB0={k:headbase(q) for k,q in HDS.items()}
def headim(t,k):
    q=HDS[k];im=HB0[k].copy();b=.5+.5*math.sin(t*11)
    for s in('R','L'):
        a=q['am'+s];x,y=q['p'+s];R=30 if k=='head' else 80;d=np.hypot(X_-x,Y_-y);z=(TL[:H,:W]<(.35+.35*b)*np.clip(1.1-d/R,0,1));im[z]=np.clip(im[z]*.45+np.array([255,150,50])*.62,0,255).astype(np.uint8);o=dil(a['m'],3 if k=='head' else 5);im[o]=(40,8,10);im[a['m']]=np.clip(a['im'][a['m']]*(np.array([1.1,.95,.7])+.35*b),0,255).astype(np.uint8)
        rr=(t*1.3)%1;cv2.circle(im,(int(x),int(y)),int((12 if k=='head' else 36)+R*rr),(255,210,120),1 if rr>.5 else 2)
    motes(im,t,20,4,(150,230,220));return im
# ------------------------------------------------ the watch-post
def porthole(im,L_img,cx,cy,z):
    k=S_['glass'];x,y=S_['win'];ys,xs=np.nonzero(k);sx=np.clip((cx+(xs-x)/z).astype(int),0,L_img.shape[1]-1);sy=np.clip((cy+(ys-y)/z).astype(int),0,L_img.shape[0]-1);q=L_img[sy,sx].astype(float);e=np.hypot(xs-x,ys-y)/S_['wr'];q=q*(1.05-.45*e[:,None]**4);h=((xs-x)+(ys-y)>-S_['wr']*.95)&((xs-x)+(ys-y)<-S_['wr']*.72);q[h]=q[h]*.6+100;im[ys,xs]=np.clip(q,0,255).astype(np.uint8)
_bp=np.cumsum([0.]*1);
def post(t,on,k,p,win,red=0.,freq=2.6,t0=0.):
    """on = ringing strength, k = bell size, p = the watchman"""
    im=S_['im'].copy();porthole(im,*win);ph=(t-t0)*freq*2*math.pi;a=33*on*math.sin(ph)
    if on>0:
        x,y=S_['piv'];n=S_['neu'];b=.5+.5*math.sin(ph*2);im[n]=np.clip(im[n]*(1+.9*on*b)+np.array([50,20,0])*on*b,0,255).astype(np.uint8)
        for i in range(4):rr=((t-t0)*1.5+i/4)%1;R=int(40+230*rr);cv2.circle(im,(int(x),int(y+50*k)),R,(255,120,70) if i%2 else (255,196,110),3 if rr<.5 else 2) if rr<.92 else None
    B=BL[(k,min((-33,-22,-11,0,11,22,33),key=lambda q:abs(q-a)))];o=dil(np.pad(B['m'],3));stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([30,10,16],np.uint8),o,B['x']-3,B['y']-3);stamp(im,B['im'],B['m'],B['x'],B['y'])
    x0,y0=B['clap'];hx_,hy=p['at'][0]+p['hand'][0]-p['m'].shape[1]/2,p['at'][1]+p['hand'][1]-p['m'].shape[0]/2
    if on>0:
        P=[bez([(x0,y0),((x0+hx_)/2+14*math.sin(ph+1),(y0+hy)/2),(hx_,hy)],16).astype(np.int32)];cv2.polylines(im,P,False,(40,16,14),5);cv2.polylines(im,P,False,(216,170,110),3);cv2.polylines(im,P,False,(255,226,170),1)
    else:P=[bez([(x0,y0),(x0+4*math.sin(t*2),y0+50),(x0+6+5*math.sin(t*2),y0+94)],12).astype(np.int32)];cv2.polylines(im,P,False,(40,16,14),5);cv2.polylines(im,P,False,(216,170,110),3)
    man(im,p,shadow=False);q=DK['CC'];im[q['m']]=q['im'][q['m']];lamp(im,q['lamp'],t,1.);im=tint(im,red*(.5+.5*math.sin(ph*2)) if on>0 else red);motes(im,t,18,5,(255,190,220));return im
def lamp(im,at,t,s):
    x,y=at;d=np.hypot(X_-x,Y_-y);k=(d<46*s)&(TL[:H,:W]<(.42+.08*math.sin(t*13))*(1-d/(46*s)));im[k]=np.clip(im[k]*.7+np.array([255,190,80])*.45,0,255).astype(np.uint8)
def desk2(t,p,red=0.):
    im=DK['bg2'].copy();man(im,p,shadow=False);q=DK['CL2'];im[q['m']]=q['im'][q['m']];x,y=q['lamp'];
    if 0<x+60:lamp(im,(x,y),t,2.)
    motes(im,t,18,5,(255,190,220));return tint(im,red)
WOPEN=None
def win_lift(t,s,o):im,L=lobby(t,s,o);return im,L['mid'][0],lp(300,L['mid'][1],.3) if s<1.3 else 270,.55 if s<1.3 else .42
# ------------------------------------------------ the ledger
def ledgerbg():
    im=ramp(np.clip(.34+.07*np.sin(Y_*.10+2.2*noise(H,W,50,5)+X_*.012)+.07*noise(H,W,60,6)+.03*noise(H,W,2,7),0,.99),hx('140806 2a120c 46200f 643018 844626 a4623a c4845a'),.9);x0,y0,x1,y1=14,40,286,486;im[y0+8:y1+8,x0+6:x1+8]=(im[y0+8:y1+8,x0+6:x1+8]*.45).astype(np.uint8);im[y0-6:y1+6,x0-6:x1+6]=(30,8,10);im[y0-4:y1+4,x0-4:x1+4]=(140,34,26);v=.80+.05*noise(H,W,40,8)+.03*noise(H,W,3,9)-.20*np.exp(-((X_-x0)/16.)**2)-.10*np.exp(-((X_-x1)/9.)**2);p=ramp(np.clip(v,0,.99),hx('5a4028 8a6a46 b4946a d8bc92 eed8b2 f8ead0 fdf6e6'),.9);im[y0:y1,x0:x1]=p[y0:y1,x0:x1]
    for y in range(110,470,46):im[y:y+1,x0+10:x1-8]=(176,150,150)
    im[y0:y1,x0+34:x0+35]=(214,110,100);return im
LEDG=ledgerbg()
def puthand(v,d,x,y,sc,at,rot=0.,tn=None):
    A_=cv2.getRotationMatrix2D(at,rot,sc);A_[0,2]+=x-at[0];A_[1,2]+=y-at[1];a=cv2.warpAffine(d['im'],A_,(v.shape[1],v.shape[0]),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A_,(v.shape[1],v.shape[0]),flags=0)>0;s=np.roll(np.roll(m,9,0),7,1);v[s&~m]=(v[s&~m]*.55).astype(np.uint8);v[dil(m)]=(24,8,12);v[m]=a[m]
import film3
SKH=(hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda')*.52+hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4')*.48).astype(np.uint8)
def _pen():
    d=pickle.load(open('/home/claude/px/vid/psacalendar/a/hand.pkl','rb'))['pinch'];im=d['im'].copy();cu=(im.max(-1).astype(int)-im.min(-1)<60)&d['m'];l=(im@np.array([.3,.59,.11]))/255;im[cu]=ramp(np.clip(np.pad(l,0),0,.99),hx('050812 101a32 22345c 3e5a90 7894c4 d8e2f2'),.9)[cu] if l.shape==(H,W) else np.array(hx('050812 101a32 22345c 3e5a90 7894c4 d8e2f2'))[np.clip((l*6).astype(int),0,5)][cu];J=d['J'];return dict(im=im,m=d['m'],at=tuple(float(a) for a in (np.array(J[2][3])+np.array(J[1][3]))/2))
PEN=_pen()
def _palm(n):
    d=pickle.load(open('/home/claude/px/vid/coveredexit/a/hands.pkl','rb'))[n];l=(d['im']@np.array([.3,.59,.11]))/255;h,w=l.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];l=(l-l[d['m']].min())/(np.ptp(l[d['m']])+1e-6);im=SKH[np.clip((l*8.6+.6+b*.8).astype(int),0,9)];return dict(im=im,m=d['m'])
PALM=_palm('open')
INK=(34,26,74)
def scribble(im,s,x,y,k,f=48,col=INK):
    n=int(len(s)*k+.001)
    if n>0:
        for j,ch in enumerate(s[:n]):txt(im,(x+int(VT(f).getlength(s[:j])),y+int(1.6*math.sin(j*2.3+x))),ch,VT(f),col,'ls',None) if 0 else txt(im,(x+int(VT(f).getlength(s[:j])),y+int(1.6*math.sin(j*2.3+x))),ch,VT(f),col,'ls')
    return x+VT(f).getlength(s[:n]),y
def ledger(t):
    im=LEDG.copy();e=(200,430);L=((c['ran'],'WE RAN',58,140),(c['lived'],'WE LIVED',58,188),(c['must'],'THAT LIFT',58,238))
    for a,s,x,y in L:
        k=cl((t-a)/.34)
        if k>0:
            q=scribble(im,s,x,y,k)
            if k<1 or t<a+.6:e=(q[0]+4,q[1]-8+5*math.sin(t*60)*(k<1))
    q=t-c['dang']
    if q>=0:
        z=1+1.2*max(0,1-q/.09);w,h=int(206*z),int(74*z);x,y=152,300;x0,y0,x1,y1=x-w//2,y-h//2,x+w//2,y+h//2;cv2.rectangle(im,(x0,y0),(x1,y1),(196,30,34),6);cv2.rectangle(im,(x0+8,y0+8),(x1-8,y1-8),(196,30,34),2);txt(im,(x,y+2),'DANGER',VT(64 if z<1.2 else 96),(196,30,34),'mm');e=(300,520)
        k=(noise(H,W,2,12)>.9)&(np.abs(im.astype(int)-np.array([196,30,34])).sum(-1)<40);im[k]=(238,216,178)
    im=im if q<0 else tint(im,.25*math.exp(-q*3));return im,e
# ------------------------------------------------ the story in pictures
def sepia(a):g=(a@np.array([.3,.59,.11]))[...,None]/255;return np.clip(np.array([52,30,28])+g*np.array([206,182,140])*1.15,0,255).astype(np.uint8)
def pics():
    o=[];a,_=lobby(0,1.,0.,2);man(a,HK['rec'][0]);o.append(a);a,_=lobby(0,1.,1.,8.5);man(a,HK['rec'][3]);o.append(a);a,_=lobby(0,1.,1.,5);p=HK['run'][3];d=np.array(pjl((.45,0,.1)))-np.array(pjl((0,0,0)));man(a,p,*d);o.append(a);a,_=lobby(0,1.,1.,1.);man(a,EX['near'][0]);o.append(a);return [vw(a,x,390,1.4)[0][40:400,20:250] for a,x in zip(o,(170,170,220,170))]
PIC=pics();PS=(118,150)
def panel(im,a,x,y,col=0.,w=118,h=150,al=1.):
    a=cv2.resize(a,(w,h),interpolation=0);s=sepia(a);a=np.where((np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<col)[...,None],a,s);r=im[y:y+h,x:x+w];k=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<al;im[y-3:y+h+3,x-3:x+w+3]=(60,34,30);r=im[y:y+h,x:x+w];r[:]=(232,210,172);r[k]=a[k]
def story(t):
    im=LEDG.copy();im[100:470,24:276]=LEDG[60:61,150:151];n=noise(H,W,30,8);k=(Y_>100)&(Y_<470)&(X_>24)&(X_<276);im[k]=np.clip(im[k]+n[k][:,None]*7,0,255).astype(np.uint8)
    for i,(x,y) in enumerate(((28,96),(156,96),(28,262))):panel(im,PIC[i],x,y)
    q=t-c['noth'];x,y=156,262
    if q<0:
        im[y-3:y+153,x-3:x+121]=(60,34,30);im[y:y+150,x:x+118]=(236,216,180);b=.5+.5*math.sin(t*8);col=(196,30,34) if b>.3 else (150,60,50);txt(im,(x+59,y+76),'?',VT(96),col,'mm')
    else:panel(im,PIC[3],x,y,col=ss(q,.25,.7),al=ss(q,0,.25)+.01)
    return im
# ------------------------------------------------ house, city
def housef(t):
    q=TW['C5'];im=q['im'].copy();o=TW['C5cab'];im[o['m']]=o['im'][o['m']];P=q['P'];y=P[...,1];x=np.abs(P[...,0]);R=lp(0,3.6,ss(t,c['lobby'],c['lobby']+.45))+lp(0,13,ss(t,c['build'],c['build']+.75));d=np.maximum(y,0)*1.0+np.where(y<2.5,x*.9,x*.35)+.25*np.sin(y*9+x*7+t*9);lim=y<(2.45 if t<c['build'] else 99);k=q['m']&~q['street']&lim&(d<R);f=.62+.22*math.sin(t*12);z=k&(TL[:H,:W]<1.2);im[z]=np.clip(im[z]*np.array([1.05,.42,.40])+np.array([84*f,4,10]),0,255).astype(np.uint8);e=k&(d>R-.35);im[e]=(255,190,120)
    x,y=TW['C5org'];rings(im,x,y-26,((t-c['lobby'])*1.1)%1.2,150,2,(255,130,90),2);motes(im,t,14,6,(200,210,255));return im
def cityf(t):
    q=TW['city'];P=q['P'];r=np.hypot(P[...,0],P[...,2]);R=lp(24,3.4,ss(t,c['world']+.05,c['world']+.95)**.8);im=q['im'].copy();n=.6*np.sin(P[...,0]*1.7)+.6*np.sin(P[...,2]*2.1);k=r+n>R;g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.20,.24,.38]);im[k]=np.clip(g+np.array([6,8,20]),0,255).astype(np.uint8)[k];e=(np.abs(r+n-R)<.16)&(P[...,1]<.12);im[e]=(240,60,60);k=q['home'];im[k]=np.clip(im[k]*(1.1+.2*math.sin(t*9)),0,255).astype(np.uint8);motes(im,t,12,6,(255,220,150));return im
def section(t):
    q=TW['C1'];im=q['im'].copy();u=ss(t,c['one']+.05,c['stays']-.02);dx,dy=TW['C1up'][0]*u,TW['C1up'][1]*u;o=TW['C1cab'];x,y=TW['C1org'];X0=int(x+dx)
    cv2.line(im,(int(x+2),0),(int(x+dx+2),int(y+dy-190)),(20,14,20),5);cv2.line(im,(int(x+2),0),(int(x+dx+2),int(y+dy-190)),(200,190,190),2)
    stamp(im,o['im'],o['m'],int(round(dx)),int(round(dy)));p=TW['man'][int(t*3)%2];h,w=p['m'].shape;stamp(im,p['im'],p['m'],int(round(p['at'][0]+dx-w/2)),int(round(p['at'][1]+dy-h/2-86)));motes(im,t,14,6);return im,(x+dx,y+dy)
# ------------------------------------------------ a tidy plan
def planf(t):
    im=bgd('0a1c1c 123232 1c4c48 2a6a60 408a7a',9,(150,230,150));q=ss(t,c['plan']-.02,c['plan']+.22);oy=int(lp(300,0,q));x0,y0,x1,y1=30,64+oy,270,500+oy;rrect(im,x0+6,y0+8,x1+8,min(519,y1+8),12,(6,16,18));rrect(im,x0-2,y0-2,x1+2,min(519,y1+2),12,(30,12,8));rrect(im,x0,y0,x1,min(519,y1),11,(146,88,46));rrect(im,x0+12,y0+26,x1-12,min(519,y1-10),3,(248,240,220));rrect(im,112,y0-14,188,y0+20,6,(40,24,16));rrect(im,114,y0-12,186,y0+18,6,(226,176,76))
    for i,s in enumerate(('STAND NEAR','DOORS OPEN','ONE FLOOR')):
        a=c['plan']+.12+i*.13;y=y0+78+i*84
        if t<a or y>470:continue
        u=ss(t,a,a+.12);cv2.circle(im,(74,y),int(19*u),(20,100,86),-1);cv2.circle(im,(74,y),int(19*u),(10,40,38),2)
        if u>.6:txt(im,(75,y+1),str(i+1),VT(32),(255,250,232),'mm');txt(im,(104,y+1),s,VT(32),(30,24,40),'lm')
        if y+42<510:im[y+40:y+42,56:244]=(206,190,164)
    return im
def therapist(im,t,dx,fx=1.0,key='CL',dy=0.):
    p=TH[key][(0,1,0,2,0,3)[int(t*2.6)%6]];h,w=p['m'].shape;x,y=pjl((dx,FL,.35));hh=.915*118*.99;stamp_sh(im,x,y+2);stamp(im,p['im'],p['m'],int(x-w/2),int(y-h/2-hh+dy))
def stamp_sh(im,fx,fy):
    s=(slice(max(0,int(fy-12)),int(fy+13)),slice(max(0,int(fx-40)),int(fx+41)));q=im[s];yy,xx=np.mgrid[0:q.shape[0],0:q.shape[1]];k=((xx-40)/38)**2+((yy-12)/11)**2;z=(k<1)&(tl(q)<1.05-k*.9);q[z]=(q[z]*.42).astype(np.uint8)
WALKSPOT=(-.34,.36)
def cabin(t,i,o=1.):
    im=BG['MID'].copy();liftq(im,1,1,fear(t),LM,('MID',1.));p=EX['cabm'][i];man(im,p,shadow=False)
    K=min((0,.35,.7,1.),key=lambda a:abs(a-o));liftq(im,1,K,fear(t),LM,('MID',K),'fr');return im
def blurbg(a,k):
    b=cv2.resize(a[90:380,30:200],(W,H),interpolation=1);b=cv2.GaussianBlur(b,(0,0),7).astype(float)*np.array(k);return np.clip(np.floor(b/14+TL[:H,:W,None]*.95)*14,0,255).astype(np.uint8)
_m0,_=lobby(0,1.,1.,8);WARM=blurbg(_m0,(1.35,1.15,.75));REDB=blurbg(_m0,(1.15,.42,.42))
def curve(v,t,t0,t1):
    """fear over the visits: every peak a little lower; no numbers"""
    x0,y0,w,h=12,30,246,112;v[y0+4:y0+h+4,x0+4:x0+w+4]=(v[y0+4:y0+h+4,x0+4:x0+w+4]*.35).astype(np.uint8);v[y0-2:y0+h+2,x0-2:x0+w+2]=(238,196,100);v[y0:y0+h,x0:x0+w]=(8,28,28);v[y0+h-16:y0+h-15,x0+8:x0+w-8]=(70,120,112);txt(v,(x0+w-66,y0+2),'FEAR',VT(32),(250,240,214));n=int((w-20)*cl((t-t0)/(t1-t0)));P=[]
    for i in range(w-20):
        u=i/(w-20)*4;k=int(u);z=u-k;a=(66,50,34,18)[min(3,k)];P.append((x0+10+i,int(y0+h-18-a*(z/.28 if z<.28 else math.exp(-(z-.28)*4.2))**1.)))
    if n>2:
        q=np.array(P[:n],np.int32);cv2.polylines(v,[q],False,(60,16,20),6);[cv2.line(v,P[i],P[i+1],((236,70,62),(240,150,50),(236,206,80),(90,220,160))[min(3,int(i/(w-20)*4))],3) for i in range(n-1)];cv2.circle(v,P[n-1],5,(255,250,230),-1)
    return 4*cl((t-t0)/(t1-t0))
def lbl(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b]-.04 if isinstance(b,str) else b),s1,s2,ptr,acc,y)
def frame(t):
    t=float(t);g=True;f=fear(t)
    if t<c['why']:
        im=hook(t);im=tint(im,.30*ss(t,.1,.35)*(1-ss(t,c['stops']-.1,c['stops']+.3)));motes(im,t);d=shake(t-.13,6)
        for k in(.95,1.25,1.55):
            if t>k:d=shake(t-k,5)
        v,p=vw(im,*[a+b for a,b in zip(keys(t,[(0,(170,350,1.22)),(.30,(172,350,1.26)),(.95,(262,322,1.12)),(1.25,(262,318,1.10)),(1.8,(246,280,.88)),(c['why'],(246,280,.87))]),(*d,0))]);lbl(v,t,.12,c['stops']-.05,'HE TAKES','THE STAIRS',None,GOLD);lbl(v,t,'stops','why','THE FEAR STOPS','',None,GRN)
    elif t<c['meet']:
        ks=[c['lift1'],c['scar'],c['evs'],c['evs']+.32,c['week']];n=sum(t>=k for k in ks);q=LOW_['bg'][n];im=q['im'].copy();needle(im,*q['dial'],q['dr']*.8,f,3);im=tint(im,.10*n);man(im,LOW_['man'][min(2,n//2)]);motes(im,t);d=(0,0)
        for k in ks:
            if t>=k:d=shake(t-k,7)
        z=1.12+.03*max([math.exp(-(t-k)*9) for k in ks if t>=k]+[0]);v,p=vw(im,150+d[0],lp(282,250,n/5)+d[1],z);lbl(v,t,'why','meet','SO WHY DOES IT','GET SCARIER?')
        if n>=4 and int(t*7)%2:edge(v,(224,40,46))
    elif t<c['sees']:
        a,e=c['deep']+.10,c['sees']
        if t<a:im=headim(t,'head');v,p=vw(im,*keys(t,[(c['meet'],(150,230,1.12)),(c['meet']+.7,(148,215,1.18)),(a,(140,150,2.6))]))
        else:im=headim(t,'close');v,p=vw(im,*keys(t,[(a,(152,262,1.12)),(e-.32,(140,270,1.3)),(e,(HDS['close']['pL'][0],HDS['close']['pL'][1],7.))]))
        lbl(v,t,'meet','deep','MEET HIS ALARM','',None,GOLD);k='head' if t<a else 'close';lbl(v,t,'deep',c['sees']-.25,'DEEP IN','THE BRAIN',p(*HDS[k]['pL']) if t>a+.1 else None,GOLD)
    elif t<c['heart']:
        r=c['rings'];wi=win_lift(t,1.,ss(t,c['sees']+.35,r-.1))
        if t<r:im=post(t,0,1.,MW['look'][min(3,int((t-c['sees'])/.45*4))],wi)
        else:ph=((t-r)*2.6)%1;im=post(t,min(1,(t-r)*7),1.,MW['ring'][int((.5-.5*math.cos(2*math.pi*ph))*7.9)],wi,.5,2.6,r)
        d=shake(t-r,7);v,p=vw(im,*[a+b for a,b in zip(keys(t,[(c['sees'],(118,240,1.5)),(c['sees']+.3,(118,236,1.42)),(r-.05,(150,235,1.12)),(c['heart'],(152,228,1.14))]),(*d,0))]);lbl(v,t,'sees','rings','IT SEES','THE LIFT',None,GRN);lbl(v,t,'rings','heart','AND IT RINGS')
    elif t<c['hands']:
        q=t-c['heart'];b=(t*2.6)%1;kb=math.exp(-b*4);p_=BU['fear'][int(t*8)%3];im=REDB.copy();e=dil(p_['m']);im[e]=(20,6,12);im[p_['m']]=(p_['im'][p_['m']]*np.array([1.,.74,.74])).astype(np.uint8);R=78*ss(q,0,.18)+6*kb;x,y=152,352;d=np.hypot(X_-x,Y_-y)+3*np.sin(np.arctan2(Y_-y,X_-x)*9);im[d<R+4]=(255,206,130);im[d<R]=(34,8,20);k=d<R;z=k&(TL[:H,:W]<.5*kb+.12);im[z]=(120,20,34);a,m=HB[int(((b+.1)%1)*24)%24];tm=im.copy();s=.43+.03*kb;mm=put(tm,a,m,x-2,y+4,s)&k;im[mm]=tm[mm];rings(im,x,y,b,130,2,(255,120,96),2);v,p=vw(im,150+2*math.sin(t*50)*kb,lp(300,322,ss(q,0,.6)),1.14);lbl(v,t,'heart','hands','HEART POUNDING','',None,RED);
    elif t<c['away']:
        q=t-c['hands'];im=REDB.copy();j=(1.8*math.sin(t*83),1.4*math.sin(t*71));d=PALM;h,w=d['m'].shape;o=dil(np.pad(d['m'],2));k=1.22;x,y=150+j[0],300+j[1]+lp(60,0,ss(q,0,.16));put(im,np.zeros(d['im'].shape,np.uint8)+np.array([30,6,12],np.uint8),dil(d['m']),x+8,y+10,k,0,.6);put(im,np.zeros(d['im'].shape,np.uint8)+np.array([24,8,12],np.uint8),dil(d['m'],5),x,y,k);M_=put(im,(d['im']*np.array([1.,.88,.86])).astype(np.uint8),d['m'],x,y,k);r=np.random.default_rng(5);ys,xs=np.nonzero(cv2.erode(M_.astype(np.uint8),np.ones((13,13))));u=0
        for i in range(60):
            n=int(r.integers(len(ys)));a=q*2.4-.02*i
            if ys[n]>440 or a<=0:continue
            rr=min(1,a)*r.uniform(2.4,6.2);yy=ys[n]+(max(0,q-.35)*r.uniform(30,110) if i%4==0 else 0);X0,Y0=int(xs[n]+j[0]),int(yy);cv2.circle(im,(X0,Y0+1),int(rr+1.6),(96,44,34),-1);cv2.circle(im,(X0,Y0),max(1,int(rr)),(168,214,232),-1);cv2.circle(im,(X0-1,Y0-1),max(0,int(rr*.4)),(255,255,255),-1)
        v,p=vw(im,150,250,1.14);lbl(v,t,'hands','away','HANDS WET','',None,CY)
    elif t<c['won']:
        a=c['away'];im=BG['MID'].copy();o=1-ss(t,a+.5,a+1.1);K=min((0,.35,.7,1.),key=lambda z:abs(z-o));liftq(im,1,K,f,LM,('MID',K));i=int(ss(t,a+.05,a+.72)*8.9);p_=MD['turn'][min(8,i)] if t<c['sil']+.3 else MD['calm'][min(5,int((t-c['sil']-.3)*9))%8];im=tint(im,.55*(1-ss(t,c['sil'],c['sil']+.2)));man(im,p_,shadow=False);motes(im,t);s=ss(t,c['sil'],c['sil']+.25)
        if t<c['sil']:rings(im,205,110,((t*1.8)%1),170,2,(255,110,90),2)
        v,p=vw(im,*keys(t,[(a,(150,250,1.12)),(a+.8,(146,240,1.2)),(c['won'],(140,215,1.32))]));lbl(v,t,'away',c['sil']-.35,'HE TURNS AWAY','',None,GOLD);lbl(v,t,c['sil']-.28,'won','INSTANTLY,','SILENCE',None,GRN)
    elif t<c['but']:
        q=(t-c['won'])/(c['but']-c['won']);im=WARM.copy();p_=BU['calm'][min(5,int(q*7))];e=dil(p_['m']);r=np.hypot(X_-150,Y_-190);k=(TL[:H,:W]<.55*np.exp(-(r/(120+50*q))**2));im[k]=(255,224,140);im[e]=(60,24,14);im[p_['m']]=np.clip(p_['im'][p_['m']]*np.array([1.10,1.02,.84]),0,255).astype(np.uint8);motes(im,t*2.2,46,3,(255,246,200));v,p=vw(im,150,lp(238,226,q),lp(1.25,1.42,q));lbl(v,t,'won','but','IT FEELS','WONDERFUL',None,GRN)
    elif t<c['ran']:
        im=desk2(t,MW2['write'][int(t*5)%4]);v,p=vw(im,*keys(t,[(c['but'],(140,250,1.12)),(c['ran']-.3,(120,300,1.35)),(c['ran'],(108,365,2.6))]));lbl(v,t,'but',c['ran']-.02,'BUT THE ALARM','JUST LEARNED',None,GOLD)
    elif t<c['next']:
        im,e=ledger(t);d=shake(t-c['dang'],7);v,p=vw(im,*[a+b for a,b in zip(keys(t,[(c['ran'],(150,220,1.14)),(c['must'],(150,226,1.12)),(c['next'],(150,250,1.14))]),(*d,0))]);x,y=p(*e)
        if e[0]<290:
            P_=np.array([(x,y),(x+5,y-13),(x+62,y-86),(x+70,y-80),(x+13,y-7)],np.int32);cv2.fillPoly(v,[P_],(30,20,50));cv2.fillPoly(v,[P_[:2].tolist()+[P_[4].tolist()]] if 0 else [np.array([P_[0],P_[1],P_[4]])],(238,196,100));cv2.line(v,tuple(int(q) for q in P_[1]+[2,0]),tuple(int(q) for q in P_[2]+[2,1]),(120,110,170),2);puthand(v,PEN,x+30,y-40,.95,PEN['at'],12)
        lbl(v,t,'ran','lived','"WE RAN..."','',None,GOLD);lbl(v,t,'lived','must','"...WE LIVED"','',None,GRN);lbl(v,t,'must','next','SO THE LIFT MUST','BE DANGEROUS')
    elif t<c['lobby']:
        r=c['next']+.42;k=1.4 if t<c['louder'] else 1.85;wi=win_lift(t,1.38,1.)
        if t<r:im=post(t,0,1.,MW['look'][3],wi)
        else:ph=((t-r)*3.0)%1;im=post(t,min(1,(t-r)*7),k,MW['ring'][int((.5-.5*math.cos(2*math.pi*ph))*7.9)],wi,.5 if k<1.8 else .85,3.0,r)
        d=shake(t-r,6) if t<c['louder'] else shake(t-c['louder'],12);v,p=vw(im,*[a+b for a,b in zip(keys(t,[(c['next'],(140,240,1.12)),(c['louder'],(156,216,1.18)),(c['louder']+.3,(168,190,1.42)),(c['lobby'],(168,190,1.46))]),(*d,0))]);lbl(v,t,'next',c['louder']-.06,'NEXT TIME','',None,GOLD);lbl(v,t,c['louder']-.05,'lobby','IT RINGS','LOUDER')
        if t>c['louder'] and int(t*8)%2:edge(v,(255,60,50))
    elif t<c['every']:
        im=housef(t);v,p=vw(im,*keys(t,[(c['lobby'],(150,425,2.1)),(c['build']-.05,(150,420,2.0)),(c['build']+.55,(150,262,1.10)),(c['every'],(150,260,1.12))]));lbl(v,t,'lobby','build',"SOON IT'S",'THE LOBBY',None,GOLD);lbl(v,t,'build','every','THEN THE','WHOLE BUILDING')
    elif t<c['world']:
        a=c['every'];n=min(2,int((t-a)/.53));q=((t-a)-n*.53)/.53;im,_=lobby(t,(1.28,1.6,2.0)[n]*(1-.10*(1-ss(q,0,.25))),1.);u=.05+.95*q;p_=HK['run'][int((q*1.7+.2*n)*10)%10]
        for h_ in(.16,.08,0):
            x=lp(-.25,1.15,max(0,u-h_));d=np.array(pjl((x,0,lp(.45,.10,u))))-np.array(pjl((0,0,0)));pp=p_ if h_==0 else dict(p_,m=p_['m']&(TL[:p_['m'].shape[0],:p_['m'].shape[1]]<.35))
            man(im,pp,*d,shadow=h_==0)
        im=tint(im,.12+.14*n);d=shake(q*.53,6);v,p=vw(im,lp(190,215,q)+d[0],lp(300,262,n/2)+d[1],(1.14,1.05,.98)[n]);lbl(v,t,'every','world','EVERY ESCAPE','MAKES IT BIGGER')
        if q<.14:flash(v,q*.53+.03)
    elif t<c['ppl']:
        im=cityf(t);v,p=vw(im,*keys(t,[(c['world'],(150,250,1.12)),(c['world']+.7,(150,240,1.35)),(c['ppl'],(150,240,1.75))]));lbl(v,t,'world','ppl','AND HIS WORLD','GETS SMALLER')
    elif t<c['what']:
        a=c['feeds'];im=BG['TWO'].copy();ks=(a+.15,a+.38,a+.61);n=sum(t>=k for k in ks);liftq(im,1,0,f,LM,('TWO',0) if n==0 else ('TWO',(1.12,1.25,1.4)[n-1],0));im=tint(im,.17*n);man(im,DD['son'][int(t*2.2)%4],-14,0);man(im,DD['dad'][int(t*3)%4],16,0);motes(im,t);d=(0,0)
        for k in ks:
            if t>=k:d=shake(t-k,5)
        v,p=vw(im,150+d[0],lp(262,250,ss(t,c['ppl'],a))+d[1],1.12)
        if t>=c['card']:
            b=card(v,t-c['card'],'JUST STAY','AWAY FROM IT',282)
            if t>=a:cross(v,t-a-.02,*b)
        lbl(v,t,'ppl','card','PEOPLE SAY','',None,GOLD);lbl(v,t,'kind','feeds',"IT'S KIND",'',None,GRN,374);lbl(v,t,a+.28,'what','IT FEEDS','THE FEAR',None,RED,374)
    elif t<c['slow']:
        if t<c['end']:im=desk2(t,MW2['calm'][int(t*3)%3]);v,p=vw(im,*keys(t,[(c['what'],(150,230,1.12)),(c['end']-.25,(130,290,1.3)),(c['end'],(108,365,2.4))]));lbl(v,t,'what',c['end']-.02,'WHAT THE ALARM','NEEDS',None,GOLD)
        else:
            im=story(t);v,p=vw(im,*keys(t,[(c['end'],(150,262,1.12)),(c['never'],(150,262,1.13)),(c['never']+.6,(205,322,1.6)),(c['noth'],(205,322,1.62)),(c['noth']+.35,(214,338,2.0)),(c['slow'],(214,338,2.05))]));lbl(v,t,'end','never','THE END','OF THE STORY',None,GRN);lbl(v,t,'never','noth','THE PART HE','NEVER STAYS FOR',None,GOLD);lbl(v,t,'noth','slow','NOTHING HAPPENS','',None,GRN)
            if t>c['noth']-.0 and t-c['noth']<.2:v[:]=np.clip(v.astype(int)+int(50*(1-(t-c['noth'])/.2)),0,255).astype(np.uint8)
    elif t<c['plan']:
        a=c['slow'];im,_=lobby(t,1.85,0.);q=cl((t-a)/1.5);z=lp(1.35,.36,q);d=np.array(pjl((0,0,z)))-np.array(pjl((0,0,0)));p_=EX['walk'][int(t*9)%10] if q<1 else EX['near'][int(t*3)%4];im=tint(im,.12);man(im,p_,*(d if q<1 else (0,0)));therapist(im,t,.49);motes(im,t);v,p=vw(im,*keys(t,[(a,(190,300,1.0)),(c['plan'],(190,325,1.14))]));lbl(v,t,'slow','ther','SO HE GOES','SLOWLY',None,GRN);lbl(v,t,'ther','plan','WITH','A THERAPIST',None,GRN)
    elif t<c['near']:im=planf(t);motes(im,t);v,p=vw(im,150,262,1.12);lbl(v,t,'plan','near','AND A PLAN','',None,GRN)
    elif t<c['nw']:
        a=c['near'];im,_=lobby(t,1.85,0.);im=tint(im,.32*ss(f,5,8.4));man(im,EX['brace' if a+.35<t<a+.95 else 'near'][int(t*4)%4]);therapist(im,t,.49);motes(im,t);v,p=vw(im,*keys(t,[(a,(182,360,1.36)),(c['nw'],(180,356,1.44))]));lbl(v,t,'near','nw','TODAY:','STAND NEAR IT',None,GOLD)
    elif t<c['one']:
        a=c['open'];im,_=lobby(t,1.6,ss(t,a,a+.45));im=tint(im,.32*ss(f,4.4,8.));man(im,EX['brace' if a+.15<t<a+.6 else 'near'][int(t*4)%4]);therapist(im,t,.49);motes(im,t);v,p=vw(im,*keys(t,[(c['nw'],(180,340,1.22)),(c['one'],(172,334,1.30))]));lbl(v,t,'nw','one','NEXT WEEK:','DOORS OPEN',None,GOLD)
    elif t<c['stays']:im,q=section(t);v,p=vw(im,*keys(t,[(c['one'],(150,300,1.12)),(c['stays'],(152,232,1.14))]));lbl(v,t,'one','stays','THEN:','ONE FLOOR',None,GOLD)
    elif t<c['ring2']:im=cabin(t,int(t*5)%2,1.);im=tint(im,.2);motes(im,t);v,p=vw(im,150+1.0*math.sin(t*31),245,lp(1.2,1.3,ss(t,c['stays'],c['ring2'])));lbl(v,t,'stays','ring2','HE STAYS','',None,GRN)
    elif t<c['bored']:
        r=c['ring2'];ph=((t-r)*2.2)%1;im=post(t,min(1,(t-r)*7)*.9,1.,MW['ring'][int((.5-.5*math.cos(2*math.pi*ph))*7.9)],(cabin(t,1),150,190,.62),.25,2.2,r);v,p=vw(im,150+3*math.sin(t*60)*math.exp(-(t-r)*6),232,1.14);lbl(v,t,'ring2','bored','IT RINGS...','',None,GOLD)
    elif t<c['expo']:
        a=c['bored'];q=(t-a)/(c['expo']-a);im=desk2(t,MW2['yawn'][int(np.interp(q,[0,.45,.8,1],[0,5,5,3]))]);v,p=vw(im,lp(140,132,q),lp(240,215,q),lp(1.14,1.34,q));lbl(v,t,'bored','expo','AND THEN','IT GETS BORED',None,GRN)
    elif t<c['lift']:
        a,e=c['expo']+.72,c['lift']
        if t<a:
            im,_=ledger(t);q=(t-c['expo']-.10)/.34;S_t=[(40,274),(262,322),(44,328),(266,280)]
            for i in range(2):
                k=cl(q*2-i)
                if k>0:A_,B_=S_t[2*i],S_t[2*i+1];e_=(int(lp(A_[0],B_[0],k)),int(lp(A_[1],B_[1],k)));cv2.line(im,A_,e_,(240,246,230),13);cv2.line(im,A_,e_,(18,120,96),8)
            v,p=vw(im,150,232,1.14+.04*(t-c['expo']))
            if q<1.1:x,y=p(*(e_ if q>0 else S_t[0]));puthand(v,PEN,x+30,y-40,.95,PEN['at'],12)
            gauge(v,t);lbl(v,t,'expo','forf','EXPOSURE','THERAPY',None,GRN);return cuts(v,t,C,['expo'])
        n=min(3,int(4*cl((t-a-.15)/(e-a-.55))+.45));s=(1.6,1.38,1.18,1.0)[n];im,_=lobby(t,s,1. if n else 0.,(7.5,5.5,3.8,2.)[n]);man(im,EX['near'][int(t*3)%4]);therapist(im,t,.49);motes(im,t);v,p=vw(im,*keys(t,[(a,(185,318,1.04)),(e,(182,332,1.14))]));curve(v,t,a+.15,e-.4);t_=t;g=False;lbl(v,t,'expo','forf','EXPOSURE','THERAPY',None,GRN);lbl(v,t,'forf','lift','WORKS BEST FOR','A FEAR LIKE THIS',None,GRN)
    else:
        a=c['lift'];im,L=lobby(t,1.,0.);man(im,HK['rec'][0]);motes(im,t);u=ss(t,a+.10,c['same']+.45);s=lp(2.0,1.,u);_xs=np.nonzero(L['fr'][L['fr'].shape[0]//2])[0];x0,x1=L['x']+_xs.min(),L['x']+_xs.max();yb=L['y']+L['m'].shape[0];top=yb-(yb-L['y'])*s;w=(x1-x0)/2*(1+.30*(s-1))+3;xm=(x0+x1)/2;q=1-ss(t,c['same']+.75,c['same']+1.05)
        if q>0:
            P=[np.array([(xm-w,yb),(xm-w,top),(xm+w,top),(xm+w,yb)],np.int32)];col=(255,84,70) if u<.98 else (110,240,180);cv2.polylines(im,P,False,(40,8,14),5);o=int(t*30)%10;pts=bez([tuple(z) for z in P[0]],0) if 0 else None
            for (xa,ya),(xb,yb_) in zip(P[0][:-1],P[0][1:]):
                n=int(math.hypot(xb-xa,yb_-ya))//5
                for i in range(n):
                    if (i+int(t*8))%2 or u>=.98:cv2.line(im,(int(lp(xa,xb,i/n)),int(lp(ya,yb_,i/n))),(int(lp(xa,xb,(i+1)/n)),int(lp(ya,yb_,(i+1)/n))),col,2)
        v,p=vw(im,*keys(t,[(a,(186,284,1.0)),(c['same']+.5,(172,340,1.16)),(DUR-.1,(170,350,1.22)),(DUR,(170,350,1.22))]));lbl(v,t,'lift',c['same']-.02,'THE LIFT WAS','',None,GOLD);lbl(v,t,'same',DUR-.12,'ALWAYS THE','SAME SIZE',None,GRN)
    if g:gauge(v,t)
    return cuts(v,t,C,['why','meet','sees','heart','hands','away','won','but','ran','next','lobby','every','world','ppl','what','end','slow','plan','near','nw','one','stays','ring2','bored','expo',c['expo']+.72,'lift'])
if __name__=='__main__':main('biggerdoor',frame,DUR,sys.argv)
