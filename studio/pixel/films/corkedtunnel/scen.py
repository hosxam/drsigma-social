"""the yellow bathroom: her face in the mirror, the basin, the drain, the gel, the calendar"""
import sys;sys.path.insert(0,'/home/claude/px/vid/corkedtunnel')
from sec import *
import facec
facec.EW=.0186
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
Y,X=Y_,X_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];N2=noise(H,W,5,71);N3=noise(H,W,22,72);N1=noise(H,W,1.3,73)
dc=lambda a:np.clip(a,0,255).astype(np.uint8)
YEL_=hx('8a5410 b47c18 d8a42c f0c448 fadc74 fdeca4 fff8d4')
def _room():
    s=36;u=X/s+.35;w=Y/s;fu,fw=u-np.floor(u),w-np.floor(w);r=np.random.default_rng(3).uniform(-.07,.07,(40,40))[np.floor(w).astype(int)%40,np.floor(u).astype(int)%40]
    v=.66+r+.20*np.exp(-((X-60)**2+(Y-70)**2)/16000)-.00055*(Y-100)-.0005*(X-100);v=np.where((fu<.08)|(fw<.08),v+.12,v);v=np.where((fu>.92)|(fw>.92),v-.14,v);im=rp(v,YEL_);k=(fu<.03)|(fw<.03);im[k]=(150,96,30);g=(np.abs(fu-.28)<.05)&(np.abs(fw-.30)<.10);im[g]=(255,252,226)
    return im
ROOM=_room()
def night(a,k=1.):return dc(a*(1-k)+(a*np.array([.42,.46,.78])+np.array([4,6,26]))*k)
F=pk('face');SCR=pk('scrub');TU=pk('tube');PRG=pk('preg')
# ------------------------------------------------ spots painted in body coordinates (metres)
SPOTS=[(.0405,.7235,4.6,0),(.0290,.7120,3.4,0),(.0480,.7365,3.0,1),(-.0560,.7260,4.4,0),(-.0450,.7120,3.2,1),(-.0510,.7400,3.0,0),(-.0130,.6720,4.2,0),(.0080,.6690,3.0,1),(-.0290,.6800,3.0,0),(-.0230,.8060,4.0,0),(.0040,.8130,3.0,1),(.0270,.8040,3.4,0),(-.0075,.7290,1.5,2),(-.0040,.7345,1.3,2),(.0010,.7260,1.3,2),(.0190,.7220,1.3,2)]
RP=hx('8c1822 b42a30 d84844 ee7060 f8a088 ffd2bc')
def spots(im,f,amt,only=None,grow=None):
    P=f['P'];fc=f['face'];x,y=P[...,0],P[...,1];h,w=fc.shape;tl=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    for i,(a,b,r,kd) in enumerate(SPOTS):
        k=amt if grow is None or i!=grow[0] else grow[1];k=cl(k*1.0 if only is None or i in only else 0)
        if k<=.03:continue
        R=r/1000*(.45+.55*k);u,v=(x-a)/R,(y-b)/R;d=np.hypot(u,v);bx=fc&(d<2.1)
        if not bx.any():continue
        if kd==2:z=bx&(d<1);im[z]=(70,38,34);continue
        hal=bx&(tl<(1.75-d)*.95*k)&(d>=1) if kd==0 else bx&(tl<(1.4-d)*.8*k)&(d>=1);im[hal]=dc(im[hal]*.52+np.array([224,62,58])*.48)
        z=bx&(d<1);q=rp(np.clip(.60+.20*(v*.7-u*.6)-.10*d*d,0,.99),RP if kd==0 else hx('b0603c d48c60 ecb48c f8d4b4 fff0dc'));im[z]=q[z];z=bx&(np.hypot(u+.30,v-.34)<(.22 if h>400 and R*h<8 else .15));im[z]=(255,216,198);z=bx&(d>.96)&(d<1.08)&(v<-.1)&(tl<.6);im[z]=(158,46,44) if kd==0 else (170,104,70)
    return im
