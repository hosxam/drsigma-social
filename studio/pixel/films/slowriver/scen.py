"""places: river window, clear cup, river-map of the body, the inside of a ureter, blood vessel, gauges"""
import sys;sys.path[:0]=['/home/claude/px/vid/slowriver','/home/claude/px']
from kit import *
import kit
from common import arr,tick,ring
from facepe import paint
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/slowriver/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
HR,OG,PR,FIG,HOS,WO,KC=ld('her'),ld('org'),ld('props'),ld('fig'),ld('hosp'),ld('womb'),ld('kcut')
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8);INK=(16,14,30)
AMB=hx('6a3606 a45c0a d48a16 f0b432 fcd45e ffec98 fff8d0');GP=hx('02201c 0a5444 129072 3fd09a b4fcd2 f4fff4');MINTB=hx('0a3a5a 1c78a8 58c4e8 c0f2ff ffffff')
GO=(255,196,84);HOT=(255,92,84);GRNN=(64,214,160);SKB=(90,190,240)
def shd(im,k,s=.5):im[k]=u8(im[k]*s)
def oval(im,x,y,a,b,s=.5,d=.75):shd(im,(((X-x)/a)**2+((Y-y)/b)**2<1)&(BB<d),s)
def ball(im,x,y,r,p,l=INK):
    if -r<x<W+r and -r<y<H+r:kit._b(im,int(round(x)),int(round(y)),r,p,l)
def halo(im,x,y,r,col,k):
    d=np.hypot(X-x,Y-y)/r;q=(d<1)&(BB<k*(1-d**1.4));im[q]=u8(im[q]*.45+np.array(col)*.6)
