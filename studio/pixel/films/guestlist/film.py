"""Sixty wedding guests, one bowl: compare those who ate it with those who did not."""
import sys;sys.path.insert(0,'/home/claude/px/vid/guestlist');sys.path.insert(0,'/home/claude/px')
from folk import *
from folk import _S,_SX,_SY,_BT
import kit
pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
C,DUR=cues('guestlist',dict(mid=('by midnight',0,-.08),n32=('32 of',0,-.04),which=('which dish',0,-.08),blames=('everyone blames',0,-.08),most=('and most',0,-.07),walk=('but walk',0,-.06),they=('they ate',0,-.06),only=('we only',0,-.08),half=('but half',0,-.06),list=('so take',0,-.08),ask=('ask everyone',0,-.05),split=('then split',0,-.08),ate1=('ate it',0,-.04),didnt=('didnt eat',0,-.04),try_=('try the',0,-.06),both=('both sides',0,-.05),free=('so it walks',0,-.08),
    now=('now the',0,-.08),n40=('40 people',0,-.04),n30=('and 30',0,-.04),n20=('20 never',0,-.04),n2=('and only',0,-.04),three=('3 and',0,-.07),one10=('against 1',0,-.06),rates=('those are',0,-.07),susp=('thats your',0,-.08),clock=('the clock',0,-.08),few=('sick within',0,-.05),toxin=('think of',0,-.08),already=('already waiting',0,-.05),lab=('you dont',0,-.08),stop=('stop serving',0,-.08),sample=('keep a',0,-.08),report=('and report',0,-.07),sixty=('60 guests',1,-.08),bowl=('one bowl',0,-.06),inn=('and the chicken',0,-.08)),tail=1.35)
c=C;LOOP=c['inn']+1.42;AMB=(255,186,60);TEAL=(90,220,200);RNDH=np.random.default_rng(12).uniform(0,9,N)
MAN,PLT,WELL,SICKT,FOOD,TOOL,SMALL,MIC=[pk(n) for n in('man','plate','well','sick','food','tools','small','micro')]
BMW=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_
def ID_(im):I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';return I,d
def dith(im,k,col,a):k=k&(BMW[:im.shape[0],:im.shape[1]]<a);im[k]=np.clip(im[k]*.45+np.array(col)*.6,0,255).astype(np.uint8)
# ------------------------------------------------------------------ the hall, from above
CARP=hx('04201e 072e2a 0b3e38 105048 17645a 227a6c 3a9482');WALL=hx('1a0a26 2a1038 3c184c 522462 6c347c 8a4c98 b078b8')
_n1=noise(512,512,9,5);_n2=noise(512,512,1.4,6)
def carpet(cx,cy,z,lum=1.):
    WX=(_SX-VW/2)/z+cx;WY=(_SY-VH/2)/z+cy;yy=WY/.62;ix,iy=np.floor(WX/26),np.floor(yy/26);fx,fy=WX/26-ix-.5,yy/26-iy-.5
    v=.40+.05*_n1[(WY.astype(int)*2)%512,(WX.astype(int)*2)%512]+.03*_n2[_SY.astype(int)%512,_SX.astype(int)%512];r=np.hypot(fx,fy);a=np.arctan2(fy,fx);st=r*(1+.20*np.abs(np.sin(a*4)));e=.028/min(z,1.6)**.5
    v+=.13*(np.abs(st-.40)<e*1.3)+.08*(st<.13)+.06*((np.abs(np.abs(fx)-.5)<e)|(np.abs(np.abs(fy)-.5)<e));k=np.abs(WX-135)<8.5;v=np.where(k,.60+.06*_n2[_SY.astype(int)%512,_SX.astype(int)%512]+.10*(np.abs((yy/9)%1-.5)<.2)*(np.abs(WX-135)<4),v);v=np.where(np.abs(np.abs(WX-135)-8.5)<.9,.92,v)
    v-=.12*np.clip((np.abs(WX-135)-90)/80,0,1);im=CARP[np.clip(np.floor(np.clip(v*lum,0,.99)*7+_BT*.9),0,6).astype(int)].astype(np.uint8)
    w=WY<66                                       # the drapes and lights behind the top tables
    if w.any():
        fo=np.sin(WX*.42+.6*np.sin(WY*.05));q=.42+.22*fo+.05*_n2[_SY.astype(int)%512,_SX.astype(int)%512]-.006*(66-WY)*.3;q=np.where(np.abs(WY-(22+13*np.abs(np.sin(WX*math.pi/54))))<1.6,.95,q);im[w]=WALL[np.clip(np.floor(np.clip(q*lum,0,.99)*7+_BT*.9),0,6).astype(int)][w];im[w&(WY>62.5)]=(12,8,20)
    return im
def lights(v,cx,cy,z,t):
    for i in range(24):
        wx=i*11.4+4;wy=24+13*abs(math.sin(wx*math.pi/54));x,y=int((wx-cx)*z+VW/2),int((wy-cy)*z+VH/2);r=max(1,int(1.3*z))
        if -9<x<VW+9 and -9<y<VH+9:on=(math.sin(t*3+i*2.1)>-.5);cv2.circle(v,(x,y),r+1,(20,10,24),-1);cv2.circle(v,(x,y),r,(255,236,170) if on else (190,140,80),-1)
def tsprite(z):
    k=min((q for q in SMALL if q>=z*.98),default=max(SMALL));d=SMALL[k];s=z/k
    if abs(s-1)<.02:return d['im'],d['m'],d['c']
    key=(k,round(s,2))
    if key not in _TC:n=(max(4,int(d['m'].shape[1]*s)),max(4,int(d['m'].shape[0]*s)));_TC[key]=(cv2.resize(d['im'],n,interpolation=0),cv2.resize(d['m'].astype(np.uint8),n,interpolation=0)>0,(d['c'][0]*s,d['c'][1]*s))
    return _TC[key]
_TC={};H0=27.
def stamp(v,a,m,x,y):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a0,b0,c0,d0=max(0,y),min(v.shape[0],y+h),max(0,x),min(v.shape[1],x+w)
    if a0<b0 and c0<d0:q=v[a0:b0,c0:d0];k=m[a0-y:b0-y,c0-x:d0-x];q[k]=a[a0-y:b0-y,c0-x:d0-x][k]
