import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/stone')
from inner import *
from kit import _b
import people
C,DUR=cues('stone',json.load(open(HERE+'cues.json')),tail=1.0)
c=C
ROLL=A('roll0')+A('roll1');RIG=A('rigid');SCAN=A('scan');VI=A('vial');BM_=A('bmap');MANF=people.Man('bust')
g_=lambda c0,w:np.exp(-((YS-c0)/w)**2)
def lq(a,b):return np.array([ss(q,a,b) for q in YS])
# ---------- small things
def drop(im,x,y,r=3,col=((20,60,96),(120,200,236),(244,254,255))):
    x,y=int(x),int(y)
    if not(4<x<W-5 and 4<y<H-5):return
    p=np.array([(x,y-int(r*1.9)),(x-r,y),(x-r//2-1,y+r-1),(x+r//2+1,y+r-1),(x+r,y)],np.int32);cv2.fillPoly(im,[p],col[1]);cv2.polylines(im,[p],True,col[0],1);im[y-1:y+1,x-r//2:x-r//2+1]=col[2]
def dust(im,q,x,y,n=16,seed=1,k=1.):
    if not 0<=q<.8:return
    r=np.random.default_rng(seed);q/=.8
    for i in range(n):
        s=1 if i%2 else -1;px=x+s*(8+r.uniform(15,70)*k*q**.6);py=y-r.uniform(0,28)*k*q**.5;rr=(3+9*q)*r.uniform(.6,1.1);m=((X_-px)**2+((Y_-py)*1.4)**2<rr*rr)&(TILE<.7*(1-q));im[m]=(im[m]*.35+np.array([240,214,176])*.65).astype(np.uint8)
def chips(im,q,x,y,n=14,seed=2):
    if not 0<=q<.55:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-2.9,-.25);s=r.uniform(60,230);px=x+math.cos(a)*s*q;py=y+math.sin(a)*s*q+420*q*q;z=1+i%3
        if 2<px<W-4 and 2<py<H-4:im[int(py)-1:int(py)+z+1,int(px)-1:int(px)+z+1]=(50,24,8);im[int(py):int(py)+z,int(px):int(px)+z]=(246,206,120)
def zig(im,x,y,t,n=6,R=34,col=(255,60,60)):
    for i in range(n):
        a=i*2*math.pi/n+.35*math.sin(t*3);q=(t*2.2+i*.37)%1;r0=R*(.55+.5*q);p=[(x+math.cos(a+.13*(-1)**j)*(r0+j*9),y+math.sin(a+.13*(-1)**j)*(r0+j*9)) for j in range(4)];p=[np.array(p).round().astype(np.int32)];cv2.polylines(im,p,False,(50,4,14),4);cv2.polylines(im,p,False,col if q<.6 else (255,190,120),2)
# ---------- close-up of the kitchen floor
def _tile():
    n1,n2,n3=noise(H,W,1.1,3),noise(H,W,5,4),noise(H,W,40,5);a=math.radians(-13);U=(X_-150)*math.cos(a)-(Y_-250)*math.sin(a);V=(X_-150)*math.sin(a)+(Y_-250)*math.cos(a);gx,gy=U+118,V+96;lit=.64+.05*n3-.0011*np.hypot(X_-120,(Y_-230)*.8);gl=.30*np.exp(-(((X_-70)/70)**2+((Y_-150)/90)**2))
    A1=hx('3a160e 5c2616 80361f a24a2a be6038 d47c4e e69c6e f4c096');A2=hx('4e4234 74644e 988668 b6a484 cebfa0 e0d4b8 eee6d0 faf6e8');v=np.clip(lit+gl+.045*n1+.022*n2,0,.99);q=((gx>0)^(gy>0));im=np.where(q[...,None],ramp(v,A2,.9),ramp(v,A1,.9))
    r=np.random.default_rng(5)
    for i in range(420):x,y=r.integers(2,W-2),r.integers(2,H-2);im[y,x]=(im[y,x]*(.7 if i%2 else 1.2)).clip(0,255)
    for g in(gx,gy):
        d=np.abs(g);k=d<5;im[k]=ramp(np.clip(.34+.10*n1+.10*n2,0,.99),hx('1c1412 30241f 463630 5e4a42'),.9)[k];k=(g>-7)&(g<=-5);im[k]=np.clip(im[k]*.6,0,255);k=(g>=5)&(g<7);im[k]=np.clip(im[k]*1.18+12,0,255)
    return im.astype(np.uint8)
TILEIM=cache('tile.pkl',_tile)
def shad(im,x,y,rx,ry,k=.42,al=.86):q=(((X_-x)/rx)**2+((Y_-y)/ry)**2);m=(q<1)&(TILE<al*(1.25-q*.6));im[m]=(im[m]*k).astype(np.uint8)
RX,RY,SX,SY=180,280,82,268
def macro(t,sy=None,rock=0.,rot=0,rr=0):
    """sy: height of the stone above the tile, None = no stone yet"""
    im=TILEIM.copy();hop=-14*abs(math.sin(min(rock,1)*math.pi)) if rock>0 else 0
    shad(im,RX+8,RY+19,72-abs(hop),15,.40);spr(im,SM['rice'][rr%4],RX,RY+hop,-2*math.sin(rock*9)*(rock<1),.72)
    if sy is not None:
        h=max(0,sy);shad(im,SX+6+h*.10,SY+25,33+h*.05,11+h*.02,.40,.9-.004*min(h,150));s=SM['big'][rot%12];spr(im,s,SX,SY-h,0,.64)
        q=(t*1.3)%1
        if q<.3 and h<3:
            for dx,dy in((-12,-16),(13,-8)):
                z=int(5*math.sin(q/.3*math.pi));x,y=SX+dx,SY+dy;im[y-z:y+z+1,x]=(255,255,240);im[y,x-z:x+z+1]=(255,255,240)
    return im
def bounce(q):
    if q<.24:return 175*(1-(q/.24)**2)
    if q<.46:u=(q-.24)/.22;return 34*4*u*(1-u)
    if q<.56:u=(q-.46)/.10;return 7*4*u*(1-u)
    return 0
# ---------- kitchen
def room(t,spd=1.,pain=1.,frame=None):
    d=ROLL[int(t*spd/2.35*26)%26] if frame is None else frame;im=d['im'].copy();x,y=d['fl'];hx_,hy_=d['hd'];x,y=lp(x,hx_,.20),lp(y,hy_,.20)
    if pain>0:
        z=im.copy();halo(z,x,y,46+8*math.sin(t*9),(255,30,30),.95*pain);sh_=d['man']&(im[...,0].astype(int)>im[...,2]+50);im[sh_]=z[sh_];zig(im,x,y,t)
    if 1:pass
    hx_,hy_=d['hd'];r=np.random.default_rng(int(t*3))
    for i in range(5):q=(t*3+i/5)%1;a=r.uniform(-3.0,-.1);drop(im,hx_+math.cos(a)*(16+30*q),hy_+math.sin(a)*(16+30*q)+22*q*q,2+i%2)
    return im,(x,y),(hx_,hy_)
def lens(v,t,cx=205,cy=100,R=58,k=1.):
    """magnifier: the stone beside the rice"""
    R=int(R*k)
    if R<6:return
    z=macro(t,0,rot=int(t*2.4));s=cv2.resize(z[190:350,54:254+14],(152,114),interpolation=0) if False else z[190:350,48:268];s=cv2.resize(s,(int(220*.56),int(160*.56)*1),interpolation=0);b=np.zeros((2*R+1,2*R+1,3),np.uint8);bg=cv2.resize(TILEIM[60:200,60:200],(2*R+1,2*R+1),interpolation=0);b[:]=bg
    h,w=s.shape[:2];y0,x0=(2*R+1-h)//2,(2*R+1-w)//2;ys,xs=max(0,-y0),max(0,-x0);y0,x0=max(0,y0),max(0,x0);hh_,ww=min(h-2*ys,2*R+1-y0),min(w-2*xs,2*R+1-x0);b[y0:y0+hh_,x0:x0+ww]=s[ys:ys+hh_,xs:xs+ww]
    yy,xx=np.mgrid[-R:R+1,-R:R+1];m=xx**2+yy**2<=(R-1)**2;gl=((xx+R*.36)**2+(yy+R*.46)**2<(R*.23)**2)&(TILE[:2*R+1,:2*R+1]<.35);b[gl]=(255,255,250)
    a=math.radians(128);e=(int(cx+math.cos(a)*(R+34)),int(cy+math.sin(a)*(R+34)));s_=(int(cx+math.cos(a)*(R+3)),int(cy+math.sin(a)*(R+3)));cv2.line(v,s_,e,(20,10,8),13);cv2.line(v,s_,e,(124,62,26),9);cv2.line(v,(s_[0]-2,s_[1]-1),(e[0]-2,e[1]-1),(206,128,62),3)
    cv2.circle(v,(cx+2,cy+3),R+4,(14,8,12),-1);y0,x0=cy-R,cx-R;y1,x1=max(0,y0),max(0,x0);y2,x2=min(VH,cy+R+1),min(VW,cx+R+1);mm=m[y1-y0:y2-y0,x1-x0:x2-x0];v[y1:y2,x1:x2][mm]=b[y1-y0:y2-y0,x1-x0:x2-x0][mm]
    cv2.circle(v,(cx,cy),R+2,(20,12,14),7);cv2.circle(v,(cx,cy),R+2,(214,170,84),4);cv2.circle(v,(cx-1,cy-1),R+3,(255,234,170),1)
# ---------- inside the pipe
STY=292
def pipe_flow(t):
    q=((t-c['thin'])*190+110)%440-70;L=5+19*g_(q,46);w=.9*g_(q-92,34);return ureter(t,L-1.5*w,np.abs(YS-q)<86,w,scroll=0)
def pipe_stone(t,ts,press,waves=(),cloud=0.,red=0.,stent=None,tilt=0.):
    """ts: time it jams; press 0..1 urine piling up"""
    q=t-ts;sy=STY if q>0 else lp(-40,STY,1-(-q/1.15)**1.5 if q>-1.15 else 0)
    up=1-lq(sy+2,sy+44);L=6.5+(9+23*press)*(1-lq(sy-60,sy+30))*(1 if q>-1.2 else 0)+19*g_(sy+4,27);w=np.zeros(H)
    for a in waves:
        u=(t-a)/.62
        if -.1<u<1.05:w=np.maximum(w,g_(lp(20,sy-52,cl(u)),40)*min(1,(1.05-u)*5));
    L=L-(7+11*press)*w;L=np.maximum(L,4.5)
    if stent:L=np.maximum(L,11)
    fl=YS<sy+(0 if not stent else 0);j=(1.8*math.sin(t*60) if any(0<t-a-.55<.22 for a in waves) or 0<q<.2 else 0);im=ureter(t,L,fl,w,cloud,red=red)
    if stent:st(im,t,stent,cloud)
    x=float(CXL[int(cl(sy,0,H-1))])+(9 if stent else 0)+j;i=int(t*9)%12 if q<0 else 2;shade_stone(im,x,sy,i,.98,tilt)
    if 0<q<.5 or any(0<t-a-.55<.25 for a in waves):
        qq=q if 0<q<.5 else min(t-a-.55 for a in waves if t-a-.55>0);r=int(30+60*qq);cv2.circle(im,(int(x),int(sy)),r,(255,236,190),1);cv2.circle(im,(int(x),int(sy)),r-3,(255,120,90),1)
    return im,(x,sy)
def st(im,t,k,cloud):
    """soft plastic stent, coming up from below; k 0..1"""
    top=int(lp(H,-20,k));P=[(float(CXL[max(0,y)])-(11*math.exp(-((y-STY)/46)**2)),y) for y in range(top,H,6)]
    if len(P)<3:return
    cu=[(P[0][0]+14*math.cos(a)-14,top-14*math.sin(a)*1.) for a in np.linspace(0,4.6,16)] if False else [];P=cu[::-1]+P;p=[np.array(P).round().astype(np.int32)]
    cv2.polylines(im,p,False,(6,20,46),15);cv2.polylines(im,p,False,(30,104,176),11);cv2.polylines(im,p,False,(96,180,232),7)
    q=[np.array([(a-3,b) for a,b in P]).round().astype(np.int32)];cv2.polylines(im,q,False,(214,244,255),1)
    for y in range(top+8,H-4,26):x=int(float(CXL[max(0,min(H-1,y))])-(11*math.exp(-((y-STY)/46)**2)));cv2.circle(im,(x,y),3,(10,36,66),-1)
    if k>.8:
        for i in range(24):y=(t*170+i*23)%(H-top)+top;x=float(CXL[max(0,min(H-1,int(y)))])-(11*math.exp(-((y-STY)/46)**2));cv2.circle(im,(int(x),int(y)),3,(60,60,20),-1);cv2.circle(im,(int(x),int(y)),2,(196,190,92),-1)
_KS=[tuple(p) for p in URD[::-1]]+[tuple(p) for p in URP[::-1]]+[(PV[0]-2,PV[1]+2)]
_KS=[(x-(4 if 330<y<372 else 0),y) for x,y in _KS];_e=_KS[-1];_KS+=[(_e[0]+15+15*math.cos(a),_e[1]-2-15*math.sin(a)) for a in np.linspace(math.pi,-2.6,20)]
def kstent(im,t):
    p=[np.array(_KS).round().astype(np.int32)];cv2.polylines(im,p,False,(6,20,46),9);cv2.polylines(im,p,False,(30,104,176),7);cv2.polylines(im,p,False,(110,190,238),4);cv2.polylines(im,[p[0]-np.array([1,1])],False,(224,248,255),1)
    for j in range(16):x,y=along(_KS,1-((t*.6+j/16)%1));cv2.circle(im,(int(x),int(y)),2,(60,60,20),-1);im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(214,206,110)
    shade_stone(im,USTONE[0]+8,USTONE[1]+1,3,.52,20)
# ---------- bodies on the x-ray map
def mapbeads(im,t,n=9,stop=1.):
    for j in range(n):
        u=(t*.42+j/n)%1
        if u<stop:x,y=along(XM['UL'],u);_b(im,x,y,2.6,hx('b87a10 ffd24a fff3b0'),(70,34,4))
        x,y=along(XM['UR'],(u+.4)%1);_b(im,x,y,2.,hx('8a5c14 d8a83a f2dc90'),(50,26,4))
_ul=np.asarray(XM['UL'],float);DU=polyd(X_,Y_,[tuple(p) for p in _ul[::4]])[0]
_blm=cv2.erode(BM_['bl']['m'].astype(np.uint8),np.ones((7,7)))>0
def _bmap():
    im=ramp(np.clip(.34+.10*noise(H,W,24,2)+.05*noise(H,W,2,7),0,.99),hx('140e28 1e163a 2a204e 383068'),.9);b=BM_['bone'];l=(b['im']@np.array([.3,.59,.11]))/255.;q=b['m'];im[cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0]=(16,10,34);im[q]=ramp(np.clip(l*.96,0,.99),hx('2a2456 463f7e 6a64a6 928ec8 bab8e2 e4e2f8'),.9)[q]
    for g in(BM_['org'],BM_['bl']):e=cv2.dilate(g['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,6,18);im[g['m']]=g['im'][g['m']]
    return im
BMAP=cache('bmapc.pkl',_bmap);_by=np.nonzero(_blm)[0];BY0,BY1=_by.min(),_by.max();BXc=np.nonzero(_blm)[1].mean()
def bladder(t,tp):
    im=BMAP.copy();wl=BY0+(BY1-BY0)*.26+1.5*np.sin(X_/9+t*5)+(5*np.sin((X_-BXc)/6-t*20)*math.exp(-3*(t-tp)) if t>tp else 0);f=_blm&(Y_>wl);im[_blm]=(im[_blm]*.36).astype(np.uint8);d=np.hypot((X_-BXc+22)/70,(Y_-(BY0+BY1)/2+4)/40);im[f]=ramp(np.clip(.82-.42*d+.05*np.sin(X_/7+t*3)+.03*noise_(),0,.99),YEL_,.8)[f];im[f&(Y_<wl+2)]=(255,250,206)
    UL=np.asarray(BM_['UL'],float)
    q=(t-(tp-1.0));
    if q<1.:u=lp(.62,1.,ss(q,0,1)**1.2);x,y=along(UL,u);k=(np.hypot(X_-x,Y_-y)<13)&(DB<11);im[k]=np.clip(im[k]*1.2+20,0,255).astype(np.uint8);halo(im,x,y,24,(255,220,120),.5);shade_stone(im,x+math.sin(t*50),y,int(t*12),.62,0,'sml')
    else:
        x0,y0=along(UL,1.);u=q-1.;x=lp(x0,BXc-6,ss(u,0,.4));y=min(BY1-11,lp(y0,wl_mid(),ss(u,0,.12))+60*u*u*3);shade_stone(im,x,y,int(min(u,.6)*14),.62,0,'sml');chips(im,u,x0-10,y0+6,12,5)
        if u<.45:
            for r in(int(8+70*u),int(2+70*u)):cv2.circle(im,(int(x0-6),int(y0+4)),r,(255,244,180),1)
    return im
_n0=noise(H,W,3,8)
def noise_():return _n0
def wl_mid():return BY0+(BY1-BY0)*.3
DB=polyd(X_,Y_,[tuple(p) for p in np.asarray(BM_['UL'],float)[::4]])[0]
def _ctin():
    b,g=XM['bone'],XM['org'];im=np.zeros((H,W));s=XM['skin']['m'];im[s]=.22;im[g['m']]=.46+.12*(g['im'][g['m']].mean(-1)/255);k=b['m'];im[k]=.55+.4*(b['im'][k].mean(-1)/255);im+=.03*noise(H,W,1.,4);z=ramp(np.clip(im,0,.99),hx('05070a 14181e 2c333c 4c5660 76828c a6b0b8 d6dde2 ffffff'),.8);return cv2.resize(z[150:466,30:280],(104,132),interpolation=cv2.INTER_AREA)
CTIN=_ctin()
def ctbox(v,t,t0,x=14,y=30):
    if t<t0:return
    h=int(132*ss(t,t0,t0+.14));v[y+3:y+h+3,x+3:x+107]=(6,6,10);v[y-3:y+h+3,x-3:x+107]=(150,214,226);v[y-1:y+h+1,x-1:x+105]=(8,10,16);v[y:y+h,x:x+104]=CTIN[:h]
    p=along(XM['UL'],.45);px,py=int(x+(p[0]-30)*104/250),int(y+(p[1]-150)*132/316);ln=int(((t-t0)/.42)*132)
    if ln<h:v[y+ln:y+ln+2,x:x+104]=(120,240,255)
    if y+ln>py and h>130:
        cv2.circle(v,(px,py),4,(20,8,10),-1);cv2.circle(v,(px,py),3,(255,255,255),-1);R=8+int(3*math.sin(t*16));cv2.circle(v,(px,py),R+1,(20,8,10),1);cv2.circle(v,(px,py),R,(255,70,70),1)
# ---------- pain strip
def painstrip(v,t,t0,x0=14,y0=392,w=242,h=40):
    if t<t0:return
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,10);v[y0-2:y0+h+2,x0-2:x0+w+2]=(200,90,96);v[y0:y0+h,x0:x0+w]=(26,8,16);v[y0:y0+h:8,x0:x0+w]=(48,14,26);v[y0:y0+h,x0:x0+w:12]=(48,14,26);txt(v,(x0+6,y0+5),'PAIN',SK,(255,170,160))
    f=lambda T:max(0,math.sin((T-t0)*2*math.pi/1.0-1.2))**1.6 if T>t0-.3 else 0;p=[np.array([(x0+38+i,int(y0+h-6-27*f(t-(w-46-i)/80.))) for i in range(w-46)],np.int32)];cv2.polylines(v,p,False,(110,10,24),4);cv2.polylines(v,p,False,(255,86,86),2);e=p[0][-1];cv2.circle(v,(int(e[0]),int(e[1])),3,(255,236,220),-1)
# ---------- tray
def _tray():
    v=.40+.10*noise(H,W,30,3)-.0008*np.abs(X_-130)+.05*noise(H,W,2,5);im=ramp(np.clip(v+.25*np.exp(-(((X_-90)/110)**2+((Y_-150)/130)**2)),0,.99),hx('0a2624 10383a 184e50 226668 328284 4ca0a0'),.9)
    for x in range(0,W,50):im[:352,x:x+2]=(im[:352,x:x+2]*.7).astype(np.uint8);im[:352,x+2:x+3]=np.clip(im[:352,x+2:x+3]*1.2+8,0,255)
    for y in range(20,352,50):im[y:y+2]=(im[y:y+2]*.7).astype(np.uint8);im[y+2]=np.clip(im[y+2]*1.2+8,0,255)
    k=Y_>338;s=.52+.16*np.sin(X_/70.+Y_/30.)+.06*noise(H,W,1.,8)+.10*noise(H,W,(20),9)-.0016*(Y_-338);im[k]=ramp(np.clip(s,0,.99),hx('28323e 465462 68788a 8e9eae b2c0cc d4dee6 f2f7fa'),.9)[k];im[336:339]=(240,248,250);im[339:342]=(70,84,98);im[330:336]=(im[330:336]*.6).astype(np.uint8);return im
TRAY=cache('tray.pkl',_tray)
def _lab(s,w,col):
    a=s[0].copy();txt(a,(75,163),w,VT(32),col,'mm');a[146:148,18:133]=col;a[179:181,18:133]=col;return a,s[1]
VI['mor']=_lab(VI['mor'],'MORPHINE',(150,24,44));VI['nsa']=_lab(VI['nsa'],'NSAID',(12,96,72))
def vial(im,s,x,y=262,rot=0.,refl=True):
    a,m=s
    if refl:
        q=np.zeros((H,W,3),np.uint8);mm=put(q,a[::-1],m[::-1],x,y+282,1.,-rot);k=mm&(TILE<.30)&(Y_>340);im[k]=(im[k]*.5+q[k]*.5).astype(np.uint8);shad(im,x+16,y+140,74,12,.45)
    put(im,a,m,x,y,1.,rot)
# ---------- fever face
def _ward():
    im=ramp(np.clip(.42+.10*noise(H,W,30,3)+.04*noise(H,W,2,5)-.0009*Y_,0,.99),hx('1a0e1c 2c1630 422048 5a3060 744678'),.9);u,w=(X_-150)/172,(Y_-300)/196;d=(np.abs(u)**3.2+np.abs(w)**3.2);k=d<1;v=.66-.24*u*.6-.20*w*.4-.30*d**2+.06*noise(H,W,7,6)+.06*np.sin(X_/13+Y_/29.)*(d>.3)-.24*np.exp(-(((X_-150)/92)**2+((Y_-250)/140)**2));im[k]=ramp(np.clip(v,0,.99),hx('303a5c 4a5880 6e7ea6 94a4c6 bccadf dee7f1 f8fbfe'),.9)[k];im[(d>=1)&(d<1.03)]=(20,14,30);return im
WARD=cache('ward.pkl',_ward)
def feverface(t,k):
    im=WARD.copy();q=.5+.5*math.sin(t*5);a=MANF.face(open=(.42+.1*round(q),)*2,pup=(2.2,2.2),gaze=(0,-1.5),mouth=.25+.15*round(.5+.5*math.sin(t*7)),brow=-.1,pain=1.);dx=1.6*math.sin(t*38);put(im,a,MANF.m,150+dx,322+2*math.sin(t*5),.86,0,tint=((255,50,30),.10+.12*k))
    r=np.random.default_rng(2);P=[(108,150),(150,142),(190,152),(226,170),(98,206),(84,236),(214,232),(228,250),(124,284),(186,288)]
    for i,(x,y) in enumerate(P):
        z=(t*r.uniform(.5,.9)+r.uniform())%1;yy=y+(0 if z<.35 else 60*((z-.35)/.65)**1.7);drop(im,x+dx,yy,2+i%3 if z>.2 else 2)
    return im
def thermo(v,t,k,x=232,y=40):
    h=150;yy,xx=np.mgrid[0:h,0:34];cx=17;g=((np.abs(xx-cx)<7)&(yy>8)&(yy<122))|((xx-cx)**2+(yy-8)**2<49)|((xx-cx)**2+(yy-130)**2<144);o=cv2.dilate(g.astype(np.uint8),np.ones((5,5)))>0;b=v[y-4:y-4+h,x-17:x+17];b[o]=(16,12,22);b[g]=(206,220,230);b[g&(xx<cx-3)]=(250,254,255);i=((np.abs(xx-cx)<4)&(yy>12)&(yy<128))|((xx-cx)**2+(yy-130)**2<81);b[i]=(50,40,58);top=lp(104,22,k);r=i&(yy>top);b[r]=(236,40,48);b[r&(xx<cx-1)]=(255,150,130)
    for q in range(24,110,12):b[q,cx+7:cx+12]=(250,246,232);b[q+1,cx+7:cx+12]=(16,12,22)
# ---------- pressure story
def P_(t):
    for a,b,x,y in((0,c['make'],.10,.10),(c['make'],c['climb'],.12,.34),(c['climb'],c['pipesq'],.34,.62),(c['pipesq'],c['kidst'],.62,.80),(c['kidst'],c['thats'],.80,1.),(c['thats'],c['down'],.97,.97),(c['down'],c['scan'],.95,.42),(c['scan'],c['infected'],.42,.80),(c['infected'],c['drain'],.86,1.),(c['drain'],c['drain']+.4,1.,1.),(c['drain']+.4,c['small']-.3,1.,.12),(c['small']-.3,DUR,.12,.1)):
        if a<=t<b:return lp(x,y,ss(t,a,b))
    return .1
def frame(t):
    if t<c['man']:                                   # the stone lands beside a grain of rice
        q=t;im=macro(t,bounce(q),rock=cl((q-.24)/.4) if q>.24 else 0,rot=int(q*20) if q<.56 else 11,rr=1 if .26<q<.38 else 0);dust(im,q-.24,SX,SY+30,14,1,.7);chips(im,q-.24,SX,SY+22,16);a=shake(q-.24,5);v,p=view(im,144+a[0],250+a[1],lp(1.14,1.27,ss(q,.15,.6)))
    elif t<c['pipe']:                                # he rolls
        a=c['man'];im,fl,hd=room(t-a+.62,1.);z=t-a;q=ss(t,c['pipe']-.42,c['pipe']);dx,dy=shake(z,6);b=keys(t,[(a,(150,250,1.10)),(c['why'],(150,250,1.10)),(c['why']+.9,(150,236,1.26)),(c['pipe'],(150,236,1.30))]);b=[lp(b[0],fl[0],q),lp(b[1],fl[1],q),lp(b[2],3.6,q)];v,p=view(im,b[0]+dx,b[1]+dy,b[2])
        k=ss(t,a+.05,a+.22)*(1-ss(t,c['why']+.15,c['why']+.32));lens(v,t,68,92,56,k);LB(v,t,a+.02,c['why']-.04,'SMALLER THAN','A GRAIN OF RICE',(41,104) if k>.9 else None,GOLD)
        LB(v,t,c['why'],c['pipe']-.25,'SO WHY IS HE','ON THE FLOOR?')
    elif t<c['thin']:                                # the pipe from his kidney
        a=c['pipe'];im=MAP.copy();mapbeads(im,t);k=ss(t,a+.35,a+.7);gl=(DU<9)&(DU>4.5)&(TILE<(.35+.3*math.sin(t*9))*k);im[gl]=(255,226,120);x,y=along(XM['UL'],.42);v,p=view(im,*keys(t,[(a,(170,250,1.10)),(a+.45,(170,250,1.14)),(c['thin'],(196,290,2.0))]));LB(v,t,a+.05,c['thin']-.05,'THE PIPE','FROM HIS KIDNEY',p(x,y) if t>a+.4 else None,GOLD)
    elif t<c['came']-.05:                            # thin, made of muscle
        a=c['thin'];im=pipe_flow(t);v,p=view(im,*keys(t,[(a,(150,230,2.0)),(a+.7,(150,240,1.12)),(c['came'],(158,240,1.24))]));LB(v,t,a+.05,c['came']-.12,'THIN','MADE OF MUSCLE',p(218,300) if t>a+.6 else None)
    elif t<c['make']:                                # the stone jams
        j=c['jam'];im,(x,y)=pipe_stone(t,j,.10+.25*ss(t,j,c['make']));dx,dy=shake(t-j,7);v,p=view(im,*[m+n for m,n in zip(keys(t,[(c['came'],(158,220,1.14)),(j,(156,262,1.16)),(c['isnt'],(156,270,1.25)),(c['make'],(156,276,1.62))]),(dx,dy,0))]);gauge(v,t,P_(t)+.10*math.exp(-6*max(0,t-j)) if t>j else .1,t0=j+.25);LB(v,t,c['came']-.02,c['isnt']-.05,'THE STONE','GETS STUCK',p(x-14,y-10) if t>j+.1 else None);LB(v,t,c['isnt'],c['make']-.05,'BUT THE STONE','ISN\'T THE PAIN',p(x-14,y-4),GOLD)
    elif t<c['pipesq']:                              # the kidney never stops
        a=c['make'];pr=P_(t);k=lp(.02,.42,ss(t,a+.4,c['pipesq']));im=kidney(t,k,red=.25*ss(t,c['climb'],c['pipesq']));v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['now'],(146,262,1.14)),(c['now']+.45,(112,300,1.62)),(c['climb']-.1,(112,300,1.66)),(c['climb']+.35,(148,264,1.16)),(c['pipesq'],(148,264,1.22))]));gauge(v,t,pr);LB(v,t,a+.03,c['now']-.04,'THE KIDNEY KEEPS','MAKING URINE',None,GOLD);LB(v,t,c['now']+.02,c['climb']-.04,'NOW IT HAS','NOWHERE TO GO',p(USTONE[0],USTONE[1]-8) if t>c['now']+.42 else None);LB(v,t,c['climb']+.02,c['pipesq']-.05,'SO THE PRESSURE','CLIMBS')
    elif t<c['kidst']:                               # squeeze, and again, and again
        a=c['pipesq'];im,(x,y)=pipe_stone(t,-9,lp(.5,.9,ss(t,a,c['kidst'])),waves=(a+.12,c['ag1']-.12,c['ag2']-.18),red=.35*ss(t,a,c['kidst']));v,p=view(im,*keys(t,[(a,(156,220,1.12)),(c['ag1'],(156,232,1.14)),(c['kidst'],(156,250,1.32))]));gauge(v,t,P_(t));LB(v,t,a+.02,c['ag1']-.05,'THE PIPE','SQUEEZES');LB(v,t,c['ag1']-.02,c['kidst']-.05,'AGAIN','AND AGAIN')
    elif t<c['waves']:                               # the balloon
        a=c['kidst'];b=c['thats'];k=lp(.42,1.,ss(t,a,b-.15))+(.05*math.sin(t*14)-.05 if t>b else 0);im=kidney(t,k,red=lp(.25,.55,ss(t,a,b))+(.4*abs(math.sin((t-b)*7)) if t>b else 0),jolt=1.);dx,dy=shake(t-b,6)
        if t>b:zig(im,150,275,t,9,118)
        v,p=view(im,*[m+n for m,n in zip(keys(t,[(a,(146,266,1.30)),(b,(150,262,1.12)),(c['waves'],(150,262,1.18))]),(dx,dy,0))]);gauge(v,t,P_(t));LB(v,t,a+.03,b-.05,'THE KIDNEY','STRETCHES',None,GOLD);LB(v,t,b,c['waves']-.05,'THAT\'S','THE PAIN')
        if t>b and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['still']:                               # waves, back to groin
        a=c['waves'];im=MAP.copy();P=XM['pain'];kx,ky=XM['kL'];halo(im,kx,ky,44+8*math.sin(t*6.3),(255,50,50),.6);g=ss(t,c['back']-.1,c['groin']+.25)
        n=int(len(P)*g)
        if n>2:q=[np.array(P[:n]).round().astype(np.int32)];cv2.polylines(im,q,False,(70,6,20),13);cv2.polylines(im,q,False,(190,30,44),9);cv2.polylines(im,q,False,(255,110,90),3)
        for j in range(4):
            u=(t*1.0+j/4)%1
            if u<g:
                x,y=along(P,u);x2,y2=along(P,min(1,u+.05));an=math.atan2(y2-y,x2-x) if u<.95 else 1.9;w=16;pp=[np.array([(x+math.cos(an+s*1.9)*w-math.cos(an)*2,y+math.sin(an+s*1.9)*w-math.sin(an)*2) for s in np.linspace(-1,1,9)]).round().astype(np.int32)];
                pp=[np.array([(x-math.cos(an)*8-math.sin(an)*w,y-math.sin(an)*8+math.cos(an)*w),(x+math.cos(an)*7,y+math.sin(an)*7),(x-math.cos(an)*8+math.sin(an)*w,y-math.sin(an)*8-math.cos(an)*w)]).round().astype(np.int32)];cv2.polylines(im,pp,False,(60,4,16),8);cv2.polylines(im,pp,False,(255,226,170),4)
        v,p=view(im,*keys(t,[(a,(168,300,1.10)),(c['back'],(172,316,1.13)),(c['still'],(176,322,1.17))]));painstrip(v,t,a+.05);LB(v,t,a+.05,c['back']-.03,'IT COMES','IN WAVES',None,RED,34);LB(v,t,c['back'],c['still']-.05,'FROM THE BACK','TO THE GROIN',None,RED,34)
    elif t<c['belly']:                               # he can't lie still
        a=c['still'];im,fl,hd=room(t,1.1);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['rem'],(150,246,1.18)),(c['belly'],(150,240,1.32))]))
        if t<c['rem']-.02:x=card(v,t-a-.02,'HE\'S','EXAGGERATING',356);cross(v,t-a-.50,*x)
        LB(v,t,c['rem'],c['belly']-.04,'STONE PAIN:','HE KEEPS ROLLING')
    elif t<c['what']:                                # belly infection: rigid
        a=c['belly'];d=RIG[int(t*1.4)%2];im=d['im'].copy();x,y=d['be'];y-=20;g=ss(t,a+.05,a+.5);halo(im,x,y,46+3*math.sin(t*3),(255,30,30),.95*g);halo(im,x,y,24,(255,190,90),.55*g)
        r=np.random.default_rng(5)
        for i in range(24):
            q=(t*.18+r.uniform())%1;xx,yy=r.uniform(20,280),r.uniform(40,440)-20*q;im[int(yy)-1:int(yy)+1,int(xx)-1:int(xx)+1]=(236,206,160)
        v,p=view(im,*keys(t,[(a,(150,246,1.12)),(c['dare'],(150,246,1.30)),(c['what'],(150,244,1.42))]));LB(v,t,a+.03,c['dare']-.04,'INFECTED BELLY?',"",p(x,y) if t>a+.3 else None);LB(v,t,c['dare'],c['what']-.04,'HE WOULDN\'T','DARE TO MOVE',None,CY)
    elif t<c['down']:                                # what do you give him
        a=c['what'];m,n=c['mor'],c['anti'];im=TRAY.copy();q=t-(n-.22)
        if t<n+.1:y=lp(-160,240,ss(t,a-.05,a+.25))+(-8*abs(math.sin((t-a-.25)*14))*math.exp(-6*(t-a-.25)) if t>a+.25 else 0);vial(im,VI['mor'],150+(q*q*1500 if q>0 else 0)+1.2*math.sin(t*5),y+(-60*q if q>0 else 0),-q*260 if q>0 else 0,q<=0)
        if t>n-.1:u=ss(t,n-.1,n+.22);vial(im,VI['nsa'],lp(-90,150,u)+6*math.exp(-6*max(0,t-n-.22))*math.sin(max(0,t-n-.22)*24),240,lp(16,0,u))
        if t>n+.25:
            for j in range(10):
                an=j*.628+t*.8;r0=112+7*math.sin(t*6+j);x0,y0=150+math.cos(an)*r0*.86,250+math.sin(an)*r0*1.25;x1,y1=150+math.cos(an)*(r0+13)*.86,250+math.sin(an)*(r0+13)*1.25;cv2.line(im,(int(x0),int(y0)),(int(x1),int(y1)),(6,50,40),4);cv2.line(im,(int(x0),int(y0)),(int(x1),int(y1)),(140,255,214),2)
        v,p=view(im,*keys(t,[(a,(150,262,1.10)),(m,(150,258,1.18)),(n,(150,258,1.12)),(c['down'],(150,250,1.26))]));LB(v,t,a+.03,m-.06,'WHAT DO YOU','GIVE HIM?',None,GOLD)
        if m-.02<=t<n-.05:x=card(v,t-m+.02,'MORPHINE','FIRST',330);cross(v,t-m-.42,*x)
        LB(v,t,n+.10,c['down']-.05,'GIVE THIS FIRST:','ANTI-INFLAMMATORY',None,GRN)
    elif t<c['scan']:                                # the pressure falls
        a=c['down'];pr=P_(t);im=kidney(t,lp(.95,.45,ss(t,a+.1,c['scan']+.1)),red=.55*(1-ss(t,a+.1,c['scan']-.2)),drug=1.,urine=.5);v,p=view(im,*keys(t,[(a,(146,262,1.22)),(c['scan'],(148,262,1.12))]));gauge(v,t,pr);LB(v,t,a+.03,c['scan']-.05,'THE PRESSURE','COMES DOWN',None,GRN)
    elif t<c['most']:                                # scan
        a=c['scan'];d=SCAN[int(cl(ss(t,a-.15,a+.6)*9.99,0,9))];im=d['im'].copy();x,y=166,264;r=int(30+((t*90)%50));cv2.ellipse(im,(x,y),(int(r*1.05),int(r*1.1)),0,0,360,(120,236,250),1);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(c['most'],(154,256,1.18))]));ctbox(v,t,a+.10);LB(v,t,a+.02,c['most']-.05,'THEN SCAN',"",None,BLU)
    elif t<c['fever']:                               # small ones pass
        a=c['most'];tp=c['pass']+.10;im=bladder(t,tp);v,p=view(im,*keys(t,[(a,(176,200,1.25)),(tp,(158,262,1.25)),(c['fever'],(150,276,1.36))]));LB(v,t,a+.03,c['fever']-.05,'MOST SMALL ONES','PASS ON THEIR OWN',None,GRN)
    elif t<c['infected']:                            # unless there is a fever
        a=c['fever'];k=ss(t,a,a+.8);im=feverface(t,k);v,p=view(im,*keys(t,[(a,(150,250,1.10)),(c['infected'],(150,236,1.30))]));thermo(v,t,k);LB(v,t,a+.03,c['infected']-.05,'BUT IF HE','HAS A FEVER...')
        if t>a+.5 and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['drain']:                               # infected urine, trapped
        a=c['infected'];b=c['kill'];k=ss(t,a,a+.9);im=kidney(t,lp(.62,1.,ss(t,a,b)),cloud=k,urine=0,red=.2+.55*k+(.2*abs(math.sin(t*8)) if t>b else 0),germs=int(4+22*k),leak=ss(t,b-.1,b+.6) if t>b-.1 else 0,jolt=1.)
        v,p=view(im,*keys(t,[(a,(130,280,1.36)),(a+.9,(150,264,1.12)),(b-.1,(150,264,1.14)),(b+.7,(110,262,1.60)),(c['drain'],(106,262,1.72))]));gauge(v,t,P_(t));LB(v,t,a+.03,c['trap']-.03,'NOW IT\'S','INFECTED URINE');LB(v,t,c['trap'],b-.05,'TRAPPED','UNDER PRESSURE',p(USTONE[0],USTONE[1]-8));LB(v,t,b,c['drain']-.05,'THIS CAN KILL','HIM TONIGHT')
        if t>b and int(t*7)%2:edge(v,(224,30,50))
    elif t<c['wait']:                                # drain first
        a=c['drain'];k=ss(t,a-.05,a+.45);dr=ss(t,a+.40,c['small']);im,(x,y)=pipe_stone(t,-9,lp(.95,.12,dr),cloud=1.-.4*dr,red=.5*(1-dr),stent=max(.001,k));v,p=view(im,*keys(t,[(a,(150,290,1.14)),(a+.5,(150,250,1.12)),(c['wait'],(152,262,1.20))]));gauge(v,t,P_(t));LB(v,t,a+.02,c['wait']-.05,'DRAIN IT','FIRST',None,GRN)
    elif t<c['small']:                               # the stone can wait
        a=c['wait'];k=ss(t,a-.3,c['small']-.15);im=kidney(t,lp(.95,.15,k),cloud=1-k,red=.6*(1-k),urine=.6*k,germs=int(16*(1-k)),stone=False);kstent(im,t);v,p=view(im,*keys(t,[(a,(140,268,1.14)),(c['small'],(118,280,1.42))]));gauge(v,t,P_(t));LB(v,t,a+.02,c['small']-.05,'THE STONE','CAN WAIT',p(USTONE[0]+8,USTONE[1]) if t>a+.15 else None,GOLD)
    elif t<c['fit']:                                 # rice again
        a=c['small'];im=macro(t,0,rot=11+int((t-a)*2.2));v,p=view(im,*keys(t,[(a,(142,262,1.12)),(c['fit'],(140,264,1.26))]));LB(v,t,a+.03,c['fit']-.05,'SMALLER THAN','A GRAIN OF RICE',None,GOLD)
    elif t<c['loop']:                                # it only has to fit badly
        a=c['fit'];im,(x,y)=pipe_stone(t,-9,lp(.6,.95,ss(t,a,c['loop'])),waves=(a-.05,a+.62),red=.3,tilt=8*math.sin(t*3));v,p=view(im,*keys(t,[(a,(156,272,1.3)),(c['loop'],(156,276,1.8))]));LB(v,t,a+.02,c['loop']-.04,'IT ONLY HAS TO','FIT BADLY')
    else:                                            # the grain waits: loop
        q=t-DUR;im=macro(t,175+(-q)*900 if q>-.14 else None,rock=.02+.3*cl((t-c['loop'])/.3)*0,rot=0);r=np.random.default_rng(3)
        for i in range(20):
            u=(t*.3+r.uniform())%1;x,y=r.uniform(10,290)+8*math.sin(t+i),lp(420,60,u);im[int(y):int(y)+1+i%2,int(x):int(x)+1+i%2]=(255,232,190)
        v,p=view(im,*keys(t,[(c['loop'],(150,262,1.22)),(DUR,(142,262,1.10))]))
    return cuts(v,t,C,['man','pipe','thin','make','pipesq','kidst','waves','still','belly','what','down','scan','most','fever','infected','drain','wait','small','fit','loop'])
if __name__=='__main__':main('stone',frame,DUR,sys.argv)
