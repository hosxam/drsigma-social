"""thinlawn: heavy periods; the lining is a lawn, the hormonal coil is the gardener that keeps it short"""
import sys;sys.path[:0]=["/home/claude/px","/home/claude/px/vid/thinlawn"]
from kit import *
import kit,lawn as LW
from lawn import meadow,TQ
V_='/home/claude/px/vid/thinlawn/';pk=lambda n:pickle.load(open(V_+'a/'+n+'.pkl','rb'))
C,DUR=cues('thinlawn',dict(plans=('she plans',0,-.06),near=('around the',0,-.08),so=('so why',0,-.12),small=('smaller than',0,-.05),come=('come inside',0,-.12),womb=('the womb',0,-.05),each=('each month',0,-.12),thick=('thick and',0,-.12),lawn=('like a',0,-.05),ifno=('if theres',0,-.08),shed=('its shed',0,-.06),hers=('and hers',0,-.10),far=('far too',0,-.04),scr=('you could',0,-.12),roots=('but the',0,-.08),nxt=('next month',0,-.08),back=('is back',0,-.06),
 inst=('instead',0,-.12),gard=('a tiny',0,-.10),coil=('a coil',0,-.10),lets=('lets out',0,-.05),right=('right where',0,-.10),stops=('the lining',1,-.12),less=('and when',0,-.10),lessb=('theres less',1,-.05),usu=('usually',0,-.02),lot=('a lot',0,-.05),isnt=('it isnt',0,-.12),first=('the first',0,-.06),give=('so give',0,-.05),bef=('before you',0,-.05),chk=('first check',0,-.12),fib=('or has',0,-.06),bl=('and check',0,-.10),heavy=('because',0,-.10),hop=('hoping',0,-.12),noh=('or no',0,-.06),tab=('there are',0,-.12),just=('just for',0,-.10),risky=('some are',0,-.10),end=('next month',1,-.14),win=('the window',0,-.06)),tail=1.3)
c=C;LOOP=round(DUR-.40,3)
RD=(214,44,66);GR=(40,140,84);PU=(130,84,196);PK=(222,88,130);GO=(226,156,30)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def kf(t,K_):return float(np.interp(t,[a for a,_ in K_],[b for _,b in K_]))
def look(im,t,K_,sh=(0,0)):x,y,z=keys(t,K_);return view(im,x+sh[0],y+sh[1],z)
def spr(im,a,x,y,sc=1.,rot=0.,al=None,shadow=0):
    if shadow:put(im,np.zeros_like(a[...,:3])+np.array([14,10,24],np.uint8),a[...,3]>0,x+shadow,y+shadow*1.3,sc,rot,.45)
    return put(im,a[...,:3],a[...,3]>0,x,y,sc,rot,al)
def glow(im,x,y,r,cc,a):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=np.clip(1-d,0,1)*a>TQ[y0:y1,x0:x1]*.9;s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.55+np.array(cc)*.45,0,255).astype(np.uint8)
def ring(v,x,y,r,cc=(255,236,170)):cv2.circle(v,(int(x),int(y)),int(r)+2,(30,8,34),2);cv2.circle(v,(int(x),int(y)),int(r),cc,2)
def arrow(v,x,y,dx,dy,s=1.,cc=(255,206,60)):
    n=math.hypot(dx,dy)+1e-6;u=np.array([dx/n,dy/n]);w=np.array([-u[1],u[0]]);q=np.array([x,y],float);P=np.array([q+u*16*s,q+w*12*s,q+w*5*s,q-u*14*s+w*5*s,q-u*14*s-w*5*s,q-w*5*s,q-w*12*s]).astype(np.int32);cv2.fillPoly(v,[P],cc);cv2.polylines(v,[P],True,(24,12,30),2)
# ------------------------------------------------ the score: BLEEDING, ten little calendar squares
BK=[(0,0),(c['shed'],0),(c['hers']-.05,3),(c['hers']+.1,3),(c['far']+.35,10),(c['scr'],10),(c['nxt'],2),(c['nxt']+.1,2),(c['back']+.2,10),(c['inst'],10),(c['less'],10),(c['lessb'],7),(c['usu'],4),(c['lot']+.4,1.5),(DUR,1.5)]
def hud(v,t,t0=-9.):
    y=int(lp(-60,20,ss(t,t0,t0+.18)));val=kf(t,BK);x,w,h=14,206,48;a,b=max(0,y),y+h
    if b<=0:return
    v[a+3:b+3,x+3:x+w+3]=(v[a+3:b+3,x+3:x+w+3]*.35).astype(np.uint8);v[a:b,x:x+w]=(250,240,226);v[a+2:b-2,x+2:x+w-2]=(58,16,58)
    if y>=0:
        txt(v,(x+9,y+1),'BLEEDING',VT(32),(255,240,228));lo=val<4 and t>c['inst']
        cv2.circle(v,(x+w-22,y+17),6,(150,14,44),-1);cv2.fillPoly(v,[np.array([(x+w-27,y+14),(x+w-17,y+14),(x+w-22,y+5)])],(150,14,44));v[y+13:y+17,x+w-25:x+w-23]=(255,150,160)
        for i in range(10):
            xx=x+9+i*19;k=cl(val-i);v[y+29:y+42,xx:xx+16]=(96,44,92)
            if k>.05:v[y+42-max(2,int(13*k)):y+42,xx:xx+16]=(92,190,128) if lo else (232,52,78);v[y+30:y+32,xx+2:xx+6]=(255,214,214)
