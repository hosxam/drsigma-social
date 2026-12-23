"""Standing inside his right eye, looking at the back wall. Same way round as an examiner sees it: disc to the right (nose side), macula left of it (temple side).
The tear is in the upper outer film = upper left."""
from sec import *
RW=hx('1e0408 3a0a0c 5e1410 862414 ae3c1a d05a24 ea7e36 faa452 ffc878 ffe4a8')
UND=hx('1a0408 340a10 54121a 781e22 9a3028 b84a34 cc6a46');GRY=hx('1e1a2a 342e44 4e4660 6c6480 8c84a0 aca4bc ccc6d6 e8e4ee')
DX,DY=212,236;MX,MY=128,252;HX_,HY_=66,118        # disc, macula, tear
def grow(im,p,w,col,hi,sh,dep=0,r=None,out=None):
    out.append((p,w))
def tree(seed=7):
    r=np.random.default_rng(seed);V=[]
    def br(x,y,a,l,w,kind,bend,dep=0):
        P=[(x,y)];n=int(l/5)
        for i in range(n):
            a+=bend/n+r.normal(0,.07);x+=5*math.cos(a);y+=5*math.sin(a);P.append((x,y))
            if math.hypot((x-MX)/1.0,y-MY)<30:P=P[:-2];break
            if dep<4 and i>1 and r.random()<(.115 if dep<1 else .06):s=r.choice([-1,1]);br(x,y,a+s*r.uniform(.45,.95),l*r.uniform(.35,.62)*(1-i/n*.4),w*.52,kind,s*r.uniform(-.5,.3),dep+1)
        if len(P)>2:V.append((np.array(P),w,kind))
    for kind,o in((1,0),(0,1)):
        for a,l,bd in((-2.02,330,-.95),(2.10,330,.95),(-.95,240,.45),(1.0,240,-.45),(-1.45,230,-.12),(1.5,230,.12)):
            a+=(.13 if o else -.07)*(1 if a>0 else -1);br(DX+4*math.cos(a),DY+6*math.sin(a),a,l,3.4 if kind else 2.3,kind,bd)
    for a in(2.75,3.4):br(DX-10,DY+(6 if a<3 else -5),a,46,1.2,0,.2,3)
    return V
TREE=tree()
def wall():
    """height + texture of the healthy film"""
    n1=noise(H,W,1.0,3);n4=noise(H,W,5,4);n20=noise(H,W,24,5);R=np.hypot((Xp-150)/1.0,(Yp-250)/1.35)
    v=.66-.0021*np.clip(R-40,0,999)+.05*n20+.025*n4+.022*n1+.05*(-(Xp-150)*.5-(Yp-250)*.4)/200
    dm=np.hypot(Xp-MX,(Yp-MY)*1.08);v-=.13*np.exp(-(dm/24)**2);v-=.06*np.exp(-(dm/9)**2)
    d=np.hypot(Xp-DX,(Yp-DY)*.92);v+=.10*np.exp(-(d/34)**2)
    im=ramp(np.clip(v,0,.99),RW,.8).copy()
    # nerve fibre sheen, fanning from the disc
    a=np.arctan2(Yp-DY,Xp-DX);k=(np.sin(a*64+n4*.8)>.72)&(d<120)&(d>18)&(dm>26)&(BT<.34*(1-d/120));im[k]=np.clip(im[k].astype(int)+26,0,255)
    k=(np.abs(dm-23)<1.1)&(BT<.45);im[k]=np.clip(im[k].astype(int)+34,0,255);k=dm<2.2;im[k]=(255,244,190)
    for lay in(1,0):
        for P,w,kind in TREE:
            if kind!=lay:continue
            c0,c1,c2=((62,6,22),(120,16,36),(176,48,62)) if kind else ((96,16,16),(196,44,34),(255,150,110));n=len(P)
            for (th,c) in((2,c0),(0,c1)):
                for i in range(n-1):ww=max(1,int(round(w*(1-.62*i/n)+th*(1 if w>1.3 else .5))));cv2.line(im,tuple(np.round(P[i]).astype(int).tolist()),tuple(np.round(P[i+1]).astype(int).tolist()),c,ww)
            if w>2:
                Q=np.round(P[:int(n*.7)]-[.8,.8]).astype(np.int32);cv2.polylines(im,[Q],False,c2,1)
    k=d<17.5;im[k]=(120,44,16);k=d<16;im[k]=ramp(np.clip(.60-.018*(Xp-DX)-.014*(Yp-DY)+.04*n1,0,.99),hx('c87a34 e29a50 f2bc74 fbd898 fff0c4 fffbe6'),.8)[k];k=np.hypot(Xp-DX-1,Yp-DY)<7.5;im[k]=ramp(np.clip(.7-.04*(Xp-DX)+.03*n1,0,.99),hx('f2d08c fdecb8 fffbe6 ffffff'),.7)[k]
    for P,w,kind in TREE:
        if w>2:Q=[np.round(P[:5]).astype(np.int32)];cv2.polylines(im,Q,False,(120,16,36) if kind else (196,44,34),max(1,int(w)-1))
    return im
