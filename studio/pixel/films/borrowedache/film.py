"""She fell on her ribs. The ache is in her shoulder. The nerve that joins them comes from the neck."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from scen import *
import kit
_l=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
FALL,MED,ARM,LONG,CLO,BIG,WRD,OT,CTD=[_l(n) for n in('fall','med','arm','long','close','big','ward','ot','ct')];HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))
C,DUR=cues('borrowedache',dict(onto=('onto her',0,-.05),but=('but its',0,-.06),ache=('shoulder that',0,-.05),press=('press on',0,-.08),n1=('nothing',0,-.02),move=('move it',0,-.08),n2=('nothing',1,-.02),fine=('that shoulder',0,-.07),go=('go lower',0,-.06),under=('under those',0,-.04),sits=('sits the',0,0.),soft=('its soft',0,-.07),pack=('and its',0,-.02),fall=('the fall',0,-.06),tore=('tore it',0,-.02),leak=('and now',0,-.03),creep=('the blood',0,-.07),coll=('and collects',0,-.03),sheet=('thats the',0,-.07),irr=('and blood',0,-.06),strange=('heres the',0,-.05),nerve=('the nerve',0,-.06),neck=('it comes',0,-.05),same=('and the',0,-.05),tip=('tip of',0,-.05),call=('so a',0,-.04),brain=('and the',1,-.05),guess=('shoulder',3,-.03),xr=('you could',0,-.06),get=('youd get',0,-.03),wrong=('wrong place',0,-.03),check=('check her',0,-.07),pres=('and pressure',0,-.02),crash=('crashing',0,-.10),us=('ultrasound',0,-.07),full=('full of',0,-.03),surg=('straight to',0,-.06),steady=('steady',0,-.10),ct=('a ct',0,-.07),many=('many torn',0,-.07),knife=('without a',0,-.05),keep=('if you',0,-.08),she=('she points',0,-.07),look=('you look',0,-.06)),tail=1.05)
c=C;LOOP=DUR-.34;HIT=.95;PI2=2*math.pi
AR=arena();NEAR=soft(AR,2.1,190,230);NEAR2=soft(AR,2.9,214,214,.8);XR=xray();GAL=gallery()
RN=np.random.default_rng(11).random((120,4))
WH=(246,241,226);BLD=hx('1a0208 34040e 540816 760c1c 981624 b8262e d44440 ec7460 fcb096')
def paste(im,d,dx=0,dy=0,al=None,k=None):
    x,y=d['o'];x+=int(dx);y+=int(dy);h,w=d['m'].shape;x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    m=d['m'][y0-y:y1-y,x0-x:x1-x]
    if al is not None and al<1:yy,xx=np.mgrid[y0:y1,x0:x1];m=m&(B8[yy%8,xx%8]+.5<al)
    a=d['im'][y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][m]=(a if k is None else np.clip(a*np.array(k),0,255).astype(np.uint8))[m]
def cam(im,cx,cy,z):
    hh,ww=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,ww-w/2);cy=cl(cy,h/2,hh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def add3(a,b):return [x+y for x,y in zip(a,b)]
def glow(im,x,y,r,col=(255,120,60),a=.9):
    hh,ww=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(ww,int(x+r)),max(0,int(y-r)),min(hh,int(y+r))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=(B8[yy%8,xx%8]+.5)<np.clip(1-d,0,1)**1.3*a;R=im[y0:y1,x0:x1];R[k]=np.clip(R[k]*.45+np.array(col)*.60,0,255).astype(np.uint8)
def rings(v,x,y,t,col=(255,90,70),r=30,f=1.1):
    for i in(0,.5):p=(t*f+i)%1;cv2.circle(v,(int(x),int(y)),int(5+r*p),col if p<.6 else tuple(int(q*.7) for q in col),2 if p<.4 else 1)
def tick(v,x,y,q,s=1.,box=True):
    if q<0:return
    k=min(1,q/.14)
    if box:r=int(24*s*(1.25-.25*k));cv2.circle(v,(x,y),r+3,(10,20,20),-1);cv2.circle(v,(x,y),r,(20,150,110),-1);cv2.circle(v,(x,y),r,(150,246,206),1)
    P=[(x-11*s,y+1*s),(x-3*s,y+9*s),(x+12*s,y-9*s)];P=np.array(P);n=1 if k<.4 else 2;cv2.polylines(v,[P[:n+1].round().astype(np.int32)],False,(8,50,40),int(8*s));cv2.polylines(v,[P[:n+1].round().astype(np.int32)],False,(250,255,246),max(2,int(4*s)))
# ---------------------------------------------------------------- the score
def lost(t):
    if t>=LOOP:return 0.
    K=[(0,0),(HIT,.0),(HIT+.3,.04),(c['go'],.10),(c['leak'],.14),(c['creep'],.20),(c['sheet'],.36),(c['strange'],.46),(c['xr'],.56),(c['check'],.66),(c['crash'],.72),(c['us'],.80),(c['surg'],1.0),(c['steady']-.02,1.0),(c['steady'],.34),(c['many'],.36),(DUR,.36)]
    return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def hud(v,t,y=26):
    g=lost(t);st=t>=c['steady'] and t<LOOP;fl=g>.7 and not st and int(t*6)%2;x0,w,h=14,242,34;v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(18,16,24);v[y:y+h,x0:x0+w]=(30,8,16) if fl else (12,16,26);col=(236,58,66) if not st else (70,210,160);v[y:y+2,x0:x0+w]=col
    txt(v,(x0+7,y+18),'BLOOD LOST',VT(32),(250,226,220) if not fl else (255,150,140),'lm');bx=x0+144;n=10;f=g*n
    for i in range(n):
        x=bx+i*9+i//2;v[y+9:y+27,x:x+8]=(52,30,42);k=cl(f-i)
        if k>0:e=int(18*k);v[y+27-e:y+27,x:x+8]=(206,34,46) if not st else (48,170,130);v[y+27-e:y+29-e,x:x+8]=(255,130,120) if not st else (160,250,210)
# ---------------------------------------------------------------- the arena
def fallf(t):T=FALL['T'];i=int(np.argmin([abs(x-t) for x in T]));return FALL['f'][i]
def shad(im,x,y,rx,ry,k=.52):m=(((X-x)/rx)**2+((Y-y)/ry)**2<1)&(RIM<.8);im[m]=(im[m]*k+np.array([20,4,20])).astype(np.uint8)
def dust(im,q,x,y,n=46):
    if not 0<=q<1.3:return
    for i in range(n):
        a,b,e,f=RN[i];s=1-math.exp(-q*3.2);px=x+(a-.5)*(90+130*s);py=y+6-(6+30*e)*s*(1-.35*q)+4*b;r=(4+11*f)*(.5+.5*s)
        x0,x1,y0,y1=max(0,int(px-r)),min(W,int(px+r)),max(0,int(py-r)),min(H,int(py+r))
        if x1>x0 and y1>y0:D=np.hypot(X[y0:y1,x0:x1]-px,Y[y0:y1,x0:x1]-py)/r;k=RIM[y0:y1,x0:x1]<np.clip(1-D,0,1)*1.1*(1-q/1.3);im[y0:y1,x0:x1][k]=((250,220,170),(238,196,146),(222,170,130))[i%3]
def arena_(t):
    dr=0;im=AR.copy();s=ss(t,.3,1.0);shad(im,138,375,84,7);d=fallf(t);
    if t>.4:shad(im,lp(150,196,s),lp(380,390,s),lp(24,78,s),lp(4,9,s))
    paste(im,d);dust(im,t-HIT+.05,200,388)
    for i in range(18):a,b,e,f=RN[i+50];x=int((a*W-t*(14+20*e))%W);y=int(280+b*200);im[y,x:x+2]=(255,232,184)
    return im
def medf(t,L=None):
    q=t-c['but'];k=(q-.10)/.42
    if L is not None:return MED[L]
    if k<1:return MED[int(cl(k,0,.999)*4)]
    return MED[4] if .9<(t%1.7)<1.25 else MED[3]
def near(t,d,bg=None,b=0.):
    im=(NEAR if bg is None else bg).copy()
    for i in range(14):a,z,e,f=RN[i+30];x=int((a*W-t*12*(1+e))%W);y=int(b+z*500+4*math.sin(t*2+f*6));im[y%H,x:x+2]=(255,224,176)
    dy=int(round(1.2*math.sin(t*3.6)));m=np.roll(d['m'],dy,0);m[:dy if dy>0 else 0]=False;im[m]=np.roll(d['im'],dy,0)[m];return im,dy
# ---------------------------------------------------------------- the inside, long view
LS=LONG['skin'];LH,LW=LS['m'].shape;LX=lambda x:(x-.03)*1000+LW/2;LY=lambda y:LH/2-(y-.615)*1000;PT_=LONG['pts'];yL,xL=np.mgrid[0:LH,0:LW].astype(float);LB8=np.tile(B8+.5,(LH//8+1,LW//8+1))[:LH,:LW]
def _glass():
    m=LS['m'];d=edt(m);v=.16+.10*gf(np.random.default_rng(3).standard_normal((LH,LW)),18)*18+.10*(1-yL/LH);im=ramp_(np.clip(v,0,.99),hx('040a18 081226 0c1c36 12284a 1a3660 24487a'));k=m&(LB8<np.clip(1-d/26,0,1)*.75);im[k]=np.clip(im[k]*.5+np.array([40,120,150])*.62,0,255);e=m&(d<2.2);im[e]=(120,214,226);k=((yL.astype(int)%20==0)|(xL.astype(int)%20==0))&(LB8<.12);im[k]=(36,78,110);return im.astype(np.uint8)
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(v*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,len(p)-1).astype(int)]
GLS=_glass();GLS_B=GLS.copy();GLS_B[LONG['back']['m']]=LONG['back']['im'][LONG['back']['m']]
def ln(im,P,col,w):cv2.polylines(im,[np.round(P).astype(np.int32)],False,col,w)
def upto(P,k):n=max(2,int(len(P)*cl(k)));return P[:n]
PH=np.concatenate([np.stack([np.linspace(LX(.084),PT_['phr'][-1][0],10),np.linspace(LY(.424),PT_['phr'][-1][1],10)],1)[:-1],PT_['phr'][::-1]]);SH=PT_['sho'];HUBP=PT_['hub']          # PH runs dome -> neck
def puls(im,P,p,col=(255,250,220),n=9):
    if not 0<=p<=1:return
    i=int(p*(len(P)-1))
    for j in range(n):
        q=P[max(0,i-j*2)];r=max(1,5-j//2);cv2.circle(im,(int(q[0]),int(q[1])),r+1,(255,150,40),-1)
    q=P[i];cv2.circle(im,(int(q[0]),int(q[1])),4,col,-1)
def inside(t,br=0.,phr=1.,sho=0.,irr=0.,pool=1.,hub=0.,heart=True,brain=1.):
    im=GLS_B.copy();d=LONG['dome'][int(br*6)%6];paste(im,d)
    e=d['e'];
    if pool>0:lpool(im,e,pool,1.,t)
    if irr>0:
        P=e[e[:,0]>150];ln(im,P,(255,120,40),5) if (t*5)%1<.6 else None;glow(im,196,190+0*irr,0)
        for q in P[::9]:glow(im,q[0],q[1],16,(255,130,50),.7*irr)
    if heart:paste(im,LONG['heart'][int(t*1.25*8)%8])
    paste(im,LONG['brain'])
    if phr>0:
        if phr>=1:paste(im,LONG['phr'])
        else:
            q=dict(LONG['phr'],m=LONG['phr']['m'].copy());q['m'][:max(0,int(LY(.449))-q['o'][1])]=False;paste(im,q);P=upto(PH,phr);ln(im,P,(60,26,6),6);ln(im,P,(236,172,30),4);ln(im,P-[1,0],(255,240,160),1)
    if sho>0:
        if sho>=1:paste(im,LONG['sho'])
        else:P=upto(SH,sho);ln(im,P,(60,26,6),6);ln(im,P,(236,172,30),4);ln(im,P-[0,1],(255,240,160),1)
    if hub>0:
        x,y=HUBP;glow(im,x-6,y-24,44,(255,214,90),.8*hub);
        for q in PT_['root']:cv2.circle(im,(int(q[0]),int(q[1])),4,(60,26,6),-1);cv2.circle(im,(int(q[0]),int(q[1])),3,(255,244,170) if (t*4)%1<.6 else (255,190,60),-1)
        cv2.circle(im,(int(x),int(y)),7,(60,26,6),-1);cv2.circle(im,(int(x),int(y)),5,(255,226,110),-1);cv2.circle(im,(int(x)-1,int(y)-1),2,(255,255,240),-1)
    return im
def lpool(im,e,k,s,t,x0=.30,scale=1.,mk=None):
    """blood lying under the cut edge of the left dome, in any picture; e = edge polyline in pixels"""
    a=e[e[:,0]>e[0,0]+(e[-1,0]-e[0,0])*x0*1.9];xs=np.arange(int(a[0,0]),int(a[-1,0])+1);yt=np.interp(xs,a[:,0],a[:,1])+3*scale;u=(xs-xs[0])/(len(xs)-1.);D=k*scale*(20*np.sin(np.pi*np.clip(u*.92+.04,0,1))**.7)*(1+.10*np.sin(u*17+t*3)+.05*np.sin(u*31-t*4));hh,ww=im.shape[:2]
    for x,y,d,uu in zip(xs,yt,D,u):
        if d<1.5 or not 0<=x<ww:continue
        y0,y1=int(y),int(y+d);y0=max(0,y0);y1=min(hh,y1)
        if y1<=y0:continue
        yy=np.arange(y0,y1);v=.62-.34*(yy-y)/max(d,1)+.10*math.sin(uu*40+t*2);i=np.clip(np.floor(v*9+B8[yy%8,x%8]*1.2),0,7).astype(int);im[y0:y1,x]=BLD[i];im[y1-1,x]=(26,2,8)
        if y1-2>y0:im[y1-2,x]=BLD[6] if (x+int(t*20))%7<4 else BLD[4]
# ---------------------------------------------------------------- near view of the left dome and the spleen
BGC=bgd('070a18 0c1428 13203c 1c3054 28446e',5,(190,180,130));CB=BGC.copy();paste(CB,CLO['back'],k=(.78,.76,.86))
TL_=np.array([(.055,.402),(.066,.398),(.071,.389),(.083,.386),(.090,.377),(.103,.373),(.110,.362)]);TL2=np.array([(.083,.386),(.088,.395),(.094,.399)])
def _td(P,m):
    o=[]
    for L in(TL_,TL2):
        d,u=polyd(P[...,0].astype(float)*1000,P[...,1].astype(float)*1000,L*1000);o+=[np.where(m,d,99),u]
    return o
try:_td(BIG[0]['P'],BIG[0]['m'])
except Exception as ex:
    def polyd(X,Y,P):
        P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];D=np.full(X.shape,1e9);U=np.zeros(X.shape)
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];v=b-a;h=np.clip(((X-a[0])*v[0]+(Y-a[1])*v[1])/(v@v),0,1);d=np.hypot(X-a[0]-h*v[0],Y-a[1]-h*v[1]);k=d<D;D[k]=d[k];U[k]=((L[i]+h*np.hypot(*v))/L[-1])[k]
        return D,U
for d in BIG:d['td']=_td(d['P'],d['m'])
for d in CLO['fr']:d['td']=_td(d['P'],d['sp'])
def tear(d,k,heal=0.,t=0.):
    """the split in the capsule: k how far it has run, heal 0..1 how far it has knitted"""
    im=d['im'].copy()
    if k<=0:return im
    for j,(D,U) in enumerate(((d['td'][0],d['td'][1]),(d['td'][2],d['td'][3]))):
        kk=k if j==0 else cl((k-.6)/.4);
        if kk<=0:continue
        on=U<kk;tp=np.sqrt(np.clip(np.minimum(U/.14,(kk-U)/.16+.02),0,1));w=(2.5 if j==0 else 1.6)*tp*(1-heal);on&=D<9
        a=on&(D<w+1.5);im[a]=np.clip(im[a]*np.array([.80,.45,.50]),0,255).astype(np.uint8)
        a=on&(D<w+.7);im[a]=(236,150,156) if heal<.6 else (238,196,200);a=on&(D<w)&(w>.25);im[a]=(132,14,30);a=on&(D<w*.62)&(w>.5);im[a]=(66,4,14)
        if heal>.5:a=on&(D<.8*cl((heal-.5)*2));im[a]=(246,214,214);a=on&(D>1.0)&(D<2.0)&(U*40%2<.55);im[a]=(226,150,166)
    return im
def closef(t,br,pool,k=1.,irr=0.,ribs=0.,amp=1.,strm=1.,lp_=None):
    im=CB.copy();f=CLO['fr'][int(br*12)%12];g=dict(f,im=tear(f,k));paste(im,g);e=f['e']
    if strm>0:                                      # beads creep from the tear up to the dome
        S0=np.array([157,205+31*f['b']]);
        for i in range(34):
            a,b,q_,z=RN[i];p=(t*.42*(1+.4*q_)+a)%1
            if p>strm*1.3:continue
            P0=S0+np.array([(b-.5)*56,(b-.5)*30]);P2=np.array([120+130*z,np.interp(120+130*z,e[:,0],e[:,1])+10]);Pm=(P0+P2)/2+np.array([14*math.sin(a*9),-6]);q=(1-p)**2*P0+2*p*(1-p)*Pm+p*p*P2;r=2+int(3*b*(1-.3*p));x,y=int(q[0]),int(q[1]);cv2.circle(im,(x,y),r+1,(30,2,8),-1);cv2.circle(im,(x,y),r,(176,20,36),-1);im[y-1,x-1]=(255,150,140)
    if pool>0:lpool(im,e,pool,1.,t,.30,1.9)
    if irr>0:
        P=e[e[:,0]>70];fl=.55+.45*math.sin(t*17)
        for q in P[::8]:glow(im,q[0],q[1]-2,30,(255,140,40),.62*irr*fl)
        ln(im,P,(255,206,96) if fl>.5 else (255,130,50),4)
        for i in range(10):
            q=P[int(RN[i][0]*(len(P)-1))];p=(t*2.6+RN[i][1])%1;y=q[1]-6-22*p;x=q[0]+8*math.sin(p*7+i);cv2.line(im,(int(x),int(y)),(int(x+3),int(y-6)),(255,240,150),2) if p<.7 else None
    if ribs>0:paste(im,CLO['ribs'],al=ribs)
    return im,f
# ---------------------------------------------------------------- the spleen alone, very near
BGB=bgd('10061a 1c0c2c 2c143e 401e54 562a68',8,(170,190,140))
def _cells():
    r=np.random.default_rng(6);im=np.full((220,220,3),(70,6,20),np.uint8)
    for i in range(1250):
        x,y=r.integers(0,220,2);a=r.uniform(0,180);w=r.integers(5,8);h=r.integers(4,8)
        for dx in(-220,0,220):
            for dy in(-220,0,220):cv2.ellipse(im,(int(x+dx),int(y+dy)),(int(w)+1,int(h)+1),a,0,360,(44,2,12),-1);cv2.ellipse(im,(int(x+dx),int(y+dy)),(int(w),int(h)),a,0,360,((212,36,44),(190,26,38),(226,58,54))[i%3],-1);cv2.ellipse(im,(int(x+dx),int(y+dy)),(max(1,int(w)-3),max(1,int(h)-3)),a,0,360,(140,14,30),-1);cv2.circle(im,(int(x+dx)-2,int(y+dy)-3),1,(255,170,150),-1)
    return im
CEL=_cells()
def bigf(t,k=0.,heal=0.,win=0.,leak=0.,wob=1.):
    im=BGB.copy();d=BIG[int(t*11*wob)%12];g=dict(d,im=tear(d,k,heal,t));S=dict(o=(d['o'][0]+9,d['o'][1]+13),m=d['m'],im=np.zeros_like(d['im']));paste(im,S,al=.5);paste(im,g)
    if win>0:
        M=np.zeros((H,W),bool);x,y=d['o'];h,w=d['m'].shape;M[y:y+h,x:x+w]=d['m'];cx,cy=150,196;r=62*win;D=np.hypot(X-cx,Y-cy);D2=D+3*np.sin(np.arctan2(Y-cy,X-cx)*7);q=M&(D2<r);j=np.roll(np.roll(CEL,int(t*9),1),int(4*math.sin(t*3)),0);T_=np.tile(j,(3,2,1))[:H,:W];im[q]=T_[q];e=M&(D2>=r)&(D2<r+4);im[e]=(246,190,200);e=M&(D2>=r-3)&(D2<r);im[e]=(90,8,26)
    if leak>0:
        for i in range(30):
            a,b,e,f=RN[i];p=(t*.62*(1+.5*e)+a)%1
            if p>leak*1.4:continue
            u=b;L=(TL_-np.array([.082,.372]))*520/.205*np.array([1,-1])+[150,260];q=np.array([np.interp(u*(len(L)-1),range(len(L)),L[:,j]) for j in(0,1)]);x=q[0]+10*math.sin(p*5+f*6)+p*14*(f-.5);y=q[1]-118*p**1.25;r=2+int(4.2*f*(1-.4*p));cv2.circle(im,(int(x),int(y)),r+1,(30,2,8),-1);cv2.circle(im,(int(x),int(y)),r,(182,22,38),-1);cv2.circle(im,(int(x)-1,int(y)-1),max(0,r//3),(255,150,140),-1)
    return im
# ---------------------------------------------------------------- the picture on the wall
def gal(t):
    im=GAL.copy();q=(t-c['xr'])/.42;v=XR.copy();im[86:386,35:265]=(4,6,12);n=int(300*cl(q));P=ramp_(np.clip(v,0,.99),FILM_).astype(np.uint8);im[86:86+n,35:265]=P[:n]
    if 0<q<1:im[86+max(0,n-3):86+n,35:265]=(190,240,255)
    s=((X-35-(t*70)%420+Y*.35)%420<16)&(X>=35)&(X<265)&(Y>=86)&(Y<386)&(RIM<.22);im[s]=np.clip(im[s]+60,0,255);goldframe(im,35,86,265,386)
    k=(np.abs(X-150)<18+ (Y)*.36)&(RIM<.13)&(Y<430);im[k]=np.clip(im[k].astype(int)+34,0,255).astype(np.uint8);im[405:423,112:188]=(60,30,20);im[406:422,113:187]=(222,176,84);im[406:408,113:187]=(255,236,170);txt(im,(150,415),'SHOULDER',SK,(60,26,12),'mm');return im
# ---------------------------------------------------------------- ward, doors, theatre, scans
def lit(o,a=(1,.85,.25)):return np.clip(o['f']*a[0]+o['s']*a[1]+o['r']*a[2],0,255).astype(np.uint8)
WIM={k:lit(v[0] if isinstance(v,list) else v) for k,v in WRD.items()};LCD=WRD['watch_a']['lcd'];MLC={k:(v[0] if isinstance(v,list) else v)['mlcd'] for k,v in WRD.items()};OTI=lit(OT,(1,.95,.3))
def pw(p):p%=1;return math.exp(-((p-.16)/.07)**2)+.42*math.exp(-((p-.40)/.09)**2)
def screen(t,bad,w=180,h=124):
    s=np.zeros((h,w,3),np.uint8);s[:]=(6,18,26);s[::12]=(10,34,44);s[:,::12]=(10,34,44);c1=(255,84,92) if bad else (70,240,170);f=2.4 if bad else 1.15;amp=13 if bad else 24
    p=np.array([(i,int(44-amp*pw((t-(w-i)*.012)*f))) for i in range(w)],np.int32);cv2.polylines(s,[p],False,tuple(int(q*.4) for q in c1),4);cv2.polylines(s,[p],False,c1,2);txt(s,(6,2),'PULSE',VT(32),(190,226,226));txt(s,(6,66),'PRESSURE',VT(32),(190,226,226))
    k=(.20 if bad else .62)+.03*math.sin(t*5);s[92:114,8:172]=(26,46,56);n=int(164*k);s[92:114,8:8+n]=c1;s[92:95,8:8+n]=tuple(min(255,q+60) for q in c1);s[88:118,62:64]=(240,236,220);return s
def warp(im,s,Q,mk):
    h,w=s.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(Q));a=cv2.warpPerspective(s,A,(W,H),flags=cv2.INTER_NEAREST);m=(cv2.warpPerspective(np.ones((h,w),np.uint8),A,(W,H),flags=0)>0)&mk;im[m]=a[m]
def wardf(t,n,bad):
    im=WIM[n].copy();warp(im,screen(t,bad),LCD,MLC[n]);q=np.array(LCD).mean(0);glow(im,q[0],q[1],90,(255,90,100) if bad else (70,220,190),.10);return im
def corridor():
    v=.40+.05*noise(H,W,30,4)-.12*np.abs(X-150)/150;im=ramp(np.clip(v,0,.99),hx('0a1a2a 10283c 183a50 224e66 30667e 447f94 6099aa'),.9).astype(np.uint8);k=Y>404;f=ramp(np.clip(.45+.25*np.exp(-((X-150)/90)**2)+.05*noise(H,W,14,2)-.1*(np.floor((X-150)/(20+(Y-404)*.3))%2),0,.99),hx('16202e 223044 30425a 425874 5a7290 7a92ac 9eb4c8'),.8);im[k]=f[k];im[396:404]=(190,204,212);im[396:398]=(240,246,246);im[403]=(30,40,56);im[:26]=(24,34,50);return im
COR=corridor()
def doors(t,act,q):
    """two ways out of the monitor: her pulse and pressure pick the door"""
    im=COR.copy()
    for i,(x0,col,hi,s) in enumerate(((22,(176,30,46),(255,120,120),'CRASHING'),(156,(20,130,104),(130,246,200),'STEADY'))):
        on=i==act;x1=x0+122;y0,y1=196,398;im[y0-9:y1,x0-8:x1+8]=(28,34,48);im[y0-7:y1,x0-6:x1+6]=(196,206,214);im[y0-7:y0-5,x0-6:x1+6]=(250,252,252);im[y0:y1,x0:x1]=(255,236,190) if i==1 else (255,214,196);o=ss(q,.12,.5)*.82 if on else 0
        for sd in(0,1):
            w=int(60*(1-o));a,b=(x0,x0+w) if sd==0 else (x1-w,x1)
            if w>3:
                g=np.clip((np.arange(b-a)/max(1,w)*.30+.62)*(1. if on else .62),0,1.1);P=np.array(col)*g[:,None];im[y0:y1,a:b]=np.clip(P*1.05,0,255).astype(np.uint8)[None];im[y0:y1,a:a+2]=np.clip(np.array(col)*1.5,0,255);im[y0:y1,b-2:b]=(np.array(col)*.4).astype(int);cx=(a+b)//2;r=max(2,int(17*(1-o)));cv2.ellipse(im,(cx,y0+62),(r+3,20),0,0,360,(210,220,226),-1);cv2.ellipse(im,(cx,y0+62),(r,17),0,0,360,(255,240,206) if on else (70,96,116),-1);im[y0+112:y0+150,a+4:b-4]=(196,206,214);im[y0+112:y0+114,a+4:b-4]=(250,252,252)
        fl=on and (t*5)%1<.6;im[142:182,x0-4:x1+4]=(14,16,26);im[145:179,x0-1:x1+1]=np.array(col)*(1.15 if fl else .75 if on else .4);txt(im,((x0+x1)//2,162),s,VT(32),(255,250,240) if on else (150,150,160),'mm')
        if on:glow(im,(x0+x1)/2,162,86,hi,.22)
    return im
def usf(t):
    fl=.10+.9*ss(t,c['full']-.35,c['full']+.55);g,I=ultra(t,fl);im=np.zeros((H,W,3),np.uint8);im[:]=(8,12,18);n=cl((t-c['us'])/.35);x=np.arange(270.)-135;y=np.arange(400.)[:,None]-26;vis=np.arctan2(x,y)<-.80+1.65*n;q=ramp_(g*vis,US).astype(np.uint8);im[62:462,15:285]=q
    F=I['F']&I['fan'];e=F&~(np.roll(F,2,0)&np.roll(F,-2,0)&np.roll(F,2,1)&np.roll(F,-2,1))
    if t>c['full']-.02 and (t*4)%1<.62:s=im[62:462,15:285];s[e]=(255,70,80)
    im[60:62,15:285]=(40,60,70);D=edt(F&(np.arange(270)[None]<150)&(np.arange(270)[None]>40)&(np.arange(400)[:,None]>150));y_,x_=np.unravel_index(int(D.argmax()),D.shape);return im,(int(x_)+15,int(y_)+62)
CTI=ramp_(CTD['v'],hx('020306 0a0e14 151b24 222a36 323c4a 465262 5e6c7c 7a8898 98a6b4 b6c2cc d4dce2 f4f8fa')).astype(np.uint8)
def ctf(t):
    im=np.zeros((H,W,3),np.uint8);im[:]=(4,6,10);q=t-c['ct'];n=int(300*cl(q/.32));s=CTI.copy();
    if q>.34 and (t*4)%1<.62:k=CTD['lac'];k2=(cv2.dilate(k.astype(np.uint8),np.ones((5,5)))>0)&~(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0);s[k2]=(255,190,70)
    im[100:100+n,:]=s[:n]
    if n<300:im[max(100,98+n):101+n]=(120,240,255)
    a=t*5;[cv2.ellipse(im,(150,250),(148,168),0,math.degrees(a)+j*120,math.degrees(a)+j*120+34,(40,110,140),2) for j in range(3)];return im,(int(CTD['c'][0]),int(CTD['c'][1])+100)
def scalp(v,x,y,q):
    """a scalpel, crossed out"""
    P=np.array([(-52,30),(-6,2),(4,12),(-42,42)],float);B_=np.array([(-6,2),(38,-34),(46,-30),(30,-4),(4,12)],float);o=np.array([x,y])
    for K,cc,hl in((P,(150,164,176),(226,236,240)),(B_,(214,226,234),(255,255,255))):q_=[np.round(K+o).astype(np.int32)];cv2.fillPoly(v,q_,cc);cv2.polylines(v,q_,True,(16,18,28),2);cv2.line(v,tuple(q_[0][0]+[2,1]),tuple(q_[0][1]+[1,2]),hl,1)
    if q>0:cv2.circle(v,(x,y),50,(20,8,14),7);cv2.circle(v,(x,y),50,(226,34,52),4);k=cl(q/.12);cv2.line(v,(x-35,y-35),(int(x-35+70*k),int(y-35+70*k)),(20,8,14),8);cv2.line(v,(x-35,y-35),(int(x-35+70*k),int(y-35+70*k)),(226,34,52),5)
def handat(v,x,y,sc=.9,rot=0.,k='point'):
    d=HND[k];tx,ty=(d['tip'][0]-150)*sc,(d['tip'][1]-150)*sc;a=math.radians(-rot);cx,cy=x-(tx*math.cos(a)-ty*math.sin(a)),y-(tx*math.sin(a)+ty*math.cos(a));A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=cx-150;A[1,2]+=cy-150;a_=cv2.warpAffine(d['im'],A,(VW,VH),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(VW,VH),flags=0)>0;s=np.roll(np.roll(m,7,0),4,1)&~m;v[s]=(v[s]*.55).astype(np.uint8);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;v[o]=(30,10,16);v[m]=np.clip(a_[m]*np.array([.98,.86,.86]),0,255).astype(np.uint8)
# ---------------------------------------------------------------- brain and its little switchboard
BRN=(lambda d:dict(im=cv2.resize(d['im'],None,fx=1.5,fy=1.5,interpolation=0),m=cv2.resize(d['m'].astype(np.uint8),None,fx=1.5,fy=1.5,interpolation=0)>0))(LONG['brain']);BGN=bgd('08081c 10122e 1a1e44 28305e 3a467c',3,(150,170,120))
def lamp(im,x,y,on,col=(255,214,80)):
    cv2.circle(im,(x,y),12,(14,14,24),-1);cv2.circle(im,(x,y),10,col if on else (66,58,60),-1);cv2.circle(im,(x-3,y-3),3,(255,255,236) if on else (130,122,126),-1)
    if on:glow(im,x,y,34,col,.55)
def board(t):
    im=BGN.copy();h,w=BRN['m'].shape;x0,y0=150-w//2,82;g=t-c['guess'];m=BRN['m'];im[y0:y0+h,x0:x0+w][m]=BRN['im'][m]
    for i in range(26):                      # flickers of thought
        a,b,e,f=RN[i];X0,Y0_=int(x0+10+a*(w-20)),int(y0+10+b*(h*.72));
        if m[Y0_-y0,X0-x0] and (t*3+f)%1<.25:glow(im,X0,Y0_,11,(255,220,120),.8)
    cv2.rectangle(im,(26,306),(274,420),(12,10,18),-1);k=(X>29)&(X<271)&(Y>309)&(Y<417);wd=ramp(np.clip(.42+.10*np.sin(Y*.55+2*noise(H,W,10,3))-.001*(Y-309),0,.99),hx('2a120c 46200f 663214 864a20 a66832 c48a4c'),.8);im[k]=wd[k];im[309:311,30:271]=(230,170,100)
    x,y=150,306
    P=np.array(bez([(150,440+80),(150,470),(150,440),(150,412)],20));P2=bez([(150,y0+h-6),(150,y0+h+10),(150,300),(150,312)],12)
    ln(im,P,(60,26,6),7);ln(im,P,(236,172,30),5);ln(im,P-[1,0],(255,240,160),1);ln(im,P2,(60,26,6),7);ln(im,P2,(236,172,30),5);p=(t*2.4)%1;puls(im,P,p) if g<0 else None;puls(im,P2[::-1],(p+.3)%1,n=3)
    alt=int(t*9)%2 if g<0 else 1
    for i,(yy,s) in enumerate(((342,'DIAPHRAGM'),(384,'SHOULDER'))):
        on=(alt==i) if g<0 else i==1;im[yy-16:yy+16,66:258]=(20,12,16);im[yy-14:yy+14,68:256]=(246,236,206) if on else (120,100,92);txt(im,(162,yy),s,VT(32),(40,16,20) if on else (62,46,46),'mm');lamp(im,48,yy,on,(255,80,70) if (i==1 and g>=0) else (255,214,80))
    return im
def sp_(t):       # skin of the long view with a window opened over the ribs
    return None
def torso(t,win,wx=118,wy=590,sp=1.):
    """her own clothes, and a round window through them over the left lower ribs"""
    im=LSK.copy();wx=LX(.092);wy=LY(.392)
    if win>.03:
        r=84*win;d=np.hypot((xL-wx),(yL-wy)*.92);q=d<r;I=INR_[0] if (t*2)%1<.5 else INR_[0];im[q]=I[q];e=(d>=r)&(d<r+3);im[e]=(150,240,246);e=(d>=r-2)&(d<r);im[e]=(16,40,56)
    return im
_bg=cv2.resize(NEAR2[60:460,:],(LW,LH),interpolation=0);LSK=_bg.copy();LSK[LS['m']]=np.clip(LS['im'][LS['m']]*np.array([1.02,.92,.92]),0,255)
def _inr():
    a=GLS_B.copy();s=LONG['spl'];a[s['m']]=s['im'][s['m']];g=LONG['cage'];k=g['m']&(LB8<.0);zc=(g['z']>s['z'])&g['m'];a[zc]=np.clip(g['im'][zc]*np.array([.92,.94,1.0]),0,255);return a
INR_=[_inr()]
INR_S=INR_[0].copy();_s=LONG['spl'];_e=_s['m']&~(cv2.erode(_s['m'].astype(np.uint8),np.ones((3,3)))>0)
# ---------------------------------------------------------------- the film
CUT=['but','press','go','soft','fall','creep','strange','brain','xr','check','crash','us','surg','steady','ct','many','keep','she','look']
def frame(t):
    L=[];lab=lambda *a,**k:L.append((a,k));t=float(t)
    if t<c['but'] or t>=LOOP:
        q=t if t<c['but'] else (t-LOOP)*.0;im=arena_(q);sx,sy=shake(q-HIT,3.5) if q>=HIT else (0,0);v,p=cam(im,*add3(keys(q,[(0,(146,262,1.12)),(.35,(150,268,1.14)),(1.05,(178,326,1.40)),(2.4,(208,350,1.56))]),(sx,sy,0)))
        if t<c['but'] and q>HIT:x,y=p(212,384);rings(v,x,y,q-HIT,(255,92,70),34,1.3)
        lab(.04,HIT-.05,'SHE FELL','OFF A HORSE',None,RED);lab(HIT,c['but']-.05,'ONTO HER','LEFT RIBS',p(212,380),RED)
    elif t<c['press']:
        d=medf(t);im,dy=near(t,d);v,p=cam(im,*keys(t,[(c['but'],(150,240,1.12)),(c['ache']+.3,(168,226,1.30)),(c['press'],(176,222,1.40))]));x,y=p(*MED[3]['sh'])
        if t>c['ache']-.1:glow(v,x+6,y-2,44,(255,70,50),.62+.2*math.sin(t*9));rings(v,x+6,y-2,t,(255,110,80),36,1.2)
        lab(c['but']+.04,c['press']-.05,'SO WHY DOES HER','SHOULDER ACHE?',None,RED)
    elif t<c['go']:
        k=0.
        if c['move']<=t<c['fine']:q=(t-c['move']-.05)/.95;k=math.sin(math.pi*cl(q))**.8 if q<1 else 0
        d=ARM[int(round(7*k))];im,dy=near(t,d,NEAR2);v,p=cam(im,*keys(t,[(c['press'],(178,236,1.16)),(c['n1'],(186,250,1.26)),(c['move'],(170,262,1.12)),(c['fine'],(172,250,1.14)),(c['go'],(190,240,1.34))]));x,y=p(*d['sh'])
        if t<c['move']+.02:
            q=t-c['press'];pr=ss(q,.08,.30)*(1-.35*ss(q,.42,.56)+.35*ss(q,.62,.76))*(1-ss(t,c['move']-.18,c['move']));handat(v,lp(x+150,x+10,ss(q,.0,.26))+150*ss(t,c['move']-.18,c['move'])+3-3*pr,lp(y+70,y+4,ss(q,0,.26))+2*pr,.80)
            if pr>.6:rings(v,x+6,y+2,t,(255,244,214),20,2.2)
        lab(c['press']+.03,c['move']-.04,'PRESS ON IT','NOTHING' if t>c['n1'] else '',None,GRN);lab(c['move']+.02,c['fine']-.04,'MOVE IT','NOTHING' if t>c['n2'] else '',None,GRN);lab(c['fine']+.02,c['go']-.04,'THAT SHOULDER','IS FINE',None,GRN)
        ty=100
        if c['n1']<t<c['move']:tick(v,224,ty,t-c['n1'])
        if c['n2']<t<c['fine']:tick(v,224,ty,t-c['n2'])
        if t>c['fine']+.12:tick(v,224,ty,t-c['fine']-.12,1.25)
    elif t<c['soft']:
        w=ss(t,c['under']-.05,c['under']+.55);im=torso(t,w);xs,ys=LX(.092),LY(.392)
        if t>c['sits']-.1:
            fl=(t*4)%1<.6;im[_e&(np.hypot(xL-xs,(yL-ys)*.92)<84*w)]=(255,226,120) if fl else (220,120,160)
        v,p=cam(im,*keys(t,[(c['go'],(LX(.085),LY(.66),1.02)),(c['under']-.1,(LX(.090),LY(.45),1.16)),(c['under']+.4,(LX(.090),LY(.395),1.28)),(c['sits'],(LX(.088),LY(.385),1.42)),(c['soft'],(LX(.088),LY(.375),1.62))]))
        if t<c['under']-.05:
            for i in range(3):y=150+i*34+int(24*((t*2.4)%1));P=np.array([(-16,-9),(0,5),(16,-9),(16,-1),(0,13),(-16,-1)])+[196,y];cv2.fillPoly(v,[P],(255,226,110));cv2.polylines(v,[P],True,(40,20,10),2)
        lab(c['go']+.02,c['under']-.03,'GO LOWER','',None,BLU);lab(c['under']+.02,c['soft']-.05,'UNDER THOSE RIBS','SITS THE SPLEEN' if t>c['sits'] else '',p(LX(.090),LY(.375)) if t>c['sits']+.0 else None,GOLD)
    elif t<c['fall']:
        w=ss(t,c['pack']-.06,c['pack']+.22);im=bigf(t,0,0,w);v,p=cam(im,*keys(t,[(c['soft'],(160,246,1.12)),(c['pack'],(158,232,1.16)),(c['fall'],(152,206,1.46))]));lab(c['soft']+.02,c['pack']-.03,'IT\'S SOFT','',None,GOLD);lab(c['pack']+.02,c['fall']-.05,'PACKED','WITH BLOOD',None,RED)
    elif t<c['creep']:
        k=ss(t,c['tore']-.04,c['tore']+.30);im=bigf(t,k,0,0,ss(t,c['leak']-.05,c['leak']+.5));sx,sy=shake(t-c['tore'],5) if t>c['tore'] else (0,0);v,p=cam(im,*add3(keys(t,[(c['fall'],(158,244,1.14)),(c['tore'],(154,232,1.20)),(c['leak'],(158,216,1.30)),(c['creep'],(160,196,1.36))]),(sx,sy,0)));lab(c['fall']+.02,c['leak']-.04,'THE FALL','TORE IT',None,RED);lab(c['leak']+.02,c['creep']-.05,'NOW IT LEAKS','',None,RED)
    elif t<c['strange']:
        pool=.08+.92*ss(t,c['creep']+.35,c['sheet']-.1);br=((t-c['sheet'])/1.85)%1 if t>=c['sheet'] and t<c['irr'] else (t*.18)%1*0;ir=ss(t,c['irr']-.02,c['irr']+.25)
        im,f=closef(t,br,pool,1.,ir,strm=ss(t,c['creep']-.4,c['creep']+.6));v,p=cam(im,*keys(t,[(c['creep'],(160,236,1.24)),(c['coll'],(166,200,1.30)),(c['sheet'],(166,190,1.30)),(c['irr'],(158,206,1.14)),(c['strange'],(170,186,1.44))]));q=f['e'];q=q[np.argmin(np.abs(q[:,0]-150))];pt=p(150,q[1])
        if c['sheet']<=t<c['irr']:
            s=1 if br<.5 else -1;a=int(8*math.sin(t*9))
            for xx in(92,196):x,y=p(xx,100);y+=a//2;P=np.array([(-9,0),(9,0),(0,14)],float)*[1,s]+[x,y];cv2.fillPoly(v,[P.astype(np.int32)],(120,220,240));cv2.polylines(v,[P.astype(np.int32)],True,(14,30,44),2)
        lab(c['creep']+.02,c['coll']-.03,'THE BLOOD','CREEPS UP',None,RED);lab(c['coll']+.02,c['sheet']-.05,'COLLECTS UNDER','THE DIAPHRAGM',pt,RED);lab(c['sheet']+.02,c['irr']-.05,'THE MUSCLE SHE','BREATHES WITH',pt,BLU);lab(c['irr']+.02,c['strange']-.05,'BLOOD','IRRITATES IT',None,GOLD)
    elif t<c['brain']:
        dm=(LX(.075),LY(.44));N=(LX(.050),LY(.69));ph=0.
        if t<c['call']:
            ph=.03+.10*ss(t,c['strange']+.2,c['nerve'])+.16*ss(t,c['nerve']+.1,c['neck']-.1)+.71*ss(t,c['neck']-.05,c['neck']+.75);sh=ss(t,c['same']+.95,c['tip']+.35);hb=ss(t,c['neck']+.6,c['neck']+.85);im=inside(t,(t*.35)%1,ph,sh,.7*(1-ss(t,c['nerve'],c['nerve']+.5)),1.,hb)
            if t<c['neck']+.8:q=PH[int(cl(ph)*(len(PH)-1))];glow(im,q[0],q[1],20,(255,230,130),.9);cv2.circle(im,(int(q[0]),int(q[1])),4,(255,252,226),-1)
            if t>c['tip']:q=SH[-1];glow(im,q[0]+6,q[1],30,(255,110,70),.8);
            v,p=cam(im,*keys(t,[(c['strange'],(LX(.070),LY(.44),1.55)),(c['nerve'],(LX(.062),LY(.445),1.50)),(c['neck'],(LX(.060),LY(.47),1.44)),(c['neck']+.8,(LX(.052),LY(.655),1.46)),(c['same']+.4,(LX(.050),LY(.665),1.60)),(c['tip'],(LX(.095),LY(.645),1.46)),(c['call'],(LX(.085),LY(.600),1.16))]))
            if t>c['tip']-.02:q=p(*SH[-1]);rings(v,q[0]+5,q[1],t,(255,130,90),28,1.4)
            lab(c['strange']+.02,c['nerve']-.04,'HERE\'S THE','STRANGE PART',None,GOLD);lab(c['nerve']+.02,c['neck']-.04,'ITS NERVE ISN\'T','FROM THE BELLY',p(*PH[int(ph*(len(PH)-1))]),GOLD);lab(c['neck']+.02,c['same']-.04,'IT COMES FROM','THE NECK',p(*HUBP) if t>c['neck']+.6 else None,GOLD);lab(c['same']+.02,c['call']-.04,'THE SAME SPOT','HEARS THE TIP' if t<c['tip'] else 'HEARS HER SHOULDER',None,GOLD) if 0 else lab(c['same']+.02,c['call']-.04,'SAME SPOT HEARS','THE SHOULDER TIP',None,GOLD)
        else:
            q=(t-c['call']-.12)/1.05;im=inside(t,(t*.35)%1,1.,1.,1.,1.,1.);puls(im,PH,q);puls(im,PH,q-.18)
            if q>1:
                r=cl((q-1)/.45);a=np.array([(HUBP[0],HUBP[1]),(LX(.0),LY(.72)),(LX(0),LY(.80))]);P=bez([a[0],a[1],a[1],a[2]],40);puls(im,P,r)
            if (t*6)%1<.55:glow(im,*HUBP,36,(255,240,150),.6*(q>.85))
            v,p=cam(im,*keys(t,[(c['call'],(LX(.080),LY(.52),1.18)),(c['call']+.6,(LX(.066),LY(.58),1.24)),(c['brain'],(LX(.030),LY(.72),1.32))]));lab(c['call']+.02,c['brain']-.04,'A CALL COMES IN','ON THAT LINE',None,GOLD)
    elif t<c['xr']:
        im=board(t);v,p=cam(im,150,262,1.12 if t<c['guess'] else 1.12+.05*math.exp(-(t-c['guess'])*6));lab(c['brain']+.02,c['xr']-.05,'THE BRAIN GUESSES','',None,RED,72)
        if t>c['guess']:x,y=p(162,384);cv2.rectangle(v,(int(p(66,0)[0])-3,y-20),(int(p(258,0)[0])+3,y+20),(255,70,70) if (t*5)%1<.65 else (255,190,120),3)
    elif t<c['check']:
        im=gal(t);v,p=cam(im,*keys(t,[(c['xr'],(150,248,1.11)),(c['wrong'],(150,244,1.14)),(c['check'],(150,240,1.18))]))
        if t<c['get']+.0:b=card(v,t-c['xr']-.02,'X-RAY THE','SHOULDER',276);
        else:
            b=card(v,9,'X-RAY THE','SHOULDER',276)
            if t>c['wrong']:cross(v,t-c['wrong'],*b)
        lab(c['get']+.02,c['wrong']-.04,'A BEAUTIFUL','PICTURE',None,GOLD);lab(c['wrong']+.02,c['check']-.05,'OF THE','WRONG PLACE',None,RED)
    elif t<c['crash']:
        im=wardf(t,'pulse',t>c['pres']+.2);q=np.array(LCD).mean(0);v,p=cam(im,*keys(t,[(c['check'],(150,246,1.12)),(c['pres'],(172,224,1.22)),(c['crash'],(190,206,1.36))]));lab(c['check']+.02,c['crash']-.05,'CHECK HER PULSE','AND PRESSURE' if t>c['pres'] else '',None,BLU)
    elif t<c['us'] or c['steady']<=t<c['ct']:
        a=0 if t<c['us'] else 1;q=t-(c['crash'] if a==0 else c['steady']);im=doors(t,a,q);x=83 if a==0 else 217;v,p=cam(im,*keys(q,[(0,(150,256,1.12)),(.22,(150,256,1.14)),(.62,(x,272,1.55))]));lab((c['crash'] if a==0 else c['steady'])+.02,(c['us'] if a==0 else c['ct'])-.04,'IS SHE CRASHING?' if a==0 else 'OR IS SHE STEADY?','',None,RED if a==0 else GRN)
    elif t<c['surg']:
        im,pt=usf(t);v,p=cam(im,*keys(t,[(c['us'],(150,262,1.12)),(c['full'],(150,256,1.14)),(c['surg'],(140,262,1.34))]));lab(c['us']+.02,c['full']-.04,'ULTRASOUND','THE BELLY',None,BLU);lab(c['full']+.02,c['surg']-.05,'FULL OF BLOOD?','',p(*pt),RED)
    elif t<c['steady']:
        im=OTI.copy();
        for x,y in((67,72),(208,46)):glow(im,x,y+6,64+3*math.sin(t*7+x),(255,250,214),.45)
        v,p=cam(im,*keys(t,[(c['surg'],(150,214,1.11)),(c['steady'],(150,262,1.26))]));lab(c['surg']+.02,c['steady']-.05,'STRAIGHT','TO SURGERY',None,RED)
    elif t<c['many']:
        im,pt=ctf(t);v,p=cam(im,*keys(t,[(c['ct'],(150,250,1.12)),(c['many'],(170,262,1.36))]));lab(c['ct']+.02,c['many']-.05,'A CT SCAN','FINDS THE TEAR',p(*pt),GRN)
    elif t<c['keep']:
        h=ss(t,c['many']+.25,c['keep']-.25);im=bigf(t,1.,h,0,0,.8);v,p=cam(im,*keys(t,[(c['many'],(158,232,1.24)),(c['keep'],(156,222,1.38))]))
        if t>c['knife']-.05:q=t-c['knife'];scalp(v,int(lp(300,200,ss(q,-.05,.12))),286,q-.16)
        lab(c['many']+.02,c['keep']-.05,'MANY HEAL','WITHOUT A KNIFE' if t>c['knife'] else 'ON THEIR OWN' if 0 else '',None,GRN)
    elif t<c['she']:
        im=wardf(t,'watch_b' if (t%1.3)>1.15 else 'watch_a',False);v,p=cam(im,*keys(t,[(c['keep'],(150,250,1.14)),(c['she'],(134,254,1.22))]));lab(c['keep']+.02,c['she']-.05,'IF YOU KEEP','WATCHING',None,GRN)
    elif t<c['look']:
        d=MED[6] if (t%1.4)>1.28 else MED[5];im,dy=near(t,d);v,p=cam(im,*keys(t,[(c['she'],(150,236,1.14)),(c['look'],(172,232,1.34))]));x,y=p(*d['sh']);glow(v,x+6,y-2,40,(255,70,50),.55+.2*math.sin(t*9));rings(v,x+6,y-2,t,(255,110,80),34,1.2);lab(c['she']+.02,c['look']-.05,'SHE POINTS TO','HER SHOULDER',None,RED)
    else:
        w=ss(t,c['look']+.25,c['look']+.70);im=torso(t,w);xs,ys=LX(.092),LY(.392);
        if w>.5:im[_e&(np.hypot(xL-xs,(yL-ys)*.92)<84*w)]=(255,90,90) if (t*4)%1<.6 else (255,226,120)
        v,p=cam(im,*keys(t,[(c['look'],(LX(.085),LY(.64),1.04)),(c['look']+.6,(LX(.090),LY(.41),1.36)),(DUR,(LX(.088),LY(.385),1.5))]));lab(c['look']+.02,LOOP-.05,'YOU LOOK','UNDER HER RIBS',p(xs,ys) if w>.9 else None,GOLD)
    if .7<lost(t) and c['crash']<=t<c['steady']:edge(v,(150,14,30))
    for a,k in L:
        if len(a)==7:LB(v,t,a[0],a[1],a[2],a[3],a[4],a[5],a[6])
        else:LB(v,t,*a)
    hud(v,t);return cuts(v,t,C,CUT+[LOOP])
if __name__=='__main__':
    if sys.argv[1]=='time':
        import time
        for x in np.linspace(.1,DUR-.1,24):a=time.time();frame(x);print(round(x,1),int((time.time()-a)*1000),end=' | ')
    else:main('borrowedache',frame,DUR,sys.argv)
