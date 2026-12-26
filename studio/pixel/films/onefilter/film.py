"""No spleen since 19: the missing filter, the slippery coats, and one fever that cannot wait"""
import sys;sys.path[:0]=['/home/claude/px/vid/onefilter','/home/claude/px']
from scen import *
C,DUR=cues('onefilter',dict(nin=('at 19',0,-.06),now=('hes 45',0,-.06),ton=('and tonight',0,-.05),cant=('cant he',0,-.06),back=('go back',0,-.06),filt=('the spleen is',0,-.06),runs=('blood runs',0,-.10),cat=('and it catches',0,-.06),some=('some germs',0,-.06),coat=('slippery',0,-.20),white=('white cells',0,-.08),slide=('and slide',0,.02),was=('the spleen was',0,-.06),yrs=('for 26',0,-.03),wrong=('the wrong germ',0,-.06),here=('tonight its',0,-.06),two=('becomes two',0,.10),four=('become four',0,.10),noth=('and nothing',0,-.06),ten=('at 10',0,-.05),morn=('by morning',0,.02),life=('and that risk',0,-.08),bed=('so he',0,-.06),takes=('he takes',0,-.06),keeps=('keeps at home',0,-.12),goes=('and goes',0,-.06),no=('no tablets',0,-.08),go=('just go',0,-.07),btw=('between',0,-.08),vac=('vaccines',0,-.08),daily=('and a daily',0,.0),ifd=('if his',0,-.05),scar=('his scar',0,-.05),gap=('the gap',0,-.08)),tail=1.05)
c=C;SIT,TOP,ORB,CAR,PIC,HD,PRO,SPL=pk('sit'),pk('top'),pk('orb'),pk('car'),pk('pic'),pk('hand')['palm'],pk('prop'),pk('spl');mix=lambda o,n,w:u8(o['n'].astype(float)*n+o['w']*w)
def night(a,o,x0=0):
    z=o['sky'];yy=np.mgrid[0:a.shape[0],0:a.shape[1]][0];s=rp(.2+.5*yy/520.,'0a0e2c 141c4c 22306c 34488c 4c64a4');a[z]=s[z];return a
ON=[night(mix(o,.86,.60),o) for o in SIT];OFF=[night(mix(o,.62,.03),o) for o in SIT];TON=[night(mix(o,.62,.55),o) for o in TOP];TDY=[night(u8(mix(o,1.12,.10)*np.array([1.04,1.02,.92])),o) for o in TOP]
for a,o in zip(ON,SIT):a[o['shade']]=u8(a[o['shade']]*1.0+np.array([52,36,6]))
RBG=blur(ON[0],(0,10,210,360),(.80,.72,.66));NBG_=blur(OFF[0],(0,10,210,360),(.62,.66,.86));DAWN=blur(TDY[2],(20,0,280,480),(.78,.72,.80));DAY=rp(.50+.10*nz(30,3)+.26*np.exp(-(((X-70)/170)**2+((Y-90)/200)**2)),'16342e 245046 3a7060 58927c 7eb298 a8d0b4 d2e8cc')
DEEP=rp(.24+.09*nz(26,8)+.40*np.exp(-(((X-150)/130)**2+((Y-230)/170)**2)),'060a1e 0c1434 14204e 1e306a 2c4486 3e5ca0');DEEP2=rp(.24+.09*nz(26,9)+.40*np.exp(-(((X-140)/130)**2+((Y-220)/170)**2)),'04161a 0a262c 123a40 1e5254 2e6e6a 468c82')
def wood():
    n=nz(26,5,.10);v=.46+.10*np.sin(Y/3.0+4*n)+.10*n+.30*np.exp(-(((X-60)/150)**2+((Y-130)/190)**2))-.10*(np.abs((Y%128)-2)<2);return rp(v,'1c0c10 34181a 542a22 7a432c a2633c c48852 e2b272 f6d8a2')
WOOD=wood()
# ---------------------------------------------------------------- him, seen through
SXR=SIT[0]['x']
def bones(im,x,k,liver=1.,off=0):
    """k 0..1 dithers the skeleton in; returns nothing"""
    if k<=0:return
    B=bt(*im.shape[:2])<k
    for n,mu in(('liver',.62),('bone',.92)):
        if n=='liver' and not liver:continue
        m=x[n]['m']&B;im[m]=u8(x[n]['im'][m]*mu)