_fc={}
def face(n,o=1.,worry=.4,gaze=(0,0),smile=0.,amt=1.,flush=0.,grow=None,only=None):
    key=(n,round(o,1),round(worry,1),gaze,round(smile,1),round(amt,2),round(flush,1),grow and (grow[0],round(grow[1],2)),only)
    if key not in _fc:
        if len(_fc)>40:_fc.clear()
        f=F[n];a=facec.paint(f['im'],f['P'],f['face'],o=o,worry=worry,gaze=gaze,smile=smile,flush=flush);_fc[key]=spots(a,f,amt,only,grow)
    return _fc[key]
def blink(t,per=2.7,ph=.4):return .05 if ((t+ph)%per)<.12 else 1.
# foam lives on the face too
def _foam(f):
    P=f['P'];x,y=P[...,0],P[...,1];h,w=f['face'].shape;n=noise(h,w,7,31);a,_,g=cells(h,w,6,6,hx('b4cbee cfe0f8 e4f0fe f4faff ffffff ffffff'),(186,206,238),41,jit=.49,lw=.6,tone=.10*noise(h,w,6,44)-.05);_q=np.random.default_rng(6)
    for i in range(260):foamb(a,_q.uniform(0,w),_q.uniform(0,h),_q.uniform(2.5,6.5));a[(g>2.2)&(noise(h,w,.8,5)>1.3)]=(255,255,255)
    q=1.15-np.hypot((x+.006)/.062,(y-.742)/.086)**4+.16*n
    for s in(-.0425,.0305):q-=1.6*np.exp(-(((x-s)/.021)**2+((y-.768)/.015)**2)**2)
    q-=1.5*np.exp(-(((x+.0075)/.026)**2+((y-.699)/.009)**2)**2);q[~f['face']]=-1;return a,q
FM={n:_foam(F[n]) for n in('front','down')}
def foamface(im,n,front,k=1.):
    """foam where the water has not been yet; front = canvas row the water has reached"""
    a,q=FM[n];z=(q>.62-.50*k)&(Y>front+9*np.sin(X/9.)+5*np.sin(X/4.));e=cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0;s=np.roll(z,(3,2),(0,1))&~z&F[n]['face'];im[s]=dc(im[s]*.7);im[e&~z&F[n]['face']]=(120,146,200);im[z]=a[z];return im
def drop(im,x,y,r,vx=0,vy=1):
    x,y=int(x),int(y);n=math.hypot(vx,vy)+1e-6;e=(int(x-vx/n*r*1.8),int(y-vy/n*r*1.8));cv2.line(im,(x,y),e,(24,70,140),int(r+2));cv2.circle(im,(x,y),int(r+1),(24,70,140),-1);cv2.line(im,(x,y),e,(126,204,248),max(1,int(r)));cv2.circle(im,(x,y),int(r),(150,220,252),-1);cv2.circle(im,(x-1,y-1),max(1,int(r*.4)),(255,255,255),-1)
_d=np.random.default_rng(14);DR_=[(_d.uniform(-1,1),_d.uniform(-1.2,.1),_d.uniform(1.5,4.5),_d.uniform(0,.22),_d.uniform(.7,1.3)) for i in range(54)]
def splash(im,q,cx=128,cy=190):
    for a,b,r,d,s in DR_:
        u=q-d
        if 0<u<.75:vx,vy=a*270*s,(b*250-60)*s;x=cx+a*40+vx*u;y=cy+b*50+vy*u+620*u*u;drop(im,x,y,r*(1-.35*u),vx,vy+1240*u) if -10<x<W+10 and -10<y<H+10 else 0
def sheet_(im,front,t,th=54):
    """a sheet of water sliding down the face"""
    d=Y-front-10*np.sin(X/13.+t*7)-5*np.sin(X/5.);z=(d<8)&(d>-th)&(np.abs(X-128)<96-10*np.sin(Y/9.))&(TL<.35+.65*np.clip((d+th)/th,0,1));v=.45+.3*np.sin(X/5.+np.sin(Y/9.-t*20))+.2*np.clip(d/10,-1,1);w=rp(np.clip(v,0,.99),hx('3a86d0 6cb6ec a4dafa dcf4ff ffffff'));im[z]=dc(im[z]*.30+w[z]*.70)