def hall(t,cam,sick,tint=None,tab=1.,pos=None,walk=None,lum=1.,glow=.55,under=None):
    """sick: bool[60] shown amber right now. pos: floor spots; tab: how much of the tables is still there"""
    cx,cy,z=cam;v=carpet(cx,cy,z,lum);lights(v,cx,cy,z,t);px=HX if pos is None else pos[0];py=HY if pos is None else pos[1];sx=np.round((px-cx)*z+VW/2).astype(int);sy=np.round((py-cy)*z+VH/2).astype(int);h=int(round(H0*z));P=lambda x,y:(int((x-cx)*z+VW/2),int((y-cy)*z+VH/2))
    if under:under(v,P,z)
    for i in np.flatnonzero(sick):halo(v,sx[i],sy[i],h*(.85+.10*math.sin(t*6+RNDH[i])),(255,150,30),glow)
    for i in range(N):shadow(v,sx[i],sy[i],h)
    ev=[(py[i],0,i) for i in range(N)]+([(TY[k],1,k) for k in range(6)] if tab>0 else [])
    for _,kd,i in sorted(ev):
        if kd:
            a,m,cc=tsprite(z);x,y=P(TX[i],TY[i]);
            if tab<1:m=m&(np.tile(B8+.5,(m.shape[0]//8+1,m.shape[1]//8+1))[:m.shape[0],:m.shape[1]]<tab)
            stamp(v,a,m,x-cc[0],y-cc[1])
        else:
            w=walk is not None and walk[i];ph=(2+int(t*9+RNDH[i])%4) if w else int((t*.9+RNDH[i])%2.2>1.5);tn=(tint[i] if tint is not None else '') or ('a' if sick[i] else '')
            if tn=='n':tn=''
            paste(v,person(LOOK[i],h,ph,tn,2 if (sick[i] and not w) else 0,bool(FRONT[i]) and pos is None),sx[i],sy[i])
    return v,P
# ------------------------------------------------------------------ backdrop for the close shots
def mkback(seed=2,fl=352,small=True):
    n=noise(H,W,20,seed);n2=noise(H,W,1.6,seed+3);v=.40+.20*np.sin(X*.16+.7*np.sin(Y*.012))+.08*np.sin(X*.43+1)+.05*n+.03*n2-.14*np.abs(X-150)/150;im=ramp(np.clip(v*.8,0,.99),WALL,.9)
    for x0,x1 in((-30,70),(70,230),(230,330)):        # swags
        for k,dy in((0,0),(1,16),(2,30)):y=30+dy+42*np.clip(1-((X-(x0+x1)/2)/((x1-x0)/2))**2,0,1);q=np.abs(Y-y)<7;im[q&(X>x0)&(X<x1)]=ramp(np.clip(.75-.09*(Y-y),0,.99),WALL,.7)[q&(X>x0)&(X<x1)]
    k=Y>fl;d=np.maximum(Y-fl+14,1)/14;u=(X-150)/d;w=np.log(d)*7;s=.40-.05*n+.12*((np.abs((u/9)%1-.5)<.10)|(np.abs((w)%1-.5)<.10))+.10*(np.abs(u)<9);im[k]=ramp(np.clip(s*(.75+.35*(Y-fl)/170),0,.99),CARP,.9)[k];im[(Y>fl-3)&(Y<=fl)]=(10,8,20)
    return im
BACK=mkback();BACK2=mkback(5,300)
def bulbs(im,t,y0=66):
    for i in range(15):
        x=int(8+i*20.5);y=int(y0+22*math.sin(i*.9)**2+6*math.sin(i*2.2));on=.75+.25*math.sin(t*3.1+i*1.9);k=np.hypot(X-x,Y-y)<11*on;dith(im,k,(255,204,120),.38);cv2.circle(im,(x,y),4,(30,14,30),-1);cv2.circle(im,(x,y),3,(255,238,180) if on>.6 else (226,170,96),-1);im[y-1,x-1]=(255,255,255)
def guests_far(im,t,ids,xs,y,h,tint='d'):
    for i,x in zip(ids,xs):paste(im,person(LOOK[i],h,int((t*.9+RNDH[i])%2.2>1.5),tint),x,y)
# ------------------------------------------------------------------ 1 the hook
RIMP=(83,239);MY=44
def hook(t):
    """t from -? to 1.6; the plate slides off his hand at .06, breaks at .36"""
    im=BACK.copy();bulbs(im,t)
    for j,(x,y,z) in enumerate(((44,372,1.8),(262,366,1.8))):
        guests_far(im,t,[1+j*3,4+j*3,8+j*3],[x-46,x,x+46],y-34,58,'')
        a,m,cc=tsprite(z);stamp(im,(a*.80).astype(np.uint8),m,x-cc[0],y-cc[1]);
    k=np.hypot((X-158)/62,(Y-462)/11)<1;im[k]=(im[k]*.42).astype(np.uint8)
    f=0 if t<.22 else int(round(11*ss(t,.22,.98)));d=MAN[f] if t<1.0 else MAN[12+int(t*5)%6];x,y=d['o'];o=cv2.dilate(np.pad(d['m'],2).astype(np.uint8),np.ones((3,3)))>0;stamp(im,np.zeros(o.shape+(3,),np.uint8)+np.array([12,8,20],np.uint8),o,x-2,y-2+MY);stamp(im,d['im'],d['m'],x,y+MY)
    tb=.36
    if t<tb:
        q=cl((t-.03)/(tb-.03));p=PLT[int(q*7.9)];px=lp(RIMP[0]-8,RIMP[0]-26,q);py=lp(RIMP[1]-1,446,q*q);h,w=p['m'].shape;stamp(im,p['im'],p['m'],px-w/2,py-h/2)
    else:
        q=t-tb;r=np.random.default_rng(6)
        for i in range(26):
            a=r.uniform(-.2,3.35);s=r.uniform(40,150);ro=r.uniform(0,6);up=r.uniform(60,190);sz=r.uniform(3,9);tt=min(q,2*up/900);px=57+math.cos(a)*s*tt*1.5;py=448+8*math.sin(a*3)-(up*tt-450*tt*tt);g=ro+tt*14;P=np.array([(px+sz*math.cos(g+u),py+sz*.6*math.sin(g+u)) for u in(0,2.0,3.9)]).astype(np.int32)
            if i<20:cv2.fillPoly(im,[P+[1,1]],(20,16,30));cv2.fillPoly(im,[P],(240,242,248) if i%3 else (190,194,210))
            else:cv2.circle(im,(int(px),int(py)),3,(40,16,8),-1);cv2.circle(im,(int(px),int(py)),2,(214,110,40) if i%2 else (240,214,120),-1)
        if q<.16:
            for i in range(9):a=math.pi+i*math.pi/8;cv2.line(im,(int(57+math.cos(a)*(8+q*130)),int(448+math.sin(a)*(5+q*90))),(int(57+math.cos(a)*(16+q*230)),int(448+math.sin(a)*(9+q*170))),(255,250,230),2)
    return im[:,::-1].copy()
# ------------------------------------------------------------------ counters
def panel(v,x,y,w,h,col):v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col
def chipn(v,x,name,val,col,w=121,y=26,pulse=0.):
    panel(v,x,y,w,38,col);txt(v,(x+8,y+15),name,SK,(150,200,200));txt(v,(x+w-8,y+21),str(val),VT(32),(255,255,255) if pulse>.5 else col,'rm')
def top(v,sick,t=0,pulse=0):chipn(v,12,'GUESTS',60,(214,226,232));chipn(v,137,'SICK',int(sick),AMB if sick else (130,150,160),pulse=pulse)
def roomhud(v,n,s,lab=('ATE IT',"DIDN'T"),on=(1,1),big=None,t=0):
    """n: people in each room, s: sick in each room (None = not shown yet)"""
    for j,x in enumerate((9,142)):
        if not on[j]:panel(v,x,24,119,36,(50,64,72));txt(v,(x+8,45),lab[j],VT(32),(48,70,78),'lm');continue
        hh=62 if s is not None and s[j] is not None else 36;panel(v,x,24,119,hh,TEAL if j==0 else (170,190,230));txt(v,(x+4,44),lab[j],VT(32),(240,244,236),'lm')
        if n is not None and n[j] is not None:txt(v,(x+116,44),str(n[j]),VT(32),TEAL if j==0 else (190,206,240),'rm')
        if hh>40:txt(v,(x+4,72),'SICK',VT(32),AMB,'lm');txt(v,(x+116,72),str(s[j]),VT(32),(255,255,255) if big==j and int(t*8)%2 else AMB,'rm')
def eqbars(v,k,t):
    """same share of each room is sick: 8 of 15 segments on both sides (24 of 45, 8 of 15)"""
    for j,x in enumerate((9,142)):
        panel(v,x,64,119,24,AMB);n=int(round(8*k))
        for i in range(15):v[70:83,x+8+i*7:x+13+i*7]=AMB if i<n else (36,56,64)
        for i in range(n):v[70:72,x+8+i*7:x+13+i*7]=(255,232,160)
# ------------------------------------------------------------------ rooms
def glass(q,on=(1.,1.)):
    def f(v,P,z):
        for j,(x0,x1,col) in enumerate(((5,131,(70,210,190)),(139,265,(130,160,235)))):
            a,b=P(x0,92),P(x1,353);k=(_SX>=a[0])&(_SX<=b[0])&(_SY>=a[1])&(_SY<=lp(a[1],b[1],q));g=k&(BTs<.13+.16*on[j]);v[g]=np.clip(v[g]*.6+np.array(col)*.35,0,255).astype(np.uint8);s=k&(((_SX-a[0])+(_SY-a[1])*.55)%64<5)&(BTs<.45);v[s]=np.clip(v[s].astype(int)+60,0,255).astype(np.uint8)
    return f
def frames(v,P,q,on=(1.,1.)):
    for j,(x0,x1,col) in enumerate(((5,131,(110,240,216)),(139,265,(168,192,255)))):
        a,b=P(x0,92),P(x1,353);yb=int(lp(a[1],b[1],q));cc=tuple(int(lp(80,u,on[j])) for u in col)
        for th,cl_ in((5,(10,12,22)),(3,cc)):cv2.rectangle(v,a,(b[0],yb),cl_,th)
        cv2.line(v,(a[0]-1,a[1]-1),(b[0],a[1]-1),(240,255,252),1)
def move(t,a,b,p0,p1,sp=.45):
    """everyone walks from p0 to p1 between a and b, staggered; nobody is ever added or lost"""
    d=np.hypot(p1[0]-p0[0],p1[1]-p0[1]);st=np.random.default_rng(3).uniform(0,sp,N)*(b-a);k=np.clip((t-a-st)/((b-a)*(1-sp)),0,1);k=k*k*(3-2*k);return (p0[0]+(p1[0]-p0[0])*k,p0[1]+(p1[1]-p0[1])*k),(k>.01)&(k<.99)&(d>2)
def inside(pos):return int((pos[0]<135).sum()),int((pos[0]>=135).sum())
def mini(v,d,x,y,w,al=1.):
    """a dish as a small sprite, w pixels wide"""
    m=d['m'];ys,xs=np.nonzero(m);a=d['im'][ys.min():ys.max()+1,xs.min():xs.max()+1];mm=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=w/a.shape[1];n=(max(3,int(w)),max(3,int(a.shape[0]*s)));a=cv2.resize(a,n,interpolation=cv2.INTER_AREA if s<.8 else 0);mm=cv2.resize(mm.astype(np.float32),n,interpolation=cv2.INTER_AREA)>.5
    o=cv2.dilate(np.pad(mm,2).astype(np.uint8),np.ones((5,5)))>0;stamp(v,np.zeros(o.shape+(3,),np.uint8)+np.array([14,10,22],np.uint8),o,x-n[0]/2-2,y-n[1]/2-2);o=cv2.dilate(np.pad(mm,2).astype(np.uint8),np.ones((3,3)))>0;stamp(v,np.zeros(o.shape+(3,),np.uint8)+np.array([246,241,226],np.uint8),o,x-n[0]/2-2,y-n[1]/2-2);stamp(v,a,mm,x-n[0]/2,y-n[1]/2)
def dishtag(v,t,a,d):
    """the dish being asked about: big, then parks between the two signs"""
    q=ss(t,a+.75,a+1.05);u=ss(t,a,a+.16)*(1+.12*math.sin(cl((t-a)/.3)*math.pi));
    if u>.05:mini(v,d,135,lp(210,97,q),max(6,lp(150,28,q)*u))
# ------------------------------------------------------------------ big dishes
TCL=ramp(np.clip(.60+.10*noise(H,W,30,4)+.03*noise(H,W,2,5)+.05*np.sin((X+Y*.4)*.05)-.20*(Y/H)+.14*np.exp(-((X-150)**2+(Y-190)**2)/9000),0,.99),hx('2a1a3a 40284f 5a3c68 785684 9c7ca4 c0a6c4 e2d2e2 faf4f8'),.9)
_k=Y>236;_u=(X-150)/(.55+.45*(Y-236)/284);_q=.80-.10*np.exp(-(Y-236)/9)+.05*(((np.abs((_u/34+Y/40)%1-.5)<.06)|(np.abs((_u/34-Y/40)%1-.5)<.06))*-1)+.03*noise(H,W,2,5)-.12*(np.abs(X-140)/160)**2-.10*np.clip((Y-400)/120,0,1);TCL=(BACK*.80).astype(np.uint8);TCL[_k]=ramp(np.clip(_q,0,.99),hx('3a2c50 5c4a74 8a78a0 b4a6c2 d8cede f0eaf2'),.9)[_k];TCL[234:237]=(24,14,30)
def dish(d,y=150,dark=1.,dx=0,sc=None,bg=None):
    im=(TCL if bg is None else bg).copy()
    if dark<1:im=(im*dark).astype(np.uint8)
    h,w=d['m'].shape;yy=int(y);m=np.zeros((H,W),bool);a0=max(0,yy);m[a0:yy+h]=np.pad(d['m'],((0,0),(0,max(0,W-w))))[:H-a0,:W] if yy>=0 else 0
    if dx:m=np.roll(m,int(dx),1)
    s=np.roll(np.roll(m,9,0),7,1);im[s]=(im[s]*.5).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,10,20);a=np.zeros((H,W,3),np.uint8);a[a0:yy+h]=np.pad(d['im'],((0,0),(0,max(0,W-w)),(0,0)))[:H-a0,:W];a=np.roll(a,int(dx),1) if dx else a;im[m]=a[m];return im
def steam(im,t,x,y,n=5):
    for i in range(n):
        for j in range(22):
            u=((t*.5+j/22+i*.17)%1);px=x+(i-n/2)*22+9*math.sin(u*7+i*2+t);py=y-u*95;r=2+5*u;k=np.hypot(X-px,(Y-py)*.7)<r;im[k&(BMW<.16*(1-u))]=(250,244,240)
def sweat(im,t,t0):
    r=np.random.default_rng(8);q=t-t0
    for i in range(13):
        x,y0=int(r.uniform(74,196)),r.uniform(296,352);u=((q*r.uniform(.5,.9)+i*.21)%1.25);y=int(y0+22*max(0,u-.45)**1.5)
        if q>.05*i:cv2.ellipse(im,(x,y),(3,4),0,0,360,(40,70,110),-1);cv2.ellipse(im,(x,y),(2,3),0,0,360,(150,214,250),-1);im[y-1,x-1]=(255,255,255);im[y-5,x]=(150,214,250)
def aura(im,t,x,y,rx,ry=None):
    """ring halo above the bird"""
    ry=ry or rx*.28;b=2*math.sin(t*2.6);k=np.hypot((X-x)/rx,(Y-y-b)/ry);dith(im,np.abs(k-1)<.55,(255,232,140),.40)
    for th,cc in((7,(70,44,10)),(5,(240,186,70)),(2,(255,248,200))):cv2.ellipse(im,(int(x),int(y+b)),(int(rx),int(ry)),0,0,360,cc,th)
def bars(im,k,x0=0,x1=300,y0=-20,y1=440):
    """prison bars that lift; k 0 shut .. 1 gone"""
    dy=int(-470*k)
    for i in range(8):
        x=22+i*37
        for w,cc in((7,(10,12,22)),(5,(84,98,124)),(1,(214,226,240))):
            a,b=y0+dy,y1+dy
            if b>0:im[max(0,a):b,x-w//2-(1 if w==1 else 0):x+w//2+1-(1 if w==1 else 0)]=cc
    for y in(60,y1-10):
        yy=y+dy
        if yy>6:im[yy-6:yy+6]=(10,12,22);im[yy-4:yy+4]=(84,98,124);im[yy-4:yy-2]=(214,226,240)
# ------------------------------------------------------------------ seated tables
def seated(t,D,who):
    d=D[[0,1,2,3][int(t*4)%4]];im=BACK2.copy();bulbs(im,t,46);y0=-20;m=np.zeros((H,W),bool);m[:H+y0]=d['m'][-y0:];a=np.zeros((H,W,3),np.uint8);a[:H+y0]=d['im'][-y0:];w=np.zeros((H,W),bool);w[:H+y0]=d['who'][-y0:];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
    if who=='sick':
        k=np.zeros((H,W),bool);k[:]=cv2.dilate(w.astype(np.uint8),np.ones((13,13)))>0;dith(im,k&~m,(255,150,30),.5)
        g=(a@np.array([.3,.59,.11]))/255.;q=AMBP[np.clip(np.floor(np.clip(g*1.05+.06,0,.99)*6+(BMW-.5)*.9),0,5).astype(int)];a=np.where(w[...,None],(q*.62+a*.38),a).astype(np.uint8)
    im[o]=(12,8,20);im[m]=a[m];p=np.zeros((H,W),bool);p[:H+y0]=d['pl'][-y0:];return im,p
# ------------------------------------------------------------------ the list
def parch(h,w,seed=1):n=cv2.resize(noise(256,256,14,seed),(w,h),interpolation=1);n2=noise(256,256,1.5,seed+2);n2=np.tile(n2,(h//256+1,w//256+1))[:h,:w];v=.80+.05*n+.035*n2;p=hx('8a7452 b09a72 cfbb94 e6d6b2 f4e9cc fcf5e2');b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.99)*6+b*.9),0,5).astype(int)].astype(np.uint8)
RH=36
def mklist():
    im=parch(60*RH+20,236);I,d=ID_(im)
    for i in range(N):
        y=i*RH;d.line((8,y+RH-1,228,y+RH-1),fill=(176,154,116));d.line((8,y+RH,228,y+RH),fill=(250,244,226))
    im=np.array(I)
    for i in range(N):
        y=i*RH;s=person(LOOK[i],40,0,'a' if SICK[i] else '');s=s[:30];k=s[...,3]>0;x=44;q=im[y+4:y+4+30,x:x+s.shape[1]];q[k[:q.shape[0]]]=s[:q.shape[0],:,:3][k[:q.shape[0]]];txt(im,(9,y+19),str(i+1),VT(32),(74,56,60),'lm')
        for j in range(3):x=92+j*48;im[y+7:y+30,x:x+23]=(74,56,60);im[y+9:y+28,x+2:x+21]=(250,246,232)
    return im
LIST=mklist();ANS=np.stack([CHICK,SALAD,RICE],1)
def tick(im,x,y,ok):
    if ok:P=np.array([(x-7,y),(x-2,y+6),(x+10,y-9)],np.int32);cv2.polylines(im,[P],False,(8,70,60),6);cv2.polylines(im,[P],False,(20,170,140),4)
    else:cv2.line(im,(x-5,y-5),(x+5,y+5),(150,120,110),3);cv2.line(im,(x+5,y-5),(x-5,y+5),(150,120,110),3)
def listing(t,a,b):
    """paper unrolls, then runs past all sixty rows; answers land as each row passes the pen"""
    v=(BACK[20:20+VH,15:15+VW]*.45).astype(np.uint8);un=ss(t,a+.02,a+.55);sc=(60*RH+20-330)*ss(t,a+.75,b-.30);x0,y0=17,86;hh=int(330*un);hh=min(hh,VH-y0)
    s=int(sc);seg=LIST[s:s+hh].copy();pen=170+165*ss(t,b-.55,b-.12) if sc>2 else lp(-20,170,ss(t,a+.45,a+.85))
    for i in range(max(0,s//RH),min(N,(s+hh)//RH+1)):
        y=i*RH-s+18
        for j in range(3):
            if y<pen-j*7 and 0<y<hh-9:tick(seg,103+j*48,y,ANS[i,j])
    v[y0+5:min(VH,y0+hh+5),x0+5:x0+241]=(v[y0+5:min(VH,y0+hh+5),x0+5:x0+241]*.4).astype(np.uint8);v[y0-0:y0+hh,x0-2:x0+238]=(40,26,30);v[y0:y0+hh,x0:x0+236]=seg
    if hh>10:                                    # the roll still to come
        yb=y0+hh;r=int(lp(15,8,un));cv2.rectangle(v,(x0-8,yb-r),(x0+244,yb+r),(40,26,30),-1)
        for i in range(-r+1,r):v[min(VH-1,yb+i),x0-7:x0+243]=(np.array([238,224,190])*(.95-.45*abs((i+r*.35)/r)**1.5)).clip(0,255)
    panel(v,x0-6,28,248,56,AMB);v[82:84,x0-6:x0+242]=(6,10,14)
    for j,(d) in enumerate((FOOD['bird'],FOOD['bowl'])):mini(v,d,x0+103+j*48,56,40)
    RICEI(v,x0+103+96,57);txt(v,(x0+2,57),'60',VT(48),(240,244,236),'lm')
    if 0<pen<hh and un>.9:y=int(y0+pen);v[y-1:y+2,x0:x0+236]=np.clip(v[y-1:y+2,x0:x0+236]*.5+np.array([255,150,40])*.5,0,255);penart(v,x0+222+int(5*math.sin(t*30)),y)
    return v
def RICEI(v,x,y):
    bx=FOOD['buffet'];p=FOOD['bpos'][2];a=bx['im'][int(p[1])-42:int(p[1])+36,int(p[0])-56:int(p[0])+56];m=np.hypot((np.arange(112)[None]-56)/52,(np.arange(78)[:,None]-39)/38)<1;mini(v,dict(im=a,m=m),x,y,40)
def penart(v,x,y):
    I,d=ID_(v);d.polygon([(x,y),(x+7,y-13),(x+13,y-7)],fill=(250,226,180),outline=(20,14,24));d.polygon([(x+7,y-13),(x+13,y-7),(x+60,y-54),(x+54,y-60)],fill=(30,120,120),outline=(20,14,24));d.line((x+10,y-13,x+55,y-58),fill=(120,220,210),width=2);d.polygon([(x,y),(x+3,y-5),(x+5,y-3)],fill=(20,14,24));v[:]=np.array(I)
# ------------------------------------------------------------------ rates
def ratebars(v,t,a):
    v[:]=(v*.34).astype(np.uint8)
    for j,(x,n,s,cc) in enumerate(((22,15,'75%',AMB),(147,2,'10%',(120,214,196)))):   # 20 blocks: 15 = 75%, 2 = 10%
        panel(v,x-4,86,108,272,cc);u=ss(t,a+.05+.12*j,a+.60+.12*j);k=int(round(n*u))
        for i in range(20):
            y=344-i*11-9;on=i<k;v[y:y+9,x+4:x+96]=cc if on else (28,46,54)
            if on:v[y:y+2,x+4:x+96]=np.minimum(255,np.array(cc)+50);v[y+7:y+9,x+4:x+96]=(np.array(cc)*.6).astype(int)
        if k==n:txt(v,(x+50,108),s,VT(48),(255,255,255) if t<a+.95 else cc,'mm')
    txt(v,(68,64),'ATE IT',VT(32),(240,244,236),'mm');txt(v,(197,64),"DIDN'T",VT(32),(240,244,236),'mm')
# ------------------------------------------------------------------ clock
def clockface(t,q):
    im=(BACK*.62).astype(np.uint8);bulbs(im,t);cx,cy,R=150,205,98;ol=(14,10,22);k=np.hypot(X-cx-7,Y-cy-9)<R+8;im[k]=(im[k]*.4).astype(np.uint8);r=np.hypot(X-cx,Y-cy);lt=(-(X-cx)*.6-(Y-cy)*.8)/R
    im[r<R+10]=ol;k=(r<R+8)&(r>=R-3);im[k]=ramp(np.clip(.55+.42*lt*np.where(r>R+3,1,-1),0,.99),GLDX,.8)[k];k=r<R-3;im[k]=ramp(np.clip(.86+.10*lt-.25*(r/R)**6,0,.99),hx('8a7a80 b8aaa8 dcd0c4 f2eadc fdf8ee'),.7)[k]
    h0,h1=8.4,12.0;hr=lp(h0,h1,q);a0,a1=h0/12*2*math.pi,h1/12*2*math.pi*1.;A=np.arctan2(X-cx,-(Y-cy))%(2*math.pi);an=hr/12*2*math.pi;w=(r<R-12)&(A>a0)&(A<an-.001)&(BMW<.62);im[w]=np.clip(im[w]*.35+np.array([255,170,40])*.65,0,255).astype(np.uint8)
    for i in range(60):
        a=i*math.pi/30;l=10 if i%5==0 else 4;cv2.line(im,(int(cx+math.sin(a)*(R-6)),int(cy-math.cos(a)*(R-6))),(int(cx+math.sin(a)*(R-6-l)),int(cy-math.cos(a)*(R-6-l))),(40,28,40),3 if i%15==0 else 2 if i%5==0 else 1)
    for a,l,wd in((an,52,7),((hr%1)*2*math.pi,78,4)):
        e=(int(cx+math.sin(a)*l),int(cy-math.cos(a)*l));cv2.line(im,(cx+3,cy+4),(e[0]+3,e[1]+4),(150,136,136),wd);cv2.line(im,(cx,cy),e,ol,wd+2);cv2.line(im,(cx,cy),e,(70,34,90),wd)
    cv2.circle(im,(cx,cy),8,ol,-1);cv2.circle(im,(cx,cy),6,(220,170,70),-1);cv2.circle(im,(cx-2,cy-2),2,(255,246,200),-1);return im
GLDX=hx('3a2408 6a4412 9c701e c8983a e8c468 fbe8a8')
# ------------------------------------------------------------------ inside the salad
_r=np.random.default_rng(77);TOXP=[(_r.uniform(10,290),_r.uniform(10,510),_r.uniform(0,6),_r.uniform(.6,1.2)) for _ in range(150)]
def macro(t,k):
    im=FOOD['macro']['im'].copy();im[~FOOD['macro']['m']]=(200,180,140);nm=FOOD['macro']['names'];ch=FOOD['macro']['pid']==nm.index('chive');im=(im*np.array([.86,.82,.90])).astype(np.uint8)
    for i,(x,y,p,s) in enumerate(TOXP):
        if i>150*k:break
        x+=3*math.sin(t*1.3+p);y+=3*math.cos(t*1.1+p*2);g=.5+.5*math.sin(t*5*s+p);x,y=int(x),int(y)
        if not(6<x<294 and 6<y<514) or ch[y,x]:continue
        R=5+int(4*g);q=(np.abs(X[y-9 if y>9 else 0:y+10,max(0,x-9):x+10]-x)+np.abs(Y[y-9 if y>9 else 0:y+10,max(0,x-9):x+10]-y));B=im[max(0,y-9):y+10,max(0,x-9):x+10];b=BMW[max(0,y-9):y+10,max(0,x-9):x+10];q=q[:B.shape[0],:B.shape[1]];m=(q<R)&(b<.42);B[m]=np.clip(B[m]*.35+np.array([190,40,220])*.7,0,255).astype(np.uint8)
        cv2.circle(im,(x,y),3,(40,6,54),-1);cv2.circle(im,(x,y),2,(206,70,236),-1);im[y-1,x-1]=(255,220,255)
        if g>.82:im[y,x-5:x+6]=(255,230,255);im[y-5:y+6,x]=(255,230,255)
    return im
# ------------------------------------------------------------------ lab, lid, jar, phone
LABB=ramp(np.clip(.34+.08*noise(H,W,26,9)+.03*noise(H,W,2,3)+.22*np.exp(-((X-120)**2+(Y-170)**2)/12000)+.10*((np.abs((X%62)-31)>29)|(np.abs((Y%44)-22)>20))*-1,0,.99),hx('061018 0a1c28 102c3c 184054 24586e 367690 5c9ab0'),.9);LABB[368:]=ramp(np.clip(.65-.004*(Y-368)+.04*noise(H,W,3,2),0,.99),hx('10141e 222a38 3a4658 5a6a7e 8496a6 b4c4ce'),.8)[368:];LABB[366:369]=(232,240,244)
def lab(t):
    im=LABB.copy();d=MIC;m=np.zeros((H,W),bool);m[92:452]=d['m'];a=np.zeros((H,W,3),np.uint8);a[92:452]=d['im'];s=np.roll(np.roll(m,8,0),9,1);im[s]=(im[s]*.5).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(10,8,18);im[m]=a[m]
    I,dr=ID_(im);x,y=220,176;ph=(t*.9)%1;ol=(14,10,22)                     # hourglass: results take time
    dr.rectangle((x-28,y-48,x+28,y-40),fill=(150,96,50),outline=ol);dr.rectangle((x-28,y+40,x+28,y+48),fill=(150,96,50),outline=ol);dr.polygon([(x-22,y-39),(x+22,y-39),(x+20,y-22),(x+3,y),(x+20,y+22),(x+22,y+39),(x-22,y+39),(x-20,y+22),(x-3,y),(x-20,y-22)],fill=(150,190,206),outline=ol);dr.polygon([(x-15,y-20),(x+15,y-20),(x+2,y-2),(x-2,y-2)],fill=(240,196,96));dr.polygon([(x-20,y+38),(x+20,y+38),(x+6,y+22),(x-6,y+22)],fill=(240,196,96));dr.line((x-17,y-35,x-15,y-22),fill=(250,255,255),width=2)
    for i in range(5):yy=y+int((ph+i/5)%1*24);dr.point((x,yy),fill=(255,230,150));dr.point((x,yy+1),fill=(240,196,96))
    return np.array(I)
BOWLB=ramp(np.clip(.44+.08*noise(H,W,26,4)+.03*noise(H,W,2,5)+.22*np.exp(-((X-150)**2+(Y-250)**2)/15000)-.16*(Y/H),0,.99),hx('0a1a1c 102c2e 184446 226062 34807e 5aa49e 98ccc4'),.9)
def cover(t,q):
    """gloved hand brings the lid down on the bowl"""
    im=dish(FOOD['bowl'],150,bg=BOWLB);d=TOOL['lid'];ox,oy=TOOL['lid0'];y=lp(-250,268,q);A=np.zeros((H,W),bool);a=np.zeros((H,W,3),np.uint8);stamp(a,d['im'],d['m'],150-ox*1.0,y-oy);mm=np.zeros((H,W,3),np.uint8);stamp(mm,np.full(d['im'].shape,255,np.uint8),d['m'],150-ox,y-oy);A=mm[...,0]>0
    o=cv2.dilate(A.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,10,22);im[A]=a[A];return im
def fridge(t,q):
    im=ramp(np.clip(.62+.05*noise(H,W,30,6)+.02*noise(H,W,2,8)+.20*np.exp(-((X-150)**2+(Y-120)**2)/22000)-.25*np.abs(X-150)/150,0,.99),hx('10283a 1a4660 2c6a8a 4a94b2 7cbcd2 b4e0ec e8fafe'),.9);ol=(12,16,30)
    for y in(116,356):im[y:y+12]=(214,236,244);im[y:y+3]=(255,255,255);im[y+10:y+13]=ol
    dith(im,(Y>128)&(Y<152),(20,50,70),.4);x0=50;y0=int(lp(20,356-226,q));d=TOOL['jar'];stamp(im,d['im'],d['m'],x0,y0)
    I,dr=ID_(im);a,b=x0+37,x0+163;yy=y0+72;zz=y0+230                           # the glass around it
    dr.rounded_rectangle((a-1,yy-1,b+1,zz-3),12,outline=ol,width=2);dr.rounded_rectangle((a+1,yy+1,b-1,zz-5),11,outline=(210,240,248),width=2);dr.line((a+9,yy+14,a+9,zz-22),fill=(255,255,255),width=4);dr.line((b-9,yy+20,b-9,zz-40),fill=(190,226,240),width=2);im=np.array(I);l=TOOL['jlid'];stamp(im,l['im'],l['m'],x0,int(lp(y0-70,y0-1,ss(q,.6,1.)))+0)
    lx,ly=x0+50,y0+136;im[ly:ly+44,lx:lx+100]=(246,241,226);cv2.rectangle(im,(lx-1,ly-1),(lx+100,ly+44),ol,1);im[ly+3:ly+6,lx+4:lx+96]=(224,60,70);txt(im,(lx+50,ly+25),'SAMPLE',VT(32),(30,22,36),'mm')
    r=np.random.default_rng(4)
    for i in range(46):px=(r.uniform(0,300)+t*12*r.uniform(-1,1))%300;py=(r.uniform(0,520)+t*22)%520;im[int(py)%H,int(px)%W]=(255,255,255)
    return im
def phone(t,q):
    im=(BACK*.5).astype(np.uint8);bulbs(im,t);ol=(8,10,18);j=int(round(2*math.sin(t*70)))*(1 if (t*2.2)%1<.55 else 0);cx=150+j;cy=int(lp(640,210,q));I,d=ID_(im)
    d.rounded_rectangle((cx-74,cy-136,cx+80,cy+146),18,fill=(4,8,12));d.rounded_rectangle((cx-76,cy-140,cx+76,cy+138),18,fill=ol);d.rounded_rectangle((cx-73,cy-137,cx+73,cy+135),16,fill=(150,162,176));d.rounded_rectangle((cx-69,cy-133,cx+69,cy+131),13,fill=ol);d.rounded_rectangle((cx-65,cy-128,cx+65,cy+126),10,fill=(18,40,66))
    d.rounded_rectangle((cx-57,cy-112,cx+57,cy-20),8,fill=(246,241,226),outline=ol);im=np.array(I);mini(im,FOOD['bowl'],cx-26,cy-78,48);txt(im,(cx+30,cy-78),'30',VT(48),(190,96,10),'mm') if 0 else None
    for i in range(3):paste(im,person(LOOK[(0,1,3)[i]],34,int(t*3+i)%2,'a',2),cx+12+i*17,cy-60)
    txt(im,(cx,cy-36),'OUTBREAK',VT(32),(40,24,40),'mm')
    for i in range(3):r=int(26+((t*1.8+i/3)%1)*40);cv2.circle(im,(cx,cy+66),r,(150,40,56),2)
    I,d=ID_(im);on=int(t*6)%2;d.rounded_rectangle((cx-54,cy+34,cx+54,cy+98),12,fill=(255,110,100) if on else (224,60,70),outline=ol,width=2);d.rounded_rectangle((cx-50,cy+38,cx+50,cy+44),3,fill=(255,170,160));im=np.array(I);txt(im,(cx,cy+68),'REPORT',VT(32),(255,255,255),'mm');return im
# ------------------------------------------------------------------ the wave of sickness, from the first guest outwards
_d=np.hypot(HX-HX[_S[0]],(HY-HY[_S[0]])*1.5);TS=np.full(N,1e9);_o=_S[np.argsort(_d[_S])];TS[_o]=np.concatenate([[0.],np.linspace(c['mid']+.30,c['n32']+.62,31)])
def sicknow(t):return t>=TS
ALLW=(HX,HY)
def three_pos():return (SXp,SYp)
def frame(t):
    t=float(t);v=None
    if t<c['mid'] or t>=LOOP:                       # a plate drops, one guest folds
        u=t if t<LOOP else min(.05,(t-LOOP)*.05/(DUR-LOOP));im=hook(u);dx,dy=shake(u-.36,7);z=keys(u,[(0,(158,284,1.11)),(.36,(160,286,1.12)),(1.0,(146,286,1.22)),(c['mid'],(144,280,1.34))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        s=int(u>=.62);top(v,s,pulse=float(s and u<.9))
        if t<LOOP:LB(v,t,-.30,c['mid']-.05,'60 GUESTS','AT A WEDDING')
        if s and int(u*7)%2:edge(v,(255,150,30))
    elif t<c['which']:
        a=c['mid'];s=sicknow(t);cam=keys(t,[(a,(TX[0]+22,TY[0]+14,2.2)),(a+.75,(135,237,1.0)),(c['which'],(135,240,1.0))]);v,_=hall(t,cam,s);n=int(s.sum());top(v,n,pulse=float(n<32 and int(t*20)%2));LB(v,t,c['n32'],c['which']-.05,'32 OF THEM','ARE SICK',None,(230,150,30))
    elif t<c['blames']:
        a=c['which'];b=FOOD['buffet'];im=b['im'].copy();im[~b['m']]=(60,40,70);i=int(cl((t-a-.02)/(c['blames']-a))*4*1.6)%4;P=FOOD['bpos'];k=np.hypot((X-P[i][0])/74,(Y-P[i][1])/60)>1;e=k&(np.hypot((X-P[i][0])/78,(Y-P[i][1])/64)<1);im[k]=(im[k]*np.array([.34,.28,.46])).astype(np.uint8);im[e]=(255,214,120);v,_=view(im,*keys(t,[(a,(150,236,1.12)),(c['blames'],(150,240,1.24))]))[0:2] if 0 else view(im,*[lp(m,n_,.35) if j<2 else lp(1.26,1.36,ss(t,a,c['blames'])) for j,(m,n_) in enumerate(zip((150,240,0),(P[i][0],P[i][1],0)))]);
        LB(v,t,a+.02,c['blames']-.05,'WHICH DISH','DID IT?')
    elif t<c['most']:                               # the chicken takes the blame
        a=c['blames'];im=dish(FOOD['bird'],190);steam(im,t,140,262);sweat(im,t,a+.62);q=t-a-.42;dx,dy=shake(q,8);v,_=view(im,150+dx,lp(262,268,ss(t,a,c['most']))+dy,lp(1.12,1.24,ss(t,a,c['most'])))
        if q>0:card(v,q+.05,'IT WAS','THE CHICKEN',62)
    elif t<c['walk']:                               # sick table: chicken bones
        a=c['most'];im,p=seated(t,SICKT,'sick');v,P=view(im,*keys(t,[(a,(150,215,1.13)),(c['walk'],(150,240,1.13))]));k=p&(((X+Y*.6-t*190)%130)<13);im[k]=np.minimum(255,im[k].astype(int)+70);LB(v,t,a+.03,c['walk']-.05,'MOST SICK ONES','ATE CHICKEN',P(182,302),(230,150,30))
    elif t<c['only']:                               # glide over to the well
        a,b=c['walk'],c['they']
        if t<a+.95:
            q=ss(t,a+.10,a+.80);im,_=seated(t,SICKT,'sick');im2,_=seated(t,WELL,'well');w=np.concatenate([im,im2],1);z=1.13;x0=lp(150,450,q);vw=VW/z;vh=VH/z;xs=np.clip((x0-vw/2+np.arange(VW)/z),0,599).astype(int);ys=np.clip((240-vh/2+np.arange(VH)/z),0,519).astype(int);v=w[ys][:,xs];
            if .05<q<.95:
                for i in range(14):yy=(i*37+int(t*900))%VH;v[yy:yy+1,(i*53)%200:(i*53)%200+90]=(236,220,240)
        else:
            im,p=seated(t,WELL,'well');v,P=view(im,*keys(t,[(a+.95,(150,240,1.13)),(b,(150,238,1.17)),(b+.45,(150,276,1.42)),(c['only'],(150,280,1.48))]))
            if t>b+.35:
                for x,y in((130,264),(152,280),(224,266)):x_,y_=P(x-28 if x==130 else x,y);r=int(20+3*math.sin(t*8));cv2.ellipse(v,(x_,y_+4),(int(r*2.0),int(r*1.05)),0,0,360,(20,14,24),4);cv2.ellipse(v,(x_,y_+4),(int(r*2.0),int(r*1.05)),0,0,360,(90,226,200),2)
        LB(v,t,a+.10,b-.05,'BUT THESE GUESTS','FEEL FINE',None,GRN);LB(v,t,b,c['only']-.05,'THEY ATE THE','CHICKEN TOO',None,GRN)
        if t>b+.42:bx=card(v,t-b-.42,'IT WAS','THE CHICKEN',28);cross(v,t-b-.68,*bx)
    elif t<c['list']:                               # who gets asked
        a,h=c['only'],c['half'];q=ss(t,h,h+.35);cam=(135,240-3*ss(t,a,h)+6*q,1.0);tn=np.where(SICK,'' if q<.5 else 'd','d' if q<.5 else 'n');s=SICK.copy();v,P=hall(t,cam,s if q<.5 else np.zeros(N,bool),tint=[str(x) for x in tn],lum=.62)
        if q>=.5:
            for i in np.flatnonzero(~SICK):x,y=P(HX[i],HY[i]);r=int((t*30+i*7)%30);k=int(3+2*math.sin(t*6+i));cv2.ellipse(v,(x,y),(11,4),0,0,360,(90,226,200),1)
        else:
            for i in np.flatnonzero(SICK):
                x,y=P(HX[i],HY[i])
                if (t-a)>.12+.018*i:txt(v,(x,y-int(H0*cam[2])-9+int(2*math.sin(t*7+i))),'?',VT(32),(255,240,200),'mm') if i%3==0 else None
        chipn(v,12,'SICK',32,AMB if q<.5 else (96,84,60));chipn(v,137,'FEEL FINE',28,(70,90,96) if q<.5 else TEAL,pulse=float(q>.5 and t<h+.5));LB(v,t,a+.03,h-.05,'WE ONLY ASK','THE SICK',None,(230,150,30));LB(v,t,h,c['list']-.05,'HALF THE ANSWER','IS OVER HERE',None,GRN)
    elif t<c['split']:
        v=listing(t,c['list'],c['split']);LB(v,t,c['ask'],c['split']-.05,'ASK EVERYONE','ABOUT EVERY DISH',None,GRN)
    elif t<c['free']:                               # the room splits; then the chicken
        a,b=c['split'],c['try_'];pos,w=move(t,a+.12,c['didnt']+.42,ALLW,(CXp,CYp));q=ss(t,a+.05,a+.50);on=(ss(t,c['ate1'],c['ate1']+.12),ss(t,c['didnt'],c['didnt']+.12));v,P=hall(t,(135,240,1.0),SICK,tab=1-ss(t,a+.05,a+.45),pos=pos,walk=w,under=glass(q,on));frames(v,P,q,on)
        roomhud(v,None,None,on=[u>.5 for u in on]);LB(v,t,a+.05,b-.05,'SPLIT THE ROOM','IN TWO',None,GRN)
        if t>b:
            dishtag(v,t,b,FOOD['bird'])
            if t>c['both']-.1:eqbars(v,ss(t,c['both']-.05,c['both']+.45),t)
            LB(v,t,b+.02,c['both']-.05,'TRY THE CHICKEN','',None,(230,150,30));LB(v,t,c['both'],c['free']-.05,'BOTH SIDES','JUST AS SICK',None,(230,150,30))
    elif t<c['now']:                                # the chicken walks free
        a=c['free'];im=dish(FOOD['bird'],190,dark=lp(.62,1.,ss(t,a+.25,a+.6)));k=ss(t,a+.28,a+.62)
        if k>.4:aura(im,t,142,232-10*(1-ss(t,a+.5,a+.7)),50)
        if k<1:bars(im,k)
        dx,dy=shake(t-a-.60,4);v,_=view(im,150+dx,262+dy,1.14+.08*ss(t,a,c['now']));LB(v,t,a+.05,c['now']-.05,'THE CHICKEN','WALKS FREE',None,GRN)
    elif t<c['rates']:                              # potato salad: the count
        a=c['now'];pos,w=move(t,a+.10,c['n40']+.10,(CXp,CYp),(SXp,SYp));nl,nr=inside(pos);u3,u1=c['three'],c['one10'];hl=None
        cam=keys(t,[(a,(135,240,1.0)),(u3,(135,240,1.0)),(u3+.35,(96,212,1.55)),(u1-.05,(96,212,1.6)),(u1+.35,(176,240,1.12)),(c['rates'],(176,240,1.14))]) if t>u3 else (135,240,1.0)
        n_=[None,None];s_=[None,None];seq=lambda t0,d,n:int(round(n*cl((t-t0)/d)))
        tn=None;lit=None
        if t>=c['n40']:n_[0]=seq(c['n40'],.55,40)
        if t>=c['n30']:s_[0]=seq(c['n30'],.55,30)
        if t>=c['n20']:n_[1]=seq(c['n20'],.55,20)
        if t>=c['n2']:s_[1]=seq(c['n2']+.05,.35,2)
        if t>=u1:tn=['' if not SALAD[i] else 'd' for i in range(N)]
        elif t>=u3:row=5;tn=['' if SALAD[i] and abs(SYp[i]-lp(120,346,row/9))<2 else 'd' for i in range(N)]
        sk_=SICK if t<u3 else SICK&np.array([x!='d' for x in tn]);v,P=hall(t,cam,sk_,tint=tn,tab=0,pos=pos,walk=w,under=glass(1.));frames(v,P,1.)
        # count rings: exactly as many as the number on the sign
        for side,cnt,only,t0 in((True,n_[0],None,'n40'),(True,s_[0],True,'n30'),(False,n_[1],None,'n20'),(False,s_[1],True,'n2')):
            nx=dict(n40='n30',n30='n20',n20='n2',n2='three')[t0]
            if cnt and c[t0]<=t<c[nx]:
                ids=np.flatnonzero((SALAD==side)&(SICK if only else True));ids=ids[np.lexsort((SXp[ids],SYp[ids]))][:cnt]
                for i in ids:x,y=P(SXp[i],SYp[i]);cv2.ellipse(v,(x,y),(12,5),0,0,360,(255,250,220) if not only else (255,120,40),2 if only else 1)
        if t<u3:
            roomhud(v,n_,s_,big=0 if c['n30']<=t<c['n30']+.7 else 1 if c['n2']<=t<c['n2']+.7 else None,t=t);dishtag(v,t,a,FOOD['bowl'])
            LB(v,t,a+.03,c['n40']-.05,'NOW THE','POTATO SALAD',None,(200,160,30));LB(v,t,c['n40'],c['n30']-.05,'40 PEOPLE','ATE IT',None,GRN);LB(v,t,c['n30'],c['n20']-.05,'30 OF THEM','ARE SICK',None,(230,150,30));LB(v,t,c['n20'],c['n2']-.05,'20 NEVER','TOUCHED IT',None,BLU);LB(v,t,c['n2'],u3-.05,'ONLY 2','ARE SICK',None,(230,150,30))
        else:
            z=cam[2];ids=[i for i in range(N) if tn[i]=='']
            if t>u3+.3 and t<u1:x0,y0=P(68-39-13,lp(120,346,5/9)-33);x1,y1=P(68+39+13,lp(120,346,5/9)+5);cv2.rectangle(v,(x0,y0),(x1,y1),(14,10,20),5);cv2.rectangle(v,(x0,y0),(x1,y1),AMB,3)
            if t>u1+.3:
                x0,y0=P(202-16-14,120-34);x1,y1=P(202-16+14,346+5);cv2.rectangle(v,(x0,y0),(x1,y1),(14,10,20),5);cv2.rectangle(v,(x0,y0),(x1,y1),TEAL,3)
            LB(v,t,u3+.03,u1-.05,'ATE IT:','3 IN 4 SICK',None,(230,150,30));LB(v,t,u1,c['rates']-.05,"DIDN'T:",'1 IN 10 SICK',None,GRN)
    elif t<c['susp']:
        a=c['rates'];v,_=hall(t,(135,240,1.0),SICK,tab=0,pos=(SXp,SYp),under=glass(1.));ratebars(v,t,a);LB(v,t,a+.02,c['susp']-.05,'ATTACK RATES','',None,(230,150,30))
    elif t<c['clock']:                              # the bowl under the lamp
        a=c['susp'];im=dish(FOOD['bowl'],150,bg=(TCL*np.array([.42,.36,.55])).astype(np.uint8));k=(np.abs(X-150-18*math.sin(t*3))<30+Y*.42)&(Y<330);j=k&(BMW<.22);im[j]=np.minimum(255,im[j].astype(int)+66).astype(np.uint8);r=np.hypot((X-150),(Y-238)*1.25);
        for R0,w in((132,3),(112,1)):im[np.abs(r-R0-3*math.sin(t*6))<w]=(236,50,60)
        for an in range(4):x,y=150+math.cos(an*math.pi/2)*140,238+math.sin(an*math.pi/2)*112;x2,y2=150+math.cos(an*math.pi/2)*116,238+math.sin(an*math.pi/2)*92;cv2.line(im,(int(x),int(y)),(int(x2),int(y2)),(236,50,60),4)
        v,_=view(im,*keys(t,[(a,(150,240,1.5)),(a+.22,(150,250,1.10)),(c['clock'],(150,250,1.16))]));LB(v,t,a+.06,c['clock']-.05,"THAT'S YOUR",'SUSPECT')
    elif t<c['toxin']:
        a=c['clock'];f=c['few'];im=clockface(t,ss(t,a+.25,f+.95)*.999);v,_=view(im,*keys(t,[(a,(150,220,1.12)),(c['toxin'],(150,214,1.28))]));LB(v,t,a+.04,f-.05,'THE CLOCK','AGREES',None,GOLD);LB(v,t,f,c['toxin']-.05,'SICK WITHIN','A FEW HOURS',None,GOLD)
    elif t<c['lab']:
        a,b=c['toxin'],c['already'];z=ss(t,a+.10,a+.55)
        if t<a+.42:im=dish(FOOD['bowl'],150,bg=(TCL*np.array([.42,.36,.55])).astype(np.uint8));v,_=view(im,150,lp(250,226,z),lp(1.12,3.0,z))
        else:im=macro(t,ss(t,a+.45,b+.6));v,_=view(im,*keys(t,[(a+.42,(140,240,1.9)),(b,(150,240,1.35)),(c['lab'],(156,250,1.14))]))
        LB(v,t,a+.05,b-.05,'THINK OF','A TOXIN',None,(180,50,210));LB(v,t,b,c['lab']-.05,'ALREADY WAITING','IN THE FOOD',None,(180,50,210))
    elif t<c['stop']:
        a=c['lab'];im=lab(t);v,_=view(im,*keys(t,[(a,(140,262,1.12)),(c['stop'],(156,250,1.24))]));LB(v,t,a+.03,c['stop']-.05,"DON'T WAIT",'FOR THE LAB',None,BLU)
    elif t<c['sample']:
        a=c['stop'];h=a+.42;q=ss(t,a-.05,h)**1.4;im=cover(t,q);dx,dy=shake(t-h,6);v,_=view(im,150+dx,236+dy,1.12+.06*ss(t,h,c['sample']));LB(v,t,a+.03,c['sample']-.05,'STOP SERVING','THE SALAD')
    elif t<c['report']:
        a=c['sample'];im=fridge(t,ss(t,a+.02,a+.45));dx,dy=shake(t-a-.42,3);v,_=view(im,150+dx,262+dy,1.13+.05*ss(t,a,c['report']));LB(v,t,a+.03,c['report']-.05,'KEEP','A SAMPLE',None,BLU)
    elif t<c['sixty']:
        a=c['report'];im=phone(t,ss(t,a,a+.22));v,_=view(im,150,lp(250,254,ss(t,a,c['sixty'])),lp(1.12,1.22,ss(t,a,c['sixty'])));LB(v,t,a+.04,c['sixty']-.05,'REPORT IT','NOW')
    elif t<c['inn']:                                # back in the hall
        a,b=c['sixty'],c['bowl'];cam=keys(t,[(a,(135,240,1.12)),(b-.1,(135,240,1.0)),(c['inn'],(135,240,1.0))]);v,P=hall(t,cam,SICK,lum=lp(1.,.55,ss(t,b,b+.2)));top(v,32)
        LB(v,t,a+.03,b-.05,'60 GUESTS','',None,GOLD)
        if t>b:mini(v,FOOD['bowl'],135,214,max(8,170*ss(t,b,b+.16)*(1+.10*math.sin(cl((t-b)/.3)*math.pi))));LB(v,t,b+.02,c['inn']-.05,'ONE BOWL','')
    else:
        a=c['inn'];im=dish(FOOD['bird'],190);steam(im,t,140,262);aura(im,t,142,lp(150,226,ss(t,a+.30,a+.62)),50);v,_=view(im,150,264,1.12+.10*ss(t,a,LOOP));LB(v,t,a+.05,LOOP-.06,'THE CHICKEN','WAS INNOCENT',None,GRN)
    return cuts(v,t,C,CUTS)
CUTS=['mid','which','blames','most','only','list','split','free','now','rates','susp','clock','toxin','lab','stop','sample','report','sixty','inn',LOOP]
if __name__=='__main__':main('guestlist',frame,DUR,sys.argv)