def gapp(im,x,t,k,full=0.,w=2):
    """the empty place: dark hole, dotted pink rim, or the spleen itself coming back (full)"""
    s,b=x['spleen'],x['bone'];m=s['m'];B=bt(*im.shape[:2])
    if k>0:
        q=m&(B<k);im[q]=(26,6,34);r=b['m']&m&(b['z']>s['z'])&(B<k*.85);im[r]=u8(b['im'][r]*.50+np.array([40,6,34]))
        if full>0:q=m&~(b['m']&(b['z']>s['z']))&(B<full);im[q]=s['im'][q]
        ys,xs=np.nonzero(m);glow(im,xs.mean(),ys.mean(),(ys.max()-ys.min())*(.9+.1*sin(t*6)),.42*k*(1-full*.6),PNK);dash(im,m,t,(255,190,226) if full<.5 else (255,236,250),w)
def roomx(t,i,lamp,xk,z):
    """bedroom frame: lamp 1 on 0 off (one smooth fall), xk = how much we see through him"""
    a,b=ON[i],OFF[i];im=a.copy() if lamp>=1 else b.copy() if lamp<=0 else u8(a*lamp+b.astype(float)*(1-lamp))
    if lamp>.02:x,y=SIT[i]['pt'][1];glow(im,x,y,96,.30*lamp,(255,206,120))
    if xk>0:bones(im,SXR,xk);gapp(im,SXR,t,xk,w=2)
    return im
def shiver(t,a=1.):return a*(1.1*sin(t*43)+.7*sin(t*61))
def hook(t):
    i=1 if (t<.30 and int(t*22)%2) or (t>.45 and int(t*15)%5==0) else 0;L=1-ss(t,.28,.44);k=ss(t,.42,.85);im=roomx(t,i,L,k if i==0 else k,1)
    return vE(im,key(t,[(0,208),(.30,210),(1.1,292)]),key(t,[(0,256),(.3,250),(1.1,190)]),key(t,[(0,.94),(.3,.98),(1.15,2.1),(2.,2.25)]),(shiver(t,.8),0))
def photo(t):
    q=t-c['nin'];im=WOOD.copy();x0,y0=150,232;a=-5+4*(1-ss(q,0,.25));z=np.zeros((372,320,3),np.uint8);z[:]=(70,34,24);z[4:-4,4:-4]=(206,150,70);z[8:-8,8:-8]=(150,96,40);z[16:-16,16:-16]=INK;h,w=PIC['m'].shape;P=rp(.45+.30*np.linspace(1,0,336)[:,None]+.1*cv2.resize(nz(16,3),(284,336)),'2c6a86 4a92a8 7cbac4 b4dcd8 e8f2e0');y=336-h;y=max(0,y);m=np.zeros((336,284),bool);m[y:,12:12+w]=PIC['m'];P[y:,12:12+w][PIC['m']]=PIC['im'][PIC['m']];z[18:-18,18:-18]=P;q_=(np.mgrid[0:336,0:284].sum(0)%230)<16;z[18:-18,18:-18][q_]=u8(z[18:-18,18:-18][q_]*.8+50)
    k=put(im,z,np.ones(z.shape[:2],bool),x0+8,y0+10,.72,a);im[:]=WOOD;k=k;im[k]=(im[k]*.4).astype(np.uint8);put(im,z,np.ones(z.shape[:2],bool),x0,y0-10,.72,a);return vE(im,150,250-6*q,1.16+.10*q)
def faceN(t):
    q=t-c['now'];hot=ss(t,c['ton'],c['ton']+.8);sh_=shiver(t,.9*hot);bl=.06 if .62<q<.72 or 1.95<q<2.05 else 1.;im=him(RBG,'bust',150+sh_,310,.92,(1.0+.06*hot,.92-.10*hot,.84-.12*hot),open=(bl*(1-.35*hot),)*2,brow=(.1+.4*hot,)*2,worry=.8*hot,mouth=.18*hot*(.5+.5*sin(t*22)))
    v,p=vE(im,150-14*hot,key(t,[(c['now'],270),(c['cant'],236)]),key(t,[(c['now'],1.12),(c['cant'],1.32)]));
    if hot>0:sweat(v,lambda x,y:p(x,y+216),t,int(16*hot));thermo(v,int(lp(-40,36,ss(t,c['ton'],c['ton']+.25))),232,lp(.25,.90,ss(t,c['ton']+.2,c['cant']-.15)),150)
    return v,p