def mirror(t,n='front',nk=0.,bg=None,**k):
    im=(ROOM if bg is None else bg).copy();a=face(n,**k);m=F[n]['m'];s=np.roll(m,(6,9),(0,1))&~m;im[s]=dc(im[s]*.72);a=night(a,nk) if nk else a;im[m]=a[m];return im
def glare(im):
    k=((X*.8+Y)%520>30)&((X*.8+Y)%520<44)&(TL<.35);im[k]=dc(im[k]*.8+52);return im
def tally(v,q,x=14,y=26):
    """drawn with a wet finger on the glass; q 0..5"""
    w,h=88,54;z=v[y:y+h,x:x+w];b=BM[y:y+h,x:x+w];z[:]=np.where((b<.72)[...,None],dc(z*.35+np.array([196,214,236])*.62),dc(z*.6+80));cv2.rectangle(v,(x-1,y-1),(x+w,y+h),INK,1)
    for i in range(5):
        k=cl(q-i)
        if k<=0:continue
        p,e=((x+14+i*16,y+9),(x+12+i*16,y+45)) if i<4 else ((x+4,y+42),(x+76,y+12));e=(int(lp(p[0],e[0],k)),int(lp(p[1],e[1],k)))
        for a,c in((8,(26,40,84)),(5,(206,44,62)),(1,(255,190,180))):cv2.line(v,p,e,c,a)
def ringm(v,x,y,r,c=(255,255,255)):
    cv2.circle(v,(int(x),int(y)),int(r),INK,4);cv2.circle(v,(int(x),int(y)),int(r),c,2)
def px(n,a,b):
    """canvas pixel of a face point"""
    P=F[n]['P'];d=np.where(F[n]['face'],np.hypot(P[...,0]-a,P[...,1]-b),9);j,i=np.unravel_index(np.argmin(d),d.shape);return i,j
# ------------------------------------------------ basin with hands
def _sink():
    im=ROOM.copy();TQ=hx('0c4a5c 16708a 2a9ab0 5cc2cc 9ae2e2 d4f6f2 ffffff')
    e=((X-150)/152)**2+((Y-424)/70)**2;k=e<1.14;im[k]=(20,30,60);k=e<1.09;im[k]=rp(.86-.0012*X+.05*N3,TQ)[k];k=e<.84;im[k]=rp(.18+.50*((Y-370)/100)+.05*N2,TQ)[k]
    k=Y>492;im[k]=rp(.75-.004*(Y-492)+.05*N3,TQ)[k]
    au=hx('4a2606 8a5210 c88a1c f0bc3c ffe07c fff8cc');d,_=polyd(X,Y,bez([(240,-10),(240,70)],4).tolist()+bez([(240,70),(238,100),(204,98)],8).tolist()+bez([(204,98),(152,96),(150,126)],8).tolist());im[d<15.5]=INK;k=d<13;im[k]=rp(np.clip(.5+.42*np.cos(d/13*2.4+.7)+.10*np.sin((X+Y)/8),0,.99),au)[k];k=(np.abs(Y-128)<6)&(np.abs(X-150)<17);im[k]=INK;k=(np.abs(Y-128)<4)&(np.abs(X-150)<15);im[k]=(214,156,44);return im
SINK=_sink();HL,HLm=HA[:,::-1].copy(),HMk[:,::-1].copy()
def hput(im,a,m,x,y,sc,rot):
    A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=x-150;A[1,2]+=y-150;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,7,0),4,1)&~mm;im[s]=dc(im[s]*.62);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[mm]=aa[mm]
def water(im,t,y0,y1,w=10,al=.75):
    k=(Y>y0)&(Y<y1)&(np.abs(X-150-1.2*np.sin(Y/9-t*16))<w);v=.52+.30*np.sin((X-150)/2.6+np.sin(Y/14-t*20)*1.3)+.12*np.sin(Y/5-t*34);b=rp(np.clip(v,0,.99),hx('3c90cc 6cb8e8 a4dcfa dcf6ff ffffff'));im[k]=dc(im[k]*(1-al)+b[k]*al)
