"""pictures of the film: monitor strip, theatre, switches, round vessel, lying cut, melon on the hose, front view"""
import sys;sys.path[:0]=['/home/claude/px/vid/heavywomb','/home/claude/px']
from kit import *
import kit
sys.path.append('/home/claude/px/vid/lowtide')
from common import arr,tick,ring,spline
from scipy.ndimage import gaussian_filter1d
A_='/home/claude/px/vid/heavywomb/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'));ROOM,FACE,MAP,IN=ld('room'),ld('face'),ld('map'),ld('in');CV=lambda n:pickle.load(open('/home/claude/px/vid/coveredexit/a/'+n+'.pkl','rb'))
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,60))[:H,:W];BW=np.tile(B8+.5,(66,60))[:H,:460];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
INK=(24,12,22);MINT=(110,232,170);GO=(255,190,70);HOT=(255,92,84);VEIN=hx('10123c 20286c 34449c 5068c4 7c98e2 b4c8f6 e6eeff')
def spr(im,q,x,y,al=1.):
    a,m=q[:2];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    k=m[ya-y0:yb-y0,xa-x0:xb-x0]>0
    if al<1:k=k&(BW[ya:yb,(np.arange(xa,xb))%460]<al)
    im[ya:yb,xa:xb][k]=a[ya-y0:yb-y0,xa-x0:xb-x0][k]
def along(P,u):i=cl(u)*(len(P)-1.001);j=int(i);return P[j]+(P[j+1]-P[j])*(i-j)
def _rbc():
    o=[]
    for k in range(10):
        a=k/10*math.pi;y,x=np.mgrid[-12:13,-12:13].astype(float);sq=.45+.55*abs(math.cos(a));c,s=math.cos(a*2+.4),math.sin(a*2+.4);u,v=x*c+y*s,(-x*s+y*c)/sq;r=np.hypot(u,v)/9.6;m=r<1;vv=.66-.30*np.exp(-(r/.42)**2)*(sq>.6)-.022*(x+y)-.25*np.clip(r-.75,0,1);p=hx('4a0814 86141e bc2a2c e44e42 fa8a70 ffd0b8');im=p[np.clip((np.clip(vv,0,.99)*6+np.tile(B8,(4,4))[:25,:25]*.7).astype(int),0,5)].astype(np.uint8);e=(r>=1)&(r<1.16);im[e]=(34,4,14);o.append((im,m|e))
    return o
RB=_rbc();_ra=np.random.default_rng(8);RAN=_ra.uniform(0,2*np.pi,64);RRD=np.sqrt(_ra.uniform(.02,1,64));RSZ={n:[(cv2.resize(a,(n,n),interpolation=0),cv2.resize(m.astype(np.uint8),(n,n),interpolation=0)>0) for a,m in RB] for n in(7,9,11,15,19,25,31,39)}
def motes(im,t,n=22,c=(236,190,150)):
    r=np.random.default_rng(5);w=im.shape[1]
    for i in range(n):x=(r.uniform(0,w)+7*math.sin(t*.7+i))%w;y=(r.uniform(0,H)-t*r.uniform(5,14))%H;s=1+(i%3==0);im[int(y):int(y)+s,int(x):int(x)+s]=c
# ------------------------------------------------ the score, always on screen
PHB=lambda t:t*2.
def hud(v,t,P,F):
    x0,y0,w,h=8,25,254,56;v[y0+3:y0+h+3,x0+3:x0+w+3]=(16,8,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=(232,206,170);v[y0:y0+h,x0:x0+w]=(38,18,34);p,f=cl(P(t)),cl(F(t))
    txt(v,(x0+5,y0+11),'BLOOD PRESSURE',VT(32),(250,236,214),'lm');txt(v,(x0+w-5,y0+11),'BABY',VT(32),(250,236,214),'rm');n=14;c=(120,220,140) if p>.6 else (250,184,70) if p>.34 else (250,86,76)
    for i in range(n):
        hh=7+int(i*1.55);a=x0+6+i*13;k=cl(p*n-i);v[y0+h-4-hh:y0+h-4,a:a+10]=(70,40,58);z=int(round(hh*k))
        if z>0:v[y0+h-4-z:y0+h-4,a:a+10]=c;v[y0+h-4-z:y0+h-3-z,a:a+10]=(255,255,240)
    c=(255,104,96) if f<.5 else (255,196,90) if f<.72 else (120,236,190);a,b=x0+194,x0+w-4;v[y0+23:y0+h-4,a:b]=(20,10,24);L=[]
    for i in range(0,b-a,2):
        tt=t-(b-a-i)/60*2.4;g=F(tt);L.append((a+i,int(y0+h-8-19*cl(g*.9+.07*math.sin(tt*17)+.05*math.sin(tt*29+1)))))
    L=[np.array(L,np.int32)];cv2.polylines(v,L,False,c,2);e=L[0][-1];cv2.circle(v,(int(e[0])-1,int(e[1])),2+int((PHB(t)%1)<.25),(255,255,250),-1)
# ------------------------------------------------ theatre
def lcd(im,q,t,p,f):
    w,h=132,84;a=np.zeros((h,w,3),np.uint8);a[:]=(10,26,24);a[::14]=(20,52,44);a[:,::14]=(20,52,44)
    P=[(x,int(26-(18*p+3)*max(0,math.sin((t-(w-x)/w*2)*2*math.pi*lp(2.1,1.5,p)))**3)) for x in range(0,w,2)];cv2.polylines(a,[np.array(P,np.int32)],False,(255,190,90),3);P=[(x,int(54-16*f(t-(w-x)/w*4)-2*math.sin(x*.7+t*9))) for x in range(0,w,2)];cv2.polylines(a,[np.array(P,np.int32)],False,(120,236,190),2);c=(120,220,140) if p>.6 else (250,184,70) if p>.34 else (250,86,76);a[62:78,8:124]=(40,30,40);a[62:78,8:8+int(116*p)]=c
    s=np.array(q['scr'],np.float32);z=cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),s),(W,H),flags=0);k=q['lcd'];im[k]=z[k]