def topv(t,i,z0,z1,a,b,day=0.,dx=0.):q=ss(t,a,b);im=TDY[i] if day else TON[i];return vE(im,150+dx,lp(250,190,q),lp(z0,z1,q))
def orbit(t,u,k,full,z,cy=300,cx=None,liver=1,scar=0.,dim=.44,bg=None):
    o=ORB[int(cl(u,0,.999)*12)];im=(DEEP if bg is None else bg).copy();m=o['m'];e=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[e]=(120,190,236) if dim<.8 else INK;im[m]=u8(o['im'][m]*np.array([dim*.8,dim*.95,dim*1.15] if dim<.8 else [1,.98,.92]))
    bones(im,o['x'],k,liver);gapp(im,o['x'],t,k,full,3)
    if scar>0:
        S=o['scar'];n=int(len(S)*cl(scar));p=[np.round(S[:n]+np.stack([.8*np.sin(np.arange(n)*.9),0*np.arange(n)],1)).astype(np.int32)]
        if n>1:
            for w,cc in((5,(92,128,142)),(3,(176,206,212))):
                l=np.zeros(m.shape,np.uint8);cv2.polylines(l,p,False,1,w);q=(l>0)&m&(bt(H,W)<(.75 if w>3 else .85));im[q]=cc
            for x,y in S[:n:3]:im[int(y),int(x)-4:int(x)+5:2]=(196,220,224)
    s=o['x']['spleen']['m'];ys,xs=np.nonzero(s);return vE(im,(xs.mean() if cx is None else cx),cy,z),(xs.mean(),ys.mean())