def hands_(t,foam=1.,sp=6.):
    im=SINK.copy();water(im,t,132,250);w=math.sin(t*sp)*8;w2=math.cos(t*sp)*3;hput(im,HL,HLm,82-w,330+w2,.92,-6);water(im,t,132,246,8);hput(im,HA,HMk,206+w,294-w2,.92,4);r=np.random.default_rng(9)
    for i in range(54):
        x=152+r.normal(0,42)+w*.6*(1 if i%2 else -1);y=276+r.normal(0,22);rad=r.uniform(3,8)*foam
        if rad>2:foamb(im,x,y,rad)
    for i in range(12):
        q=(t*1.1+i*.137)%1;x=118+(i*31)%74;y=lp(284,430,q**1.4);drop(im,lp(x,150,cl((q-.55)/.45)),y,2)
    return im
# ------------------------------------------------ looking straight down into the basin
_R=np.hypot((X-150),(Y-250)*1.0);_A=np.arctan2(Y-250,X-150)
def drain(t,k):
    """k 0..1: foam and the wiped-off oil spiral in and vanish"""
    TQ=hx('0c4a5c 16708a 2a9ab0 5cc2cc 9ae2e2 d4f6f2 ffffff');v=.60-.32*np.exp(-(_R/70.)**2)+.10*np.sin(_A*3+np.log(_R+8)*7-t*9)*(_R<175)+.05*N3+.12*(-(X-150)-(Y-250))/300+.16*((_R>150)&(_R<158));im=rp(np.clip(v,0,.99),TQ)
    s=np.sin(_A*4+np.log(_R+8)*9-t*12)*.6+.4*np.sin(_A*7+np.log(_R+8)*5-t*8);z=(_R<150)&(s>.80);im[z]=(226,250,255)
    z=_R<34;im[z]=INK;z=_R<31;im[z]=rp(np.clip(.7-.012*((X-150)+(Y-250))+.0*X,0,.99),hx('4a2606 8a5210 c88a1c f0bc3c ffe07c fff8cc'))[z];z=_R<24;im[z]=(14,8,24)
    for a in range(0,180,45):
        c,q=math.cos(math.radians(a)),math.sin(math.radians(a));cv2.line(im,(int(150+c*25),int(250+q*25)),(int(150-c*25),int(250-q*25)),(200,142,40),3)
    r=np.random.default_rng(21);L=[]
    for i in range(96):
        a0,r0,ra,o=r.uniform(0,6.28),r.uniform(50,190),r.uniform(3,10),r.uniform(0,.35);q=cl((k*1.35-o)/1.0);R=r0*(1-q)**1.1+4;a=a0+5.5*q*q+1.2*t+(1-R/200)*2.2
        if q<.97:L.append((R,150+R*math.cos(a),250+R*math.sin(a),ra*(.35+.65*(1-q)),i))
    for R,x,y,ra,i in sorted(L,reverse=True):
        if i%4==0:ball(im,x,y,max(2.5,ra*.7),PO,(90,46,8))
        else:foamb(im,x,y,max(2.,ra))
    return im
# ------------------------------------------------ scrubbing hard
def scrub(t,q):
    f=(t*5.2)%2;i=1 if f<1 else 2;s=SCR[i];im=ROOM.copy();dx=0;m=s['m'];sh=np.roll(m,(6,9),(0,1))&~m;im[sh]=dc(im[sh]*.72);a=s['im'].copy();cx=(144,447-300,743-600)[i]
    nm=np.array(s['names']+['']);fk=nm[s['p']]=='fskin';fk&=m
    for sx in(-1,1):
        d=np.hypot((X-cx-sx*27)/20.,(Y-292)/24.);z=fk&(TL<(1.25-d)*q);a[z]=dc(a[z]*.55+np.array([232,40,48])*.47)
    for x,y,r in((cx-12,206,4),(cx+16,212,3),(cx+4,322,4),(cx-30,276,4),(cx+29,272,4),(cx-20,312,3),(cx+22,306,3)):
        d=np.hypot(X-x,Y-y);z=fk&(d<r+2.5)&(TL<.6);a[z]=dc(a[z]*.6+np.array([214,50,52])*.4);z=fk&(d<r);a[z]=(206,50,52);z=fk&(np.hypot(X-x+1,Y-y+1)<1.2);a[z]=(255,206,190)
    im[m]=a[m];r=np.random.default_rng(4)
    for j in range(38):
        sx=-1 if j%2 else 1;x=cx+sx*(46+r.normal(0,13))+3*math.sin(t*30+j);y=296+r.normal(0,26);foamb(im,x,y,r.uniform(2.5,7))
    for j in range(14):
        u=(t*2.3+j*.31)%1;sx=-1 if j%2 else 1;foamb(im,cx+sx*(50+95*u),290-60*u+130*u*u+(j*13)%30,4*(1-u*.5))
    return im