# ------------------------------------------------ calendar pages
def page(w,h,red,head=None,n=(5,6),num=None,seed=1,hc=(150,52,96)):
    a=np.zeros((h,w,3),np.uint8);yy,xx=np.mgrid[0:h,0:w];a[:]=ramp(np.clip(.80+.04*noise(max(h,8),max(w,8),3,seed)-.0006*yy,0,.99),hx('c8a888 e0c8a8 f0e0c8 f8f0e0 fffaf0'),.6)
    hh=int(h*(.19 if num is None else .27));a[:hh]=hc;a[hh-2:hh]=tuple(int(q*.5) for q in hc);cv2.rectangle(a,(0,0),(w-1,h-1),(34,14,36),2)
    if num is not None:txt(a,(w//2,hh//2+1),str(num),VT(32),(255,244,232),'mm')
    elif w>100:
        for i in range(3):cv2.rectangle(a,(16+i*18,hh//2-3),(28+i*18,hh//2+3),(255,226,220),-1)
    C_,R_=n;gx,gy=(w-12)/C_,(h-hh-10)/R_
    for i in range(C_*R_):
        x,y=int(6+(i%C_)*gx),int(hh+5+(i//C_)*gy);x1,y1=int(x+gx-3),int(y+gy-3);k=red.get(i,0) if isinstance(red,dict) else (1 if i in red else 0);cv2.rectangle(a,(x,y),(x1,y1),(214,190,170),-1)
        if k>=1:cv2.rectangle(a,(x,y),(x1,y1),(206,34,62),-1);cv2.rectangle(a,(x,y),(x1,y),(255,120,130),-1);cv2.rectangle(a,(x,y1),(x1,y1),(130,10,40),-1)
        elif k>0:cv2.circle(a,((x+x1)//2,(y+y1)//2),max(1,int(min(gx,gy)*.42*k)),(206,34,62),-1)
    return np.dstack([a,np.full((h,w),255,np.uint8)])
HVY=list(range(5,14));P1=page(136,176,HVY);P2=page(136,176,[7,8,9,10,11,12,13,14,15],seed=2);PG=page(136,176,{7:1,8:1,9:.6},seed=3,hc=(44,122,84))
BACKB=np.dstack([np.full((190,150,3),(92,34,64),np.uint8),np.full((190,150),255,np.uint8)]);cv2.rectangle(BACKB[...,:3].copy(),(0,0),(149,189),(30,10,30),2);BACKB[:3]=(30,10,30,255);BACKB[-3:]=(30,10,30,255);BACKB[:,:3]=(30,10,30,255);BACKB[:,-3:]=(30,10,30,255)
def pad(im,x,y,pages,t):
    """a tear-off block; pages = [(sprite, tear progress)], bottom first"""
    spr(im,BACKB,x,y,1,0,None,5)
    def rings():
        for i in(-1,1):cv2.rectangle(im,(int(x+i*36-4),int(y-96)),(int(x+i*36+4),int(y-78)),(30,10,30),-1);cv2.rectangle(im,(int(x+i*36-2),int(y-94)),(int(x+i*36+2),int(y-80)),(214,222,234),-1)
    for a,q in pages:
        if q<=0:spr(im,a,x,y+2);rings()
        elif q<1:e=q**1.5;s=1+.7*e;w=a.copy();w[...,:3]=np.clip(w[...,:3]*(1.-.12*math.sin(q*9)),0,255);spr(im,w,x+40*q+150*e,y-60*q-330*e,s*(1 if q<.1 else 1),-(12*q+64*e),None,6)
# ------------------------------------------------ the cabin by day
CAB=pk('cab');HM=pk('home');SKYP=hx('3c8edc 5aa6ea 80c0f4 aadafa d8f0fe')
_cl=noise(H,W*2,17,8)+.45*noise(H,W*2,6,9)
def cab(n,t):
    d=CAB[n];im=d['im'].copy();m=d['sky'];s=int(t*22)%W;g=np.clip((Y_/H*1.9)*3+TQ*.9,0,4).astype(int);q=SKYP[g].copy();k=_cl[:,s:s+W];q[k>.50]=(255,255,255);q[(k>.30)&(k<=.50)]=(232,244,252);im[m]=q[m];return im
def sign(im,x,y,s,on,t):
    """hanging toilet sign: two figures and a lamp"""
    w,h=int(56*s),int(40*s);x,y=int(x),int(y);cv2.rectangle(im,(x-int(18*s),0),(x-int(15*s),y),(40,30,54),-1);cv2.rectangle(im,(x+int(15*s),0),(x+int(18*s),y),(40,30,54),-1);cv2.rectangle(im,(x-w//2-3,y-3),(x+w//2+3,y+h+3),(22,12,34),-1);cv2.rectangle(im,(x-w//2,y),(x+w//2,y+h),(38,66,132),-1);cv2.rectangle(im,(x-w//2,y),(x+w//2,y+2),(120,160,220),-1);W_=(250,250,255)
    for i,g in((-1,0),(0,1)):
        cx=x+int((i*17-1)*s);cv2.circle(im,(cx,y+int(9*s)),max(2,int(3.6*s)),W_,-1)
        if g:cv2.fillPoly(im,[np.array([(cx-int(3*s),y+int(14*s)),(cx+int(3*s),y+int(14*s)),(cx+int(8*s),y+int(28*s)),(cx-int(8*s),y+int(28*s))])],W_)
        else:cv2.rectangle(im,(cx-int(5*s),y+int(14*s)),(cx+int(5*s),y+int(25*s)),W_,-1)
        for q in(-1,1):cv2.rectangle(im,(cx+q*int(2.6*s)-max(1,int(s)),y+int(25*s)),(cx+q*int(2.6*s)+max(1,int(s)),y+int(35*s)),W_,-1)
    cx=x+int(17*s);glow(im,cx,y+h//2,20*s,(255,70,80),.8+.2*math.sin(t*5));cv2.circle(im,(cx,y+h//2),int(7*s),(80,8,24),-1);cv2.circle(im,(cx,y+h//2),int(5*s),(250,60,74),-1);cv2.circle(im,(cx-1,y+h//2-2),max(1,int(1.6*s)),(255,214,214),-1)
# ------------------------------------------------ cloth table
_n2,_n9=noise(H,W,2,5,1.),noise(H,W,14,9)
FELT=ramp(np.clip(.46+.07*_n9+.06*noise(H,W,1.1,4)+.05*np.sin(X_*1.05)*np.sin(Y_*1.05)-.0004*(Y_-200)-.0004*(X_-60),0,.99),hx('0a2c22 124232 1c5c44 2a7858 42946e 68b08a'),.9)
for x in range(0,W,60):
    k=np.abs((X_-x)%60-30)<1.2;FELT[k&(TQ>.35)]=(96,176,140)
for y in range(0,H,60):
    k=np.abs((Y_-y)%60-30)<1.2;FELT[k&(TQ>.35)]=(96,176,140)
LIL=ramp(np.clip(.52+.09*_n9+.05*noise(H,W,1.2,14)+.05*np.sin((X_+Y_)*.55),0,.99),hx('34204e 4a3070 664694 8662b4 a884d0 c8a8e6'),.9)
PR=pk('props')
# ------------------------------------------------ the womb, opened
WB=pk('womb');CUTS=WB['cut'];BG=bgd('0c0a22 18123a 241c54 342a70',6,(110,190,130))
HAL=CUTS[0]
DP=[((i+.5)/16*5%1+q*.05,(1,-.35,.6,-.9,.1,-.6,.85,-.15,.4,-1,.7,-.45,.25,-.75,.95,-.05)[i]) for i,q in enumerate(np.random.default_rng(6).uniform(-1,1,16))]
def wombim(t,q,coil=None,fib=None,flow=0.,beads=0.,b0=0.,tint=None):
    """q lining 0..1 ; coil = (arm frame, crossbar height) ; flow 0..1 red drops down the canal (few) ; beads = hormone"""
    d=fib if fib is not None else CUTS[int(round(cl(q)*8))];im=BG.copy();o=WB['out'];m=o['m'];im[m]=o['im'][m];s=dil(d['m'],3)&~d['m'];im[s]=(24,6,24);im[d['m']]=d['im'][d['m']];cav=d['cav']
    if flow>0:
        ln=im.copy()
        for i in range(int(16*flow)):
            u=(t*.62+DP[i][0])%1;yy=lp(182,414,u**1.25);w=lp(36,3.5,ss(yy,190,352));x=160+(-8 if yy>350 else 0)*0+DP[i][1]*w;x=lp(x,161.5,ss(yy,300,360));r=4 if i%3==0 else 3
            cv2.circle(ln,(int(x),int(yy)),r+1,(64,2,20),-1);cv2.circle(ln,(int(x),int(yy)),r,(216,34,50),-1);ln[int(yy)-2:int(yy),int(x)-2:int(x)]=(255,150,150)
        k=cav&(ln!=im).any(-1);im[k]=ln[k]
    if coil is not None:
        a,y=coil;ln=im.copy();cy=y+68;x=160
        for g,cc in((-1,(150,196,224)),(1,(190,222,240))):
            P=[np.array([(x+g*2+1.2*math.sin(z*.07+g),z) for z in range(int(cy+64),470,4)],np.int32)]
            if len(P[0])>1:cv2.polylines(ln,P,False,(40,40,70),3);cv2.polylines(ln,P,False,cc,1)
        k=cav&(ln!=im).any(-1);im[k]=ln[k];S_=PR['mid'][a];z=np.zeros_like(im);mm=spr(z,S_,x,cy);mm&=(Y_<cy+66);mm&=cav|(a==5);im[mm]=z[mm]
        if beads>0:
            E=d['edge'];E=E[(E[:,1]<330)&(E[:,1]>150)&((E[:,1]>200)|(np.abs(E[:,0]-164)<44))]
            for i in range(34):
                j=(i*37)%len(E);u=((t-b0)*.55+i*.271)%1
                if (t-b0)*.55+i*.271<(i*.271)%1+0 or (t-b0)<u/.55-.02:continue
                sx,sy=x+math.copysign(5,E[j,0]-x),cy-35+(i*13)%58;bx,by=lp(sx,E[j,0],ss(u,0,.8)),lp(sy,E[j,1],ss(u,0,.8))+2*math.sin(t*5+i)
                if u<.9:cv2.circle(im,(int(bx),int(by)),3,(96,44,4),-1);cv2.circle(im,(int(bx),int(by)),2,(255,206,70),-1);im[int(by)-1,int(bx)-1]=(255,252,220)
                else:glow(im,E[j,0],E[j,1],9,(255,220,110),1.2*beads)
    return im
def gardener(t,hat=0.,bob=1.):
    def f(im):
        x,y=158,232+2.2*bob*math.sin(t*2.2);glow(im,x,y-20,92,(255,206,120),.42);spr(im,PR['gard'],x,y-36,1.,1.5*math.sin(t*1.7))
        if hat>0:spr(im,PR['hat'],x-5,lp(-40,y-121,hat),1.18,-4+3*math.sin(t*1.7))
    return f
DQ=np.random.default_rng(12).uniform(0,1,80)
def drift(im,t,t0,n=46,lo=300,cx=158,cy=196,rate=.5):
    """gold hormone beads leaving the coil and settling on the blades"""
    for i in range(n):
        z=(t-t0)*rate+DQ[i];u=z%1
        if (t-t0)*rate<u-.0 and z<1.0001+0*u and (t-t0)*rate<u:continue
        a=i*2.4;sp=30+110*((i*.377)%1);x=cx+math.cos(a)*(10+sp*ss(u,0,.9)*1.15);y=cy-26+((i*17)%60)*.8+lp(0,lp(40,lo-cy-20,(i*.29)%1),u**1.6)+3*math.sin(t*3+i);r=2.6+1.8*((i*.29)%1)
        if 0<x<W-1 and 0<y<H-1:
            cv2.circle(im,(int(x),int(y)),int(r)+1,(110,48,8),-1);cv2.circle(im,(int(x),int(y)),int(r),(255,200,64),-1);im[int(y)-1,int(x)-1]=(255,252,220)
            if u>.86:glow(im,x,y,12,(255,226,120),(1-u)*8)
def motes(im,t):
    for i in range(22):x=(i*53+t*(9+i%5*3))%W;y=60+(i*37)%150+6*math.sin(t*1.3+i);im[int(y),int(x)]=(255,206,216);im[int(y),min(W-1,int(x)+1)]=(214,120,160)
# ------------------------------------------------ six months of pages
_r=np.random.default_rng(8)
SP=[{2:1,3:.5,7:.9,11:.4,12:1,16:.6,21:.5,26:.7},{1:.6,6:1,7:.5,14:.8,18:.4,23:1},{4:.5,9:.9,10:.6,17:.4,22:.7},{6:.8,7:.5,19:.5},{7:.7,8:.5},{7:.6}]
PGS=[page(76,96,SP[i],num=i+1,seed=i+3,hc=(44,122,84) if i==5 else (150,52,96)) for i in range(6)];PG0=[page(76,96,{},num=i+1,seed=i+3) for i in range(6)]
def months(t):
    im=LIL.copy();a=c['isnt'];b=c['first'];g=c['give'];T_=[b-.35,b+.05,b+.45,b+.9,g+.15,g+.55]
    for i in range(6):
        x,y=77+(i%3)*73,136+(i//3)*112;q=ss(t,a-.10+i*.07,a+.12+i*.07);f=t>T_[i];s=.92+.13*math.exp(-max(0,t-T_[i])*9)*(1 if f else 0)
        if q>0:spr(im,PGS[i] if f else PG0[i],x,lp(-90,y,q)+(1.2*math.sin(t*2+i)),s,(-3 if i%2 else 2.4)+1.0*math.sin(t*1.6+i*1.3),None,4)
        if f and q>=1:cv2.circle(im,(int(x),int(y-52)),4,(30,10,30),-1);cv2.circle(im,(int(x),int(y-52)),3,(255,206,70),-1)
    return im
# ------------------------------------------------ red cells losing colour
_r=np.random.default_rng(3);CE=[(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(.8,1.35),_r.integers(8),_r.uniform(0,6.3),_r.uniform(0,1)) for _ in range(64)];CE.sort(key=lambda q:q[2])
VB=ramp(np.clip(.36+.10*_n9+.03*_n2+.12*np.exp(-((X_-90)**2+(Y_-150)**2)/2e4),0,.99),hx('1c0618 2e0a24 46102e 641c3c 86304e'),.9)
def cells_(t,k):
    im=VB.copy()
    for x,y,s,f,ph,z in CE:
        yy=(y-t*26*s)%(H+60)-30;xx=x+6*math.sin(t*1.1+ph);pale=k>z*.85+.08;spr(im,(PR['pc'] if pale else PR['rc'])[int(f+t*2.2+ph)%8],xx,yy,s*(.92 if pale else 1.))
        q=(k-z*.85-.08)/.35
        if 0<q<1:
            for j in(-1,0,1):X0,Y0=xx+j*(5+9*ph/6)+j*14*q,yy+14+(100+22*j)*q*q+7*abs(j)*z;cv2.circle(im,(int(X0),int(Y0)),4,(50,20,10),-1);cv2.circle(im,(int(X0),int(Y0)),3,(214,120,50),-1);cv2.circle(im,(int(X0)-1,int(Y0)-1),1,(255,220,170),-1)
    return im
def ironhud(v,t,t0,k):
    y=int(lp(-60,22,ss(t,t0,t0+.18)));x,w=14,134;a=max(0,y);v[a+3:y+47,x+3:x+w+3]=(v[a+3:y+47,x+3:x+w+3]*.35).astype(np.uint8);v[a:y+44,x:x+w]=(250,240,226);v[a+2:y+42,x+2:x+w-2]=(58,16,58)
    if y>0:
        txt(v,(x+9,y+1),'IRON',VT(32),(255,240,228))
        for i in range(8):
            xx=x+8+i*15;q=cl(8*(1-.8*k)-i);v[y+29:y+39,xx:xx+12]=(96,44,92)
            if q>.05:v[y+39-int(max(2,10*q)):y+39,xx:xx+12]=(236,140,60)
# ------------------------------------------------ a deep vein with a clot
def vein():
    n=noise(H,W,6,31);y0=lambda x:150+10*np.sin(x*.02);d=np.abs(Y_-(250+8*np.sin(X_*.022)));im=np.zeros((H,W,3),np.uint8);v=.42+.10*np.sin(d*.33+n)+.05*_n2;im[:]=ramp(np.clip(v,0,.99),hx('14183e 243066 3a4c92 5a72ba 8a9edc bccaf2'),.9);f=d>158;im[f]=ramp(np.clip(.44+.12*np.sin(Y_*.24+X_*.05+2*n)+.04*_n2,0,.99),hx('3a0e1e 621c2c 8c3038 b04c48 cc6e60'),.9)[f]
    l=d<112;im[l]=ramp(np.clip(.36+.08*n+.0016*(112-d)+.03*_n2,0,.99),hx('200616 380a22 541430 74203c 943248'),.9)[l];e=(d>=112)&(d<116);im[e]=(236,186,206);e=(d>=116)&(d<118);im[e]=(24,10,40);return im,l
VN,VL=vein()
_cx=np.hypot((X_-206)/80,(Y_-300)/92)+.09*noise(H,W,5,41);CLM=(_cx<1)&VL;_t,_,_=__import__('art').cells(H,W,15,13,hx('2c0610 4e0c1a 76182a 9e2a36 c24a48 e27a6a'),(30,2,14),8,jit=.45)
CLT=_t.copy();_g=(np.sin(X_*.17+Y_*.21+2*noise(H,W,6,4))>.95);CLT[_g]=(255,206,180)
def veinim(t):
    im=VN.copy()
    for x,y,s,f,ph,z in CE[:46]:
        xx=(x-t*34*s)%(W+40)-20;yy=150+z*190+4*math.sin(t*1.6+ph)
        if _cx[int(np.clip(yy,0,H-1)),int(np.clip(xx,0,W-1))]<1.14:continue
        spr(im,PR['rc'][int(f+t*2+ph)%8],xx,yy,s*.8)
    im[CLM]=CLT[CLM];e=dil(CLM)&~CLM;im[e]=(20,2,14);return im
def warn(v,x,y,s,t):
    P=np.array([(x,y-22*s),(x+25*s,y+20*s),(x-25*s,y+20*s)]);cv2.fillPoly(v,[P.astype(np.int32)],(30,14,20));Q=(P-[x,y+3*s])*.80+[x,y+3*s];cv2.fillPoly(v,[Q.astype(np.int32)],(255,190,40));cv2.rectangle(v,(int(x-2*s),int(y-7*s)),(int(x+2*s),int(y+6*s)),(30,14,20),-1);cv2.rectangle(v,(int(x-2*s),int(y+10*s)),(int(x+2*s),int(y+14*s)),(30,14,20),-1)
# ------------------------------------------------ thought bubbles
def bubble(v,x,y,r,k,kind,t):
    if k<=0:return
    r=r*k;y+=2*math.sin(t*2.4+x)
    for a,b,q in((.95,1.05,.16),(.70,.86,.24)):
        X0,Y0=int(x+(135-x)*.0+math.copysign(r*a*.8,135-x)),int(y+r*b*1.15);cv2.circle(v,(X0,Y0),int(r*q)+2,(34,14,46),-1);cv2.circle(v,(X0,Y0),int(r*q),(255,250,244),-1)
    cv2.circle(v,(int(x),int(y)),int(r)+2,(34,14,46),-1);cv2.circle(v,(int(x),int(y)),int(r),(255,250,244),-1)
    if k<.8:return
    x,y=int(x),int(y)
    if kind=='baby':       # a tiny romper on a peg
        cc,dk=(120,196,220),(50,110,150);cv2.line(v,(x-30,y-25),(x+30,y-25),(120,90,110),2);P=np.array([(-20,-22),(-8,-24),(0,-18),(8,-24),(20,-22),(27,-8),(17,-4),(15,14),(8,24),(3,18),(-3,18),(-8,24),(-15,14),(-17,-4),(-27,-8)])+[x,y];cv2.fillPoly(v,[P.astype(np.int32)],cc);cv2.polylines(v,[P.astype(np.int32)],True,(34,30,70),2);cv2.line(v,(x-14,y+12),(x+14,y+12),dk,1)
        for i in(-6,4):cv2.circle(v,(x,y+i),2,(255,250,240),-1)
    else:
        for i,(a,b) in enumerate(((-12,-8),(10,-12),(0,8),(-16,14),(16,10))):q=t*1.5+i;X0,Y0=int(x+a+2*math.sin(q)),int(y+b+2*math.cos(q));cv2.circle(v,(X0,Y0),6,(110,48,8),-1);cv2.circle(v,(X0,Y0),5,(255,196,56),-1);cv2.circle(v,(X0-1,Y0-2),1,(255,250,220),-1)
        for th,cc in((9,(60,6,16)),(5,(226,34,52))):cv2.line(v,(x-24,y+24),(x+24,y-24),cc,th)
def tick(v,x,y,k):
    if k<=0:return
    P=np.array([(x-17,y),(x-5,y+13),(x+19,y-16)],float);q=[P[0],P[0]+(P[1]-P[0])*cl(k*2),P[1]+(P[2]-P[1])*cl(k*2-1)];q=[np.array(q[:3 if k>.5 else 2],np.int32)];cv2.polylines(v,q,False,(16,40,30),11);cv2.polylines(v,q,False,(84,214,130),6)
def blink(t,p=2.7):return (t%p)<.13
MAGE=bgd('0c0a22 18123a 241c54 342a70',6)
# ================================================================ film
def hook(t):
    n='a0' if t<.50 else ('a1' if t<1.0 else 'a2');im=cab(n,max(t,0));sign(im,235,84,.95,1,t);q1=cl((t-.12)/.46);q2=cl((t-.74)/.40);pad(im,104,322,[(P1,0) if q2<=0 else (P2,0),(P2,q2 if q1>=1 else 0),(P1,q1)] if 1 else 0,t);return im
def frame(t):
    t=float(t);v=None
    if t>=LOOP or t<c['near']:
        q=0. if t>=LOOP else t;im=hook(q);v,p=look(im,q,[(0,(147,262,1.12)),(.4,(148,258,1.13)),(c['plans']+.3,(158,240,1.24)),(c['near'],(186,214,1.42))],shake(q-.14,4) if q>.14 else (0,0))
        if t<LOOP:LB(v,t,-.6,c['plans']+.02,'EVERY MONTH','',None,RD);LB(v,t,c['plans']+.06,c['near']-.04,'SHE PLANS','HER LIFE',None,RD)
    elif t<c['so']:
        a=c['near'];im=cab('m2' if blink(t-a+2.0) else ('m0' if t<a+.30 else 'm1'),t);sign(im,232,54,1.35,1,t);v,p=look(im,t,[(a,(160,214,1.14)),(c['so'],(178,196,1.30))]);LB(v,t,a+.02,c['so']-.04,'AROUND THE NEAREST'[:17] if 0 else 'AROUND THE','BATHROOM',None,RD)
    elif t<c['come']:
        a,b=c['so'],c['small'];im=FELT.copy();q=ss(t,b-.15,b+.12);spr(im,PR['match'],lp(-150,150,ss(t,a+.05,a+.35)),118,1.,-3+1.2*math.sin(t*1.3),None,6);y=lp(-190,302,ss(t,a+.30,a+.62));spr(im,PR['big'],158,y,1.+.05*math.exp(-abs(t-a-.66)*9),1.5*math.sin(t*1.8),None,7)
        if q>0:
            for x0,x1,yy,cc in((40,262,150,(255,226,170)),(78,238,206,(255,206,70))):
                m=(x0+x1)/2;xa,xb=int(lp(m,x0,q)),int(lp(m,x1,q));cv2.line(im,(xa,yy),(xb,yy),(16,34,30),5);cv2.line(im,(xa,yy),(xb,yy),cc,2)
                for x in(xa,xb):cv2.line(im,(x,yy-6),(x,yy+6),(16,34,30),5);cv2.line(im,(x,yy-6),(x,yy+6),cc,2)
        v,p=look(im,t,[(a,(150,262,1.12)),(b,(152,240,1.15)),(c['come'],(156,232,1.26))]);LB(v,t,a+.02,b-.04,'WHY IS THE','ANSWER',None,GR);LB(v,t,b,c['come']-.05,'SMALLER THAN','A MATCHSTICK?',None,GR)
    elif t<c['thick']:
        a,b,e=c['come'],c['womb'],c['each'];o=WB['out'];k=ss(t,b+.05,e+.15);g=ss(t,e+.15,c['thick']);im=wombim(t,.05+.75*g)
        if k<1:w=np.hypot((X_-160)/1.,(Y_-255)/1.2)>k*230;im2=BG.copy();im2[o['m']]=o['im'][o['m']];im[w]=im2[w];r=(np.abs(np.hypot((X_-160)/1.,(Y_-255)/1.2)-k*230)<2.2)&(k>.02)&(o['m']);im[r]=(255,220,214)
        v,p=look(im,t,[(a,(150,262,2.6)),(a+.45,(150,262,1.14)),(e,(152,250,1.2)),(c['thick'],(196,196,2.1))]);LB(v,t,a+.02,b-.04,'COME INSIDE','',None,PK);LB(v,t,b,e-.04,'THE WOMB','',None,PK);LB(v,t,e+.02,c['thick']-.04,'EACH MONTH','THE LINING GROWS',None,PK)
    elif t<c['hers']:
        a,b,d,s=c['thick'],c['lawn'],c['ifno'],c['shed'];h=lp(.25,1.08,ss(t,a-.1,d-.3));sq=.95*cl((t-s)/(c['hers']-s+.12)) if t>s else None;im=meadow(t,h,shed=sq,film=.35*ss(t,s+.1,s+.5));motes(im,t);v,p=look(im,t,[(a,(150,262,1.55)),(a+.5,(142,250,1.30)),(d,(166,236,1.14)),(c['hers'],(150,262,1.28))])
        LB(v,t,a+.02,b-.04,'THICK','AND SOFT',None,PK);LB(v,t,b,d-.05,'LIKE A LAWN','IN SPRING',None,GR);LB(v,t,d+.02,s-.04,'NO PREGNANCY?','',None,PU);LB(v,t,s,c['hers']-.04,"IT'S SHED",'',None,RD)
        if t>s-.1:hud(v,t,s-.1)
    elif t<c['scr']:
        a,b=c['hers'],c['far'];im=wombim(t,lp(1,.12,ss(t,a,c['scr'])),flow=lp(.4,1,ss(t,a,b)));v,p=look(im,t,[(a,(156,250,1.14)),(b,(160,248,1.30)),(c['scr'],(160,254,1.42))]);hud(v,t);LB(v,t,a+.02,b-.04,'HERS BLEEDS','',None,RD);LB(v,t,b,c['scr']-.05,'FAR TOO MUCH','',None,RD)
    elif t<c['inst']:
        a,r_,n,b=c['scr'],c['roots'],c['nxt'],c['back'];x=lp(-60,390,ss(t,a+.22,r_+.12));g=ss(t,r_,r_+.4)*(1-.75*ss(t,n+.1,b));h=1.05 if t<r_+.12 else lp(.14,1.08,ss(t,n+.05,b+.25));im=meadow(t,h,cutx=x if t<r_+.12 else None,stub=.14,glow=g)
        if t<r_+.15:
            for j in range(18):
                u=(t*2.3+j*.37)%1;X0=x-10-u*60*((j*.61)%1);Y0=262-70*u*(1-u)*3*(.4+(j*.27)%1)+30*u;cv2.line(im,(int(X0),int(Y0)),(int(X0+7*math.cos(j+t*9)),int(Y0+7*math.sin(j+t*9))),(50,6,36),5);cv2.line(im,(int(X0),int(Y0)),(int(X0+7*math.cos(j+t*9)),int(Y0+7*math.sin(j+t*9))),(246,130,160),3)
            spr(im,PR['rake'],x+2,206+5*math.sin(t*16),1.08,6+3*math.sin(t*8))
        v,p=look(im,t,[(a,(150,242,1.14)),(r_-.1,(156,244,1.16)),(r_+.4,(150,322,1.50)),(n,(150,322,1.55)),(b,(150,262,1.18)),(c['inst'],(150,250,1.15))],(1.5*math.sin(t*37),0) if a+.3<t<r_ else (0,0))
        if t<r_+.1 or t>b-.1:
            bx=card(v,t-a-.06 if t<r_+.1 else t-b+.1,'SCRAPE','THE WOMB?',78)
            if t>b:cross(v,t-b-.16,*bx)
        if t>n:hud(v,t,n)
        LB(v,t,r_,n-.04,'THE ROOTS','ARE STILL THERE',None,GO);LB(v,t,n+.02,c['inst']-.05,'NEXT MONTH',"THE LAWN'S BACK",None,RD)
    elif t<c['gard']:
        a=c['inst'];k=ss(t,a+.05,a+.72);A_=int(round(5*ss(t,a+.66,a+1.0)));im=wombim(t,.55,coil=(A_,lp(400,184,k)));v,p=look(im,t,[(a,(158,320,1.4)),(a+.7,(158,262,1.22)),(c['gard'],(160,246,1.34))]);LB(v,t,a+.02,c['gard']-.04,'INSTEAD','',None,GR,34)
    elif t<c['coil']:
        a=c['gard'];im=meadow(t,.62,mid=(4,gardener(t,ss(t,a+.22,a+.46))));motes(im,t);v,p=look(im,t,[(a,(156,220,1.2)),(c['coil'],(156,196,1.5))]);LB(v,t,a+.02,c['coil']-.04,'A TINY GARDENER','INSIDE',None,GR)
    elif t<c['right']:
        a,b=c['coil'],c['lets'];im=wombim(t,lp(.55,.3,ss(t,a,c['right'])),coil=(5,184),beads=1,b0=b-.15);v,p=look(im,t,[(a,(160,262,1.2)),(b,(160,250,1.5)),(c['right'],(160,236,1.85))]);LB(v,t,a+.02,b-.04,'A COIL','',None,GO);LB(v,t,b,c['right']-.04,'LETS OUT','A LITTLE HORMONE',None,GO)
    elif t<c['less']:
        a,b=c['right'],c['stops'];h=lp(.55,.30,ss(t,a,b+.3))+.045*max(0,math.sin((t-b)*5.5))*(t>b);im=meadow(t,h,mid=(4,gardener(t,1)),wind=.7);drift(im,t,a-1.6);v,p=look(im,t,[(a,(152,226,1.46)),(b-.1,(150,224,1.54)),(b+.5,(152,214,1.16)),(c['less'],(152,222,1.24))]);LB(v,t,a+.02,b-.04,'RIGHT WHERE',"IT'S NEEDED",None,GO);LB(v,t,b+.02,c['less']-.04,'THE LINING STOPS','BUILDING UP',None,GR)
    elif t<c['isnt']:
        a,b,u,l=c['less'],c['lessb'],c['usu'],c['lot'];im=wombim(t,.10,coil=(5,184),beads=.8,b0=a-3,flow=lp(.40,.10,ss(t,a+.5,l)));v,p=look(im,t,[(a,(160,236,1.6)),(b,(158,250,1.3)),(u,(158,252,1.2)),(l+.3,(158,250,1.14)),(c['isnt'],(158,250,1.2))]);hud(v,t,a);LB(v,t,a+.02,b-.04,'LESS TO SHED','',None,GR);LB(v,t,b,u-.02,'LESS TO BLEED','',None,GR);LB(v,t,u+.02,c['isnt']-.05,'USUALLY','A LOT LESS',None,GR)
    elif t<c['chk']:
        a,f,g,b=c['isnt'],c['first'],c['give'],c['bef'];im=months(t);v,p=look(im,t,[(a,(150,250,1.12)),(f+.1,(150,214,1.16)),(g-.1,(150,216,1.15)),(g+.35,(150,244,1.13)),(b,(150,244,1.13)),(c['chk'],(156,240,1.18))])
        if t>b:X0,Y0=p(223,250);ring(v,X0,Y0,lp(110,50,ss(t,b,b+.3)),(255,214,80))
        LB(v,t,a+.02,f-.04,"IT ISN'T",'INSTANT',None,PU);LB(v,t,f,g-.03,'FIRST MONTHS','CAN BE SPOTTY',None,RD);LB(v,t,g,b-.03,'GIVE IT','6 CYCLES',None,GR);LB(v,t,b,c['chk']-.05,'BEFORE YOU','JUDGE IT',None,GR)
    elif t<c['bl']:
        a,b=c['chk'],c['fib'];fi=None if t<b+.05 else WB['fib'][min(2,int((t-b-.05)/.12))];im=wombim(t,.35,fib=fi);g=(im@np.array([.3,.59,.11]))[...,None]/255.;u=ss(t,a+.05,b-.1);yy=60+u*420;im2=np.clip(g*np.array([150,236,255])*1.05+np.array([4,14,34]),0,255).astype(np.uint8);k=(Y_<yy) if t<b else np.ones((H,W),bool);im[k]=im2[k];
        if t<b:e=np.abs(Y_-yy)<2;im[e]=(190,255,240)
        v,p=look(im,t,[(a,(150,250,1.14)),(b,(150,248,1.2)),(b+.5,(134,186,1.62)),(c['bl'],(134,184,1.70))])
        tick(v,222,60,cl((t-c['fib']+.42)/.25) if t<b else 0)
        if t>b+.2:
            for x,y,r in((90,224,20),(176,120,18)):X0,Y0=p(x,y);ring(v,X0,Y0,lp(70,r*1.7,ss(t,b+.2,b+.5)),(255,206,70))
        LB(v,t,a+.02,b-.04,'CHECK THE WOMB','IS NORMAL',None,GR);LB(v,t,b,c['bl']-.04,'OR HAS ONLY','SMALL FIBROIDS',None,GO)
    elif t<c['hop']:
        a,b=c['bl'],c['heavy']
        if t<b:im=FELT.copy();spr(im,PR['tube'][int(round(5*ss(t,a+.1,a+.6)))],150,232,1.05,-10+2*math.sin(t*2),None,8);v,p=look(im,t,[(a,(150,246,1.12)),(b,(150,226,1.26))]);LB(v,t,a+.02,b-.04,'CHECK','HER BLOOD',None,RD)
        else:k=ss(t,b+.2,c['hop']-.1);im=cells_(t,k);v,p=look(im,t,[(b,(150,262,1.4)),(c['hop'],(150,250,1.14))]);ironhud(v,t,b,k);LB(v,t,b+.02,c['hop']-.04,'HEAVY PERIODS','DRAIN HER IRON',None,RD)
    elif t<c['tab']:
        a,b=c['hop'],c['noh'];im=HM['u2' if blink(t-a+1.7) else ('u0' if t<b else 'u1')]['im'].copy();im[:3]=im[3];v,p=look(im,t,[(a,(160,222,1.13)),(c['tab'],(158,210,1.22))]);bubble(v,54,74,38,ss(t,a+.1,a+.32),'baby',t);bubble(v,222,74,38,ss(t,b+.02,b+.24),'h',t);LB(v,t,a+.02,b-.04,'HOPING','FOR A BABY?',None,BLU);LB(v,t,b,c['tab']-.05,'OR NO HORMONES?','',None,GO)
    elif t<c['just']:
        a=c['tab'];im=LIL.copy();spr(im,PR['bl'],150,lp(520,220,ss(t,a,a+.3)),.98,-4+2*math.sin(t*1.7),None,8);v,p=look(im,t,[(a,(150,244,1.12)),(c['just'],(150,226,1.20))]);LB(v,t,a+.02,c['just']-.04,'THERE ARE','TABLETS',None,BLU)
    elif t<c['risky']:
        a=c['just'];im=LIL.copy();spr(im,DAYP,150,228,1.,0,None,7)
        for j,i in enumerate(DAYS):
            x=150-104+6+(i%5+.5)*(208-12)/5-1;y=228-132+51+5+(i//5+.5)*(264-60)/6-1;q=ss(t,a+.10+j*.15,a+.34+j*.15)
            if q>0:spr(im,PR['tabs'][j%4],x,lp(y-300,y,q),1.+.25*math.exp(-max(0,t-a-.34-j*.15)*8)*(q>=1),0,None,2)
        v,p=look(im,t,[(a,(150,250,1.12)),(c['risky'],(150,236,1.17))]);LB(v,t,a+.02,c['risky']-.04,'ONLY ON THE DAYS','SHE BLEEDS',None,BLU)
    elif t<c['end']:
        a=c['risky'];im=veinim(t);v,p=look(im,t,[(a,(150,250,1.14)),(c['end'],(170,262,1.32))]);k=ss(t,a+.1,a+.35);X0=lp(-40,66,k);spr(v,PR['tab'],X0,78,1.1,8*math.sin(t*2),None,4);warn(v,lp(330,196,ss(t,a+.3,a+.5)),78,1.25+.06*math.sin(t*6),t);LB(v,t,a+.02,c['end']-.04,'SOME ARE RISKY','AFTER A CLOT',None,GO)
    else:
        a,b=c['end'],c['win']
        if t<b:im=cab('w0' if (t*1.1)%2<1 else 'w1',t);pad(im,216,322,[(PG,0),(P1,cl((t-a-.16)/.5))],t);v,p=look(im,t,[(a,(170,258,1.12)),(b,(167,248,1.16))]);LB(v,t,a+.02,b-.04,'NEXT MONTH','',None,GR,34)
        else:im=cab('n1' if t>b+1.15 else ('n2' if .55<t-b<.68 else 'n0'),t);v,p=look(im,t,[(b,(150,226,1.14)),(LOOP,(136,200,1.34))]);LB(v,t,b+.02,LOOP-.04,'SHE BOOKS','THE WINDOW SEAT',None,GR)
    return cuts(v,t,C,['near','so','come','thick','hers','scr','inst','gard','coil','right','less','isnt','chk','bl','heavy','hop','tab','just','risky','end','win',LOOP])
DAYS=[7,8,9,10,11];DAYP=page(208,264,DAYS,seed=6)
if __name__=='__main__':main('thinlawn',frame,DUR,sys.argv)