def spleenv(t):
    q=t-c['filt'];o=SPL[int(q*7)%8];im=DEEP2.copy();s=np.roll(o['m'],(10,9),(0,1))&~o['m'];im[s]=(im[s]*.5).astype(np.uint8);e=cv2.dilate(o['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[o['m']]=o['im'][o['m']];P=o['path']
    for i in range(16):
        u=(q*.75+i/16)%1;j=int(u*86);x,y=P[j];paste(im,red(6,i%4,i*40) if i%4 else gm(5,i*30),x,y+3*sin(i*2),1)
    r=lp(0,330,ss(t,c['runs']-.42,c['runs']+.02)**1.6);cx,cy=186,330
    if r>2:
        z=sieve(t);d=np.hypot(X-cx,Y-cy)+min(4,r*.06)*np.sin(np.arctan2(Y-cy,X-cx)*7);k=d<r;im[k]=z[k];im[(d>=r)&(d<r+5)]=(255,196,226);im[(d>=r+5)&(d<r+7)]=INK
    return vE(im,lp(150,160,ss(q,0,1.2)),lp(330,312,ss(q,0,1.2)),lp(1.0,1.18,ss(q,0,1.3)))
def coatv(t):
    q=t-c['some'];k=ss(t,c['coat'],c['coat']+.45);im=DEEP.copy()
    for i in range(7):paste(im,red(12+i%4*2,i%4,i*30+t*20),(i*61+t*24)%360-30,(i*97)%430+30+6*sin(t+i),.8)
    R=52+2*sin(t*5)*k+3*math.exp(-max(0,t-c['coat']-.45)*5)*sin((t-c['coat'])*30)*(t>c['coat']+.4);paste(im,gm(R,24+7*sin(t*1.7),k),150+3*sin(t*2),218+4*sin(t*2.6),1,12)
    g=(t-c['coat']-.5)/.5
    if 0<g<1:
        d=(X+Y*.6)-lp(110,420,g);z=(np.abs(d)<9)&(np.hypot(X-150,Y-218)<104)&(BB<.7);c_=np.all(im!=DEEP,-1);im[z&c_]=u8(im[z&c_]*.4+160)
    return vE(im,150,226,lp(1.16,1.34,ss(q,0,1.7)))
def grab(t):
    q=t-c['white'];im=DEEP2.copy()
    for i in range(6):paste(im,red(11+i%4*2,i%4,i*30+t*20),(i*71+t*30)%360-30,(i*113)%440+20,.7)
    s=t-c['slide'];g=ss(q,.10,.55);off=ss(s,0,.40);wx,wy=212+6*sin(t*2),296;gx=lp(118,40,off)+(0 if off==0 else -30*ss(s,.4,1.2));gy=lp(196,104,off)+4*sin(t*5)-16*ss(s,.4,1.2);tr=2.5*sin(t*38)*(g>.95)*(off==0);sq=math.exp(-max(0,s)*5) if s>0 else 0
    # two arms close round it, then snap shut on nothing
    A1=[(lp(wx-30,176,g),lp(wy-60,130,g)),(lp(wx-40,lp(96,150,off),g),lp(wy-40,lp(116,176,off),g))];A2=[(lp(wx-60,130,g),lp(wy+10,300,g)),(lp(wx-60,lp(58,130,off),g),lp(wy-6,lp(226,214,off),g))]
    wcell(im,wx,wy,58,t,[A1]);paste(im,gm(38,-38+tr*2+40*off+t*20*(off>0),1),gx+tr,gy,1,8);
    if 0<s<.6:
        for i in range(5):a=-2.4+.25*(i-2);r0=54+30*s;cv2.line(im,(int(gx-cos(a)*r0),int(gy-sin(a)*r0)),(int(gx-cos(a)*(r0+26)),int(gy-sin(a)*(r0+26))),(214,255,244),2)
    fx=im.copy();wcell(fx,wx,wy,58,t,[A2]);im=fx
    if off>0:
        for i in range(8):u=(s*1.4+i*.11);x=lp(118,60,i/8)+6*sin(i*3);y=lp(206,130,i/8)+60*u*u;cv2.circle(im,(int(x),int(y)),3,INK,-1);cv2.circle(im,(int(x),int(y)),2,(150,240,224),-1)
    return vE(im,key(t,[(c['white'],168),(c['slide'],140),(c['was'],128)]),220,key(t,[(c['white'],1.14),(c['slide'],1.34),(c['was'],1.22)]),(3*sq*sin(t*50),0))
def tonight(t):
    v0=stream(t);q=t-c['here'];T=(c['two'],c['four'],c['noth']+.10,c['noth']+.62);x=key(t,[(c['here'],-40),(c['here']+.45,150)])
    n=ss(t,c['noth']-.05,c['noth']+.4)
    
    if t<T[0]:paste(v0,gm(27+3*sin(q*6)*(q>.4),20+8*sin(t*2.3)+(1-ss(q,0,.45))*90),x+3*sin(t*1.9),250+3*cos(t*1.6),1,6)
    else:double(v0,t,T,150,lp(250,232,ss(t,T[0],T[2])))
    return vE(v0,150,key(t,[(c['two'],254),(c['noth'],262)]),key(t,[(c['here'],1.45),(c['two'],1.42),(c['two']+.4,1.22),(c['ten'],1.12)]))
_s=SPL[0]['m'].copy();_e=np.all(np.abs(SPL[0]['im'].astype(int)-SPL[0]['im'].astype(int))==0,-1);_o=ORB[0]['x']['spleen']['m'];ys,xs=np.nonzero(_o);_c=_o[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8);GM=np.zeros((H,W),np.uint8);GM[84:424,20:280]=cv2.GaussianBlur(cv2.resize(_c*255,(260,340),interpolation=cv2.INTER_LINEAR),(0,0),7)>127;_d=cv2.distanceTransform(GM,cv2.DIST_L2,5);GMO=(_d>0)&(_d<5);GMI=(_d>1)&(_d<4)
def flood(t,k):
    im=stream(t,60,14);r=np.random.default_rng(12)
    for i in range(int(64*k)):x,y=r.uniform(0,370),r.uniform(80,440);paste(im,gm(11+i%4,i*37+t*20*(1 if i%2 else -1)),(x+t*50*(1+.3*(i%3)))%370-35,y+4*sin(t*2+i),1,3)
    return im
def shock(t):
    q=t-c['morn'];f=ss(q,.0,.9);im=him(DAWN,'bust',150+.6*sin(t*31),300,.92,(lp(1,.80,f),lp(.92,.86,f),lp(.86,.94,f)),open=(lp(.6,.26,f),)*2,brow=(.5,.5),worry=1.,mouth=.25+.1*sin(t*9));v,p=vE(im,150,250-14*f,1.18+.12*f);sweat(v,lambda x,y:p(x,y+206),t,18);return v,p
def tline(v,t):
    """his risk line: from 19, past 45, and on"""
    q=t-c['life'];y=322;x1=int(lp(26,240,ss(q,.05,.75)));cv2.line(v,(22,y),(x1,y),INK,13);cv2.line(v,(24,y),(x1,y),(255,90,110),8);cv2.line(v,(24,y-2),(x1,y-2),(255,170,176),2);cv2.fillPoly(v,[np.array([(x1,y-13),(x1+16,y),(x1,y+13)])],(255,90,110))
    for x,n in((36,'19'),(134,'45')):
        if x1>x:cv2.circle(v,(x,y),8,INK,-1);cv2.circle(v,(x,y),6,(255,244,220),-1);txt(v,(x+1,y-23),n,VT(32),(255,244,220),'mm',INK)
def tablet(t,empty=False):
    q=t-(c['no'] if empty else c['takes']);im=WOOD.copy();b=PRO['box'][1 if empty else 0];g=ss(q,.0,.22)
    if not empty:
        k=put(im,b['im'],b['m'],lp(360,206,g)+5,98,.92,-4,.0) if 0 else None;put(im,b['im']//3,b['m'],lp(380,196,g)+7,104,.92,-6);put(im,b['im'],b['m'],lp(380,196,g),96,.92,-6);x,y=lp(380,196,g),96
        l=np.zeros((40,170,3),np.uint8);lm=np.zeros((40,170),np.uint8);I=np.zeros((40,170,3),np.uint8);txt(I,(85,20),'ANTIBIOTIC',VT(32),(255,255,255),'mm');lm=I.max(-1)>120;l[:]=(16,96,80);put(im,l,lm,x-6,y+2,1.,-3)
    h=PRO['t1'][0];y0=lp(560,300,ss(q,.05,.32));put(im,HD['im']//3,HD['m'],158,y0+10,.80,4);put(im,HD['im'],HD['m'],150,y0,.80,4);tx,ty=142,y0+14
    if empty:
        r=20;k=(np.abs(np.hypot(X-tx,Y-ty)-r)<1.6)&(((np.arctan2(Y-ty,X-tx)*6/pi+t*2)%1)<.6);im[k]=(255,246,226)
    else:
        f=ss(q,.38,.56);yy=lp(ty-170,ty,f*f);s=(np.hypot(X-tx-4,(Y-ty-5))<20*f)&(BB<.7);im[s]=(im[s]*.6).astype(np.uint8);put(im,h['im'],h['m'],tx,yy-(6*sin(pi*cl((q-.56)/.12)) if q>.56 else 0),.62)
    return vE(im,150,lp(236,250,ss(q,0,1.2)),lp(1.12,1.22,ss(q,0,1.4)))
def carv(t):
    q=t-c['goes'];o=CAR[1 if .75<q<.88 else 0];a=mix(o,.95,.42);m=~o['sky'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];bg=rp(.10+.34*yy/300.+.05*cv2.resize(nz(18,4),(w,h)),'060a20 0c1434 16204c 243268 3a4a84');r=np.random.default_rng(5)
    for i in range(16):                                    # street lamps and windows slide away behind the car
        z=(q*.9+i/16)%1;s=1 if i%2 else -1;x=200+s*(210-170*z);y=150-40*(1-z)+20*z;R=lp(9,2,z);cc=(255,206,120) if i%3 else (255,120,110);cv2.circle(bg,(int(x),int(y)),int(R)+2,tuple(int(k*.4) for k in cc),-1);cv2.circle(bg,(int(x),int(y)),int(R),cc,-1)
    im=bg;im[m]=a[m];u=(q*1.5)%1;y=lp(60,330,u);k=m&(np.abs(yy-y+.12*xx)<16)&(bt(h,w)<.30);im[k]=u8(im[k]*.7+np.array([110,86,44]))   # lamp light runs over the car
    for x,y in o['pt']:glow(im,x,y,46+3*sin(t*20),.85,(255,240,180))
    return vE(im,key(t,[(c['goes'],200),(c['no'],200)]),key(t,[(c['goes'],262),(c['no'],226)]),key(t,[(c['goes'],.94),(c['no'],1.16)]),(.8*sin(t*23),1.6*sin(t*17)))
# ---------------------------------------------------------------- the calm part
def vial(v,x,y,s=1.):
    for g,cc in((2,INK),(0,(196,226,236))):cv2.rectangle(v,(int(x-15*s-g),int(y-14*s-g)),(int(x+15*s+g),int(y+30*s+g)),cc,-1);cv2.rectangle(v,(int(x-9*s-g),int(y-24*s-g)),(int(x+9*s+g),int(y-14*s)),cc,-1)
    cv2.rectangle(v,(int(x-11*s),int(y-36*s)),(int(x+11*s),int(y-24*s)),INK,-1);cv2.rectangle(v,(int(x-9*s),int(y-34*s)),(int(x+9*s),int(y-25*s)),(236,110,90),-1);cv2.rectangle(v,(int(x-15*s),int(y+4*s)),(int(x+15*s),int(y+30*s)),(120,196,226),-1);cv2.rectangle(v,(int(x-15*s),int(y-4*s)),(int(x+15*s),int(y+14*s)),(250,248,240),-1);cv2.rectangle(v,(int(x-15*s),int(y+1*s)),(int(x+15*s),int(y+4*s)),(40,150,130),-1);v[int(y-12*s):int(y+28*s),int(x-12*s):int(x-10*s)]=255
def tick(v,x,y,q,cc=(30,160,110)):
    if q>0:
        for w,k in((8,INK),(4,cc)):
            cv2.line(v,(x,y),(x+6,y+7),k,w)
            if q>.5:cv2.line(v,(x+6,y+7),(x+18,y-9),k,w)
def calm(t):
    if t<c['vac']-.12:
        q=t-c['btw'];v,p=vE(him(DAY,'bust',150,304,.92,(1.04,1.02,.98),open=(.06 if .5<q<.6 else 1.,)*2,brow=(.1,.1),smile=.5),150+16*q,250,1.14+.06*q);thermo(v,40,222,lp(.86,.36,ss(q,.05,.6)),150);return v,p
    v,p=vE(DAY,150+3*sin(t),250,1.12);w=236
    for i,(a,n1_,n2_) in enumerate(((c['vac'],'VACCINES',''),(c['daily'],'DAILY','ANTIBIOTIC'),(c['ifd']+.72,'ALERT','CARD'))):
        q=t-a;y=30+i*110;h=98;x=int(lp(VW+10,17,ss(q,-.12,.12)))
        if q<-.12:continue
        for g,cc in((5,None),(2,INK),(0,(244,238,222))):
            if cc is None:v[y+5:y+h+5,max(0,x+5):min(VW,x+w+5)]=(v[y+5:y+h+5,max(0,x+5):min(VW,x+w+5)]*.55).astype(np.uint8)
            else:cv2.rectangle(v,(x-g,y-g),(x+w+g,y+h+g),cc,-1)
        cv2.rectangle(v,(x+6,y+6),(x+92,y+h-6),((150,206,214),(250,214,150),(196,214,240))[i],-1);X0,Y0=x+49,y+49
        if i==0:
            vial(v,X0-22,Y0+4,.9);z=np.zeros((60,240,3),np.uint8);z[:]=(1,2,3);syringe(z,56,30,ss(q,.2,.9)*.6);m=np.any(z!=(1,2,3),-1);b=np.rot90(cv2.resize(z,(84,24),interpolation=cv2.INTER_NEAREST));mb=np.rot90(cv2.resize(m.astype(np.uint8),(84,24),interpolation=0))>0;paste(v,(b.copy(),mb.copy()),X0+22,Y0)
        elif i==1:
            u=PRO['t1'][0];b=(cv2.resize(u['im'],None,fx=.56,fy=.56,interpolation=0),cv2.resize(u['m'].astype(np.uint8),None,fx=.56,fy=.56,interpolation=0)>0);paste(v,b,X0,Y0-10+2*sin(t*4),1,4)
            for j in range(7):cc=(40,170,120) if q>.25+.08*j else (206,196,176);cv2.rectangle(v,(x+13+j*11,y+76),(x+21+j*11,y+84),INK,-1);cv2.rectangle(v,(x+14+j*11,y+77),(x+20+j*11,y+83),cc,-1)
        else:
            cv2.rectangle(v,(X0-36,Y0-25),(X0+36,Y0+25),INK,-1);cv2.rectangle(v,(X0-34,Y0-23),(X0+34,Y0+23),(250,250,250),-1);cv2.rectangle(v,(X0-34,Y0-23),(X0+34,Y0-12),(214,40,60),-1);txt(v,(X0,Y0+1),'NO',VT(32),(30,20,40),'mm') if 0 else None;b=np.zeros((40,130,3),np.uint8);b[:]=250;txt(b,(65,20),'NO SPLEEN',VT(32),(150,20,40),'mm');paste(v,(cv2.resize(b,(64,24),interpolation=cv2.INTER_AREA),np.ones((24,64),bool)),X0,Y0+5)
        if n2_:txt(v,(x+102,y+36),n1_,VT(32),(30,22,44),'lm');txt(v,(x+102,y+62),n2_,VT(32),(30,22,44),'lm')
        else:txt(v,(x+102,y+49),n1_,VT(32),(30,22,44),'lm')
        if i==0:tick(v,x+212,y+18,(q-.2)/.2)
    return v,p
def last(t):
    q=t-c['scar'];g=ss(t,c['gap']+.05,c['gap']+.45);(v,p),s=orbit(t,.0+.62*ss(t,c['gap'],c['gap']+.8),g,0.,key(t,[(c['scar'],1.14),(c['gap'],1.28),(c['gap']+.8,1.9)]),key(t,[(c['scar'],306),(c['gap'],316),(c['gap']+.7,268)]),key(t,[(c['scar'],138),(c['gap'],136),(c['gap']+.7,176)]),scar=(.3+.7*ss(q,.05,.5)),dim=1. if g<=0 else lp(1.,.44,g),bg=RBG if g<.5 else DEEP);return v,p
END=lambda:DUR-.62
def score(t):
    """how many of 16 lamps, what the clock says, hand angle"""
    a=lambda x:1 if t>=x+.12 else 0;n=2**(a(c['two'])+a(c['four'])+a(c['noth']+.10)+a(c['noth']+.62));n=int(lp(n,26,ss(t,c['morn'],c['morn']+.5))) if t>c['morn'] else n;lab='TONIGHT' if t<c['ten'] else '10 PM' if t<c['morn']-.02 else 'MORNING';ang=key(t,[(c['here'],-2.1),(c['ten'],-pi/3),(c['morn'],-pi/3),(c['morn']+.7,pi*1.06)])
    if t>=c['bed']:lab='10 PM';n=16;ang=-pi/3
    return n,lab,ang
def frame(t):
    p=None;hq=0
    if t<c['nin']:v,p=hook(t);LB(v,t,.04,c['nin']-.04,'A CRASH TOOK','HIS SPLEEN',None,RED)
    elif t<c['now']:v,p=photo(t);LB(v,t,c['nin'],c['now']-.04,'AT 19','',None,AM)
    elif t<c['cant']:v,p=faceN(t);LB(v,t,c['now']+.02,c['ton']-.04,"HE'S 45 NOW",'',None,AM);LB(v,t,c['ton'],c['cant']-.05,'TONIGHT','HE HAS A FEVER',None,RED)
    elif t<c['back']:v,p=topv(t,0,1.14,1.42,c['cant'],c['back']);card(v,t-c['cant']-.12,'CAN HE JUST','SLEEP IT OFF?',300)
    elif t<c['filt']:
        q=t-c['back'];(v,p),s=orbit(t,.02+.80*ss(q,.0,.95),ss(q,-.1,.15),ss(q,.55,1.05),lp(1.25,2.0,ss(q,.1,1.1)),lp(300,270,ss(q,0,1)));LB(v,t,c['back']+.04,c['filt']-.05,'GO BACK TO WHAT','THEY TOOK OUT',None,PNK)
    elif t<c['runs']+.03:v,p=spleenv(t);LB(v,t,c['filt']+.04,c['runs']-.04,'THE SPLEEN','IS A FILTER',None,PNK)
    elif t<c['some']:
        im=sieve(t,1.,t-c['cat']-.1 if t>c['cat'] else None);v,p=vE(im,150,240,key(t,[(c['runs'],1.12),(c['cat'],1.18),(c['some'],1.45)]));LB(v,t,c['runs']+.05,c['cat']-.03,'BLOOD RUNS','THROUGH IT',None,RED);LB(v,t,c['cat'],c['some']-.05,'IT CATCHES GERMS','THE REST MISSES',None,GRN)
    elif t<c['white']:v,p=coatv(t);LB(v,t,c['some']+.05,c['white']-.05,'SOME GERMS WEAR','A SLIPPERY COAT',None,BLU)
    elif t<c['was']:v,p=grab(t);LB(v,t,c['white']+.05,c['slide']-.02,'WHITE CELLS','GRAB THEM...',None,AM);LB(v,t,c['slide']+.02,c['was']-.05,'...AND SLIDE OFF','',None,RED)
    elif t<c['yrs']:
        im=sieve(t+3,1.,1.2+(t-c['was'])*1.1);a,b=KS_[0];v,p=vE(im,a+6*sin(t),b,lp(2.3,1.6,ss(t,c['was'],c['yrs'])));LB(v,t,c['was']+.05,c['yrs']-.05,'THE SPLEEN COULD','HOLD THEM',None,GRN)
    elif t<c['wrong']:
        q=t-c['yrs'];(v,p),s=orbit(t,.15+.60*ss(q,0,2.2),1.,cl(1-q/.35),lp(1.5,1.9,ss(q,0,2.2)),276);n=int(26*ss(q,.05,.95)+.5);stat(v,t,c['yrs'],str(n),'YEARS',(255,150,196));LB(v,t,c['yrs']+.05,c['wrong']-.05,'THAT FILTER HAS','BEEN MISSING',None,PNK)
    elif t<c['here']:v,p=vE(sieve(t,0.),150,240,key(t,[(c['wrong'],1.42),(c['here'],1.14)]));LB(v,t,c['wrong']+.05,c['here']-.05,"THE WRONG GERM","HADN'T COME",None,BLU)
    elif t<c['ten']:v,p=tonight(t);hq=ss(t,c['here'],c['here']+.2);LB(v,t,c['here']+.04,c['two']-.32,"TONIGHT",'IT IS HERE',None,RED);LB(v,t,c['two']-.27,c['four']-.42,'ONE BECOMES TWO','',None,AM);LB(v,t,c['four']-.38,c['noth']-.03,'TWO BECOME FOUR','',None,AM);LB(v,t,c['noth'],c['ten']-.05,'NOTHING STRAINS','THEM OUT',None,RED)
    elif t<c['morn']:q=t-c['ten'];im=ON[3 if int(t*13)%2 else 2];v,p=vE(im,lp(236,262,ss(q,0,1.3)),lp(210,186,ss(q,0,1.3)),lp(1.3,1.6,ss(q,0,1.3)),(shiver(t,1.2),0));hq=1;LB(v,t,c['ten']+.04,c['morn']-.05,'AT 10: IT FEELS','LIKE FLU',None,AM)
    elif t<c['life']:
        if t<c['morn']+.42:v,p=vE(flood(t,.35+.65*ss(t,c['morn'],c['morn']+.35)),150,255,1.14)
        else:v,p=shock(t)
        hq=1;LB(v,t,c['morn']+.05,c['life']-.05,'BY MORNING IT CAN','BE SEPTIC SHOCK',None,RED)
    elif t<c['bed']:q=t-c['life'];(v,p),s=orbit(t,.98-.35*ss(q,0,1.5),1.,0.,lp(1.75,1.55,ss(q,0,1.4)),300,liver=0,bg=DEEP2);tline(v,t);LB(v,t,c['life']+.05,c['bed']-.05,'THE RISK IS THERE','FOR LIFE',None,RED)
    elif t<c['takes']:v,p=topv(t,2,1.12,1.22,c['bed'],c['takes']);b=card(v,t-c['bed']-.02,'SLEEP','IT OFF',268);cross(v,t-c['bed']-.42,*b);hq=1;LB(v,t,c['bed']+.05,c['takes']-.05,"HE DOESN'T",'GO TO BED',None,GRN)
    elif t<c['keeps']:v,p=tablet(t);LB(v,t,c['takes']+.05,c['keeps']-.02,'HE TAKES THE','ANTIBIOTIC',None,GRN)
    elif t<c['goes']:q=t-c['keeps'];v,p=vE(ON[4],270,lp(180,166,ss(q,0,1)),lp(1.55,1.85,ss(q,0,1)),(shiver(t,.5),0));LB(v,t,c['keeps'],c['goes']-.05,'KEPT AT HOME','FOR THIS',None,GRN)
    elif t<c['no']:v,p=carv(t);LB(v,t,c['goes']+.05,c['no']-.05,'STRAIGHT','TO HOSPITAL',None,RED)
    elif t<c['go']:v,p=tablet(t,True);LB(v,t,c['no']+.05,c['go']-.03,'NO TABLETS','AT HOME?',None,AM)
    elif t<c['btw']:q=t-c['go'];v,p=vE(doors(t,float(ss(q,.0,.40))),150,lp(256,276,ss(q,0,.75)),lp(1.12,1.24,ss(q,0,.75)));LB(v,t,c['go'],c['btw']-.05,'JUST GO','',None,RED)
    elif t<c['scar']:v,p=calm(t);LB(v,t,c['btw']+.05,c['ifd']-.05,'BETWEEN FEVERS','',None,GRN);LB(v,t,c['ifd'],c['scar']-.05,'IF HIS DOCTOR','ADVISES IT',None,BLU)
    elif t<END():v,p=last(t);LB(v,t,c['scar']+.05,c['gap']-.05,'HIS SCAR HEALED','LONG AGO',None,GRN);LB(v,t,c['gap'],END()-.04,"THE GAP BEHIND IT","DIDN'T",None,PNK)
    else:q=(t-END())/.62;v,p=vE(roomx(t,1 if int(t*22)%2 and q>.5 else 0,1.,0,1),lp(232,208,ss(q,0,1)),lp(220,256,ss(q,0,1)),lp(1.3,.94,ss(q,0,1)),(shiver(t,.6),0))
    if hq>0:n,l,a=score(t);hud(v,t,n,l,hq,a)
    return cuts(v,t,C,['nin','now','cant','back','filt','some','white','was','yrs','wrong','here','ten','morn','life','bed','takes','keeps','goes','no','go','btw',c['vac']-.12,'scar'])
if __name__=='__main__':main('onefilter',frame,DUR,sys.argv)