def room(i,t,p,f,pale=0.):
    q=ROOM[i];im=q['im'].copy()
    if pale>0:z=q['her'];z=z&(Y>300);g=im[z]@np.array([.3,.59,.11]);im[z]=u8(im[z]*(1-.55*pale)+g[:,None]*np.array([.96,1.02,1.0])*.55*pale)
    if q['lcd'].any():lcd(im,q,t,p,f)
    return im
_v=.46+.10*nz(30,5)+.34*np.exp(-(((X-70)/130)**2+((Y-110)/170)**2));WALL=ramp(np.clip(_v,0,.99),hx('7a5a44 a08066 c4a480 e0c6a2 f2e0c2 fcf2dc'),.95).astype(np.uint8);k=(Y%64<2)|((X+32*((Y//64)%2))%64<2);WALL[k]=u8(WALL[k]*.86);k=(Y>214)&(Y<246);WALL[k]=ramp(np.clip(_v-.05,0,.99),hx('0c3a28 185a3c 2a7a50 50a076 8cc8a2'),.9)[k];WALL=cv2.resize(cv2.resize(WALL,(100,173),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
PILW=ramp(np.clip(.60+.14*nz(26,4)+.10*np.sin(X/23.+Y/31.)-.0008*(X+Y-300),0,.99),hx('7a7490 a49eb4 c6c2d2 e2e0ea f6f4f8 ffffff'),.9).astype(np.uint8)
def bust(q,i,x,y,s=1.,bg=None,rot=0.):im=(WALL if bg is None else bg).copy();put(im,q['L'][i],q['m'],x,y,s,rot);return im
# ------------------------------------------------ big monitor: a tube of pressure, two weights that drag it down
def big(t,p,w1=0.,w2=0.,name=1.):
    im=ramp(np.clip(.22+.08*nz(24,3)+.26*np.exp(-(((X-100)/120)**2+((Y-170)/150)**2)),0,.99),hx('081c18 0e2c26 184438 26604c 3c8064'),.9).astype(np.uint8);im[::26]=(28,72,58);im[:,8::26]=(28,72,58)
    for x in range(0,W,2):
        tt=t-(W-x)/W*2.2;y=int(452-(34*p+5)*max(0,math.sin(tt*2*math.pi*1.7))**3);im[y-2:y+2,x:x+2]=(255,190,90)
    x0,x1,y0,y1=118,182,136,328;im[y0-8:y1+10,x0-9:x1+9]=INK;im[y0-6:y1+8,x0-7:x1+7]=(222,196,162);im[y0-6:y1+8,x1+2:x1+7]=(160,124,106);im[y0:y1,x0:x1]=(34,18,32);yp=int(lp(y1-12,y0+6,p));c=hx('1c5a34 2c8a4c 54bc70 9ce8a4 e4ffe0') if p>.6 else hx('7a4408 b87018 ec9c30 ffc868 fff0c4') if p>.34 else hx('6a0c1c a01c2c dc3a3c ff7a64 ffd0b8');k=(X>=x0)&(X<x1)&(Y>=yp)&(Y<y1);im[k]=ramp(np.clip(.60-.35*np.abs((X-140)/40.)+.07*np.sin(Y/6.+t*5),0,.99),c,.9)[k]
    for i in range(12):y=y0+8+i*16;im[y:y+2,x0:x0+(18 if i%3==0 else 10)]=(250,236,214)
    im[yp-6:yp+7,x0-20:x1+20]=INK;im[yp-4:yp+5,x0-18:x1+18]=(250,236,214);im[yp+2:yp+5,x0-18:x1+18]=(188,158,136)
    for s,q,n in((-1,w1,'1'),(1,w2,'2')):
        if q<=0:continue
        x=150+s*(32+44);y=yp+int(lp(-70,30,min(1,q*1.3)));sw=int(3*math.sin(t*9)*max(0,1-abs(q-1)));cv2.line(im,(x,yp),(x+sw,y),INK,7);cv2.line(im,(x,yp),(x+sw,y),(196,176,170),3);P=np.array([(x+sw-18,y),(x+sw+18,y),(x+sw+29,y+48),(x+sw-29,y+48)],np.int32);cv2.fillPoly(im,[P+[3,4]],(6,18,16));cv2.fillPoly(im,[P],(96,60,120));cv2.fillPoly(im,[P+[-3,-3]],(150,104,172));cv2.fillPoly(im,[np.array([(x+sw-17,y),(x+sw+13,y),(x+sw+16,y+9),(x+sw-20,y+9)],np.int32)],(206,168,222));cv2.polylines(im,[P],True,INK,2);txt(im,(x+sw,y+27),n,VT(48),(255,244,220),'mm')
    return im
# ------------------------------------------------ round vessel, looking into it
def rvessel(t,k,sig,flow,med=0.):
    i=int(np.clip(round(k/1.25*(len(IN['ring'])-1)),0,len(IN['ring'])-1));a,ri,ro=IN['ring'][i];im=a.copy();n=int(lp(16,34,min(k,1)))
    for j in sorted(range(n),key=lambda j:(flow*.7+j*.6180)%1):
        u=(flow*.7+j*.6180)%1;an=RAN[j]+.4*u;r=ri*.86*RRD[j]*(.15+.85*u**1.2);z=int(np.clip(u*lp(18,31,min(k,1)),6,39));z=min(RSZ,key=lambda q:abs(q-z));spr(im,RSZ[z][(j+int(t*5))%10],150+r*math.cos(an),250+r*math.sin(an),min(1,u*5))
    for j in range(6):                                          # nerve twigs that hold the muscle tight
        an=j*math.pi/3+.5;c,s=math.cos(an),math.sin(an);w=9*(1-sig);P=np.array([(150+c*r+w*math.sin(r/17.)*-s,250+s*r+w*math.sin(r/17.)*c+(1-sig)*(r-ro)*.12) for r in np.linspace(300,ro-2,24)]);q=[P.round().astype(np.int32)];col=np.array([255,206,84])*sig+np.array([128,118,132])*(1-sig);dk=tuple(int(z*.55) for z in col);col=tuple(int(z) for z in col);cv2.polylines(im,q,False,INK,9);cv2.polylines(im,q,False,dk,6);cv2.polylines(im,q,False,col,3);e=P[-1].round().astype(int);cv2.circle(im,tuple(int(z) for z in e),8,INK,-1);cv2.circle(im,tuple(int(z) for z in e),6,col,-1)
        if sig>.4:
            for m in range(3):p=along(P,(t*1.1+m/3+j*.17)%1);cv2.circle(im,(int(p[0]),int(p[1])),4,(255,252,226),-1)
    if med>0:
        for j in range(26):
            an=j*2.399;u=cl(med*1.6-(j%7)*.08);r=lp(ri*.3,(ri+ro)/2-4,u);x,y=int(150+r*math.cos(an+.3*math.sin(t+j))),int(250+r*math.sin(an+.3*math.sin(t+j)))
            if u>0:cv2.circle(im,(x,y),5,(74,40,8),-1);cv2.circle(im,(x,y),4,(255,206,72),-1);im[y-2:y,x-2:x]=(255,255,224)
    return im
# ------------------------------------------------ the needle and the medicine in the fluid round the nerves
SPN=IN['spinal']
def spinal(t,k,m):
    """k needle in, m medicine spread"""
    im=ramp(np.clip(.20+.10*nz(30,3)+.2*np.exp(-(((X-60)/120)**2+((Y-120)/200)**2)),0,.99),hx('200c1c 381830 5a2a44 844a5c b07a78'),.95).astype(np.uint8);im[SPN['m']]=SPN['im'][SPN['m']];mid=SPN['mid'];Vs=sorted(SPN['V'],key=lambda z:z[1]);i=int(np.argmin([abs(b-262) for _,b in Vs]));ty=262.;tx=float(np.interp(ty,mid[np.argsort(mid[:,1]),1],mid[np.argsort(mid[:,1]),0]))
    if m>0:
        cx=np.interp(Y[:,0],np.sort(mid[:,1]),mid[np.argsort(mid[:,1]),0])[:,None];R_=190*m;g=(np.abs(X-cx)<21)&(np.abs(Y-ty)<R_+10*np.sin(X/5.+t*3))&(BB<.72-.35*np.abs(Y-ty)/max(R_,1));im[g]=u8(im[g]*.35+np.array([255,206,96])*.65)
        for j in range(26):
            u=(t*.5+j*.171)%1;y=ty+(1 if j%2 else -1)*R_*u;x=float(cx[int(np.clip(y,0,H-1)),0])+12*math.sin(j*2.3+t)
            if 2<y<H-3:cv2.circle(im,(int(x),int(y)),4,(96,48,8),-1);cv2.circle(im,(int(x),int(y)),3,(255,232,140),-1)
    return im,(tx,ty)
def needle(im,tx,ty,k,s=1):
    """comes in from her back"""
    x=tx+lp(120,0,k)*s;d=np.array([s*.93,.36]);p=np.array([x,ty]);a=lambda q:tuple(int(z) for z in (p+d*q).round())
    for w,c in((6,INK),(4,(150,164,186)),(2,(240,246,255))):cv2.line(im,a(0),a(150),c,w)
    for w,c in((26,INK),(22,(150,96,170)),(12,(206,160,222))):cv2.line(im,a(120),a(142),c,w)
    for w,c in((34,INK),(30,(214,230,238)),(20,(255,214,120))):cv2.line(im,a(148),a(260),c,w)
# ------------------------------------------------ two switches
def _panel():
    im=ramp(np.clip(.30+.10*nz(26,3)+.22*np.exp(-(((X-80)/130)**2+((Y-100)/170)**2)),0,.99),hx('10261c 1a3c2c 2a5a42 40785a 64987a'),.95).astype(np.uint8)
    for y0 in(106,250):
        k=(np.abs(X-150)<118)&(np.abs(Y-y0-62)<62);r=np.maximum(np.abs(X-150)-106,0)**2+np.maximum(np.abs(Y-y0-62)-50,0)**2<144;s=np.roll(np.roll(r,5,0),4,1);im[s&~r]=u8(im[s&~r]*.45);im[r]=ramp(np.clip(.62+.06*nz(1.2,3,9)-.0016*(X-150+Y-y0-62),0,.99),hx('4a2c14 7a4c20 ac7430 d6a04c f2cc82 fff0c0'),.8)[r];im[r&~(cv2.erode(r.astype(np.uint8),np.ones((5,5)))>0)]=(74,42,16)
        for x,y in((46,y0+12),(254,y0+12),(46,y0+112),(254,y0+112)):cv2.circle(im,(x,y),5,(92,56,22),-1);cv2.circle(im,(x-1,y-1),3,(255,232,170),-1)
        r=np.maximum(np.abs(X-86)-14,0)**2+np.maximum(np.abs(Y-y0-72)-26,0)**2<100;im[r]=(34,20,24);cv2.circle(im,(214,y0+76),42,INK,-1);cv2.circle(im,(214,y0+76),39,(28,14,26),-1)
    return im
PANEL=_panel()
def switches(t,a,b):
    """a,b 1 on .. 0 off"""
    im=PANEL.copy()
    for y0,q,n in((106,a,'PAIN'),(250,b,'VESSEL TONE')):
        txt(im,(150,y0+16),n,VT(32),(52,26,12),'mm');y=int(lp(24,-24,q));P=[(86,y0+72),(86,y0+72+y)]
        for w,c in((18,INK),(14,(206,60,62) if q<.5 else (70,176,104)),(5,(255,216,196) if q<.5 else (210,255,214))):cv2.line(im,P[0],P[1],c,w)
        cv2.circle(im,P[1],13,INK,-1);cv2.circle(im,P[1],11,(236,222,208),-1);cv2.circle(im,(P[1][0]-3,P[1][1]-3),4,(255,255,255),-1);cv2.circle(im,(132,y0+76),8,INK,-1);cv2.circle(im,(132,y0+76),6,(130,255,150) if q>.5 else (96,36,40),-1)
    d=np.hypot(X-214,Y-182)<38;col=(255,214,90) if a>.5 else (110,100,112)
    for j in range(3):
        L=np.array([(x,182+(j-1)*15+(4*math.sin(x/8.+j)))for x in range(178,251,3)],np.int32);cv2.polylines(im,[L],False,INK,9);cv2.polylines(im,[L],False,tuple(int(z*.6) for z in col),6);cv2.polylines(im,[L],False,col,3)
        if a>.5:
            for m in range(2):p=along(L.astype(float),(t*1.6+m*.5+j*.3)%1);cv2.circle(im,(int(p[0]),int(p[1])),4,(255,255,240),-1)
    z=IN['ring'][int(np.clip(round((1-b)*8),0,8))][0][250-120:250+120,150-120:150+120];z=cv2.resize(z,(78,78),interpolation=cv2.INTER_AREA);k=np.hypot(*(np.mgrid[-39:39,-39:39]))<38;im[326-39:326+39,214-39:214+39][k]=z[k];return im
# ------------------------------------------------ blood goes to the legs: seen from above, she lies head left
MR=(np.rot90(MAP['im'])[:,120:420].copy(),np.rot90(MAP['m'])[:,120:420].copy());RP=lambda P:np.stack([np.asarray(P)[:,1]-120,W-1-np.asarray(P)[:,0]+110],1)
_pad=ramp(np.clip(.36+.10*nz(20,4)-.0006*(X+Y-300),0,.99),hx('101a34 1c2a4c 2c3e68 445a88 6a82ae'),.9).astype(np.uint8);_flo=ramp(np.clip(.40+.12*nz(30,8),0,.99),hx('12402e 1e5a42 327a5a 549c78'),.9).astype(np.uint8);PADB=_flo.copy();PADB[146:374]=_pad[146:374];PADB[143:146]=PADB[374:377]=INK;PADB[377:392]=u8(PADB[377:392]*.5)
LEGP={k:spline(RP(MAP['leg'][k]),14) for k in MAP['leg']}
def legs(t,rel,flow):
    im=PADB.copy();a,m=MR;s=np.roll(m,6,0);im[110:410][s]=u8(im[110:410][s]*.5);im[110:410][m]=a[m]
    for j,(k,P) in enumerate(LEGP.items()):
        r=lp(4,13,rel)*(1. if len(k)==1 else .62);q=[P.round().astype(np.int32)]
        for d,c in((5,INK),(3,(250,170,150)),(0,(150,20,42)),(-r*.5,(188,38,54))):cv2.polylines(im,q,False,c,max(1,int(round(r+d))))
        n=int(lp(6,26,rel))
        for i in range(n):
            u=(i*.6180+flow*.25)%1;x,y=along(P[::-1],lp(u,1-(1-u)**1.8,rel));spr(im,RSZ[9 if rel>.4 else 7][(i+int(t*4))%10],x,y+math.sin(i*3.)*r*.22)
    return im
# ------------------------------------------------ the lying cut: spine, big vein, womb. a wide world, 460 across
def _lying():
    w=460;yy,xx=np.mgrid[0:H,0:w].astype(float);n=noise(H,w,28,3);bg=ramp2(np.clip(.22+.10*n+.24*np.exp(-(((xx-120)/190)**2+((yy-120)/170)**2)),0,.99),hx('1c0c1c 30162c 4c2640 704056 9c6a70 c89c90'))
    sp,sm=IN['sp'];s=.56;sw,sh=int(sp.shape[1]*s),int(sp.shape[0]*s);a=cv2.resize(sp,(sw,sh),interpolation=cv2.INTER_AREA);m=cv2.resize(sm.astype(np.uint8)*255,(sw,sh),interpolation=cv2.INTER_AREA)>127;x0=14;SM=np.zeros((H,w),bool);col=np.nonzero(m.any(0))[0];top=np.array([np.nonzero(m[:,c])[0].min() if m[:,c].any() else 999 for c in range(sw)]);y0=336-top[200:360].min();yb=min(H,y0+sh);S=np.zeros((H,w,3),np.uint8);S[y0:yb,x0:x0+sw]=a[:yb-y0];SM[y0:yb,x0:x0+sw]=m[:yb-y0]
    t=np.full(w,np.nan);t[x0:x0+sw]=np.where(top<900,top+y0,np.nan);i=np.arange(w);ok=~np.isnan(t);t=np.interp(i,i[ok],t[ok]);t=gaussian_filter1d(t,9);return bg,S,SM,t
def ramp2(v,p):return p[np.clip((v*len(p)+BW*.9).astype(int),0,len(p)-1)].astype(np.uint8)
LBG,LSP,LSM,LTOP=_lying()
def _lw():
    o=[]
    for a,m in IN['womb']:
        a=np.rot90(a[:,::-1]);m=np.rot90(m[:,::-1]);s=.71;h,w=int(m.shape[0]*s),int(m.shape[1]*s);a=cv2.resize(a.copy(),(w,h),interpolation=cv2.INTER_AREA);m=cv2.resize(m.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>140;y,x=np.nonzero(m);o.append((a[y.min():y.max()+1,x.min():x.max()+1],m[y.min():y.max()+1,x.min():x.max()+1]))
    return o
LW=_lw();WX=146;_m=LW[0][1];_b=np.array([np.nonzero(_m[:,c])[0].max() if _m[:,c].any() else -999 for c in range(_m.shape[1])]);WBOT=np.full(460,-999.);WBOT[WX:WX+len(_b)]=_b[:460-WX];T0=26
_xs=np.arange(460);_core=(_xs>170)&(_xs<400);DREST=float((LTOP-T0-WBOT)[_core].min())-5.                 # womb just above the full vein
def lying(t,k,flow,hb=None,br=0):
    """k 0 the vein is round .. 1 the womb lies on it"""
    im=LBG.copy();motes(im,t);dy=DREST+(T0+2)*k+1.2*math.sin(t*2.);yy=np.arange(H)[:,None];wb=WBOT+dy;out=[(LSM[:,:,None],LSP)]
    im[LSM]=LSP[LSM];b=LTOP-1;XL=np.arange(460)[None]>=(112 if hb is not None else 0);tp=np.maximum(b-T0,np.minimum(wb+1,b-3));tp=gaussian_filter1d(tp,3);r=(yy-tp)/np.maximum(b-tp,1);e=XL&(yy>=tp-3)&(yy<=b+3);im[e]=INK;e=XL&(yy>=tp-2)&(yy<=b+2);im[e]=(150,172,236);e=XL&(yy>=tp)&(yy<=b);v=np.clip(.62-.42*r+.05*np.sin(np.arange(460)[None]/5.),0,.99);im[e]=ramp2(np.broadcast_to(v,(H,460)),VEIN)[e]
    N=66
    for j in range(N):
        x=452-((j*.6180+flow*.42)%1)*330;i=int(x);th=b[i]-tp[i]
        if x<250 and ((j*29)%N)/N>lp(1,.16,k):continue
        if x>=250 and k<.5 and j%4==0:continue
        if th>4:spr(im,RSZ[9 if th>15 else 7][(j+int(t*5))%10],x,tp[i]+th*(.22+.56*((j*17)%13)/12))
    a,m=LW[br];h,w=m.shape;y0=int(round(dy));z=m[:,:460-WX];
    # belly wall over the womb, clean cut layers
    M=np.zeros((H,460),np.uint8);M[y0:y0+h,WX:WX+z.shape[1]]=z;M[y0+h//2:]=0;d=cv2.distanceTransform(1-M,cv2.DIST_L2,5);up=(yy<y0+h//2+8)&(d>2);n1=NW
    for lo,hi,p in((2,9,hx('4a1020 7a2030 aa3c40 d06a5c')),(9,21,hx('9c6820 cc9a3c ecc468 fae29c')),(21,26,hx('8a4a34 b87450 e0a47c f8d0ac'))):q=up&(d>lo)&(d<=hi);im[q]=ramp2(np.clip(.5+.2*n1+.15*np.sin(d*1.4),0,.99),p)[q];im[up&(np.abs(d-hi)<.7)]=INK
    im[y0:y0+h,WX:WX+z.shape[1]][z]=a[:,:460-WX][z]
    if hb is not None:put(im,HB[int(hb*24)%24][0],HB[int(hb*24)%24][1]&HKEEP,66,LTOP[110]-T0/2-21+0,.46,90)
    return im
NW=noise(H,460,5,9);HKEEP=~((X[:420,:270]>120)&(Y[:420,:270]>324))
# ------------------------------------------------ a melon on a garden hose
def _yard():
    n=nz(24,3);im=ramp(np.clip(.56+.10*n+.05*nz(1.4,7)-.0006*(Y-200),0,.99),hx('5a2a1a 8a4628 b8683c dc9058 f4bc84 fcdcb0'),.9).astype(np.uint8);r=((Y//58)%2)*38;g=((Y%58)<3)|(((X+r)%76)<3);im[g]=ramp(np.clip(.4+.2*n,0,.99),hx('4a2418 6e3c26 965a3a'),.9)[g];g=((Y%58)==3)|(((X+r)%76)==3);im[g]=(250,206,150)
    q=np.random.default_rng(4)
    for i in range(420):x,y=int(q.uniform(0,W)),int(q.uniform(0,96)*q.uniform(.3,1));a=q.uniform(-.6,.6);L=q.uniform(14,34);cv2.line(im,(x,y),(int(x+L*math.sin(a)),int(y+L)),[(18,74,40),(34,110,54),(70,150,70),(130,196,96)][i%4],3)
    return im
YARD=_yard();HOSE=spline([(-20,470),(60,420),(128,372),(152,300),(150,220),(168,150),(196,118)],24)
def _melon():
    y,x=np.mgrid[-70:70,-92:92].astype(float);d=np.hypot(x/86,y/64);m=d<1;z=np.sqrt(np.clip(1-d**2,0,1));s=np.sin(np.arcsin(np.clip(y/64/np.sqrt(np.clip(1-(x/86)**2,.02,1)),-1,1))*7+.5*np.sin(x/9.)+.3*np.sin(x/4.));b=np.tile(B8,(18,24))[:140,:184];v=np.clip(.18+.62*np.clip(-.50*x/86-.62*y/64+.62*z,0,1)+(.20*(s>.1))+.04*np.sin(x/3.+y),0,.99);p=hx('06200e 0c3818 165424 2c7834 54a048 90c868 ccec9c f8ffd8');a=p[np.clip((v*8+b*.8).astype(int),0,7)].astype(np.uint8);a[((x+34)/13)**2+((y+34)/7)**2<1]=(255,255,240);o=cv2.dilate(np.pad(m,2).astype(np.uint8),np.ones((3,3)))>0;A=np.zeros(o.shape+(3,),np.uint8);A[:]=INK;A[2:-2,2:-2][m]=a[m];return A,o
MEL=_melon()
def melon(t,k,off=0.):
    """k 0 in the air .. 1 on the hose; the jet dies"""
    im=YARD.copy();mx,my=150+off*96,lp(120,262,min(k,1)**2);sq=cl((k-.86)/.14)*(1-off);q=[HOSE.round().astype(np.int32)];cv2.polylines(im,[q[0]+[6,8]],False,(110,52,34),24)
    for w,c in((27,INK),(23,(20,84,110)),(17,(44,136,160)),(9,(96,192,204)),(3,(204,244,240))):
        cv2.polylines(im,q,False,c,w)
    for i in range(0,len(HOSE)-3,5):p,n=HOSE[i],HOSE[min(i+3,len(HOSE)-1)]-HOSE[i];n=n/(np.hypot(*n)+1e-6);o=np.array([-n[1],n[0]])*9;cv2.line(im,tuple(int(z) for z in p-o),tuple(int(z) for z in p+o),(28,104,130),1)
    e=HOSE[-1];cv2.line(im,tuple(int(z) for z in e),(int(e[0]+16),int(e[1]-14)),INK,26);cv2.line(im,tuple(int(z) for z in e),(int(e[0]+15),int(e[1]-13)),(236,178,60),20);cv2.line(im,(int(e[0])-4,int(e[1])-3),(int(e[0]+10),int(e[1]-15)),(255,236,160),5);J=1-.93*sq
    for i in range(int(lp(8,90,J))):
        u=(t*1.7+i*.6180)%1;a=math.sin(i*2.4)*.16;x=e[0]+14+(110*u*J+6*u)*(.8+a);y=e[1]-12-150*u*J+(150*J+70*(1-J))*u*u*(1.1+a*2)
        if 1<x<W-3 and 1<y<H-3:r=2+(i%3==0);cv2.circle(im,(int(x),int(y)),r+1,(24,110,150),-1);cv2.circle(im,(int(x),int(y)),r,(190,240,250),-1)
    sx,sy=mx+10,302+14*sq;z=(((X-sx)/84)**2+((Y-sy)/26)**2<1)&(BB<.45+.4*min(k,1));im[z]=u8(im[z]*.5);put(im,*MEL,mx,my+sq*6,1.,-14-120*off);return im
# ------------------------------------------------ from the front: her right side is on the left of the picture
FW=[]
for a,m in IN['womb']:
    s=.66;h,w=int(H*s),int(W*s);FW.append((cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA),cv2.resize(m.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>140))
def _front():
    im=ramp(np.clip(.20+.12*nz(30,3)+.22*np.exp(-(((X-80)/130)**2+((Y-110)/180)**2)),0,.99),hx('10241e 1a3a30 2a5646 42765e 68987c'),.95).astype(np.uint8)
    for i in range(6):                                          # lower spine, from the front
        y=318-i*58;hw=34-i*1.2;u=(Y-y+24)/40.;b=(np.abs(X-150)<hw-5*np.sin(np.clip(u,0,1)*np.pi))&(u>0)&(u<1);d=(np.abs(X-150)<hw+1)&(Y>y+15)&(Y<y+35);e=((np.abs(X-150)-hw)/26.)**2+((Y-y+2)/7.)**2<1;im[cv2.dilate((b|d|e).astype(np.uint8),np.ones((3,3)))>0]=INK
        for k,p,v in((e,hx('5a3c24 9a7850 cca878 f0dcb0'),.55-.01*(Y-y)),(d,hx('2c6a78 4c9aa4 86c8c8 c4ece4'),.6-.012*np.abs(X-140)),(b,hx('5a3c24 8a6640 bc9464 e2c490 f8e8c0'),.86-.012*np.abs(X-138)-.10*np.abs(u-.5)+.05*nz(2,4))):im[k]=ramp(np.clip(v,0,.99),p,.85)[k]
    return im
FBG=_front();PEL=IN['pel'];_pi=np.zeros((H,W,3),np.uint8);_pm=put(_pi,*PEL,150,398,1.02);FPB=FBG.copy();FPB[_pm]=_pi[_pm];FPF=_pm&(Y>428)
GLV={}
def shr(a,m,s):sz=(int(a.shape[1]*s),int(a.shape[0]*s));return cv2.resize(a,sz,interpolation=cv2.INTER_AREA),cv2.resize(m.astype(np.uint8)*255,sz,interpolation=cv2.INTER_AREA)>120
for k in('soft','open'):
    q=CV('hands')[k];g=q['im'].astype(float)@np.array([.3,.59,.11])/255.;h,w=g.shape;GLV[k]=shr(hx('122a4c 1e4a78 346ea4 5a96c8 8cbce2 c0def4 f4fcff')[np.clip((g*1.12*7+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8).astype(int),0,6)].astype(np.uint8),q['m'],.36)
def front(t,k,flow,br=0,hands=1.,wedge=1.):
    """k 0 on the vein .. 1 moved to her left"""
    im=FPB.copy()
    if wedge>0:
        w=lp(-90,0,wedge);P=np.array([(8+w,452),(118+w,452),(8+w,336)],np.int32);cv2.fillPoly(im,[P+[4,5]],(10,24,20));cv2.fillPoly(im,[P],(190,96,40));cv2.fillPoly(im,[np.array([(8+w,336),(118+w,452),(100+w,452),(8+w,352)],np.int32)],(255,190,110));cv2.polylines(im,[P],True,INK,3);z=_pm&(Y<452)&(X<118+w);im[z]=_pi[z]
    o=ss(k,.35,.9);yv=np.arange(-10,331.,6)
    for s,p,cells in((1,hx('5a0818 981c28 cc3c38 f07860 ffc0a4'),0),(-1,VEIN,1)):
        x=150+s*17+2*np.sin(yv/50.);P=np.stack([x,yv],1);sqz=np.exp(-((yv-220)/95.)**2)*(1-o)*(s<0);hw=np.array(12.5*(1-.72*sqz)*(1+.06*np.sin(t*6-yv/40.)*(s>0)))
        for d,c in((3,INK),(1.6,(190,206,246) if s<0 else (250,190,170)),(0,None)):
            hh=np.interp(Y[:,0],yv,hw)[:,None]+d;cx=np.interp(Y[:,0],yv,x)[:,None];z=(np.abs(X-cx)<hh)&(Y<330);im[z]=ramp(np.clip(.66-.30*(X-cx+6)/14.-.1*np.abs(X-cx)/12,0,.99),p,.85)[z] if c is None else c
        for g in(-1,1):Q=spline([(x[-1],326),(150+s*17+g*20,356),(150+s*17+g*(46 if g==s else 30),398)],12);[cv2.polylines(im,[Q.round().astype(np.int32)],False,c,w_) for w_,c in((20,INK),(17,tuple(int(z) for z in p[-2])),(13,tuple(int(z) for z in p[len(p)//2])))]
        if cells:
            for j in range(34):
                u=(j*.6180+flow*.5)%1;y=326-u*336
                if y<235 and ((j*13)%34)/34>lp(.18,1,o):continue
                hh=float(np.interp(y,yv,hw))
                if y>0 and hh>5:spr(im,RSZ[11 if hh>10 else 9][(j+int(t*5))%10],float(np.interp(y,yv,x))+math.sin(j*3.)*(hh-6),y)
    a,m=FW[br];h,w=m.shape;px,py=150,402;A=cv2.getRotationMatrix2D((w*.575,h*.80),-21*k,1.);A[0,2]+=px-w*.575+20*k;A[1,2]+=py-h*.80+1.5*math.sin(t*2)-24;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,6,0),5,1);im[s]=u8(im[s]*.6);im[mm]=aa[mm];im[FPF]=_pi[FPF]
    if k<.45:
        for y in range(96,320,16):
            for x in(136-9,136+9):cv2.line(im,(x,y),(x,y+8),(206,224,255),2)
    if hands>0:
        yy=(196,286);dx=[np.nonzero(mm[y])[0].min() if mm[y].any() else 70 for y in yy]
        for y,x,g,r in((yy[0],dx[0],'soft',-78),(yy[1],dx[1],'open',-96)):put(im,*GLV[g],lp(-70,x-16,hands),y,1.,r)
    return im
BABY=[q for q in CV('props')['baby']];DRIP=CV('props')['drip']
def syr(im,x,y,p):
    """the big syringe with its word"""
    z=np.zeros((90,230,3),np.uint8);z[:]=(1,2,3);kit.syringe(z,56,44,p);m=(z!=np.array([1,2,3])).any(-1);z=cv2.resize(z,None,fx=1.3,fy=1.5,interpolation=0);m=cv2.resize(m.astype(np.uint8),(z.shape[1],z.shape[0]),interpolation=0)>0;spr(im,(z,m),x,y);txt(im,(int(x)+6,int(y)-1),'TIGHTEN',VT(32),(60,20,24),'mm')
