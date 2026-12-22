"""painted places for fasthair: a hair root in cut skin, ovaries cut open, the scalp, two rooms"""
from kit import *
import kit
_b=kit._b
A_='/home/claude/px/vid/fasthair/a/'
X,Y=X_,Y_
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
def cache(f,fn):
    p=A_+f+'.pkl'
    if not os.path.exists(p):pickle.dump(fn(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def gr(h,w):y,x=np.mgrid[0:h,0:w].astype(float);return y,x,np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def viewT(im,cx,cy,z):
    """camera on a canvas of any height"""
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ================================================================= hair root in cut skin
FH=1000;SY=300                       # canvas height, skin surface
def axis(k):
    """centre line of the main follicle: vellus root is short, terminal root sits deep"""
    yb=lp(640,760,k);return bez([(120,SY-10),(128,SY+130),(150,yb-150),(156,yb)],40)
SIDE=[(38,.42,470),(262,.38,455)]
def _skin():
    y,x,rm=gr(FH,W);n1=noise(FH,W,1.2,3);n2=noise(FH,W,5,4);n3=noise(FH,W,18,5);im=np.zeros((FH,W,3),np.uint8)
    sf=SY+5*np.sin(x/31.)+3*np.sin(x/13.+1)            # surface
    d=y-sf;rete=62+13*np.sin(x/15.)+6*np.sin(x/6.7+2)+2*n2
    air=d<0;im[air]=ramp(np.clip(.22+.40*np.exp(-((x-90)**2+(y-150)**2)/26000)+.06*n3,0,.99),hx('0a1a22 10303a 184a52 24686a 3c8a84 68ac9e'),.9)[air]
    # dermis: wavy collagen bundles with small cells
    v=.50+.20*np.sin((y*1.0+9*np.sin(x/27.+n3)+x*.35)/4.6+1.5*n3)+.09*n2+.05*n1-.06*np.clip((d-120)/400,0,1);D=ramp(np.clip(v,0,.99),hx('5e1c3a 86304e ac4c62 cc6e78 e49690 f4bcae fcdccc'),.8);k=d>=0;im[k]=D[k]
    r=np.random.default_rng(6)
    for i in range(190):
        a,b=int(r.integers(4,W-4)),int(r.integers(SY+90,FH-150));cv2.ellipse(im,(a,b),(4,2),int(r.integers(-25,25)),0,360,(74,22,70),-1);cv2.line(im,(a-2,b-1),(a+1,b-1),(150,80,140),1)
    # fat
    fl=730+14*np.sin(x/24.)+9*np.sin(x/11.);F_,_,gp=cells(FH,W,34,30,hx('8a5a14 b47e22 d8a43a eec45e f8dc8a fdeeb8 fff8dc'),(110,58,20),7,jit=.36,lw=1.6);k=y>fl;im[k]=F_[k];k=(np.abs(y-fl)<2.2);im[k]=(88,26,40)
    # epidermis: living cells, dark basal row, flaky top
    E,_,g=cells(FH,W,11,9,hx('7a2c4c a04a62 c26c7c dc929a f0b8b4 fcd8cc fff0e6'),(96,30,62),9,jit=.4,nuc=(2.4,2.2,((70,20,74),(104,44,112),(170,104,170)),.95));k=(d>=12)&(d<rete);im[k]=E[k]
    k=(d>=rete-9)&(d<rete);p=(x/6.2+np.floor(0*y))%1;q=ramp(np.clip(.55-.9*np.abs(p-.5)+.08*n1,0,.99),hx('3a0e40 5a1e5e 80387e aa5c9e d08ec0'),.6);im[k]=q[k];k=np.abs(d-rete)<1.4;im[k]=(52,10,34)
    k=(d>=0)&(d<12);q=ramp(np.clip(.50+.30*np.sin(d*1.5+1.2*np.sin(x/17.)+n2)+.08*n1,0,.99),hx('a87050 c89470 e2b890 f4d8b4 fdf0d8'),.7);im[k]=q[k];k=np.abs(d)<1.3;im[k]=(255,246,226)
    # small vessels
    def ves(P,w,c):
        P=[np.array(P).round().astype(np.int32)]
        for a,cc in((w+3,(40,6,20)),(w,c[0]),(max(1,w-3),c[1])):cv2.polylines(im,P,False,cc,a)
        cv2.polylines(im,[P[0]-np.array([1,1])],False,c[2],1)
    AR=((150,26,36),(212,58,56),(255,160,140));VE=((40,54,132),(82,104,186),(170,190,240))
    ves(bez([(-6,700),(60,690),(210,712),(306,694)],24),7,AR);ves(bez([(-6,716),(80,708),(220,728),(306,712)],24),7,VE)
    for xx in(66,206,240):ves(bez([(xx,694),(xx-8,560),(xx+14,470),(xx+4,392)],24),3,AR);ves(bez([(xx+4,392),(xx+18,410),(xx+20,560),(xx+12,708)],24),3,VE)
    return im
def _foll(k,base):
    """draw one follicle state; k 0 vellus .. 1 terminal"""
    im=base.copy();y,x,rm=gr(FH,W);n1=noise(FH,W,1.2,13);n2=noise(FH,W,5,14)
    def one(P,sw,rb,main,dim=0.):
        P=np.array(P);yb=P[-1][1];xb=P[-1][0];y0=int(max(0,SY-30));y1=int(min(FH,yb+rb*2.2+20));xs0,xs1=(0,W);S_=np.s_[y0:y1,xs0:xs1];yy,xx,r_=y[S_],x[S_],rm[S_];d,_=polyd(xx,yy,[tuple(p) for p in P]);sg=xx-np.interp(yy,P[:,1],P[:,0]);q=im[S_];nn=n1[S_];n_=n2[S_]
        sf=SY+5*np.sin(xx/31.)+3*np.sin(xx/13.+1);ins=yy>sf-1
        # bulb = an onion around the papilla
        c=(xb,yb+rb*.35);bd=np.hypot((xx-c[0])/1.0,(yy-c[1])/1.22)-rb;t1=sw+lp(9,17,k)*(1 if main else .5)
        f=lambda e:-7*np.log(np.exp(-np.clip((d-t1-e)/7,-60,60))+np.exp(-np.clip((bd-e)/7,-60,60)));o=f(0)
        z=ins&(o<7);v=.50+.26*np.sin(o*1.9+n_)+.10*nn;q[z]=ramp(np.clip(v,0,.99),hx('4a1434 7a3050 a85a70 d08c94 f0c0b8'),.7)[z]
        z=ins&(o<0);ce,_i,g=cells(y1-y0,W,8,8,hx('6e2a5c 944878 b86c94 d696b0 eec0cc fbe2e2'),(84,26,72),21,jit=.42,nuc=(2.0,2.0,((62,16,74),(100,44,116),(170,110,176)),.95));q[z]=ce[z];q[ins&(np.abs(o)<1.3)]=(48,10,38)
        z=ins&(o<0)&(o>-4.5);ph=((yy+xx*.4)/5.6)%1;q[z&(ph>.18)]=(120,52,124);q[z&(ph>.4)&(ph<.7)]=(66,22,82)
        # inner sheath, amber
        z=ins&(d<sw+lp(3,6,k))&(yy<yb-rb*.1);q[z]=ramp(np.clip(.55+.03*sg+.12*np.sin(yy/2.6)+.06*nn,0,.99),hx('6a3416 9a5a26 c68640 e6b468 f8dca0'),.7)[z]
        # matrix, dark when the root makes pigment
        if main:
            m=(bd<-5)&(yy<c[1]+rb*.25);w=np.clip(1-(c[1]-yy)/(rb*1.5),0,1)
            z=m&(r_<(.25+.75*k)*(.35+.65*w));q[z]=(q[z]*lp(.80,.42,k)).astype(np.uint8)
            pd=np.hypot((xx-c[0])/(rb*.46),(yy-c[1]-rb*.36)/(rb*.80));pd=np.where(yy>c[1]+rb*.36,np.abs(xx-c[0])/(rb*(.46-.16*np.clip((yy-c[1]-rb*.36)/(rb*.6),0,1))),pd);z=(pd<1)&(yy<c[1]+rb*1.30);pc,_i,g=cells(y1-y0,W,9,7,hx('7a1438 a42848 cc4a5c ea7a78 faaca0 fed8cc'),(110,16,46),31,jit=.42,nuc=(2.3,1.7,((90,10,60),(140,40,90),(220,130,150)),.95));e=(pd<1.13)&(yy<c[1]+rb*1.32);q[e]=(255,214,190);e=(pd<1.05)&(yy<c[1]+rb*1.32);q[e]=(60,8,34);q[z]=pc[z]
            # capillary loop in the papilla
            for dx,cc in((-.17,((150,26,36),(255,120,100))),(.17,((50,64,150),(150,170,235)))):
                L=np.array(bez([(c[0]+dx*rb*1.2,c[1]+rb*1.5),(c[0]+dx*rb*1.3,c[1]+rb*.6),(c[0]+dx*rb*.6,c[1]-rb*.05),(c[0],c[1]-rb*.08)],14))-np.array([0,y0]);L=[L.round().astype(np.int32)];w=max(2,int(rb*.11));cv2.polylines(q,L,False,(50,8,30),w+2);cv2.polylines(q,L,False,cc[0],w);cv2.polylines(q,L,False,cc[1],1)
        # shaft
        P2=[tuple(p) for p in P if p[1]<yb-rb*.25];ds,_=polyd(xx,yy,P2);u=sg/sw
        pale=hx('8a6a4a b8966c dcc094 f4e2c0 fffaec');dark=hx('060308 100810 20121c 38222c 5e3e44 a07c78');v=.50-.34*u+.10*np.sin((yy+3*np.abs(u))*.9)*(sw>4)+.05*nn+.22*(np.abs(u+.45)<.16)
        a=ramp(np.clip(v,0,.99),pale,.6);b=ramp(np.clip(v-.10,0,.99),dark,.6);z=ins&(ds<sw);kk=(np.clip(k*1.5-.15,0,1));q[z]=np.where((r_<kk)[...,None],b,a)[z];q[ins&(ds>=sw)&(ds<sw+1.2)]=(34,12,14)
        if dim:zz=ins&(o<7);q[zz]=(q[zz]*(1-dim)).astype(np.uint8)
    for x0,s,yb in SIDE:one(bez([(x0,SY-8),(x0+4,SY+70),(x0+10,yb-40),(x0+12,yb)],16),lp(1.3,5.2,k),lp(11,19,k),True)
    P=axis(k)
    # oil gland beside the follicle
    gx,gy=62,430
    for cx,cy,r in((gx,gy,27),(gx-22,gy+20,20),(gx+22,gy+26,22),(gx+2,gy+40,20)):
        M.blob(im,cx,cy,r,r*.92,hx('8a5424 b47c38 d8a85a eecb84 fae6b2 fff6dc'),(80,32,24),int(cx))
        rr=np.random.default_rng(int(cx))
        for i in range(12):a,b=rr.uniform(0,6.28),r*.72*rr.uniform(0,1)**.5;cv2.circle(im,(int(cx+a.__class__(math.cos(a))*b),int(cy+math.sin(a)*b)),3,(255,244,206),-1);cv2.circle(im,(int(cx+math.cos(a)*b),int(cy+math.sin(a)*b)),3,(176,116,56),1)
    q=bez([(gx+18,gy-14),(100,402),(124,392)],12);cv2.polylines(im,[np.array(q).round().astype(np.int32)],False,(80,32,24),13);cv2.polylines(im,[np.array(q).round().astype(np.int32)],False,(238,204,140),9)
    # muscle strip
    q=[np.array(bez([(246,SY+62),(220,470),(166,560)],20)).round().astype(np.int32)]
    for w,c in((17,(60,8,24)),(13,(176,54,62)),(7,(210,92,86))):cv2.polylines(im,q,False,c,w)
    for o in(-4,0,4):cv2.polylines(im,[q[0]+np.array([o,0])],False,(238,146,128),1)
    one(P,lp(2.6,12.5,k),lp(27,47,k),True)
    return im
NF=8
def _fa():b=_skin();return [_foll(i/(NF-1),b) for i in range(NF)]
FOL=cache('fol',_fa)
def hairs_out(im,k,t,grow=1.):
    """the part above the skin; k thickness/colour, grow length"""
    for x0,sw,L,lean,ph in((SIDE[0][0],lp(1.0,5.2,k),lp(70,190,k),.10,1.),(SIDE[1][0],lp(1.0,5.2,k),lp(62,210,k),.22,2.),(120,lp(2.2,12.5,k),lp(120,330,k),-.06,0.)):
        L*=grow;s=2.0*math.sin(t*1.6+ph);P=np.array(bez([(x0,SY+6),(x0-6,SY-L*.35),(x0+lean*L*.6+s,SY-L*.75),(x0+lean*L*1.6+s*2.5,SY-L)],26));n=len(P)
        pal=[lp(np.array(a,float),np.array(b,float),ss(k,.12,.62)) for a,b in(((92,66,40),(8,4,8)),((206,172,122),(30,18,26)),((250,232,198),(56,38,46)),((255,252,238),(150,122,124)))]
        for o,c,f in((2.4,pal[0],1.),(0,pal[1],1.),(-1.6,pal[2],.62),(-3,pal[3],.22)):
            for i in range(n-1):
                w=(sw*2)*f*(1-.72*(i/n)**1.6)+(o if o>0 else 0)
                if w>.5:a,b=P[i],P[i+1];h_=(-sw*.42*(1-i/n) if o<0 else 0);cv2.line(im,(int(a[0]+h_),int(a[1])),(int(b[0]+h_),int(b[1])),tuple(int(q) for q in c),max(1,int(round(w))))
# ================================================================= ovary cut open
TH=-.20;OC=(150,225)
def _ov(kind):
    im=ramp(np.clip(.24+.08*noise(H,W,22,4)+.30*np.exp(-((X-110)**2+(Y-190)**2)/30000),0,.99),hx('12061c 200c30 341648 4c2462 6a387e'),.9).astype(np.uint8)
    # folds of the broad ligament and the tube arching over the ovary
    v=.5+.3*np.sin((Y+14*np.sin(X/40.)+8*noise(H,W,30,8))/9.);k=(Y>330+18*np.sin(X/37.));im[k]=ramp(np.clip(v*.55,0,.99),hx('2c0c2c 4c1a40 6e2c52 924466 b46680'),.8)[k]
    T=bez([(-20,150),(40,40),(190,36),(262,128)],40);d,p=polyd(X,Y,[tuple(q) for q in T]);r=lp(13,22,p);k=d<r+2;im[k]=(34,6,24);k=d<r;gy,gx=np.gradient(-d);vv=.52+.32*(-gx*.5-gy*.7)*-1*(d/r)+.10*np.sin(p*150)+.05*noise(H,W,2,5);im[k]=ramp(np.clip(vv,0,.99),hx('4a1230 7a2646 aa4460 d06c7a ec9c98 fccabc'),.8)[k]
    for i in range(9):
        a=.35+i*.24;q=bez([(262,128),(262+30*math.cos(a),128+34*math.sin(a)),(262+(48+6*(i%3))*math.cos(a+.25),128+(56+7*(i%2))*math.sin(a+.25))],10);q=[np.array(q).round().astype(np.int32)]
        for w,c in((12,(34,6,24)),(9,(176,70,96)),(4,(240,160,156))):cv2.polylines(im,q,False,c,w)
    c,s=math.cos(TH),math.sin(TH);U=((X-OC[0])*c+(Y-OC[1])*s)/126;V=(-(X-OC[0])*s+(Y-OC[1])*c)/94;a=np.arctan2(V,U);R=np.hypot(U,V)/(1+.018*np.sin(5*a+1)+.012*np.sin(9*a));o=(R-1)*100
    L=[np.array(bez([(-10,300),(20,280),(44,258)],12)).round().astype(np.int32)]
    for w,cc in((26,(34,6,24)),(22,(190,120,120)),(12,(232,176,164))):cv2.polylines(im,L,False,cc,w)
    n1=noise(H,W,1.2,9);n2=noise(H,W,6,10);n3=noise(H,W,16,11)
    k=o<3;im[k]=(38,8,26);v=.50+.24*np.sin(a*3+R*26+3.2*n3)+.10*n2+.07*n1+.10*(1-R)-.05*(U+V)
    k=o<0;im[k]=ramp(np.clip(v,0,.99),hx('5a2038 86384c b05a66 d08482 e8aea2 f8d6c6 fff0e4'),.8)[k];nu=k&(np.sin(a*46+R*60+4*n3)>.72)&(n1>.75);im[nu]=(98,34,86)
    k=(o<0)&(o>-7);im[k]=ramp(np.clip(.62+.18*np.sin(o*1.4)-.22*(U+V)+.05*n1,0,.99),hx('8a5058 b88080 dcb0a6 f4d8ca fff4ea'),.7)[k];k=(o<0)&(o>-1.4);im[k]=(255,246,236)
    k=(R<.42);v2=.5+.25*np.sin(X/5.+3*n3)+.1*n2;z=k&(RIM<np.clip((.42-R)*5,0,.85));im[z]=ramp(np.clip(v2,0,.99),hx('6a1430 962a44 c04c5a e07c78 f6b0a0'),.8)[z]
    r=np.random.default_rng(3)
    for i in range(15):
        b,q=r.uniform(0,6.28),r.uniform(.04,.34);x,y=OC[0]+126*q*math.cos(b),OC[1]+94*q*math.sin(b);w=int(r.integers(3,7));cv2.ellipse(im,(int(x),int(y)),(w,max(2,w-2)),int(r.integers(180)),0,360,(70,8,24),-1);cv2.ellipse(im,(int(x),int(y)),(max(1,w-2),max(1,w-3)),0,0,360,((196,44,52),(76,92,176))[i%2],-1)
    return im,o
def fol(im,x,y,r,glow=0.):
    """a small follicle: theca, a ring of granulosa cells, clear fluid"""
    d=np.hypot(X-x,(Y-y)*1.04);y0,y1,x0,x1=max(0,int(y-r-10)),int(y+r+10),max(0,int(x-r-10)),int(min(W,x+r+10));S_=np.s_[y0:y1,x0:x1];q=im[S_];d=d[S_];xx,yy=X[S_],Y[S_];rm=RIM[S_];a=np.arctan2(yy-y,xx-x)
    q[d<r+4]=(96,24,50);z=d<r+2.6;q[z]=ramp(np.clip(.5+.3*np.sin(a*14+d*2),0,.99),hx('8a2e4a b8505e de807e f6b4a4'),.7)[z]
    z=d<r;q[z]=(86,30,92);rr=((a/(2*np.pi)*max(8,int(r*1.9)))%1);z=(d<r-.6)&(d>r-5)&(rr>.14);q[z]=(196,116,176);z=(d<r-1.6)&(d>r-4)&(rr>.36)&(rr<.72);q[z]=(104,40,122)
    z=d<r-5;u=((xx-x)+(yy-y))/(2*r);v=.42-.55*u+.35*glow;q[z]=ramp(np.clip(v,0,.99),hx('123a5a 1e5e86 3486b0 5cb2d2 98daea dcf8fc'),.8)[z];z=(np.abs(d-(r-5))<.7);q[z]=(40,14,60);cv2.ellipse(q,(int(x-x0-r*.28),int(y-y0-r*.30)),(max(1,int(r*.16)),max(1,int(r*.10))),-40,0,360,(255,255,255),-1)
FPC=[]
for i in range(13):
    a=-2.75+i*(2*math.pi/13.4);q=.745+.03*(i%2);u,v=126*q*math.cos(a),94*q*math.sin(a);FPC.append((OC[0]+u*math.cos(TH)-v*math.sin(TH),OC[1]+u*math.sin(TH)+v*math.cos(TH),(12.5,14.5,11.5,13.5)[i%4]))
TPO=(176,214);TR=50
def _ovs():
    b,o=_ov(0);p=b.copy()
    for x,y,r in FPC:fol(p,x,y,r)
    g=p.copy();q=np.zeros((H,W))
    for x,y,r in FPC:q=np.maximum(q,np.clip(1.5-np.hypot(X-x,Y-y)/(r*1.7),0,1)*(np.hypot(X-x,Y-y)<r*1.75))
    for x,y,r in FPC:fol(g,x,y,r,1.)
    z=(q>0)&(RIM<q*.7)&(np.min([np.hypot(X-x,Y-y)-r for x,y,r in FPC],0)>3);g[z]=np.clip(g[z]*.6+np.array([255,226,130])*.45,0,255).astype(np.uint8)
    n=b.copy()
    for i in(1,4,8,11):fol(n,*FPC[i])
    C_,_,gp=cells(H,W,12,11,hx('5a0c38 8a1e48 b63a56 dc6460 f29472 fcc894 fff0cc'),(80,10,44),41,jit=.45,nuc=(2.9,2.6,((66,8,54),(112,28,84),(230,150,150)),.95));N2=noise(H,W,9,43);T=[]
    for i in range(8):
        r=TR*(.18+.82*i/7);im=n.copy();a=np.arctan2(Y-TPO[1],X-TPO[0]);d=np.hypot(X-TPO[0],Y-TPO[1])-r*(1+.05*np.sin(5*a+1)+.03*np.sin(9*a));e=(d<10)&(d>0)&(RIM<.55);im[e]=(im[e]*.55).astype(np.uint8)
        im[d<3.5]=(44,4,26);z=d<2;im[z]=ramp(np.clip(.55+.3*np.sin(a*30),0,.99),hx('b0705c d8a084 f4cfb0 fff0dc'),.7)[z];z=d<-1.5;im[z]=(60,6,34);z=d<-2.5;w=np.clip(((X-TPO[0])+(Y-TPO[1]))/(2*r),-1,1);t=np.clip(C_.astype(float)*(1.02-.42*w)[...,None],0,255);im[z]=t[z].astype(np.uint8);z&=(np.abs(N2)<.10);im[z]=(255,214,170)
        T.append((im,d<2))
    return dict(n=n,p=p,g=g,T=T,o=o)
OV=cache('ovs',_ovs)
# ================================================================= scalp, only skin
def _scalp():
    n1=noise(H,W,1.2,51);n2=noise(H,W,5,52);n3=noise(H,W,20,53);u=X*.86+Y*.5;w=-X*.5+Y*.86;C_,_,g=cells(H,W,13,10,hx('8e4a30 ac6642 c68458 daa276 eabf98 f6d8bc'),(150,86,58),55,jit=.46,lw=.9);v=.60+.07*n3+.05*n2+.05*n1-.0006*(X+Y-400);b=ramp(np.clip(v,0,.99),hx('8e4a30 ac6642 c68458 daa276 eabf98 f6d8bc fdecdc'),.8);z=g<1.0;b[z]=(b[z]*.86).astype(np.uint8);z=(g>1)&(g<2)&(RIM<.4);b[z]=np.clip(b[z]*1.06+6,0,255).astype(np.uint8);return b
SCB=cache('scalp',_scalp)
_r=np.random.default_rng(8);SH=[]
for j in range(15):
    for i in range(10):SH.append((i*33+(j%2)*16+_r.uniform(-7,7)-6,j*38+_r.uniform(-7,7)+6,_r.uniform(.8,1.2),_r.uniform(0,1),_r.uniform(-.2,.2)))
def scalp(t,q):
    """q 0 full .. 1 thin; hairs let go and slide off"""
    im=SCB.copy()
    for x,y,s,o,a in SH:cv2.circle(im,(int(x),int(y)),3,(122,62,42),-1);cv2.circle(im,(int(x),int(y)),2,(66,26,24),-1);cv2.circle(im,(int(x)+2,int(y)+2),1,(250,220,190),-1)
    for x,y,s,o,a in SH:
        g=(q*1.0-o*.92)/.10 if o<.78 else 0;g=cl(g);w=1 if (q>.5 and o>.60) else 0
        if g>=1:continue
        L=78*s;sw=1.5*math.sin(t*1.4+x*.02);dx,dy=0,0
        if g>0:dx,dy=18*g,150*g*g
        p=np.array(bez([(x+dx,y+dy),(x+16+dx,y+L*.25+dy),(x+38+a*30+sw+dx,y+L*.6+dy),(x+40+a*50+2*sw+dx,y+L+dy)],14)).round().astype(np.int32)
        sh=p+np.array([5,4]);z=np.zeros((H,W),np.uint8) if 0 else None;cv2.polylines(im,[sh],False,(132,72,50),2);cv2.polylines(im,[p],False,(20,10,14),4-w);cv2.polylines(im,[p],False,(58,36,38),2-w if w==0 else 1);cv2.polylines(im,[p[2:9]-np.array([1,0])],False,(150,112,100),1)
    return im
# ================================================================= rooms, dial, small things
def _wall(pal,seed,gl):
    v=.42+.05*noise(H,W,2,seed)+.09*noise(H,W,22,seed+1)+.30*np.exp(-((X-gl[0])**2+(Y-gl[1])**2)/22000)-.10*Y/H;im=ramp(np.clip(v,0,.99),hx(pal),.9).astype(np.uint8);return im
def _rooms():
    a=_wall('3a1c18 5a2e22 824830 a86844 c88c5e e0b080',61,(60,120));b=_wall('061a24 0c2a38 144050 205a6a 327886 4e98a2',63,(90,120))
    for im,c,l in((a,(96,50,36),(214,160,112)),(b,(8,34,46),(70,132,146))):         # tiles
        for yy in range(0,H,52):im[yy:yy+2]=c;im[yy+2]=l
        for j,yy in enumerate(range(0,H,52)):
            for xx in range((j%2)*26,W,52):im[yy:yy+52,xx:xx+2]=c;im[yy+2:yy+52,xx+2]=l
    return a,b
WA,WB=cache('rooms',_rooms)
GB=[None]
BS={}
def bead(im,x,y,r=4.,g=True):
    r=round(r*2)/2
    if r not in BS:
        n=int(r*2+9)|1;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);cv2.circle(q,(n//2,n//2),int(r+2.5),(150,84,10),1);_b(q,n//2,n//2,r,hx('7a3c04 b86a0c eaa01e ffce4a fff0a8 ffffff'),(60,24,4));BS[r]=np.dstack([q,(q!=(1,2,3)).any(-1)*255]).astype(np.uint8)
    M.spr(im,BS[r],x,y)
def _dial(n):
    """round HORMONE dial"""
    y,x=np.mgrid[0:n,0:n]-n/2+.5;r=np.hypot(x,y)*84/n;a=np.degrees(np.arctan2(x,-y));im=np.zeros((n,n,3),np.uint8);bb=np.tile(B8,(n//8+1,n//8+1))[:n,:n];Q=lambda p,v:hx(p)[np.clip(np.floor(np.clip(v,0,.99)*len(hx(p))+bb*.8),0,len(hx(p))-1).astype(int)];sc=84/n
    m=r<41;im[m]=Q('1c2434 34425a 566a86 8296ae b4c4d4 e6eef4',.55-.011*(x+y)*sc+.16*np.cos((r-37)*1.0))[m];im[(r>=39.6)&m]=(10,10,18);k=r<33;im[k]=(10,10,18);k=r<31.6;im[k]=Q('0c1420 121e2e 1a2a3e 24384e',.6-.008*(x+y)*sc)[k]
    for lo,hi,c in((-130,-50,(60,200,150)),(-50,40,(250,186,52)),(40,131,(236,56,66))):
        k=(r>22)&(r<29)&(a>=lo)&(a<hi)&((a+130)%13>1.6);im[k]=c;k&=r<24.5;im[k]=(np.array(c)*.68).astype(int)
    return im,m
DL={n:_dial(n) for n in(84,72,132,200)}
def dial(v,x,y,p,t,n=84,lab=True,hot=None):
    a,m=DL[n];x0,y0=int(x-n/2),int(y-n/2);h_,w_=v.shape[:2];s,e=max(0,-y0),min(n,h_-y0);l,r=max(0,-x0),min(n,w_-x0)
    if s>=e or l>=r:return
    q=v[y0+s:y0+e,x0+l:x0+r];mm=m[s:e,l:r]
    y1,x1=min(h_,y0+e+3),min(w_,x0+r+3);sh=v[y0+s+3:y1,x0+l+3:x1];ms=mm[:sh.shape[0],:sh.shape[1]];sh[ms]=(sh[ms]*.45).astype(np.uint8);q[mm]=a[s:e,l:r][mm];k=n/84.;hot=p>.8 if hot is None else hot
    an=math.radians(-125+250*cl(p,0,1.02)+(3.*math.sin(t*51) if p>.9 else .9*math.sin(t*7)));u,w=math.sin(an),-math.cos(an);e_=(int(x+u*26*k),int(y+w*26*k));b=(int(x-u*8*k),int(y-w*8*k));cv2.line(v,b,e_,(6,6,12),int(5*k));cv2.line(v,b,e_,(255,240,214),max(2,int(2*k)));cv2.circle(v,(int(x),int(y)),int(5*k),(6,6,12),-1);cv2.circle(v,(int(x),int(y)),int(3*k),(236,190,90),-1)
    if lab:
        yy=int(y+n*.5+5);v[yy-7:yy+8,int(x)-33:int(x)+34]=(10,10,18);v[yy-6:yy+7,int(x)-32:int(x)+33]=(26,32,46);txt(v,(int(x)+1,yy),'HORMONE',SK,(255,120,110) if hot and int(t*6)%2 else (250,226,170),'mm')
def page(v,x,y,big,small,flip=1.,w=72,al=1.,col=(206,44,58)):
    """tear-off calendar sheet: number and unit"""
    h=78;yy=int(lp(-100,y,al))
    if yy<-90:return
    x=int(x);I=Image.fromarray(v);d=ImageDraw.Draw(I);d.fontmode='1';d.rectangle((x+3,yy+3,x+w+3,yy+h+3),fill=(6,6,12));d.rectangle((x-1,yy-1,x+w+1,yy+h+1),fill=(16,14,24));d.rectangle((x,yy,x+w,yy+h),fill=(244,238,222));d.rectangle((x,yy,x+w,yy+14),fill=col);d.rectangle((x,yy,x+w,yy+3),fill=tuple(min(255,int(c*1.3+30)) for c in col))
    for k in(16,w-16):d.rectangle((x+k-2,yy-6,x+k+2,yy+6),fill=(180,190,206),outline=(20,20,32))
    f=VT(48);g=VT(32);d.text((x+w//2-int(d.textlength(big,font=f)/2),yy+12),big,font=f,fill=(24,20,34));d.text((x+w//2-int(d.textlength(small,font=g)/2),yy+48),small,font=g,fill=(110,60,66))
    if flip<1:yl=yy+15+int((h-15)*flip);hh=max(3,int(20*(1-flip)));d.rectangle((x,yl,x+w,min(yy+h,yl+hh)),fill=(212,204,186),outline=(60,54,66))
    v[:]=np.array(I)
class Loose:
    """torn pages that fly off"""
    def __init__(s,seed):s.r=np.random.default_rng(seed).uniform(-1,1,(40,4))
    def draw(s,v,i,q,x,y,side):
        if not 0<q<.75:return
        a,b,c,e=s.r[i%40];px=x+side*(34+190*q);py=y+34-50*q+330*q*q+14*b;w=int(26*abs(math.cos(q*9+c*3))+5);h=30;R=cv2.boxPoints(((px,py),(w,h),math.degrees(q*5*a))).round().astype(np.int32);cv2.fillPoly(v,[R+np.array([2,2])],(8,8,14));cv2.fillPoly(v,[R],(238,230,212) if math.cos(q*9+c*3)>0 else (200,190,172));cv2.polylines(v,[R],True,(24,20,34),1)
if __name__=='__main__':
    o=[FOL[0][250:920],FOL[3][250:920],FOL[7][250:920]];cv2.imwrite('/tmp/fh/fol.png',np.concatenate(o,1)[...,::-1])
    cv2.imwrite('/tmp/fh/ov.png',np.concatenate([OV['g'],OV['n'],OV['T'][7][0],scalp(0,0),scalp(0,.6),scalp(0,1.)],1)[...,::-1])
