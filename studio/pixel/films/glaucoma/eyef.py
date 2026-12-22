"""Close view of her right eye from the front (nose on the viewer's right), hijab edge at the top and side."""
import os,sys;os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import *
import cv2
from scipy.interpolate import PchipInterpolator as PI
W,H=300,520
SK_=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda ffffff')
HJ=hx('0c1a2c 122840 1a3854 244c6c 306284 40789a 5690b0 74a8c4 98c2d6 c0dce8 e6f4fa')
SC=hx('7a4e54 9c7278 bc989a d4b8b6 e6d2cc f2e6de fbf6f0 ffffff')
IP=hx('140806 2a1008 46200e 683616 8c5020 b0702e d09644 ecc068 fbe6a0 fff8dc')
Yp,Xp=np.mgrid[0:H,0:W].astype(float);BT=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
CX,CY,RI=148,240,48
UP=PI([18,34,60,100,146,190,226,252,272],[262,246,220,199,193,201,222,246,262]);LO=PI([18,34,60,100,146,190,226,252,272],[262,254,272,284,289,284,272,266,262])
xs=np.arange(W);XX=np.clip(xs,34,271);UPx=UP(XX);LOx=LO(XX)
def curve(b,squint=0.):
    up=UPx+(LOx-UPx)*(b*.92+squint*.12);lo=LOx-(LOx-UPx)*(b*.08+squint*.10);return up,lo
def skin():
    h=np.zeros((H,W));g=lambda x,y,a,b:np.exp(-((Xp-x)/a)**2-((Yp-y)/b)**2)
    q=((Xp-148)/150)**2+((Yp-236)/88)**2;h+=44*np.exp(-q**1.25*.95)          # globe under the lids
    h+=26*g(120,118,190,44)+54*g(322,330,58,190)+22*g(60,430,170,90)-10*g(262,262,34,40) # brow ridge, nose, cheek, inner corner
    cre=np.interp(xs,[10,34,70,110,150,190,226,250,276],[232,214,186,171,167,173,190,212,238])[None];d=Yp-cre;h-=5.5*np.exp(-(d/4.2)**2)*np.clip(1-np.abs(Xp-146)/136,0,1)**.4;h+=5*np.exp(-((d+13)/10)**2)
    tr=np.interp(xs,[20,60,110,160,210,262,300],[296,318,330,331,322,298,290])[None];d=Yp-tr;h-=3.4*np.exp(-(d/7)**2)
    tr=np.interp(xs,[20,60,110,160,210,250,300],[284,300,308,309,302,288,276])[None];h-=1.3*np.exp(-((Yp-tr)/2.4)**2)
    for k in range(4):                                                       # outer corner lines
        p=[(30,262+k*4),(14,268+k*11),(-4,268+k*19)];d,_=polyd(Xp,Yp,p);h-=1.0*np.exp(-(d/1.8)**2)
    n1=noise(H,W,1.0,3);n2=noise(H,W,2.4,4);n3=noise(H,W,14,5);h2=h+.09*n1+.13*n2+.5*noise(H,W,5,14)
    gy,gx=np.gradient(h2);nx,ny=-gx,-gy;nn=np.sqrt(nx*nx+ny*ny+1);L=np.array([-.46,-.56,.69]);df=(nx*L[0]+ny*L[1]+L[2])/nn;hh=L+np.array([0,0,1]);hh/=np.linalg.norm(hh);sp=np.clip((nx*hh[0]+ny*hh[1]+hh[2])/nn,0,1)
    v=.10+.66*np.clip(df,0,1)+.16*sp**26+.02*n3;im=ramp(np.clip(v,0,.93),SK_,.8)
    # brow: hundreds of tapered hairs along an arch
    r=np.random.default_rng(6);B=Image_(im);d=B[1]
    for i in range(760):
        u=r.uniform(0,1);x=236-u*204;yc=np.interp(x,[32,70,120,180,236],[138,108,97,105,122]);wd=np.interp(u,[0,.15,.6,1],[9,11,8,2]);o=r.uniform(-1,1);y=yc+o*wd;a=np.interp(u,[0,.25,.6,1],[-1.25,-.65,-.18,.30])+o*.35;l=r.uniform(9,17)*(1-.35*u);ex,ey=x-math.cos(a)*l,y+math.sin(a)*l*.9
        d.line((x,y,ex,ey),fill=[(22,12,14),(38,22,22),(62,38,32)][int(r.integers(0,3)) if o<0 else int(r.integers(0,2))])
    im=np.array(B[0])
    # hijab: folds, hem, shadow on the skin
    edge=PI([0,40,100,170,240,300],[86,60,45,40,46,60])(Xp[0])[None]+0*Yp;ed2=PI([0,60,120,220,340,430,520],[62,36,17,8,13,31,60])(Yp[:,0])[:,None]
    din=np.minimum(Yp-edge,Xp-ed2);sh=(din>0)&(din<16);k=sh&(BT<.75*(1-din/16));im[k]=(im[k]*.50).astype(np.uint8)
    f=(Yp-edge*.9)*.8+18*np.sin(Xp/70+1);g=np.minimum(edge-Yp,99)*0+np.maximum(edge-Yp,ed2-Xp);v=.42+.20*np.sin(g/6.5+.8*np.sin(Xp/45)+.6*np.sin(Yp/60))+.10*np.sin(g/2.9+Xp/60)+.05*n1*.6+.16*((Xp*-.3-Yp*.5)/200+.4)
    w=((Xp.astype(int)+Yp.astype(int))%3==0)*.03;c=ramp(np.clip(v+w,0,.97),HJ,.8);m=g>0;im[m]=c[m];hem=(g>0)&(g<2);im[hem]=(10,16,28);hem=(g>=2)&(g<5);im[hem]=HJ[7];hem=(g>=5)&(g<6);im[hem]=HJ[2];hem=(g>=5.9)&(g<7.4)&(((Xp+Yp).astype(int)%5)<3);im[hem]=HJ[9]
    return im