def under():
    n1=noise(H,W,1.1,13);n4=noise(H,W,4,14);n16=noise(H,W,16,15);im=ramp(np.clip(.50+.10*n16+.07*n4+.03*n1-.0010*np.hypot(Xp-150,Yp-250),0,.99),UND,.85).copy();r=np.random.default_rng(3)
    for i in range(46):                                    # the big vessels of the coat behind
        x,y=r.uniform(-20,W+20),r.uniform(-20,H+20);a=r.normal(.9,.35);P=[(x,y)]
        for j in range(9):a+=r.normal(0,.2);x+=9*math.cos(a);y+=9*math.sin(a);P.append((x,y))
        P=[np.round(P).astype(np.int32)];w=int(r.integers(2,6));cv2.polylines(im,P,False,(74,12,20),w+2);cv2.polylines(im,P,False,(186,64,46),w);cv2.polylines(im,[P[0]-1],False,(222,112,78),1)
    return im
def field(X=Xp,Y=Yp):
    """0 at the upper outer rim, about 1 at the macula, lower edge sags"""
    u=((X+30)*.42+(Y-20)*.91);v=(X*.91-Y*.42);return (u-10)/(((MX+30)*.42+(MY-20)*.91)-10)+.055*np.sin(v/21+.7)+.028*np.sin(v/9.+2)-.05*np.exp(-((v-10)/70)**2)
F0=field();HO=np.hypot(Xp-HX_,Yp-HY_)
FR=lambda k:np.interp(k,[0,.06,.85,1],[.0,.42,.89,1.34])      # leading edge, macula = 1.0
def hole_mask(s=1.,X=Xp,Y=Yp):
    """horseshoe: closed end points at the back of the eye (down right), hinge on the outer side"""
    c,q=.62,.785;u=(X-HX_)*c+(Y-HY_)*q;v=-(X-HX_)*q+(Y-HY_)*c;w=15*s;return (((u/ (21*s))**2+(v/w)**2)<1)&(u>-12*s),u,v
def height(k,ph,X=Xp,Y=Yp):
    f=field(X,Y);e=np.clip((FR(k)-f)*5.0,0,1);a=e**.62*min(1,k*2.6);v=(X*.91-Y*.42);fo=lambda q:1-2*np.abs(np.sin(q))**.7;h=a*(24+6.5*fo(v/26+1.1*np.sin(f*5+ph)+ph*.25)+7.5*fo(f*8.5-ph*.4+.8*np.sin(v/38+1))+2.6*np.sin(v/6.2+f*9+ph)*np.clip(f*1.5,0,1));return h*(k>0),e