# ------------------------------------------------ germs: green rods
def _rod(L,a):
    n=int(L*2+9);yy,xx=np.mgrid[0:n,0:n]-n//2;ca,sa=math.cos(a),math.sin(a);u=xx*ca+yy*sa;v=-xx*sa+yy*ca;r=L*.30;d=np.hypot(np.maximum(np.abs(u)-L*.62,0),v);m=d<r;o=d<r+1.3
    ny,nx=v/r,np.sign(u)*np.maximum(np.abs(u)-L*.62,0)/r;Nx,Ny=nx*ca-ny*sa,nx*sa+ny*ca;nzz=np.sqrt(np.clip(1-Nx**2-Ny**2,0,1));l=np.clip(-.5*Nx-.62*Ny+.6*nzz,0,1);im=np.zeros((n,n,3),np.uint8);bb=np.tile(B8,(n//8+1,n//8+1))[:n,:n];im[m]=GP[np.clip((l*.98*5.6+bb*.7).astype(int),0,5)][m];im[o&~m]=(2,20,22)
    k=m&(np.abs(u)<.8)&(L>8);im[k]=u8(im[k]*.62);return im,o
RODS={L:[_rod(L,i*math.pi/16) for i in range(16)] for L in(3.4,5,7,10,14)}
def blit(im,a,m,x,y,al=1.):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    k=m[ya-y0:yb-y0,xa-x0:xb-x0]
    if al<1:k=k&(BB[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    im[ya:yb,xa:xb][k]=a[ya-y0:yb-y0,xa-x0:xb-x0][k]
def germ(im,x,y,a,t,L=10,al=1.,tail=True):
    if tail and L>=10 and al>.6:
        ca,sa=math.cos(a),math.sin(a)
        for j in(-1,1):
            p=[np.array([(x-ca*(L*.85+k*2.6)-sa*(2.4*math.sin(k*1.1-t*15+j*2)+j*2),y-sa*(L*.85+k*2.6)+ca*(2.4*math.sin(k*1.1-t*15+j*2)+j*2)) for k in range(6)]).round().astype(np.int32)];cv2.polylines(im,p,False,(10,70,58),1)
    q=RODS[L][int(round((a%math.pi)/math.pi*16))%16];blit(im,q[0],q[1],x,y,al)
# ------------------------------------------------ window on a slow golden river
def _palm(im,x,y,h,s,c):
    p=bez([(x,y),(x+s*4,y-h*.5),(x+s*10,y-h)],16).round().astype(np.int32);cv2.polylines(im,[p],False,c,max(2,int(h/26)));tx,ty=p[-1]
    for a in np.linspace(-2.95,-.2,9):
        L=h*.42;q=np.array([(tx+math.cos(a)*L*u,ty+math.sin(a)*L*u*.75+L*.62*u*u) for u in np.linspace(0,1,9)]).round().astype(np.int32);cv2.polylines(im,[q],False,c,2)
        for k in range(2,9):cv2.line(im,tuple(int(z) for z in q[k]),(int(q[k][0]),int(q[k][1]+4+(8-k)*.5)),c,1)
HZ=196
def _river():
    n=nz(18,3,3.2);v=.10+.88*(Y/HZ)**1.25+.05*n;im=ramp(np.clip(v,0,.99),hx('5a90b0 86b0b8 b4c8b0 e0d8a4 f8dc90 ffd078 ffbc6a ffa860'),.95).astype(np.uint8);d=np.hypot(X-246,Y-132);im[d<21]=(255,250,214);k=(d>=21)&(d<62)&(BB<.75*(1-(d-21)/41));im[k]=u8(im[k]*.5+np.array([255,238,170])*.52)
    y1=HZ-16+7*np.sin(X/37+1)+3*np.sin(X/13);k=(Y>y1)&(Y<HZ+3);im[k]=ramp(np.clip(.6-.02*(Y-y1)+.08*n,0,.99),hx('8a5a50 b47a5c d89a6a f0bc80'),.9)[k]
    for x,y,h,s in((22,HZ,66,1),(44,HZ+1,48,-1),(8,HZ+2,52,-1),(283,HZ,74,-1),(268,HZ,46,1),(118,HZ,30,1)):_palm(im,x,y,h,s,(54,72,58) if h>40 else (120,110,78))
    k=Y>=HZ;q=(Y-HZ)/130;v=.92-.62*np.clip(q,0,1)+.05*nz(3,9,7)+.26*np.exp(-((X-246+6*np.sin(Y/7))/(10+np.clip(q,0,9)*26))**2);im[k]=ramp(np.clip(v,0,.99),hx('0c3a48 145464 207080 3c8c90 6caa98 a8c49a e4d494 ffe8a8'),.95)[k]
    return im
RIV=_river();SILL=338
def _frame(im):
    for x0,x1 in((0,9),(146,153),(291,300)):
        for x in range(x0,x1):im[:,x]=np.array([(226,240,232),(250,254,248),(214,232,226),(180,206,202),(134,166,168)][min(4,int((x-x0)/(x1-x0)*5))])
        if x0:im[:,x0-1]=INK
        if x1<W:im[:,x1]=INK
    im[78:84]=(236,246,240);im[84]=INK;im[77]=INK;im[82:84]=(160,190,190)
    y=SILL;k=Y>=y;v=.62-.0022*(Y-y)+.05*nz(3,5,6)+.10*(np.sin(Y*.55+np.sin(X/31)*2)>.8);im[k]=ramp(np.clip(v,0,.99),hx('0e2e38 18485 22606a 3a8084 62a09a 94c0b0 c8e0cc'.replace('18485','184850')),.9)[k];im[y:y+3]=(236,248,236);im[y-1]=INK;return im
WIN=_frame(RIV.copy());_rn=nz(2.2,21,8)
_wk=(Y>HZ+2)&(Y<SILL-1)&~((X<10)|(X>290)|((X>144)&(X<155)))
def window(t,plain=False):
    im=(RIV if plain else WIN).copy();k=(np.sin(Y*.62+1.6*np.sin(X/21+t*.8)+_rn*2-t*1.1)>.86)&((_wk) if not plain else (Y>HZ+2));im[k]=u8(im[k]*.7+np.array([255,240,190])*.34);return im
def blurbg(t):
    im=window(t);s=cv2.resize(cv2.resize(im,(50,87),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_NEAREST);return u8(s*.96)
WBL=blurbg(0)
# ------------------------------------------------ the clear cup
def cup(im,cx,yb,hb,ht,h,lit,t,rods,over=None,level=.66,spd=1.,L=7,lid=False,seed=5,fade=1.):
    yt=yb-h;q=(Y-yt)/h;hw=ht+(hb-ht)*np.clip(q,0,1);u=(X-cx)/hw;ry=ht*.20;cap=yb+hb*.20*np.sqrt(np.clip(1-u*u,0,1));top=yt-ry*np.sqrt(np.clip(1-u*u,0,1));m=(np.abs(u)<1)&(Y>top)&(Y<cap);ys=yb-h*level;sf=((X-cx)/(ht+(hb-ht)*(1-level)))**2+((Y-ys)/(ry*.9))**2;hwl=hb+(ht-hb)*level
    o=(np.abs(X-cx)<hw+1.6)&(Y>top-1.6)&(Y<cap+1.6)&(np.abs(u)<1+1.6/hw);im[o&~m]=(16,30,48);g=m&(Y<ys);im[g]=u8(im[g]*.74+np.array([190,226,226])*.24)
    li=m&((Y>ys)|(sf<1));v=.34+.30*np.sqrt(np.clip(1-u*u,0,1))-.14*u+.05*np.sin(Y/9+2*np.sin(X/13+t))+lit*(.16+.14*np.exp(-(u/.8)**2));P=AMB[np.clip((np.clip(v,0,.99)*7+(BB-.5)*.8).astype(int),0,6)];im[li]=P[li];s=(sf<1)&m;im[s]=AMB[5 if lit>.5 else 4];k=(np.abs(sf-1)<.10)&m;im[k]=(255,250,214)
    if rods:
        r=np.random.default_rng(seed)
        for i in range(rods):
            ph=r.uniform(0,6.28);a0,b0=r.uniform(-.72,.72),r.uniform(.12,.90);x=cx+hwl*.9*(a0+.10*math.sin(t*.9*spd+ph));y=ys+5+(yb-ys-6)*b0+4*math.sin(t*1.1*spd+ph*2);germ(im,x,y,ph+.7*math.sin(t*.8+ph),t+i,L,min(lit,fade))
    k=m&(np.abs(u+.72)<.07)&(Y>yt+6)&(Y<yb-4);im[k]=u8(im[k]*.4+np.array([255,255,250])*.62);k=m&(np.abs(u-.80)<.045)&(Y>yt+12)&(Y<yb-12);im[k]=u8(im[k]*.55+np.array([255,255,250])*.42)
    e=((X-cx)/ht)**2+((Y-yt)/ry)**2;k=(np.abs(e-1)<.16);im[k]=(236,250,250);k=(np.abs(e-1.22)<.07);im[k]=(16,30,48)
    for i in range(3):yy=int(yb-h*(.18+.16*i));x0=int(cx+hb*.30);im[yy:yy+1,x0:x0+int(hb*.36)]=(250,250,236)
def lab_cup(im,cx,yb,s,lit,t,rods,**k):cup(im,cx,yb,31*s,37*s,94*s,lit,t,rods,**k)
# ------------------------------------------------ her
def _face(d,**k):
    a=paint(d['im'],d['P'],d['face'],k.get('o',.86),k.get('w',0),k.get('g',(0,0)),1,0,k.get('s',.8),0,k.get('f',.16));e=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;a=a.astype(float);bl=d['m']&~d['face']&(a[...,2]>a[...,0]+18);l=a.max(-1);wh=d['m']&~d['face']&(d['P'][...,1]<.583)&(l>200)&(a[...,2]>=a[...,0]-4);bl=bl|wh;z=np.clip((l-150)/105,0,1)*bl;a=a*(1-.62*z[...,None])+np.array([64,108,206])*.62*z[...,None];a=u8(a);a[e&~d['m']]=INK;return a,e
FC={(n,i):_face(HR[n],**kw) for n in('bust','near') for i,kw in enumerate((dict(),dict(o=.06),dict(g=(.28,-.30)),dict(o=.9,w=.2,s=.75),dict(o=.72,w=1.,s=0,f=.95)))}
HD=HR['hand'];_he=cv2.dilate(HD['m'].astype(np.uint8),np.ones((3,3)))>0
def herwin(t,lit,rods,look=0,fade=1.):
    im=window(t);dy=int(round(1.2*math.sin(t*1.9)));i=1 if (t%3.1)>2.98 else look;a,m=FC['bust',i];q=np.zeros((H,W),bool)
    rl=lambda z:np.roll(z,dy+1,0);k=rl(m);k[:3]=False;im[k]=rl(a)[k];dh=int(round(1.4*math.sin(t*1.9-.5)));rh=lambda z:np.roll(z,dh,0);cx,yb=HD['pix'][0];k=rh(_he);im[k]=INK;k=rh(HD['m']);im[k]=rh(HD['im'])[k]
    if lit>0:halo(im,cx,yb-46+dh,74,(255,226,120),.55*lit)
    cup(im,cx,yb+dh-3,31,37,94,lit,t,rods,fade=fade);k=rh(HD['front']&HD['m'])&(X>cx+20);im[k]=rh(HD['im'])[k];return im
def nearface(t,look=0,y=0):
    im=WBL.copy();dy=int(round(1.2*math.sin(t*1.9)))+y;i=1 if (t%2.7)>2.58 else look;a,m=FC['near',i];put(im,a,m,150,262+dy);return im
# ------------------------------------------------ river map of the body
def _map(w,h,s,seed=4):
    n=noise(h,w,34*s,seed)+.35*noise(h,w,15*s,seed+1);bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];yy,xx=np.mgrid[0:h,0:w];v=.26+.10*n+.22*np.exp(-(((xx-w*.4)/(w*.5))**2+((yy-h*.35)/(h*.4))**2));P=hx('041a1e 06262a 0a3436 104444 185652 226a60');im=P[np.clip((np.clip(v,0,.99)*6+(bb-.5)*.95).astype(int),0,5)].astype(np.uint8)
    f=n*3.2;gy,gx=np.gradient(f);d=np.abs(f-np.round(f))/(np.hypot(gx,gy)+1e-4);k=(d<.75);im[k]=u8(im[k]*.6+np.array([60,140,122])*.42);k=(d<.8)&(np.round(f)%4==0);im[k]=u8(im[k]*.5+np.array([110,190,150])*.45);return im
MAP=_map(W,H,1.);MAPB=_map(600,1040,2.)
def _ter(bg,t):q=t['m'];bg=bg.copy();bg[q]=u8(bg[q]*.30+t['im'][q]*.62);return bg
MAP1=_ter(MAP,OG['ter']);MAPB1=_ter(MAPB,OG['terB'])
SEQ=OG['rel']+OG['gro'][1:]
def body(t,i,flow,gh=0.,warm=0.,big=False,gmask='LR',beads=0.,al=1.):
    """i index of the state, flow phase (px), gh how far up the germs are"""
    s=2 if big else 1;o=(OG['big'] if i==0 else OG['bigR']) if big else SEQ[i];im=(MAPB1 if big else MAP1).copy();im[o['m']]=o['im'][o['m']]
    if warm>0:
        bb=np.tile(BB,(2,2))[:im.shape[0],:im.shape[1]];k=o['kd']&(bb<.75*warm);im[k]=u8(im[k]*.55+np.array([255,96,40])*.55)
    for side in 'LR':
        U=o['u'+side];n=len(U);p=U[:,:2];S=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
        # the stream inside: gold line with bright pulses
        for j in range(4,n-1):
            if U[j,3]<.5 or U[j+1,3]<.5:continue
            w=max(1,int(U[j,2]*1.0));u=(S[j]-flow*s)/(46*s);z=math.sin(u*6.283);c=(255,214,90) if z>.3 else (232,160,34) if z>-.5 else (190,112,24);cv2.line(im,tuple(p[j].round().astype(int).tolist()),tuple(p[j+1].round().astype(int).tolist()),c,w)
        if gh>0 and side in gmask:
            r=np.random.default_rng(7 if side=='L' else 8);N=int(34*gh)+4
            for a in range(N):
                h=(a+.5)/N*gh;h=min(1,max(0,h+.02*math.sin(t*2+a)));x=float(np.interp(1-h,np.linspace(0,1,n),p[:,0]));y=float(np.interp(1-h,np.linspace(0,1,n),p[:,1]));j=int((1-h)*(n-1));w=U[j,2]
                if U[j,3]>.5:germ(im,x+r.uniform(-.6,.6)*w,y,r.uniform(0,3.1)+.6*math.sin(t*3+a),t,5 if s==1 else 7,al,False)
    return im
# ------------------------------------------------ inside one ureter
_ys=np.arange(H)[:,None].astype(float);_n1=nz(1.2,31);_n2=nz(6,32,.6);_tex=nz(5,33,.22);_tex2=nz(2.2,34,.16)
URO=hx('7a2a34 b8545a e08a7c f8b89c ffdcc0 fff4e2');LAM=hx('5a1a3a 842e50 ac4a66 cc6c7c e49a98');MUS=hx('2c0618 540e24 82202e ac3a38 d05c48 ec8a62 fcb88c');ADV=hx('6a4a1c 9a7430 c8a24c ecd080 faecb4');WMB=hx('30061a 580c2a 86183c b02c50 d04a68 e67084 f49aa4 fcc0c2 fee0dc')
def pal(im,k,v,P,d=.8):im[k]=P[np.clip((np.clip(v[k],0,.99)*len(P)+(BB[k]-.5)*d).astype(int),0,len(P)-1)]
def geo_u(t,rl,ph,press):
    """centre, left and right half width per row"""
    y=_ys;c=150+7*np.sin(y/83+.6)+rl*13*np.sin(y/62+1.8);W0=lp(24,58,rl);rg=0*y;bo=0*y
    for k in range(-1,4):yk=((ph)%250)+k*250-60;rg=np.maximum(rg,np.exp(-((y-yk)/25)**2));bo=np.maximum(bo,np.exp(-((y-yk-82)/42)**2))
    w=W0*(1-.86*(1-.93*rl)*rg+.42*(1-.95*rl)*bo)+1.0*np.sin(y/7);b=np.exp(-((y-398)/64)**2)*press;return c,w*(1-.55*b),w*(1-1.38*b),rg*(1-.93*rl),b
def ureter(t,rl,ph,press,fo,glow=0.):
    c,wl,wr,rg,b=geo_u(t,rl,ph,press);dl=(c-wl)-X;dr=X-(c+wr);d=np.maximum(dl,dr);im=MAP.copy();thk=1+.55*rg-.42*rl;s=np.where(dl>dr,1,-1)
    m=(d<62*thk+2)&(d>0);im[m]=(10,16,24);e=d/thk
    k=(e>=46)&(e<60);pal(im,k,.50+.22*np.sin(Y/6+np.sin(X/5)*1.5+_n2)+.08*_n1-.10*s,ADV)
    k=(e>=16)&(e<45);f=(e-16)/29;v=.46+.16*np.sin(e*.86+1.2*np.sin(Y/21))+.13*np.sin(Y/(3.1-.9*rg)+np.sin(e/3))+.05*_n1-.10*s*0+.34*rg*(1-np.abs(2*f-1))+.10*(dl>dr);pal(im,k,v,MUS)
    k=(e>=7.5)&(e<15);pal(im,k,.45+.20*np.sin(Y/9+e*.7+_n2)+.08*_n1+.10*(dl>dr),LAM)
    k=(e>=0)&(e<7);pal(im,k,.60+.20*np.cos((Y+2*np.sin(e))*1.05)-.035*e+.12*(dl>dr),URO);k=(e>=2.4)&(e<4.6)&(np.abs(((Y/6.)%1)-.5)<.20);im[k]=(150,56,84)
    lu=d<0;hw=np.maximum((wl+wr)/2,1.);dep=np.clip(-d/np.minimum(hw,26),0,1);T=np.roll(_tex,int(fo)%H,0);T2=np.roll(_tex2,int(fo*1.12)%H,0);sp=1-.6*rl;v=.36+.34*np.sqrt(dep)+.10*T*(.5+.5*sp)+.10*(T2>1.1)*sp-.10*(X-c)/hw*.8+.03*np.sin(Y/13+t*1.3+X/17)*rl+glow;pal(im,lu,v,AMB);k=(d<0)&(d>-1.6);im[k]=(120,56,20)
    if press>0:
        R=150;xe=float(c[398,0]+wr[398,0])+lp(150,20,press);d2=np.hypot(X-xe-R,(Y-398)*.92)-R;k=d2<1.8;im[k]=(24,4,18);k=d2<0;v=.44+.30*np.clip((-(X-xe-R)*.55-(Y-398)*.62)/R,-.5,1)+.09*np.sin(d2/5+np.sin(Y/19)*1.4)+.05*_n1;pal(im,k,v,WMB)
    return im,(c[:,0],wl[:,0],wr[:,0])
def streaks(im,G,fo,n=16,k=1.):
    r=np.random.default_rng(3)
    for i in range(n):
        y=(r.uniform(0,560)+fo*r.uniform(.9,1.15))%560-20;j=int(cl(y,0,H-1));u=r.uniform(-.7,.7);x=G[0][j]+u*(G[1][j] if u<0 else G[2][j]);L=int(4+18*k*r.uniform(.6,1))
        if G[1][j]>5:cv2.line(im,(int(x),int(y-L)),(int(x),int(y)),(255,250,206),1)
# ------------------------------------------------ gauges
def hud(v,t,cur,gh,a=0.):
    if t<a:return
    x=int(lp(-240,10,ss(t,a,a+.2)));y,w,h=26,214,28;x1=x+w
    if x1>14:
        xa=max(0,x);v[y+3:y+h+3,xa:x1+3]=(4,8,12);v[y-2:y+h+2,max(0,x-2):x1+2]=(176,214,196);v[y:y+h,xa:x1]=(6,26,32)
        if x>=0:
            c=(84,220,240) if cur>.6 else GO if cur>.25 else HOT;txt(v,(x+7,y+15),'CURRENT',VT(32),(236,250,240),'lm');n=12
            for i in range(n):q=x+104+i*9;v[y+7:y+h-7,q:q+6]=c if i<round(cur*n) or (i==0 and cur>.02) else (22,54,58)
    X0=int(lp(290,240,ss(t,a+.1,a+.3)));y0,y1=70,326
    if X0>262:return
    v[y0-14+3:y1+17,X0+3:X0+25]=(4,8,12);v[y0-16:y1+16,X0-2:X0+24]=(176,214,196);v[y0-14:y1+14,X0:X0+22]=(6,26,32);v[y0+10:y1-8,X0+8:X0+14]=(20,58,60);yy=int(lp(y1-12,y0+12,cl(gh)))
    for j in range(yy,y1-8):
        if j%4<3:v[j,X0+8:X0+14]=(46,196,140)
    for i in range(9):q=int(lp(y1-12,y0+12,i/8));v[q,X0+3:X0+7]=(120,170,160)
    cv2.ellipse(v,(X0+11,y0-3),(6,9),0,0,360,(255,120,70) if gh<.95 else (255,70,50),-1);cv2.circle(v,(X0+17,y0-3),3,(6,26,32),-1);cv2.circle(v,(X0+11,y1+4),6,(190,110,176),-1);cv2.circle(v,(X0+9,y1+2),2,(240,190,226),-1)
    g=RODS[10][0];blit(v,g[0],g[1],X0+11,yy)
    if int(t*5)%2 and gh>.9:cv2.rectangle(v,(X0-3,y0-17),(X0+24,y1+16),(255,80,60),2)
# ------------------------------------------------ blood vessel in the kidney
_rc=kit.RB if hasattr(kit,'RB') else None
KTX=cells(H,W,30,26,hx('4a1020 7a2430 a84238 cc6446 e88e62 f8bc8c'),(30,6,16),6,jit=.42,lw=1.4)[0]
def _disc(R,f,k):
    n=int(2*R+7);yy,xx=np.mgrid[0:n,0:n]-n//2;ca,sa=math.cos(k),math.sin(k);u=(xx*ca+yy*sa)/R;w=(-xx*sa+yy*ca)/(R*f);d=np.hypot(u,w);m=d<1;v=.45+.35*np.cos((d-.68)*3.6)-.25*(xx+yy)/R*.5-.32*np.clip(1-d*2.2,0,1);bb=np.tile(B8,(n//8+1,n//8+1))[:n,:n];P=hx('4a0610 860e1c c0242a e84a3c fc8464 ffc4a0');im=P[np.clip((np.clip(v,0,.99)*6+bb*.8).astype(int),0,5)].astype(np.uint8);o=np.hypot(xx*ca+yy*sa,(-xx*sa+yy*ca)/f)<R+1.4;im[o&~m]=(36,2,12);return im,o
RBC=[_disc(15,f,k) for f in(.95,.7,.45) for k in(0,.5,1.,1.6,2.2,2.8)]
def vessel(t,q):
    im=KTX.copy();y0=236+10*np.sin(X/58);y1=424+9*np.sin(X/47+1);g=np.exp(-((Y-150)/120)**2);k=BB<.5*g;im[k]=u8(im[k]*.7+np.array([255,120,60])*.34);m=(Y>y0-13)&(Y<y1+13);im[m]=(26,4,14);u=np.where(Y<330,y0-Y,Y-y1);k=m&(u>1)&(u<12);pal(im,k,.55+.2*np.sin(X/5.5+u*.4)+.06*_n1-.02*u,hx('5a1030 903048 c45a62 ec9488 fccab0'));k=(Y>=y0)&(Y<=y1);pal(im,k,.30+.26*np.sin(np.clip((Y-y0)/(y1-y0),0,1)*3.14)+.07*np.roll(_tex.T[:W].T if 0 else nzv,int(t*170)%W,1),hx('26020c 480814 70101e 961c28 b83034'))
    r=np.random.default_rng(6)
    for i in range(30):x=(r.uniform(0,360)+t*r.uniform(110,170))%360-30;y=lp(258,404,r.uniform())+5*math.sin(t*2+i);a=RBC[(i*5+int(t*4+i*.7))%18];blit(im,a[0],a[1],x,y)
    GX=(84,190)
    for gx in GX:k=(np.abs(X-gx+2*np.sin(Y/5))<6)&(Y>200)&(Y<262);im[k]=(70,10,24)
    for i in range(16):
        z=q*1.05-.06*i+.15
        if z<-.05:x,y,a=r.uniform(20,280),r.uniform(90,190),r.uniform(0,3)
        gx=GX[i%2];x0=r.uniform(30,270);yy0=r.uniform(70,170)
        if z<.0:x,y,a=x0+4*math.sin(t*2+i),yy0+3*math.cos(t*2.4+i),x0+.4*math.sin(t*3+i)
        elif z<.45:u=z/.45;x,y,a=lp(x0,gx,min(1,u*1.5)),lp(yy0,268,u),1.57
        else:u=z-.45;x,y,a=gx+190*u**1.4,268+(30+90*((i*37%10)/10))*(1-math.exp(-3*u)),.5*math.exp(-3*u)
        germ(im,x,y,a,t+i,10)
    return im
nzv=nz(3,35,6)
# ------------------------------------------------ kidney cut open, with its tube
KS=.80;KX,KY=126,206
_km=KC['m'];_ki=KC['im'];_kh,_kw=_km.shape
def kpt(x,y):return (KX+KS*(-_kw/2+(_kw-1-x*1.15)),KY+KS*(-_kh/2+y*1.15))
_UR=np.array([kpt(*p) for p in bez([(98,210),(82,212),(62,216),(50,232),(42,246),(38,290),(44,356)],50)])[::-1]
_CAL=[[(98,210),(108,150),(112,132)],[(98,210),(108,150),(140,140)],[(98,210),(112,205),(148,186)],[(98,210),(112,205),(150,212)],[(98,210),(108,258),(138,250)],[(98,210),(108,258),(116,276)]];_CAL=[np.array([kpt(*p) for p in c]) for c in _CAL]
def _kbg():im=MAP.copy();put(im,_ki,_km,KX,KY,KS);d,_=polyd(X,Y,[tuple(p) for p in [(_UR[0][0],_UR[0][1]),(_UR[0][0]-4,_UR[0][1]+70),(_UR[0][0]-2,_UR[0][1]+140)]]);k=(d<9)&(Y>_UR[0][1]-3);im[(d<10.6)&(Y>_UR[0][1]-3)]=(38,8,18);pal(im,k,.86-.05*d-.02*(X-_UR[0][0]),hx('5c2c20 844a34 aa6c4c c88f68 deb088 eecbaa f9e2c8 fff4e4'));return im
KBG=_kbg();_kmask=np.zeros((H,W),bool);_z=np.zeros((H,W,3),np.uint8);_kmask=put(_z,_ki,_km,KX,KY,KS)
def kidney(t,q):
    im=KBG.copy();w=ss(q,.25,1.0);g=np.exp(-(((X-KX)/90)**2+((Y-KY)/120)**2));k=_kmask&(BB<.62*w*g*(1+.12*math.sin(t*9)));im[k]=u8(im[k]*.62+np.array([255,104,40])*.46)
    p=_UR.round().astype(np.int32);b=np.array([(_UR[0][0]-2,520),(_UR[0][0]-4,_UR[0][1]+70)],np.int32);P=np.r_[b,p];cv2.polylines(im,[P],False,(200,126,26),7);cv2.polylines(im,[P],False,(248,196,66),4)
    r=np.random.default_rng(2);P=np.r_[[(_UR[0][0]-2,540.),(_UR[0][0]-4,_UR[0][1]+70)],_UR];S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(34):
        s=(q*1.15+.42-.030*i)*S[-1]*.95
        if s<0:continue
        e=s-S[-1]
        if e<0:x,y=np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1]);x+=r.uniform(-3,3);y+=r.uniform(-2,2);a=1.57+.5*math.sin(t*4+i)
        else:
            c=_CAL[i%6];L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))];z=min(e*.8,L[-1]);x,y=np.interp(z,L,c[:,0])+4*math.sin(t*2+i*2),np.interp(z,L,c[:,1])+4*math.cos(t*2.3+i);a=i+math.sin(t*2+i)
        germ(im,x,y,a,t+i,7,1.,False)
    return im