def Image_(im):
    from PIL import Image,ImageDraw
    I=Image.fromarray(im);return I,ImageDraw.Draw(I)
def vessels():
    """list of (order 0..1, polyline, thick) red vessels running from the corners to the iris"""
    r=np.random.default_rng(12);V=[]
    def walk(x,y,a,l,th,o,dep=0):
        P=[(x,y)]
        for i in range(int(l/4)):
            tx,ty=CX-x,CY-y;ta=math.atan2(ty,tx);da=(ta-a+math.pi)%(2*math.pi)-math.pi;a+=.10*da+r.normal(0,.33);x+=4*math.cos(a);y+=4*math.sin(a);P.append((x,y))
            if math.hypot(x-CX,y-CY)<RI+2:break
            if dep<2 and r.random()<.16:walk(x,y,a+r.choice([-1,1])*r.uniform(.5,1.0),l*r.uniform(.3,.6),0,min(1,o+r.uniform(.05,.3)),dep+1)
        V.append((o,np.array(P),th))
    for i in range(46):
        s=r.random()<.5;y0=r.uniform(222,284);x0=r.uniform(28,44) if s else r.uniform(242,258);walk(x0,y0,0 if s else math.pi,r.uniform(50,110),int(r.random()<.3),r.uniform(0,.9) if i>5 else r.uniform(0,.12))
    for i in range(34):
        a=r.uniform(0,2*math.pi);R0=RI+r.uniform(18,46);walk(CX+R0*math.cos(a),CY+R0*math.sin(a),a+math.pi,34,0,r.uniform(.25,1))
    return V
def sclera():
    """returns [im for red level 0..8]"""
    q=1-((Xp-148)/150)**2-((Yp-236)/86)**2;v=.42+.44*np.sqrt(np.clip(q,0,1))-.10*((Xp-120)/140)-.05*((Yp-240)/50)+.018*noise(H,W,1.2,8);O=[];V=vessels();rr=np.hypot(Xp-CX,Yp-CY)
    for lv in range(9):
        k=lv/8;im=ramp(np.clip(v-.05*k,0,.99),SC,.8).astype(float);p=np.clip((.05+.60*k)*(.55+.45*noise(H,W,9,9)*.5+.5*np.exp(-((rr-RI)/16)**2)),0,.9);m=BT<p;im[m]=im[m]*np.array([1.0,.66,.66])-np.array([4,14,10]);m=BT<np.clip(k*.75*np.exp(-((rr-RI-2)/9)**2),0,1);im[m]=im[m]*np.array([.93,.55,.66]);im=np.clip(im,0,255).astype(np.uint8).copy()
        for o,P,th in V:
            if o<=.03+k*1.02:
                p_=[np.round(P*8).astype(np.int32)]
                if th and k>.4:cv2.polylines(im,p_,False,(226,120,116),3,0,3)
                cv2.polylines(im,p_,False,(196,44,52) if (o<.5 and k>.3) else (214,96,94),1,0,3)
        # caruncle in the inner corner
        d=((Xp-259)/11)**2+((Yp-259)/9)**2;c=d<1;cv=ramp(np.clip(.75-.35*(Xp-255)/12-.3*(Yp-256)/10+.05*noise(H,W,1,3),0,.99),hx('6a1e2a 9a3a42 c25e5e e08a80 f6b8a6 ffe2d2'),.7);im[c]=cv[c];O.append(im)
    return O