WL=None
def make_in(k=0.,ph=0.,torn=0.,scar=0.):
    global WL
    if WL is None:WL=(wall(),under())
    W0,U0=WL;im=W0.copy()
    if k>0:
        h,e=height(k,ph);det=F0<FR(k);h=gaussian_filter(h,1.5);gy,gx=np.gradient(h);gx,gy=gx*1.25,gy*1.25;nn=np.sqrt(gx*gx+gy*gy+1);df=(gx*.50+gy*.60+.62)/nn;sp=np.clip(df,0,1)**14
        mx=np.clip(Xp+gx*3.2+h*.10,0,W-1).astype(np.float32);my=np.clip(Yp+gy*3.2+h*.10,0,H-1).astype(np.float32);tx=cv2.remap(W0,mx,my,0).astype(float);g=(tx@np.array([.3,.59,.11]))/255
        z=ramp(np.clip(.06+.64*np.clip(df,0,1)+.42*(g-.42)+.18*sp+.02*noise(H,W,1.1,6),0,.99),GRY,.8);ves=(tx[...,0]>tx[...,1]*2.6)&(tx[...,1]<60);z[ves]=(z[ves]*.45+np.array([96,14,50])*.55).astype(np.uint8);im[det]=z[det]
        # shadow thrown on the flat film under the hanging edge, bright rim on the edge
        dd=(F0-FR(k));s=(dd>=0)&(dd<.085)&(BT<.95*(1-dd/.085));im[s]=(im[s]*.42).astype(np.uint8);e_=(dd<0)&(dd>-.010);im[e_]=(236,230,242);e_=(dd>=0)&(dd<.010);im[e_]=(24,6,16)
    if torn>0:
        m,u,v=hole_mask(torn);o=cv2.dilate(m.astype(np.uint8),np.ones((5,5)))>0;im[o]=(24,4,12) ;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(250,226,190) if k==0 else (236,230,242)
        im[m]=U0[m];s=m&((u<3*torn)|(v>9*torn))&(BT<.7);im[s]=(im[s]*.45).astype(np.uint8)
        # flap folded back on its hinge
        w=12.*torn;f=(((u+9*torn)/(14.*torn))**2+(v/w)**2<1)&(u<4*torn);o=cv2.dilate(f.astype(np.uint8),np.ones((3,3)))>0;im[o]=(24,4,12);z=ramp(np.clip(.62-.035*u-.03*v+.03*noise(H,W,1.,8),0,.99),GRY if k>0 else hx('ae3c1a d05a24 ea7e36 faa452 ffc878 ffe4a8'),.7);im[f]=z[f]
    if scar>0:
        n=17
        for i in range(n):
            if i/n>=scar:break
            for ring in(0,1):
                a=2*np.pi*(i+.5*ring)/n;c,q=.62,.785;R=(31,25) if ring==0 else (41,35);uu=R[0]*math.cos(a)+1;vv=R[1]*math.sin(a);x=HX_+uu*c-vv*q;y=HY_+uu*q+vv*c;d=np.hypot(Xp-x,Yp-y);m=d<4.6;im[m]=(110,50,30);m=d<3.8;im[m]=ramp(np.clip(.85-.10*d,0,.99),hx('c8b094 e8dcc0 fbf5e2 ffffff'),.6)[m]
    # eyeball curvature: darkness towards the rim
    R=np.hypot((Xp-150)/178,(Yp-255)/292);s=BT<np.clip((R-.72)*1.5,0,.72);im[s]=(im[s]*np.array([.42,.34,.46])).astype(np.uint8);return im
if __name__=='__main__':
    import time;t=time.time();a=[make_in(),make_in(0,0,1),make_in(.3,0,1),make_in(.85,1,1),make_in(1,2,1),make_in(0,0,.7,1)];print((time.time()-t)/6)
    cv2.imwrite(HERE+'t.png',cv2.resize(np.concatenate(a,1)[...,::-1],None,fx=1.1,fy=1.1,interpolation=0))
    b=[make(*VIEWS['full'],1,0,0),make(*VIEWS['mid'],1,.7,1),make(*VIEWS['near'],1,0,.0,0),make(*VIEWS['near'],1,.12,1,1),make(*VIEWS['near'],1,0,1,0,scar=1,dry=1)];cv2.imwrite(HERE+'t2.png',cv2.resize(np.concatenate(b,1)[...,::-1],None,fx=1.3,fy=1.3,interpolation=0))
