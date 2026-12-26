"""foamleak: nephrotic syndrome. The kidney filter leaks albumin (both legs swell) and antithrombin (one calf clots)."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/foamleak']
from kit import *
import kit,art,pickle,functools
D_='/home/claude/px/vid/foamleak/';pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
C,DUR=cues('foamleak',dict(morn=('and this',0,-.08),big=('one calf',0,-.04),kid=('what does',0,-.10),prot=('foam like',0,-.10),filt=('the filter',0,-.08),hold=('should hold',0,-.03),gaps=('his is',0,-.05),alb=('first he',0,-.10),vess=('it keeps',0,-.10),seep=('so water',0,-.06),both=('and both',0,-.10),but=('but something',0,-.10),ant=('antithrombin',0,-.06),thin=('the bodys',0,-.04),liv=('and his',0,-.10),less=('less thinner',0,-.10),more=('more glue',0,-.05),deep=('and in',0,-.12),sets=('the blood',0,-.30),
 read=('so read',0,-.10),bothq=('both swollen',0,-.03),one=('one bigger',0,-.10),sore=('and sore',0,-.05),dont=('dont just',0,-.12),scan=('scan that',0,-.10),clot=('if its',0,-.10),full=('he needs',0,-.05),breath=('suddenly',0,-.12),emer=('thats an',0,-.05),piece=('a piece',0,-.10),foam2=('foam in',1,-.10),clot2=('a clot',1,-.10),leak=('its all',0,-.10)),tail=1.05)
c=C;c['scr']=c['scan']+.52;c['coat']=c['full']+.62;LOOP=round(DUR-.52,3)
TQ=np.tile(B8+.5,(90,80))[:H,:W];TEAL=(20,150,138);AM=(214,140,30);BL=(60,120,214);COR=(214,66,80);PU=(120,80,210);INK=(18,12,34)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
noise_=functools.lru_cache(64)(noise)
def sp(im,s,x,y,mul=None):
    a,m=s;h,w=m.shape;x0=int(round(x-w/2));y0=int(round(y-h/2));X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0:return
    k=m[Y0-y0:Y1-y0,X0-x0:X1-x0];b=a[Y0-y0:Y1-y0,X0-x0:X1-x0];im[Y0:Y1,X0:X1][k]=b[k]
def glow(im,x,y,r,cc,a):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X_[y0:y1,x0:x1]-x,Y_[y0:y1,x0:x1]-y)/r;k=np.clip(1-d,0,1)*a>TQ[y0:y1,x0:x1]*.9;s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.5+np.array(cc)*.5,0,255).astype(np.uint8)
def arrow(v,x,y,dx,dy,s=1.,cc=(255,206,60)):
    n=math.hypot(dx,dy)+1e-6;u=np.array([dx/n,dy/n]);w=np.array([-u[1],u[0]]);q=np.array([x,y],float);P=np.array([q+u*16*s,q+w*12*s,q+w*5*s,q-u*14*s+w*5*s,q-u*14*s-w*5*s,q-w*5*s,q-w*12*s]).astype(np.int32);cv2.fillPoly(v,[P],cc);cv2.polylines(v,[P],True,(24,12,30),2)
def ring(v,x,y,r,cc=(255,240,200)):cv2.circle(v,(int(x),int(y)),int(r)+1,INK,4);cv2.circle(v,(int(x),int(y)),int(r),cc,2)
def look(im,t,K_,sh=(0,0)):x,y,z=keys(t,K_);return view(im,x+sh[0],y+sh[1],z)
def tag(v,x,y,s,col,k=1.):
    w=len(s)*13+18;h=30
    if k<.99:x+=int((1-k)*300)
    x0,x1=max(0,x),min(VW,x+w)
    if x1-x0<4:return
    v[y+3:y+h+3,x0:x1]=(v[y+3:y+h+3,x0:x1]*.4).astype(np.uint8);v[y:y+h,x0:x1]=INK;v[y+2:y+h-2,x0+2:max(x0+2,x1-2)]=col;txt(v,(x+w//2,y+h//2+1),s,VT(32),(255,252,240),'mm')
# ---------------------------------------------------------------- the balance: thinner against glue, hung on one beam
TK=[(0,8),(c['ant'],8),(c['thin']+.3,3),(c['less'],3),(c['less']+.4,1.6),(c['coat'],1.6),(c['coat']+.9,7.5),(DUR,7.5)]
GK=[(0,4),(c['liv'],4),(c['less'],7),(c['more'],7),(c['more']+.35,9),(DUR,9)]
kf=lambda t,K_:float(np.interp(t,[a for a,_ in K_],[b for _,b in K_]))
def hud(v,t,t0):
    o=int(lp(-74,0,ss(t,t0,t0+.2)));a,b=kf(t,TK),kf(t,GK);d=int(round((b-a)*1.15))
    if o<=-70:return
    L,R=(68,17+o-d),(202,17+o+d);
    for w_,cc in((7,INK),(3,(240,200,90))):cv2.line(v,L,R,cc,w_)
    cv2.circle(v,(135,17+o),6,INK,-1);cv2.circle(v,(135,17+o),4,(255,236,160),-1)
    for (x,y),n,val,cc in((L,'THINNER',a,(60,206,140)),(R,'GLUE',b,(255,140,50))):
        y0=y+8;h=40;x0=x-58
        if y0<0:continue
        cv2.line(v,(x,y),(x,y0),INK,3);v[y0:y0+h,x0:x0+116]=(240,230,210);v[y0+1:y0+h-1,x0+1:x0+115]=(20,16,46);txt(v,(x0+58,y0+13),n,VT(32),(250,244,230),'mm')
        for i in range(10):
            k=cl(val-i);xx=x0+7+i*10;v[y0+28:y0+35,xx:xx+8]=(52,48,84)
            if k>.05:v[y0+35-max(2,int(7*k)):y0+35,xx:xx+8]=cc
# ---------------------------------------------------------------- the bowl
BO=pk('bowl')[0];_c63,_s63=math.cos(math.radians(63)),math.sin(math.radians(63))
def pj(x,y,z):return 150+560*x,260-560*(_c63*(y-.02)-_s63*(z-.02))
def egg(r,y,n=70):a=np.linspace(0,2*np.pi,n,endpoint=False);z=np.sin(a);return np.stack(pj(r*np.cos(a)*(1-.10*np.maximum(0,z)),y,r*np.where(z>0,z*1.22,z*1.02)),1)
INM=np.zeros((H,W),np.uint8);cv2.fillPoly(INM,[np.round(egg(.156,-.006)).astype(np.int32)],1);INM=INM>0
WAM=np.zeros((H,W),np.uint8);cv2.fillPoly(WAM,[np.round(egg(.134,-.105)).astype(np.int32)],1);WAM=(WAM>0)&INM;WE=dil(WAM)&~WAM&INM
_wx,_wy=pj(0,-.105,0);_wa=np.arctan2((Y_-_wy)/.89,X_-_wx);_wr=np.hypot((Y_-_wy)/.89,X_-_wx)/75
WAP=hx('2c5a86 3f7ca4 5aa0be 80c0d0 aadce0 d4f0ee f4fcfa')
_b=lambda im,x,y,r,p,l:M.blob(im,x,y,r,r,p,l)
def bub(r,pal='8e9cc4 aebad8 c8d2e8 dee6f4 eef3fb fbfdff ffffff',ln=(112,126,176)):
    n=2*r+3;y,x=np.mgrid[0:n,0:n]-(n-1)/2.;d=np.hypot(x,y)/(r+.4);m=d<=1;v=.80-.16*(x+y)/(r+.5)-.10*d**2;v=np.where(np.hypot(x+.36*r,y+.38*r)<.26*r+.4,1.,v);v=np.where((d>.72)&(x+y>.3*r),v-.10,v);b=np.tile(B8,(n//8+1,n//8+1))[:n,:n];p=hx(pal);a=p[np.clip((np.clip(v,0,.99)*7+b*.7).astype(int),0,6)];a[(d>1-1.15/(r+.4))]=ln;return a.astype(np.uint8),m
BUB={r:bub(r) for r in range(2,17)}
_r=np.random.default_rng(7);BL_=[]
for i in range(430):
    q=math.sqrt((i+.5)/430);a=i*2.39996+_r.normal(0,.12);BL_.append((q,a,_r.choice([4,5,6,7,8,10,12],p=[.12,.2,.22,.18,.14,.09,.05]),_r.uniform(0,6.28),_r.uniform()))
def bowl(t,lv,gold=0.):
    """lv 0 thin ring of foam .. 1 a high white head"""
    im=BO['im'].copy();v=.52+.16*np.sin(3*_wa+7*_wr-t*5)+.08*np.sin(5*_wa-11*_wr+t*7)+.05*noise_(H,W,3,5);im[WAM]=ramp(np.clip(v,0,.99),WAP,.8)[WAM];im[WE]=(60,84,130);hl=WAM&(np.sin(4*_wa+9*_wr-t*5.5)>.93)&(_wr>.25);im[hl]=(250,255,255)
    hh=.150*lv;L=[]
    for q,a,r,ph,u in BL_:
        cov=lp(.22,1.03,min(1,lv*1.55));
        if lv<.5 and q<(1-lv*2)*.62:continue             # starts as a collar at the edge
        rr=q*lp(.128,.150,lv) if lv>.35 else q*.128;rr+=.002*math.sin(t*1.8+ph);dm=hh*(1-min(1,q)**3)**.7+.02*lv
        if u>lv*1.9+.12:continue
        x,z=rr*math.cos(a+.10*t*(1-lv)),rr*math.sin(a+.10*t*(1-lv));z=z*1.2 if z>0 else z;sx,sy=pj(x,-.100+dm,z);L.append((z,sx,sy,r,ph,u))
    if lv>.3:
        P=np.array([(x,y) for _,x,y,_,_,_ in L],np.float32)
        if len(P)>3:m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.round(cv2.convexHull(P)).astype(np.int32)],1);m=(m>0)&INM;im[m]=(206,214,236)
    L.sort();q0=im.copy()
    for z,x,y,r,ph,u in L:
        p=(t*(.35+.4*u)+ph)%1;k=.55+.45*min(1,p*5) if p<.9 else 1.12
        sp(im,BUB[int(np.clip(round(r*k*lp(.8,1.25,lv)),2,16))],x,y)
        if gold>0 and u<.06*gold:sp(im,MOL['alb'][int(t*3+ph*3)%10],x,y-4-3*math.sin(t*3+ph))
    im[~INM]=q0[~INM];return im
MOL=pk('mol')
LVL=lambda t:.10+.62*ss(t,.10,.55)+.28*ss(t,.5,c['morn'])
# ---------------------------------------------------------------- his legs
BK,FR,SI,MN=pk('back'),pk('front'),pk('side'),pk('man')
def cont(m):
    q=max(cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0,:];return q
_sl=BK[0]['p']==2;_sl=_sl&(Y_<404);SLIM=cont(_sl);_bg=BK[0]['p']==1;_by,_bx=np.nonzero(_bg&(np.abs(Y_-262)<30));BX,BY=float(_bx.mean()),262.
_sx=float(np.nonzero(_sl&(np.abs(Y_-262)<30))[1].mean())
def slim(v,p,k,al=1.):
    q=SLIM.astype(float).copy();x=q[:,0]-_sx;q[:,0]=lp(_sx,BX,k)+x*lp(1,-1,k);P=[p(*a) for a in q[::3]]
    for i in range(0,len(P)-1):
        if (i//4)%2 or math.hypot(P[i][0]-P[i+1][0],P[i][1]-P[i+1][1])>30:continue
        cv2.line(v,P[i],P[i+1],INK,5)
    for i in range(0,len(P)-1):
        if (i//4)%2 or math.hypot(P[i][0]-P[i+1][0],P[i][1]-P[i+1][1])>30:continue
        cv2.line(v,P[i],P[i+1],(255,214,60),2)
def ache(im,o,x,y,k,r=44):
    m=(o['p']==1)&(np.exp(-(((Y_-y)/r)**2))*k*.6>TQ*.95);im[m]=np.clip(im[m]*.66+np.array([236,52,56])*.34,0,255).astype(np.uint8)
# ---------------------------------------------------------------- the filter
FI,FC=pk('filt'),pk('fclose');KI=pk('b_kidney')
BLD=hx('22040e 3c0818 5c1022 80182c a42a38 c44a48');URN=hx('2c1404 4c2606 74400a a06412 c88c24 e8b848 f8dc88')
def fbg(yb,ye):
    k=(lambda q:q*q*(3-2*q))(np.clip((Y_-yb)/(ye-yb),0,1));v=.44+.12*noise_(H,W,22,3)+.05*noise_(H,W,4,9);a=ramp(np.clip(v,0,.99),BLD,.9);b=ramp(np.clip(v*.75+.0006*(Y_-300),0,.99),URN,.9);im=np.where((k>TQ*.98)[...,None],b,a);return im.astype(np.uint8)
FB1,FB2=fbg(228,262),fbg(200,330);RB3=[M_[...,:] for M_ in RB[0]]
def specks(im,t,y0,seed=3,up=False,cc=(255,236,160),n=34):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y,s=r.uniform(0,W),r.uniform(0,H-y0),r.uniform(20,60);y=y0+(y+t*s)%(H-y0);xx=int(x+4*math.sin(t+i))%W;im[int(y)-1:int(y)+1,xx:xx+2]=cc
def wallf(t,g,rate=1.,green=0.,seed=5,close=False):
    """g gaps; pieces drift down on the wall: they bounce when it is whole and drop through when it is not"""
    if close:o=FC;im=FB2.copy()
    else:o=FI[int(round(cl(g)*6))];im=FB1.copy()
    specks(im,t,300 if not close else 330)
    r=np.random.default_rng(seed)
    for i in range(16 if not close else 9):x,y,ph=r.uniform(0,W),r.uniform(0,118 if not close else 90),r.uniform(0,6);M.spr(im,RB[0][int(i+t*2)%8],(x+t*26*(1+.3*(i%3)))%(W+40)-20,y+3*math.sin(t*2+ph))
    im[o['m']]=o['im'][o['m']]
    if close:return im
    n=int(15*rate);S_=[]
    for i in range(n):
        ch=[1,2,0,3][i%4];gx,gy,gw=o['gap'][ch];u=(t*.62*(1+.12*(i%3))+i*.618)%1;isg=green>0 and (i%5) in(1,3) and r.uniform()<2;x1=gx+((i*7)%5-2)*1.6;side=((i*13)%7-3)*16
        if g>.4:y=lp(60,470,u**1.15);x=x1+side*(1-ss(y,90,186))+(y>310)*((i*5)%7-3)*(y-310)*.10
        else:
            b=(t*.9+i*.37)%1;rest=186-((i*3)%4)*15-(ch%2)*4;y=rest-46*math.sin(math.pi*b)*(.4+.6*((i*7)%5)/5);x=gx+((i*11)%9-4)*7+3*math.sin(t*2+i)
        S_.append((y,x,i,isg))
    for y,x,i,isg in sorted(S_):sp(im,(MOL['ath'] if isg else MOL['alb'])[int(i*3+t*7)%10],x,y)
    return im
def gapclose(t):
    """close on one gap: gold rolls through, then the smaller green one"""
    im=wallf(t,1,close=True);P=[np.array(q) for q in FC['path']];S_=[]
    at=lambda q,u:(np.interp(u*39,range(40),q[:,0]),np.interp(u*39,range(40),q[:,1]))
    for i in range(7):
        if i%2 and t>c['ant']-.4:continue
        u=((t-c['but'])*.75+i/7*1.0)%1
        if t>c['ant']-.1 and ((t-c['but'])*.75+i/7)//1>((c['ant']-c['but'])*.75+i/7)//1:continue
        x,y=at(P[1+i%2],u);S_.append((y,x,'albL',i))
    z=t-c['ant']
    for i in range(5):
        a=c['but']+.55+i*.52 if i<2 else c['thin']+.1+(i-2)*.36;u=(t-a)*.72
        if 0<u<1:x,y=at(P[2-(i%2)],u);S_.append((y,x,'g',i))
    hero=None
    if z>-.35:
        q=P[2];u=lp(.05,.50,ss(t,c['ant']-.35,c['ant']+.12))+.02*math.sin(t*3) if t<c['thin']+.10 else lp(.5,1.05,ss(t,c['thin']+.10,c['thin']+.75));x,y=at(q,u);hero=(x,y);S_.append((y,x,'h',0))
    for y,x,k,i in sorted(S_,key=lambda q:q[0]):
        if k=='albL':sp(im,MOL['albL'][int(i*3+t*6)%10],x,y)
        elif k=='g':a=GRM[int(i*2+t*6)%10];sp(im,a,x,y)
        else:sp(im,GRL[int(t*5)%10],x,y)
    return im,hero
rs=lambda s,k:(cv2.resize(s[0],None,fx=k,fy=k,interpolation=0),cv2.resize(s[1].astype(np.uint8),None,fx=k,fy=k,interpolation=0)>0)
GRM=[rs(s,.52) for s in MOL['athL']];GRL=[rs(s,.80) for s in MOL['athL']]
# ---------------------------------------------------------------- the leaking vessel
VS=pk('ves');TIS=art.cells(H,W,38,30,hx('121a48 1e2c6c 304692 4866b4 6c8cd0 9cb8e6 cfe0f8'),(10,12,40),9,jit=.4)[0]
WTR=hx('0c3a5e 1c6c9c 38a4d0 7cd4ee c4f2fc ffffff');BD={r:None for r in(5,6,7,8)}
for r in BD:
    BD[r]=bub(r,'0c3a5e 1c6c9c 38a4d0 5cc0e2 8cdcf2 c4f2fc ffffff',(6,24,56))
CR=[(x,s) for s in(-1,1) for x in np.arange(-1.80+.0,2.,.52)]
def vess(t,out,na):
    """out 0..1 water leaving; na albumin pieces left"""
    im=TIS.copy()
    if out>0:k=np.exp(-((np.abs(Y_-260)-105)/50.)**2)*.7*out>TQ;im[k]=np.clip(im[k]*.62+np.array([90,190,230])*.38,0,255).astype(np.uint8)
    im[VS['m']]=VS['im'][VS['m']];S_=[]
    for i in range(7):x=(i*47+t*34)%(W+50)-25;y=260+(((i*29)%7)-3)*13+3*math.sin(t*2+i);M.spr(im,RB[0][int(i+t*2)%8],x,y)
    A=[]
    for i in range(6):
        x=(i*56+20+t*22)%(W+60)-30;y=260+[-30,18,-8,34,-36,6][i]+4*math.sin(t*1.6+i*2);
        if i<na:A.append((x,y,i))
    for x,y,i in A:
        for j in range(6):a=j*1.047+t*.7+i;sp(im,BD[6],x+27*math.cos(a),y+20*math.sin(a))
        sp(im,MOL['alb'][int(i*3+t*4)%10],x,y)
    for i in range(34):                          # loose water beads
        u0=(i*.618)%1;x0,s=CR[(i*5)%len(CR)];gx=150+88*x0+88*.022;p=((t-c['seep'])*.75+u0) if out>0 else -1
        if p<0 or (p<1 and p%1<0):
            continue
        p=p%1;wy=260-s*(70*1.0)-0;y=lp(260,260-s*70,min(1,p/.4)) if p<.4 else 260-s*lp(70,190,(p-.4)/.6);x=lp(gx+((i*37)%9-4)*9,gx,min(1,p/.36)) if p<.4 else gx+((i*31)%9-4)*7*(p-.4)/.6
        if (i%10)/10<out*1.05:sp(im,BD[5+i%4],x,y)
    return im
# ---------------------------------------------------------------- the liver sheds clotting threads into the big vein behind it
LI=pk('liv');LBG=bgd('140a2c 22124a 34206a 4a3088',6,(150,250,150));OR=((70,20,6),(255,150,50),(255,226,150))
def thread(im,x,y,a,L,ph,t,w=1):
    s=np.linspace(-1,1,9);ca,sa=math.cos(a),math.sin(a);n=1.5*np.sin(s*2.6+ph+t*4);P=np.round(np.stack([x+s*L*ca-n*sa,y+s*L*sa+n*ca],1)).astype(np.int32)
    cv2.polylines(im,[P],False,OR[0],w+3);cv2.polylines(im,[P],False,OR[1],w+0);cv2.polylines(im,[P[2:5]],False,OR[2],1)
def liver(t):
    im=LBG.copy();vx=163+5*np.sin(Y_*.02);d=(X_-vx)/25;m=np.abs(d)<1;im[(np.abs(d)<1.12)&~m]=(10,8,34);im[m]=ramp(np.clip(.62-.42*d-.35*d*d+.05*noise_(H,W,3,4),0,.99),hx('0e1448 1c2874 3046a4 4c6cc8 7496e2 a8c4f6 dceaff'),.9)[m]
    q=t-c['liv']
    for i in range(26):          # up the vein, to the heart
        u=(q*.9+i*.0385*3)%1;y=lp(250,20,u);
        if q>.12+.02*i:thread(im,163+5*math.sin(y*.02)+((i*7)%5-2)*6,y,1.57+.5*math.sin(i*2.),9,i,t)
    k=1+.018*math.sin(t*6);put(im,LI['im'],LI['m'],150,296,.98*k)
    for i in range(20):          # made all over the liver, drift to the vein
        u=(q*.8+i*.137)%1;r=np.random.default_rng(i+3);x0,y0=r.uniform(70,225),r.uniform(245,335)
        if q>.03*i:
            e=ss(u,.25,1);thread(im,lp(x0,163,e),lp(y0,196,e),i+u*2,9*min(1,u*5),i,t)
    return im
# ---------------------------------------------------------------- brass balance
SCB=bgd('0c2430 143a48 1e5464 2c7080',4,(150,200,130));k=Y_>=410;SCB[k]=ramp(np.clip(.6-.004*(Y_-412)+.05*noise_(H,W,4,3),0,.99),hx('1c0c10 3c1c1c 643428 94583a c08a5a e8c08c'),.9)[k];SCB[408:411]=(250,226,180);BRS='2a1406 5a3208 94601a c8923a ecc468 fbe8a8 fffbe0'
def rod(im,a,b,w):
    p=hx(BRS);a=np.array(a,float);b=np.array(b,float);u=(b-a)/(np.linalg.norm(b-a)+1e-6);n=np.array([-u[1],u[0]]);n=n if n[1]<0 or (n[1]==0 and n[0]<0) else -n;I=lambda q:tuple(np.round(q).astype(int).tolist());cv2.line(im,I(a),I(b),(26,10,14),int(w+4))
    for f,i in((-.36,1),(-.2,2),(0,3),(.16,4),(.28,5)):q=n*w*f;cv2.line(im,I(a+q),I(b+q),tuple(int(e) for e in p[i]),max(1,int(w*.34)))
def scales(t):
    im=SCB.copy();a,b=c['less'],c['more'];tl=math.radians(lp(4,19,ss(t,a+.1,b+.45))+1.6*math.sin((t-a)*9)*math.exp(-(t-a)*1.2));px,py=150,150;rod(im,(px,py),(px,402),12);k=np.hypot((X_-150)/62,(Y_-408)/15)<1;im[k]=ramp(np.clip(.8-.006*(X_-90),0,.99),hx(BRS),.8)[k];cv2.ellipse(im,(150,408),(62,15),0,0,360,(26,10,14),2)
    L=(150-72*math.cos(tl),py-72*math.sin(tl));R=(150+72*math.cos(tl),py+72*math.sin(tl));rod(im,L,R,9);_b(im,px,py,11,hx(BRS),(26,10,14))
    for (x,y),s in((L,0),(R,1)):
        x,yb=int(round(x)),int(round(y))+134
        if s:
            n=int(lp(10,30,ss(t,a+.3,b+.5)))
            for i in range(n):
                f=ss(t,a+.3+i*.03,a+.5+i*.03);thread(im,x+((i*17)%13-6)*4.2*(1-i/60),lp(yb-104,yb-3-(i//6)*7,f),.3*math.sin(i*3.),10,i,0)
        else:
            for i in range(5):
                g=ss(t,a+.10+i*.16,a+.45+i*.16) if i<4 else 0;sx=x+[-14,14,0,-2,8][i]+0;sy=yb-12-[0,0,17,34,2][i];sp(im,GRM[int(i*3+(t*8 if g>0 else 0))%10],sx-g*70,sy-26*math.sin(math.pi*min(1,g*1.2))+g*g*330)
        for dx in(-38,38):cv2.line(im,(x,int(y)),(x+dx,yb),(26,10,14),3);cv2.line(im,(x,int(y)),(x+dx,yb),(240,206,120),1)
        _b(im,x,int(y),6,hx(BRS),(26,10,14));k=(np.abs(X_-x)<42)&(Y_>=yb)&(Y_<yb+15*np.sqrt(np.clip(1-((X_-x)/42)**2,0,1))+2);im[k]=ramp(np.clip(.85-.05*(Y_-yb)-.004*(X_-x),0,.99),hx(BRS),.8)[k];cv2.line(im,(x-42,yb),(x+42,yb),(26,10,14),3);cv2.line(im,(x-41,yb-1),(x+41,yb-1),(255,236,170),1)
    return im
# ---------------------------------------------------------------- inside the calf, and the deep vein
CA=pk('calf');CP=np.array(CA['ptv'],np.float32);INB=bgd('07060f 100e28 1c1846 2c2668',4,(150,250,150))
def calfin(t,sw=0.):
    im=INB.copy();r=CA['rim'];m=r['m'];im[m]=np.clip(im[m]*.8+np.array([20,16,44]),0,255).astype(np.uint8);f=np.clip(1-r['nz'].astype(float),0,1)**1.2;lv=np.round((f*1.2+(TQ-.5)*.22)*5)/5;k=m&(lv>.18);im[k]=np.clip(im[k]*(1-.55*lv[k][:,None])+np.array([176,130,236])*lv[k][:,None]*.9,0,255).astype(np.uint8);im[dil(m)&~m]=(226,206,255);L=CA['L'];im[L['m']]=L['im'][L['m']]
    P=np.concatenate([CP[::-1],np.array(CA['fem'])[::-1]]);P=P[np.argsort(-P[:,1])]
    for i in range(20):
        x,y=P[int(((i/20+t*.10)%1)*(len(P)-1))]
        if 0<x<W and 0<y<H:cv2.circle(im,(int(x),int(y)),3,(30,4,40),-1);cv2.circle(im,(int(x),int(y)),2,(244,100,130),-1)
    x,y=CP[int(len(CP)*.42)];glow(im,x,y,34+4*math.sin(t*7),(255,70,70),.9);return im,(x,y)
MA=pk('macro');YU,HV=1.55,1.35;C8=math.cos(math.radians(8));CXV=lambda y:.10*np.sin(np.asarray(y)*.55+.4)
def RR(y):
    y=np.asarray(y,float);r=1.+0*y
    for y0 in(-1.95,YU,YU+3.5,-5.45):r=r+.34*np.exp(-((y-y0-.60)/.50)**2)
    return r+.03*np.sin(y*1.7)
leafx=lambda d,op:lp(1,lp(.02,.70,op),1-(1-d)**lp(2.3,1.3,op))
_cn=noise(H,W,5,21)+.4*noise(H,W,11,22);CLT=hx('1c0412 3a0a1c 5e1224 841c2c a8303a c84c4c e67e72');CTM=art.cells(H,W,17,16,CLT,(34,4,18),8,jit=.45)[0]
wy=(260-Y_)/138/C8+YU+1.02;wx=(X_-150)/138+.38-CXV(wy);_R=RR(wy);dd=(wy-YU)/HV;FM=np.hypot((wx-.72)/.62,np.where(wy>YU+.55,(wy-YU-.55)/1.05,(wy-YU-.55)/.75))+.10*_cn;OM=np.where(dd<=1,wx>leafx(np.clip(dd,0,1),.34)*_R+.03,True)&(wx<_R)&(wx>-_R)&(dd>0)&MA[0]['lum']
_r2=np.random.default_rng(9);STR=[]
for _ in range(110):a=_r2.uniform(0,6.28);r=_r2.uniform(0,1)**.5;q=np.array([212+50*r*math.cos(a),265+84*r*math.sin(a)]);b=_r2.uniform(0,6.28);L=_r2.uniform(26,62);u=np.array([math.cos(b),math.sin(b)]);STR.append((bez([tuple(q),tuple(q+L*.5*u+_r2.normal(0,8,2)),tuple(q+L*u)],14),_r2.uniform()))
def macro(t,run,ck,strands,beads=None):
    d=MA[0 if math.sin(t*1.5)>0 or ck>0 else 1];im=d['im'].copy();m=OM&(FM<ck);r=np.random.default_rng(5)
    for i in range(52):
        x,y,ph=r.uniform(8,262),r.uniform(0,H+40),r.uniform(0,6.3);pocket=x>165 and 150<y<340;y=(y-run*70*(.15 if pocket else 1))%(H+40)-20;x+=2*math.sin(t*1.3+ph);iy,ix=int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))
        if d['lum'][iy,ix] and not d['leaf'][iy,ix] and not m[iy,ix]:M.spr(im,RB[0][int(i+t*1.4)%8],x,y)
    if m.sum()>20:
        T=np.where((TQ<.72)[...,None],CTM,CLT[3]).astype(int);T[np.abs(_cn)<.10]=(255,170,80);D=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(D,18).astype(np.float32),(0,0),2.2));T=T+(np.clip((gx+gy)*62,-55,62)*(D<18))[...,None].astype(int)*[1,.62,.55];im[m]=np.clip(T,0,255).astype(np.uint8)[m];im[dil(m)&~m&OM]=(20,2,14)
    for P,z in STR:
        k=cl((strands-z*.6)/.4)
        if k>.05:
            q=np.round(P[:max(2,int(len(P)*k))]).astype(np.int32);q=q[OM[np.clip(q[:,1],0,H-1),np.clip(q[:,0],0,W-1)]]
            if len(q)>1:cv2.polylines(im,[q],False,OR[0],4);cv2.polylines(im,[q],False,OR[1],2)
    if beads is not None and m.any():
        e=dil(m,5)&~m&d['lum'];ys,xs=np.nonzero(e);o=np.argsort(ys+xs*.01);ys,xs=ys[o],xs[o]
        for i in range(22):
            j=int((i+.5)/22*len(ys));q=ss(beads,.02+.02*i,.35+.02*i);x,y=lp(60+40*math.sin(i*2.1),xs[j]-4,q),lp(480,ys[j],q)+(1-q)*20*math.sin(t*4+i)
            if q>.02:sp(im,MOL['ath'][int(i*3+(1-q)*20)%10],x,y)
    im[d['fr']]=d['im'][d['fr']];return im
# ---------------------------------------------------------------- probe, screen, tablet, drip
HPN=[]
for d in pickle.load(open(D_+'a/hand_t.pkl','rb'))['pinL']:
    a,m=d['im'],d['m'];l=(a@np.array([.3,.59,.11]))/255;sk=a[...,0].astype(int)>a[...,2];b=np.tile(B8,(m.shape[0]//8+1,m.shape[1]//8+1))[:m.shape[0],:m.shape[1]];R_=lambda p,g,o_:p[np.clip((np.clip(l*g+o_,0,.99)*len(p)+b*.6).astype(int),0,len(p)-1)];o=np.where(sk[...,None],R_(hx('062a34 0c4450 146472 208896 38aab4 66c8cc 9ee2e2 d4f6f4'),1.05,.02),R_(hx('20104a 361c70 503098 6e4cba 9270d8 b89cee'),1.2,.05)).astype(np.uint8);o[a.max(-1)<48]=(10,12,34);HPN.append((o,m))
def probe(im,x,y):
    """held against the calf from the right"""
    im[(np.hypot(X_-x+3,(Y_-y)/2.4)<9)&(TQ<.8)]=(206,240,250)
    u=(X_-x);w=np.where(u<16,25,np.where(u<34,25-(u-16)*.6,14));m=(u>0)&(u<112)&(np.abs(Y_-y-u*.10)<w);e=dil(m)&~m;im[np.roll(np.roll(m,9,0),4,1)&~m]=(im[np.roll(np.roll(m,9,0),4,1)&~m]*.6).astype(np.uint8);im[e]=INK;im[m]=ramp(np.clip(.74-(Y_-y-u*.1)/60+.02*noise_(H,W,2,3),0,.99),hx('586088 8088ac aab2cc d0d6e6 eef1f8 ffffff'),.8)[m];im[m&(u<7)]=(70,80,120);im[m&(np.abs(u-30)<1.6)]=(40,170,170)
    a,mm=HPN[0];put(im,a,mm,x+118,y+52,1.)
_n1,_n2=noise(H,W,1.3,31),noise(H,W,6,32)
def screen(t,q):
    """compression scan: the probe presses, the tissue squashes, the pulsing artery stays round and the clotted vein will not flatten"""
    im=np.zeros((H,W,3),np.uint8);im[:]=(30,34,58);pr=.5-.5*math.cos(q*7.5) if q>0 else 0;y0=66+22*pr;im[34:436,20:280]=(200,208,224);im[38:432,24:276]=(110,122,150);im[44:426,30:270]=(4,8,14)
    Y=(Y_-y0)/(1-.12*pr*np.clip(1-(Y_-y0)/330,0,1));v=.30+.10*_n1+.07*_n2-.0004*Y;v=np.where(Y<8,.85,v);v=np.where((Y>46)&(Y<84),v+.16*np.sin(Y*.8+.03*X_+_n2),v);v=np.where(Y>=84,v+.08*np.sin(Y*.45-.05*X_+_n2*1.5),v)
    a=np.hypot((X_-128)/48,(Y-164)/(40-2*pr));v=np.where(a<1,.44+.13*_n1+.10*_n2,v);v=np.where((a>=1)&(a<1.09),.86,v);pu=1+.10*max(0,math.sin(t*7.2))**2;b=np.hypot((X_-214)/(20*pu),(Y-182)/(20*pu));v=np.where(b<1,.03,v);v=np.where((b>=1)&(b<1.16),.92,v);s=np.hypot(X_-150,Y_+190);fan=(np.abs((X_-150)/(Y_+190))<.36)&(Y_>y0)&(s<596)&(X_>30)&(X_<270)&(Y_<426);im[fan]=ramp(np.clip(v,0,.99),hx('020408 0c1218 1c262e 32404a 50606c 76878f a2b1b6 d0dadc ffffff'),.8)[fan]
    k=(np.abs(X_-150)<64)&(Y_<y0)&(Y_>y0-40);im[dil(k,5)&~k]=INK;im[k]=ramp(np.clip(.8-.004*(X_-90),0,.99),hx('8088ac aab2cc d0d6e6 eef1f8 ffffff'),.8)[k];im[k&(Y_>y0-6)]=(70,80,120);return im,(128,y0+164*(1-.06*pr)),pr
SIY,SIX=np.nonzero((SI[0]['p']==1)&(np.abs(Y_-228)<4));PX=float(SIX.max())
TB=pk('tab');BG_=pk('bag');BGM=BG_['p'];DRB=bgd('0a1c34 123050 1c466e 2c6090',8,(150,200,140))
def drip(t,q):
    im=DRB.copy();a=BG_['im'];m=BG_['m'];im[np.roll(np.roll(m,10,0),12,1)&~m]=(im[np.roll(np.roll(m,10,0),12,1)&~m]*.6).astype(np.uint8);im[m]=a[m];sy=130+3*np.sin(X_*.09+t*4);k=(BGM==1)&(Y_>sy);g=(a[k]@np.array([.3,.59,.11]))/255;G=hx('064534 0c6a4c 169468 30bc84 62daa4 9af0c6 ccfae2 f0fff8');im[k]=G[np.clip(g*7.6,0,7).astype(int)];k=(BGM==4)&(Y_>330);im[k]=G[4];k=(BGM==3)&(Y_>382);im[k]=np.clip(a[k]*.4+G[3]*.6,0,255).astype(np.uint8)
    p=(t*2.2)%1;y=332+52*p*p;cv2.circle(im,(150,int(y)),5,(4,40,34),-1);cv2.circle(im,(150,int(y)),4,tuple(int(z) for z in G[4]),-1);im[int(y)-2,149]=(255,255,255)
    for i in range(6):yy=440+((t*90+i*16)%90);im[int(min(H-4,yy)):int(min(H-1,yy+4)),149:152]=(240,255,248)
    L=np.nonzero(BGM==2);x0,x1,y0,y1=L[1].min(),L[1].max(),L[0].min(),L[0].max();txt(im,((x0+x1)//2,(y0+y1)//2-12),'BLOOD',VT(32),(30,40,70),'mm');txt(im,((x0+x1)//2,(y0+y1)//2+12),'THINNER',VT(32),(20,120,90),'mm');return im
# ---------------------------------------------------------------- the body map: calf to lung
FU=pk('b_full');MPB=bgd('06101e 0c1c34 143050 1c4670',5,(150,150,120))
PATH=np.array(bez([(196,372),(190,330),(184,300),(180,262)],20)+bez([(180,262),(172,236),(156,222),(153,196)],20)+bez([(153,196),(152,170),(151,150),(151,132)],16)+bez([(151,132),(160,128),(162,118),(172,122)],10)) if isinstance(bez([(0,0),(1,1),(2,2)],3),list) else np.concatenate([bez([(196,372),(190,330),(184,300),(180,262)],20),bez([(180,262),(172,236),(156,222),(153,196)],20),bez([(153,196),(152,170),(151,150),(151,132)],16),bez([(151,132),(160,128),(162,118),(172,122)],10)])
def bodymap(t,u):
    im=MPB.copy();s=FU['skin'];m=s['m'];g=(s['im']@np.array([.3,.59,.11]))/255;im[m]=ramp(np.clip(g*.62,0,.99),hx('0a1a3c 12305e 1c4a84 2c6cac 4c94d0 8cc4ee'),.8)[m];im[dil(m)&~m]=(150,220,255)
    for k in('org','heart'):o=FU[k];im[o['m']]=o['im'][o['m']]
    q=np.round(PATH).astype(np.int32)
    for w,cc in((7,(8,12,46)),(5,(70,100,214)),(2,(150,184,250))):cv2.polylines(im,[q[:58]],False,cc,w)
    glow(im,196,366,20,(255,70,70),.9);i=int(cl(u)*(len(PATH)-1));cv2.polylines(im,[q[:i+1]],False,(255,90,70),3) if i>1 else None;x,y=PATH[i]
    for r,cc in((6,(40,2,14)),(5,(168,26,40)),(2,(255,140,110))):cv2.circle(im,(int(x),int(y)),r,cc,-1)
    if u>=.98:glow(im,172,122,24,(255,70,60),1.)
    return im,(x,y)
def redge(v,k):
    e=(TQ[:VH,:VW]<.42*k)&((np.abs(np.arange(VW)-VW/2)>VW/2-12)[None]|(np.abs(np.arange(VH)-VH/2)>VH/2-12)[:,None]);v[e]=(222,40,52)
def alarm(v,k):
    if k<=0:return
    y=int(lp(-60,30,k));a=max(0,y);x,w,h=36,198,48;v[a+4:y+h+4,x+4:x+w+4]=(20,8,16);v[a:y+h,x:x+w]=(206,36,50);cv2.rectangle(v,(x,y),(x+w-1,y+h-1),(24,10,20),2)
    if y>0:cv2.rectangle(v,(x+4,y+4),(x+w-5,y+h-5),(255,214,206),1);txt(v,(x+w//2,y+h//2+1),'EMERGENCY',VT(48),(255,250,240),'mm')
# ================================================================ film
def frame(t):
    t=float(t)
    if t>=LOOP or t<c['morn']:
        t_=t-DUR if t>=LOOP else t;im=bowl(t_,LVL(t_));v,p=look(im,max(0,t_),[(0,(150,262,1.12)),(.6,(150,266,1.22)),(c['morn'],(150,280,1.62))],shake(t_-.12,4))
        if t<LOOP:LB(v,t,0.,1.26,'THERE\'S FOAM','IN THE TOILET',None,BL);LB(v,t,1.30,c['morn']-.04,'LIKE THE TOP OF','A CAPPUCCINO',None,AM)
    elif t<c['kid']:
        a,b=c['morn'],c['big'];o=BK[0];im=o['im'].copy();ache(im,o,BX,BY,ss(t,b,b+.3)*(.55+.2*math.sin(t*5)));v,p=look(im,t,[(a,(150,250,1.14)),(b,(150,262,1.22)),(b+.5,(136,262,1.40)),(c['kid'],(134,262,1.50))])
        if t>b-.05:slim(v,p,ss(t,b+.10,b+.62))
        if t>b+.75:X0,Y0=p(BX,BY);g=5*math.sin(t*8);[arrow(v,X0+s*(58+g),Y0,s,0,1.) for s in(-1,1)]
        LB(v,t,a+.02,b-.04,'THIS MORNING','',None,AM);LB(v,t,b,c['kid']-.04,'ONE CALF','IS BIGGER',None,COR)
    elif t<c['prot']:
        a=c['kid'];o=MN[0];im=o['im'].copy();k=ss(t,a+.25,a+.6);pl=.8+.2*math.sin(t*6);K0=np.array(o['kid']);cf=o['calf'][0]
        for x,y in K0:glow(im,x,y,26,(255,196,70),k*pl)
        glow(im,cf[0],cf[1],32,(255,60,60),k*pl);P=bez([tuple(K0[0]),(K0[0][0]+66,K0[0][1]+50),(cf[0]+70,cf[1]-50),tuple(cf)],26);n=int(26*ss(t,a+.5,a+1.1))
        for i in range(n):
            if (i+int(t*8))%3:cv2.circle(im,(int(P[i][0]),int(P[i][1])),3,INK,-1);cv2.circle(im,(int(P[i][0]),int(P[i][1])),2,(255,236,120),-1)
        v,p=look(im,t,[(a,(150,240,1.13)),(c['prot'],(152,282,1.42))]);
        if k>.2:
            r=KI['kid'];x,y=p(*K0[0]);z=np.zeros((H,W,3),np.uint8);
        if n>12:x,y=p(*P[13]);cv2.circle(v,(x+14,y+int(3*math.sin(t*6))),17,INK,-1);cv2.circle(v,(x+14,y+int(3*math.sin(t*6))),15,(255,206,60),-1);txt(v,(x+15,y+1+int(3*math.sin(t*6))),'?',VT(48),INK,'mm')
        LB(v,t,a+.02,c['prot']-.04,'KIDNEY AND LEG:',"WHAT'S THE LINK?",None,PU)
    elif t<c['filt']:
        a=c['prot'];im=bowl(t,1.,ss(t,a+.35,a+.7));v,p=look(im,t,[(a,(150,262,1.75)),(c['filt'],(158,268,2.25))]);LB(v,t,a+.02,c['filt']-.04,'FOAM LIKE THAT','CAN MEAN PROTEIN',None,AM)
    elif t<c['alb']:
        a,h_,g_=c['filt'],c['hold'],c['gaps'];kv=a+.62
        if t<kv:
            im=bgd_k.copy();put(im,KI['kid']['im'],KI['kid']['m'],150,262,1.);v,p=look(im,t,[(a,(176,250,1.12)),(a+.2,(180,250,1.2)),(kv,(196,240,3.2))]);LB(v,t,a+.02,g_-.04,'THE FILTER SHOULD','HOLD IT BACK',None,TEAL)
        else:
            g=ss(t,g_+.05,g_+.40);im=wallf(t,g,1.);v,p=look(im,t,[(kv,(150,230,1.35)),(g_,(150,236,1.14)),(g_+.3,(150,240,1.14)),(c['alb'],(150,250,1.22))],shake(t-g_-.05,5) if t>g_ else (0,0))
            if t>g_+.3:
                for x,y,w in(FI[6]['gap'][1],FI[6]['gap'][2]):X0,Y0=p(x,y);ring(v,X0,Y0+6,30+3*math.sin(t*9))
            LB(v,t,a+.02,g_-.04,'THE FILTER SHOULD','HOLD IT BACK',None,TEAL);LB(v,t,g_,c['alb']-.04,'HIS IS FULL','OF GAPS',None,COR)
    elif t<c['vess']:
        a=c['alb'];im=wallf(t+.4,1.,1.5);v,p=look(im,t,[(a,(192,250,1.75)),(c['vess'],(192,292,1.55))]);LB(v,t,a+.02,c['vess']-.04,'FIRST, HE LOSES','ALBUMIN',None,AM)
    elif t<c['both']:
        a,b=c['vess'],c['seep'];o=ss(t,b,b+.35);im=vess(t,o,6 if t<b else 2);v,p=look(im,t,[(a,(150,262,1.9)),(a+.5,(150,262,1.5)),(b,(150,262,1.45)),(b+.35,(150,262,1.13)),(c['both'],(150,266,1.13))])
        if o>.5:[arrow(v,*p(x,260+s*(112+8*math.sin(t*8))),0,s,.9,(130,220,246)) for x,s in((80,-1),(210,-1),(110,1),(236,1)) if s<0 or x<0]
        LB(v,t,a+.02,b-.04,'IT KEEPS WATER','IN THE VESSELS',None,AM);LB(v,t,b,c['both']-.04,'SO WATER','SEEPS OUT',None,BL)
    elif t<c['but']:
        a=c['both'];k=ss(t,a+.10,a+.85);im=FR[int(round(k*5))]['im'].copy();v,p=look(im,t,[(a,(150,290,1.45)),(a+.5,(146,262,1.18)),(c['but'],(146,250,1.14))]);LB(v,t,a+.02,c['but']-.04,'AND BOTH LEGS','SWELL',None,BL,34)
    elif t<c['liv']:
        a,b,d=c['but'],c['ant'],c['thin'];im,h_=gapclose(t);v,p=look(im,t,[(a,(150,250,1.13)),(b,(176,262,1.30)),(d,(176,262,1.36)),(c['liv'],(170,272,1.22))])
        if h_ is not None and b<t<d+.2:X0,Y0=p(*h_);ring(v,X0,Y0,lp(120,54,ss(t,b,b+.25))+2*math.sin(t*6),(150,255,200))
        hud(v,t,b);LB(v,t,a+.02,b-.04,'SOMETHING ELSE','SLIPS THROUGH',None,TEAL);LB(v,t,b,d-.04,'ANTITHROMBIN','',None,TEAL);LB(v,t,d,c['liv']-.04,"THE BODY'S OWN",'BLOOD THINNER',None,TEAL)
    elif t<c['less']:
        a=c['liv'];im=liver(t);v,p=look(im,t,[(a,(150,290,1.5)),(a+.6,(150,250,1.15)),(c['less'],(150,240,1.15))]);hud(v,t,-1);LB(v,t,a+.02,c['less']-.04,'HIS LIVER ADDS','CLOTTING PROTEINS',None,AM)
    elif t<c['deep']:
        a,b=c['less'],c['more'];im=scales(t);v,p=look(im,t,[(a,(150,266,1.14)),(c['deep'],(150,270,1.2))]);LB(v,t,a+.02,c['deep']-.04,'LESS THINNER,','MORE GLUE',None,AM)
    elif t<c['read']:
        a,b=c['deep'],c['sets']
        if t<b:im,q=calfin(t);v,p=look(im,t,[(a,(150,250,1.14)),(a+.35,(150,250,1.2)),(b,(q[0],q[1]+20,2.6))]);hud(v,t,-1);LB(v,t,a+.02,b-.04,'IN THE DEEP VEIN','OF ONE CALF',None,PU)
        else:q=t-b;im=macro(t,.5*(1-math.exp(-q*3)),1.9*ss(t,b+.22,c['read']+.05)**.8,ss(t,b-.1,b+.55));v,p=look(im,t,[(b,(160,250,1.45)),(c['read'],(150,246,1.15))]);hud(v,t,-1);LB(v,t,b+.02,c['read']-.04,'THE BLOOD','SETS',None,COR)
    elif t<c['dont']:
        a,b,d=c['read'],c['bothq'],c['one'];im=BK[1]['im'];v,p=look(im,t,[(a,(150,250,1.14)),(d,(150,282,1.26))])
        if t<d:
            if t>b:
                for x in(BX,_sx):X0,Y0=p(x,356);ring(v,X0,Y0,28+3*math.sin(t*7),(130,220,255))
            LB(v,t,a+.02,b-.04,'SO READ','THE LEGS',None,PU,34);LB(v,t,b,d-.04,'BOTH SWOLLEN?','CAN BE WATER',None,BL,34)
        else:
            k=ss(t,d,d+.22);o=BK[0];i2=o['im'].copy();ache(i2,o,BX,BY,(.45+.45*ss(t,c['sore'],c['sore']+.2)*(.75+.25*math.sin(t*9))));u,p=view(i2,150,272,1.14);w,_=view(BK[1]['im'],150,272,1.14);y0=50;hh=214;top=w[104:104+hh];bot=u[134:134+hh];v=v.copy();v[:hh]=top;v[:hh]=(v[:hh]*.72).astype(np.uint8);yy=int(lp(VH,hh,k));z=min(hh,VH-yy)
            if z>0:v[yy:yy+z]=bot[:z];v[yy:yy+4]=INK;v[yy+1:yy+3]=(255,226,120)
            tag(v,12,14,'WATER?',(52,120,204));
            if k>.9:tag(v,VW-100,hh+16,'CLOT?',(206,40,54));arrow(v,120+4*math.sin(t*8),hh+92,-1,0,1.2)
            LB(v,t,d+.10,c['dont']-.04,'ONE BIGGER,','AND SORE?',None,COR,372)
    elif t<c['scr']:
        a,b=c['dont'],c['scan'];o=SI[0];im=o['im'].copy();ache(im,o,PX-50,235,.5,60)
        if t<b:
            q=t-a;s=(rs(TB,2.) if 0 else TB2);x,y=138+4*math.sin(t*2),lp(-60,250,ss(q,.05,.35))-10*abs(math.sin(q*9))*math.exp(-q*4)+4*math.sin(t*3);v,p=look(im,t,[(a,(150,250,1.14)),(b,(150,250,1.24))]);X0,Y0=int(x),int(y);h,w=s[1].shape;y0,y1=max(0,Y0-h//2),min(VH,Y0+h-h//2);k=s[1][y0-(Y0-h//2):y1-(Y0-h//2)];r0=v[y0:y1,X0-w//2:X0-w//2+w];r0[k]=s[0][y0-(Y0-h//2):y1-(Y0-h//2)][k]
            bx=card(v,q-.22,"IT'S JUST",'WATER',64);cross(v,q-.62,*bx);LB(v,t,a+.05,b-.04,'A WATER TABLET',"ISN'T ENOUGH",None,BL)
        else:x=lp(330,PX-3,ss(t,b,b+.24))+2*math.sin(t*4);probe(im,x,228);v,p=look(im,t,[(b,(160,236,1.14)),(c['scr'],(176,232,1.42))]);LB(v,t,b+.02,c['clot']-.04,'SCAN THAT VEIN','TODAY',None,TEAL)
    elif t<c['clot']:
        a=c['scr'];im,(x,y),pr=screen(t,t-a);v,p=look(im,t,[(a,(150,240,1.14)),(c['clot'],(146,234,1.28))]);X0,Y0=p(x,y);cv2.ellipse(v,(X0,Y0),(66,56),0,0,360,INK,4);cv2.ellipse(v,(X0,Y0),(66,56),0,0,360,(255,206,60),2);X0,Y0=p(150,96+22*pr);arrow(v,X0-90,Y0,0,1,.9);arrow(v,X0+90,Y0,0,1,.9);LB(v,t,c['scan']+.02,c['clot']-.04,'SCAN THAT VEIN','TODAY',None,TEAL)
    elif t<c['breath']:
        a,b,d=c['clot'],c['full'],c['coat']
        if t<d:im=drip(t,t-a);v,p=look(im,t,[(a,(150,210,1.14)),(d,(150,230,1.34))]);LB(v,t,a+.02,b-.03,"IF IT'S A CLOT",'',None,COR);LB(v,t,b,c['breath']-.04,'FULL-DOSE','BLOOD THINNER',None,TEAL)
        else:im=macro(t,(t-d)*1.6,1.42,0,(t-d)/.75);v,p=look(im,t,[(d,(150,246,1.13)),(c['breath'],(168,240,1.32))]);hud(v,t,d);LB(v,t,b,c['breath']-.04,'FULL-DOSE','BLOOD THINNER',None,TEAL)
    elif t<c['foam2']:
        a,b,d=c['breath'],c['emer'],c['piece']
        if t<d:i=1 if math.sin((t-a)*8)<0 else 2;v,p=look(MN[i]['im'],t,[(a,(146,220,1.2)),(d,(142,186,1.95))]);redge(v,ss(t,a,a+.4));alarm(v,ss(t,b,b+.16));LB(v,t,a+.02,d-.04,'SUDDENLY SHORT','OF BREATH?',None,COR)
        else:im,q=bodymap(t,ss(t,d+.05,d+.72));v,p=look(im,t,[(d,(170,300,1.5)),(d+.7,(156,200,1.5)),(c['foam2'],(156,196,1.56))]);x,y=p(*q);ring(v,x,y,15+2*math.sin(t*9),(255,214,90));alarm(v,1.);LB(v,t,d+.02,c['foam2']-.04,'A PIECE MAY','HAVE MOVED',None,COR)
    elif t<c['clot2']:a=c['foam2'];im=bowl(t,1.);v,p=look(im,t,[(a,(150,250,1.35)),(c['clot2'],(150,262,1.55))]);LB(v,t,a+.02,c['clot2']-.04,'FOAM IN','THE TOILET',None,BL)
    elif t<c['leak']:
        a=c['clot2'];im,(x,y)=calfin(t)
        cv2.polylines(im,[np.round(CP[27:44]).astype(np.int32)],False,(30,2,14),13);cv2.polylines(im,[np.round(CP[27:44]).astype(np.int32)],False,(158,26,42),10);cv2.polylines(im,[np.round(CP[29:42]-[2,0]).astype(np.int32)],False,(232,96,84),2)
        v,p=look(im,t,[(a,(150,250,1.3)),(c['leak'],(x,y+22,1.9))]);ring(v,*p(*CP[27:44].mean(0)),56+3*math.sin(t*8),(255,214,90));LB(v,t,a+.02,c['leak']-.04,'A CLOT','IN THE CALF',None,COR)
    else:
        a=c['leak'];im=wallf(t,1.,1.7,1.);v,p=look(im,t,[(a,(150,214,1.14)),(LOOP,(150,268,1.14))]);LB(v,t,a+.02,LOOP-.04,"IT'S ALL",'ONE LEAK',None,TEAL)
    return cuts(v,t,C,['morn','kid','prot','filt',c['filt']+.62,'alb','vess','both','but','liv','less','deep','sets','read','dont','scr','clot','coat','breath','piece','foam2','clot2','leak',LOOP])
bgd_k=bgd('100a24 1c1244 2c1e66 40308c',7,(170,250,130));TB2=rs(TB,1.35)
if __name__=='__main__':main('foamleak',frame,DUR,sys.argv)