NT,NU=512,72
def iristex():
    r=np.random.default_rng(21);T,U=np.meshgrid(np.arange(NT),np.arange(NU)/NU,indexing='xy')
    from scipy.ndimage import gaussian_filter
    f=gaussian_filter(r.standard_normal((NU,NT)),(9,.9),mode=('nearest','wrap'));f/=f.std();g=gaussian_filter(r.standard_normal((NU,NT)),(5,3),mode=('nearest','wrap'));g/=g.std();col=.34+.05*np.interp(np.arange(NT),np.linspace(0,NT,40),np.r_[(x:=r.normal(0,1,39)),x[0]])[None]
    v=.44+.15*f+.05*g+.20*np.exp(-((U-col)/.05)**2)-.16*(U<col-.05)*(1-U)-.38*np.clip((U-.80)/.2,0,1)**1.3+.10*np.exp(-((U-.62)/.16)**2)
    for i in range(15):
        a=r.uniform(0,NT);u0=r.uniform(.42,.66);da=(T-a+NT/2)%NT-NT/2;k=(da/r.uniform(5,9))**2+((U-u0)/r.uniform(.05,.10))**2;v-=.26*np.exp(-k**2)
    return v
IT=iristex()
def iris(im,rp,dx=0.,dy=0.,haze=0.,light=1.,t=0.,win=True):
    """draw iris+pupil in place; rp in px"""
    x0,x1,y0,y1=CX-RI-6,CX+RI+7,CY-RI-6,CY+RI+7;x0+=int(round(dx));x1+=int(round(dx));y0+=int(round(dy));y1+=int(round(dy));X=Xp[y0:y1,x0:x1]-CX-dx;Y=Yp[y0:y1,x0:x1]-CY-dy;R=np.hypot(X,Y);A=((np.arctan2(Y,X)/(2*np.pi))%1)*NT;rq=rp*(1+.012*np.sin(A/NT*2*np.pi*3+.6));u=np.clip((R-rq)/(RI-rq),0,.999);sq=np.clip((rp-16)/30,0,1)
    v=IT[(u*NU).astype(int),A.astype(int)%NT]+.10*sq*np.sin(u*30)*(u>.3)*0+.22*np.exp(-(((X-14)**2+(Y-20)**2)/420.))-.22*np.clip((-Y-18)/30,0,1)-.04;c=ramp(np.clip(v,0,.98),IP,.8);q=im[y0:y1,x0:x1];bt=BT[y0:y1,x0:x1]
    lim=(R>=RI-1)&(R<RI+3.5)&(bt<(RI+3.5-R)/4.5);q[lim]=(58,44,56);m=R<RI;q[m]=c[m];m=R<rq+2.2;q[m]=(30,14,12);m=R<rq;q[m]=(6,5,10)
    if haze>0:hp=ramp(np.clip(haze*(.62-.010*(X+Y*1.2)+.06*np.cos(R/5)),0,.99),hx('060509 121a20 22303a 344852 4a626a 647e84'),.9);m=R<rq;q[m]=hp[m]
    m=(R<rq)&(R>rq-3)&(X+Y>0)&(bt<.4);q[m]=(26,20,34)
    if haze>0:
        k=(R<RI+1)&(R>rq)&(bt<haze*(.34+.10*np.cos(R/9)));q[k]=(q[k]*.42+np.array([186,200,206])*.58).astype(np.uint8)
    # reflections: window with four panes (light on), faint one when dark
    wx,wy=-19,-19
    if light>.5:
        for a in(0,1):
            for b in(0,1):
                xa,ya=wx+a*9+b*1,wy+b*11-a*1;k=(X>=xa-8)&(X<xa)&(Y>=ya-10)&(Y<ya);q[k]=(255,255,255) if not haze or (a+b)==0 else (228,236,240)
        k=(R<RI-4)&(R>RI-8)&(X>12)&(Y>8)&(bt<.5);q[k]=np.clip(q[k].astype(int)+70,0,255)
    else:
        k=((X-wx)/7)**2+((Y-wy)/5)**2<1;q[k]=(96,120,170);k=((X-wx+2)/3)**2+((Y-wy+1)/2)**2<1;q[k]=(170,196,240)