# ------------------------------------------------ gel, calendar, sign
def stick(im,d,x,y,sc=1.,rot=0.,al=None):
    a,m=d['im'],d['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,s,flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;q=np.roll(mm,(6,5),(0,1))&~mm;im[q]=dc(im[q]*.55);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=INK;im[mm]=aa[mm]
def gelblob(im,x,y,r):
    """a thin smear of clear gel"""
    if r<2:return
    h,w=im.shape[:2];yy_,xx_=np.mgrid[0:h,0:w];u=(xx_-x)*.94+(yy_-y)*.34;w_=-(xx_-x)*.34+(yy_-y)*.94;d=(u/(r*2.1))**2+((w_+1.6*np.sin(u/4.))/(r*1.05))**2;z=(d<1)&(np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<.80);im[z]=dc(im[z]*.35+np.array([236,240,255])*.66);z=(d<.75)&(np.abs(w_+r*.42+1.6*np.sin(u/4.))<1.1);im[z]=(255,255,255);z=(d>=.86)&(d<1.1)&(w_>0);im[z]=dc(im[z]*.72)
def moon(im):
    x0,y0,x1,y1=226,30,296,132;im[y0-5:y1+6,x0-5:x1+6]=INK;im[y0-3:y1+4,x0-3:x1+4]=(120,110,170);q=im[y0:y1,x0:x1];q[:]=rp(.35+.3*(np.mgrid[0:y1-y0,0:x1-x0][0]/100.),hx('060a24 0c1440 16225e 24367e'));cv2.circle(q,(26,34),15,(255,244,200),-1);cv2.circle(q,(33,29),13,(14,22,68),-1)
    for a,b in((52,18),(60,62),(14,78),(44,86),(8,12)):q[b,a]=(255,255,230)
    im[y0:y1,x0+33:x0+36]=(120,110,170)
def calendar(v,t,wk,x=19,y=286,al=1.):
    """twelve weeks; the current one lit"""
    w,h=232,142;y=int(lp(VH+10,y,al))
    if y>=VH-4:return
    y2=min(VH,y+h);v[min(VH,y+4):min(VH,y2+4),x+4:x+w+4]=(8,6,18);v[y-2:y2,x-2:x+w+2]=INK;v[y:y2,x:x+w]=CREAM[y:y2,x:x+w];v[y:min(VH,y+26),x:x+w]=(196,52,72)
    if al<.98:return
    txt(v,(x+w//2,y+13),'12 WEEKS',VT(32),(255,244,226),'mm')
    for i in range(12):
        a,b=x+7+(i%6)*37,y+33+(i//6)*53;on=i<wk;cur=int(wk)==i+1 or (wk>=12 and i==11);hot=i>=5
        c=((250,206,84) if not hot else (96,206,160)) if on else (222,214,196);v[b-1:b+48,a-1:a+34]=INK if on else (170,160,150);v[b:b+47,a:a+33]=c
        if on:v[b:b+3,a:a+33]=tuple(min(255,q+40) for q in c)
        txt(v,(a+17,b+24),str(i+1),VT(32),(24,18,34) if on else (150,140,136),'mm')
        if cur and wk<12:cv2.rectangle(v,(a-3,b-3),(a+35,b+49),(224,40,60),2)
def ban(v,cx,cy,r,q):
    if q<=0:return
    k=cl(q/.14)
    for w,c in((13,INK),(9,(222,36,52)),(2,(255,130,130))):
        cv2.ellipse(v,(cx,cy),(r,r),-90,0,360*k,c,w)
    if q>.10:
        z=cl((q-.10)/.12);p=(int(cx-r*.7),int(cy-r*.7));e=(int(lp(p[0],cx+r*.7,z)),int(lp(p[1],cy+r*.7,z)))
        for w,c in((13,INK),(9,(222,36,52)),(2,(255,130,130))):cv2.line(v,p,e,c,w)
def _pbg():
    v=.44+.10*N3+.05*N2+.25*np.exp(-((X-95)**2+(Y-180)**2)/22000);return rp(np.clip(v,0,.99),hx('241250 3a1e72 563296 7850b8 a07ed6 c8aeee'),.9)
PBG=_pbg()
def preg(t,q,q2):
    """her disc, then the calendar with a heart (planning); the crossed tube in front"""
    im=PBG.copy()
    for i in range(16):r=(i*53)%300;ball(im,r,(i*97-t*14)%560-20,3+i%3,PV)
    cx,cy,R=104,150,88;k=ss(q,0,.18);cv2.circle(im,(cx+5,cy+6),int(R*k+4),(16,8,40),-1);cv2.circle(im,(cx,cy),int(R*k+4),INK,-1);d=np.hypot(X-cx,Y-cy)<R*k;c=rp(np.clip(.75-.0016*(X-40+Y-60)+.05*N2,0,.99),hx('d89a3c f0bc58 fad888 fff0c4 fffae6'));im[d]=c[d]
    p=PRG;h,w=p['m'].shape;s=.72;A=np.float32([[s,0,cx-6-s*w/2],[0,s,cy+22-s*h/2]]);a=cv2.warpAffine(p['im'],A,(W,H),flags=0);m=(cv2.warpAffine(p['m'].astype(np.uint8),A,(W,H),flags=0)>0)&d;im[m]=a[m]
    if q2>0:
        z=ss(q2,0,.16);x0,y0=40,int(lp(530,258,z));cv2.rectangle(im,(x0+4,y0+5),(x0+106,y0+105),(16,8,40),-1);cv2.rectangle(im,(x0-2,y0-2),(x0+102,y0+102),INK,-1);cv2.rectangle(im,(x0,y0),(x0+100,y0+100),(246,241,226),-1);cv2.rectangle(im,(x0,y0),(x0+100,y0+20),(196,52,72),-1)
        for i in range(20):a,b=x0+9+(i%5)*18,y0+28+(i//5)*18;cv2.rectangle(im,(a,b),(a+12,b+12),(216,208,190),-1)
        hx_,hy_=x0+51,y0+58+int(2*math.sin(t*7));z=((X-hx_)/26.)**2;v=(hy_-Y)/24.;u=(X-hx_)/26.;k=(u*u+v*v-.55)**3-1.9*u*u*v**3<0;e=cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0;im[e]=INK;im[k]=(226,58,84);k2=k&(np.hypot(u+.42,v-.42)<.16);im[k2]=(255,196,200)
    return im
if __name__=='__main__':
    import time;t0=time.time();o=[]
    def add(im):global t0;print(len(o),round((time.time()-t0)*1000));o.append(im[:520]);t0=time.time()
    a=mirror(0);foamface(a,'front',0);add(a)
    a=mirror(.3);foamface(a,'front',210);sheet_(a,210,.3);splash(a,.25);add(a)
    a=mirror(2);v=a.copy();tally(v,4.6);add(v);add(hands_(1.));add(drain(1.,.3));add(scrub(1.05,1.));add(scrub(1.25,1.))
    a=mirror(1,smile=.8,worry=0.,amt=.2,nk=1.,bg=night(ROOM));moon(a);stick(a,TU['gel'],210,250,.8,-20);v=a[:480,:270].copy();calendar(v,1,7);add(np.pad(v,((0,40),(0,30),(0,0))));a=preg(1,1,1);stick(a,TU['ret'],212,260,.95,8);add(a);ban(o[-1],212,250,74,1)
    c=face('cheek',amt=1.);b=ROOM.copy();m=F['cheek']['m'];b[m]=c[m];add(b)
    cv2.imwrite('/home/claude/px/vid/corkedtunnel/t/scen.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)],0)[...,::-1])