UL=np.random.default_rng(31)
LASH=[(u,UL.uniform(.85,1.15),UL.uniform(-.12,.12)) for u in np.linspace(.035,.94,46)];LASL=[(u,UL.uniform(.7,1.2),UL.uniform(-.2,.2)) for u in np.linspace(.10,.86,30)]
def lashes(im,up,lo,b):
    for u,l,j in LASH:
        x=34+u*232;y=up[int(x)];a=lp_(-2.75,-.75,u)+j;a=lp_(a,-a*.55,b) if b>0 else a;L=(17+15*(1-u)**.7)*l*(.75+.25*np.sin(np.pi*min(1,u*1.3+.2)));p=bez([(x,y),(x+math.cos(a)*L*.55,y+(4 if b<.5 else 2)+math.sin(a)*L*.30),(x+math.cos(a)*L,y+math.sin(a)*L)],8)
        for i in range(7):cv2.line(im,tuple(int(round(v)) for v in p[i]),tuple(int(round(v)) for v in p[i+1]),(14,8,12),2 if i<3 else 1)
    for u,l,j in LASL:
        x=34+u*226;y=lo[int(x)]+3;a=lp_(2.5,.75,u)+j;L=10*l;cv2.line(im,(int(x),int(y)),(int(x+math.cos(a)*L*.8),int(y+math.sin(a)*L)),(52,24,24),1)
def lp_(a,b,k):return a+(b-a)*k
def front(SKIN,SCL,rp=17.,red=0.,haze=0.,blink=0.,squint=0.,dx=0.,dy=0.,light=1.):
    up,lo=curve(blink,squint);m=(Yp>up[None])&(Yp<lo[None])&(Xp>=34)&(Xp<271);im=SKIN.copy();e=SCL[int(round(np.clip(red,0,1)*8))].copy();iris(e,rp,dx,dy,haze,light)
    d=Yp-up[None];k=(d<20)&(BT<.85*(1-d/20));e[k]=(e[k]*.52).astype(np.uint8)
    # tear film on the lower lid
    d2=lo[None]-Yp;k=(d2<3.2)&(d2>1.6)&(BT<.7);e[k]=np.clip(e[k].astype(int)+60,0,255);im[m]=e[m]
    # wet pink lid margin + dark upper lid line
    k=(d2<=0)&(d2>-4.5)&(Xp>40)&(Xp<268)&~m;im[k]=ramp(np.clip(.62-.09*(-d2)+.1*(Xp<150),0,.99),hx('8a3a3c b86058 d88874 f0b096 ffd8c2'),.7)[k]
    k=(d>-4)&(d<=1)&(Xp>32)&(Xp<266);im[k]=(26,12,16);k=(d>-6.5)&(d<=-4)&(Xp>36)&(Xp<262);im[k]=(im[k]*.62).astype(np.uint8);k=(np.abs(d2)<.8)&(Xp>34)&(Xp<268);im[k]=(96,36,38)
    lashes(im,up,lo,blink);return im
_v=np.exp(-(((Xp-146)/105)**2+((Yp-240)/84)**2));DK=np.stack([.10+.34*_v,.13+.37*_v,.26+.46*_v],-1).astype(np.float32)
def grade(im,k,amb=1.):
    """k 0 = lights on, 1 = dark room (moonlight stays on the eye)"""
    if k<=0:return im
    return np.clip(im*(1-k*(1-DK*amb)),0,255).astype(np.uint8)
if __name__=='__main__':
    import time;t=time.time();S=skin();O=sclera();print('bake',time.time()-t);t=time.time()
    a=front(S,O);b=grade(front(S,O,38,light=0),1);c=front(S,O,31,1.,.8,squint=.5);d=front(S,O,31,1.,.8,.95);print((time.time()-t)/4)
    cv2.imwrite('/tmp/gl/eye.png',cv2.resize(np.concatenate([a,b,c,d],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
