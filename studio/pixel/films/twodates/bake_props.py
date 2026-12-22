"""table, papers, long calendar, ovary, skyline, tape measure, padlock, small test things"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twodates')
from r3 import *
import film3 as F3
from film3 import ramp,txt,VT,SK
from datetime import date,timedelta
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);lp=lambda a,b,k:a+(b-a)*k;OL=(20,12,30)
LMP=date(2026,3,2);TODAY=LMP+timedelta(210);SCAN=LMP+timedelta(105);EGG0=LMP+timedelta(14);EGG1=LMP+timedelta(42)
assert (TODAY-SCAN).days==26*7-11*7 and (EGG1-EGG0).days==28
MN='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
PAP=hx('8a7c78 b0a296 ccc0ae e2d8c4 f0e8d6 f8f2e4 fffaf0')
def bb(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def paper(h,w,seed=1,sh=.0):y,x=np.mgrid[0:h,0:w]/[[[h]],[[w]]];return ramp(np.clip(.80+.05*noise(h,w,2,seed)+.05*noise(h,w,18,seed+1)-.12*x-.10*y+sh,0,.99),PAP,.7)
# ---------------------------------------------------------------- the long calendar: one row = one week, Monday first
R0,RH,CW,CX0=-4,36,35,23;NR=42                             # row 0 holds the first day of her last period
MC=dict(MAR='c85a50',APR='2f8f86',MAY='c98a2c',JUN='4a6cc0',JUL='b0508a',AUG='5a8a3c',SEP='c06030',OCT='7a56b0',FEB='70788a',NOV='70788a',DEC='70788a')
def roll():
    im=np.zeros((NR*RH,270,3),np.uint8);im[:]=paper(NR*RH,270,3)
    hxc=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)])
    for r in range(NR):
        for c in range(7):
            d=LMP+timedelta((r+R0)*7+c);x,y=CX0+c*CW,r*RH;col=hxc(MC[MN[d.month-1]]);q=im[y:y+RH,x:x+CW];tint=.10 if d.month%2 else .22;q[:]=(q*(1-tint)+col*tint).astype(np.uint8);q[-1]=(176,164,150);q[:,-1]=(196,186,170);q[0]=np.minimum(255,q[0].astype(int)+14)
            txt(im,(x+CW//2+1,y+RH//2+1),str(d.day),VT(32),(70,52,72) if c<5 else (150,120,128),'mm')
            if d.day<=7:im[y-1:y+1,x:x+CW]=col*.8
            if d.day==1 and c:im[y:y+RH,x-1:x+1]=col*.8
        # month band on the left
        d=LMP+timedelta((r+R0)*7);col=hxc(MC[MN[d.month-1]]);im[r*RH:r*RH+RH,0:CX0-1]=col;im[r*RH:r*RH+RH,0:2]=np.minimum(255,col+50);im[r*RH:r*RH+RH,CX0-2]=col*.5
    for m in range(2,12):
        a=(date(2026,m,1)-LMP).days/7-R0;b=((date(2026,m+1,1) if m<12 else date(2027,1,1))-LMP).days/7-R0;y=int((a+b)/2*RH)
        s=np.zeros((22,60,3),np.uint8);txt(s,(30,10),MN[m-1],VT(32),(255,250,236),'mm');s=np.rot90(s,1);k=s.sum(-1)>0;y0=y-30
        if y0<0 or y0+60>NR*RH:continue
        q=im[y0:y0+60,0:22];q[k]=s[k]
    return im
def month_card():
    """the sheet on the table: September, today ringed"""
    h,w=206,196;a=np.zeros((h,w,4),np.uint8);a[...,:3]=paper(h,w,5);a[...,3]=255;im=a[...,:3].copy();im[:44]=ramp(np.clip(.62+.06*noise(44,w,3,2)-.004*np.arange(44)[:,None],0,.99),hx('4a1420 7a2430 a83a3c cc5648 e88060 ffb490'),.8);txt(im,(w//2,26),'SEPTEMBER',VT(32),(255,244,226),'mm')
    for i in range(12):cv2.circle(im,(12+int(i*15.6),6),4,(40,18,28),-1);cv2.ellipse(im,(12+int(i*15.6),3),(3,6),0,0,360,(206,212,224),2)
    d0=date(2026,9,1);o=d0.weekday();
    for d in range(1,31):
        i=o+d-1;x,y=22+(i%7)*25,60+(i//7)*22;past=d<28;txt(im,(x,y),str(d),VT(32) if 0 else VT(16),(70,52,72) if i%7<5 else (160,110,118),'mm')
    im[:2]=im[-2:]=OL;im[:,:2]=im[:,-2:]=OL;a[...,:3]=im;i=o+27;return a,(22+(i%7)*25,60+(i//7)*22)
def print_card(us):
    h,w=206,176;a=np.zeros((h,w,4),np.uint8);a[...,3]=255;im=np.zeros((h,w,3),np.uint8);im[:]=(246,246,240);p=cv2.resize(us[86:420,10:290],(160,176),interpolation=cv2.INTER_AREA);im[8:184,8:168]=p;txt(im,(10,195),'FIRST SCAN',VT(16),(40,44,60),'lm');txt(im,(w-9,195),'15 JUN',VT(16),(40,44,60),'rm');im[:2]=im[-2:]=OL;im[:,:2]=im[:,-2:]=OL
    g=np.clip(((np.arange(w)[None]+np.arange(h)[:,None]*.6)-120)/26.,-1,1);k=(np.abs(g)<.9)&(bb(h,w)<.12);im[k]=np.minimum(255,im[k].astype(int)+50);a[...,:3]=im;return a
def stamp(s1,s2,col,w=150,h=74,seed=1):
    a=np.zeros((h,w,3),np.uint8);cv2.rectangle(a,(2,2),(w-3,h-3),(255,)*3,3);b=np.zeros((h//2,w//2,3),np.uint8);txt(b,(w//4,12),s1,VT(32),(255,)*3,'mm');txt(b,(w//4,27),s2,VT(16),(255,)*3,'mm');b=cv2.resize(b,(w//2*2,h//2*2),interpolation=0);k=(a[...,0]>0)|(b[...,0]>0);k&=(noise(h,w,1.2,seed)*.5+.55>.02);return np.dstack([np.full((h,w,3),col,np.uint8),(k*255).astype(np.uint8)])
def table():
    """glazed tiles, eight-point star pattern, dark sea blue"""
    s=74.;u=(X+8)%s-s/2;v=(Y+20)%s-s/2;i=((X+8)//s+(Y+20)//s);a,b=np.abs(u),np.abs(v);sq=np.maximum(a,b);di=(a+b)/math.sqrt(2);star=np.minimum(sq,di);n=noise(H,W,3,4);n2=noise(H,W,40,6);lit=.18*np.exp(-(((X-60)/160)**2+((Y-110)/200)**2))
    v0=.30+.04*n+.05*n2+lit-.05*((u+v)/s);im=ramp(np.clip(v0,0,.99),hx('081430 0e2450 163870 205090 3270ac 5494c4 8cc0dc'),.8)
    k=star<21;im[k]=ramp(np.clip(.40+.05*n+lit-.10*(u+v)/s,0,.99),hx('0a2c38 0e4650 186870 2a8c8c 50b0a6 92d6c4'),.8)[k];k=star<11;im[k]=ramp(np.clip(.50+.05*n+lit-.2*(u+v)/s,0,.99),hx('4a2414 7c4420 b0702c d89c48 f4ca7c fff0c0'),.8)[k]
    for r in(21,11):im[np.abs(star-r)<.9]=(196,204,206) if r==21 else (30,18,30)
    c=np.hypot(a-s/2,b-s/2);k=c<13;im[k]=ramp(np.clip(.46+.05*n+lit,0,.99),hx('3a1430 641e44 943458 c05a6c e49088'),.8)[k];im[np.abs(c-13)<.9]=(196,204,206)
    g=(np.abs(np.abs(u)-s/2)<.8)|(np.abs(np.abs(v)-s/2)<.8);im[g]=(16,22,44);return im
def frond():
    """palm leaf shadow, soft-edged, used as a moving dither mask"""
    m=np.zeros((700,480),np.uint8)
    for ox,oy,a0 in((40,30,.75),(330,-10,1.35)):
        p=bez([(ox,oy),(ox+150*math.cos(a0),oy+170*math.sin(a0)),(ox+330*math.cos(a0+.25),oy+430*math.sin(a0+.10))],60)
        for i in range(6,58,2):
            t=p[min(59,i+1)]-p[i-1];an=math.atan2(t[1],t[0]);L=130*math.sin(math.pi*i/62)**.7+16
            for s in(-1,1):e=p[i]+L*np.array([math.cos(an+s*.85),math.sin(an+s*.85)]);cv2.fillPoly(m,[np.array([p[i]-[2,3],p[i]+[2,4],e]).astype(np.int32)],255)
        cv2.polylines(m,[p.astype(np.int32)],False,255,5)
    return cv2.GaussianBlur(m,(0,0),2.4)
# ---------------------------------------------------------------- the ovary, cut open
FO=np.array([152.,236.])
def ovary(q=0.,ph=0.):
    """q 0 ripe and closed .. 1 burst and empty"""
    n=noise(H,W,3,3);n2=noise(H,W,14,8);im=ramp(np.clip(.26+.10*noise(H,W,26,5)+.20*np.exp(-(((X-80)/130)**2+((Y-120)/150)**2)),0,.99),hx('0c0a22 181438 282052 3c3070 584890 8068ac'),.9)
    e=np.sqrt(((X-120)/196)**2+((Y-392)/176)**2)+.012*noise(H,W,12,4);ins=e<1
    sw=ramp(np.clip(.54+.13*np.sin(e*46+2.4*n2+1.4*np.sin(X/21))+.07*n-.20*((X-60)/300)-.12*(Y-240)/280,0,.99),hx('341024 5c2038 8a3a4a b05e62 d08a80 e8b4a0 f8d8c4'),.8);im[ins]=sw[ins]
    k=ins&(e>.955);im[k]=ramp(np.clip(.74+.06*n-.3*(X/300),0,.99),hx('6a4450 a07c7c cca89c ecd4c0 fff4e4'),.7)[k];im[np.abs(e-.955)<.004]=(110,40,60);im[np.abs(e-1)<.0065]=(18,4,20)
    r_=np.random.default_rng(6);C=[(34,330,17),(66,392,23),(238,366,20),(206,428,15),(112,452,13),(262,440,11),(20,432,12),(156,400,12),(100,344,9),(196,352,8),(284,392,8),(44,470,10),(170,470,16)]
    def ring(cx,cy,r,fl=.62):
        d=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);im[d<r+2.4]=(70,14,34);k=d<r+1.2;im[k]=ramp(np.clip(.62+.2*np.sin(a*r*.9)*np.sin(d*2.2)-.2*((X-cx)+(Y-cy))/(2*r),0,.99),hx('7a2c4a b05066 dc8482 f8bca4 ffe6d0'),.8)[k];k=d<r*.68;im[k]=ramp(np.clip(fl-.28*((X-cx)+(Y-cy))/(1.4*r),0,.99),hx('703446 b0604e e09a60 f8cc88 fff0c0'),.9)[k];z=np.hypot(X-cx+r*.26,Y-cy-r*.26);im[z<max(1.6,r*.17)]=(255,244,214);im[z<max(.8,r*.08)]=(170,70,60)
    for c in C:ring(*c)
    # the ripe one
    R=74-17*q;cx,cy=FO[0],FO[1]+13*q;d=np.hypot((X-cx)*(1-.02*q),(Y-cy)*(1+.10*q));a=np.arctan2(Y-cy,X-cx);wr=q*3.4*np.sin(a*9+1)+q*1.8*np.sin(a*17);d=d+wr;gap=np.abs((np.degrees(a)+62+180)%360-180)<(0 if q<=0 else 5+17*min(1,q*2.5));th=1+.35*q
    k=d<R+2;im[k&~gap]=(18,4,20);w=(d<R)&~gap;im[w]=ramp(np.clip(.60+.12*np.sin(a*34+2*n2)+.06*n-.26*((X-cx)+(Y-cy))/(2*R),0,.99),hx('4c0c24 8a2038 c04450 e87c70 fcb89c ffe4cc'),.8)[w]
    for i in range(22):                                    # small vessels in the shell
        b=i*2*math.pi/22;px,py=cx+(R-5)*math.cos(b),cy+(R-5)*math.sin(b);z=np.hypot(X-px,Y-py)
        if abs((math.degrees(b)+62+180)%360-180)>(6+18*min(1,q*2.5)):im[z<3.3]=(70,6,24);im[z<2.2]=(240,74,64) if i%3 else (96,120,214)
    ri=R-10;k=(d<ri)&~gap;im[k]=(96,26,60);k=(d<ri-1)&~gap;c=F3.cells(H,W,5,5,hx('6a2450 a04874 d07c98 f0b0b8 ffe0dc'),(80,22,60),3)[0];im[k]=c[k]
    rf=ri-13*th;k=d<rf;k2=(d<R+3)&gap&(q>0);fl=ramp(np.clip(.60-.36*((X-cx)+(Y-cy))/(2*R)+.05*np.sin(Y/6+X/9+n2+ph)-.30*q,0,.99),hx('4a1c3c 8a3c48 c87450 eeaa66 fcd898 fff6d8'),.9);im[k]=fl[k];im[k2]=fl[k2];im[np.abs(d-rf)<.8]=(120,36,66) if q<.02 else (150,50,70)
    if q<.4:                                              # little hill the egg sits on
        z=np.hypot((X-(cx-20))/27,(Y-(cy+36))/17)+.05*n;k=(z<1)&(d<rf+2);im[k]=c[k];im[(np.abs(z-1)<.035)&(d<rf)]=(110,30,66)
    return im
def egg(sz=61,rot=0.,sc=21.):
    s=S();s.at(rotm(rot*.2,rot,10));i=np.arange(120)+.5;ph=np.arccos(1-2*i/120);t=np.pi*(1+5**.5)*i;p=np.stack([np.cos(t)*np.sin(ph),np.sin(t)*np.sin(ph),np.cos(ph)],1);r=np.random.default_rng(2)
    for q in p:
        w=s.R@q
        if w[2]>.42:continue
        L=r.uniform(1.0,1.16);s.ell(q*L,(.155*r.uniform(.85,1.15),)*3,2,0,.02)
    s.at();s.ell((0,0,0),(.80,.80,.80),1,0,0);o=s.render(sz,sz,0,0,sc,4,.4);im,m=shade(o,{1:(hx('6a3410 a8641c dc9c38 f8cc6c ffeaac fffbe4'),.5,1.12),2:(hx('5a1c44 903a64 c86c84 f0a4a0 ffdccc fff6ee'),.3,1.05)},dz=.7,edge=.10,ol=(60,16,40));P=o['P'];r1=np.hypot(P[...,0],P[...,1]);k=(o['m']==1);im[k&(np.abs(r1-.70)<.045)]=(255,246,214);n_=np.hypot(P[...,0]+.12,P[...,1]-.14);im[k&(n_<.25)]=(236,140,76);im[k&(np.abs(n_-.25)<.035)]=(150,70,40);im[k&(n_<.09)]=(140,56,48);return rgba(im,m)
def fimb(j):
    s=S();r=np.random.default_rng(5);C0=np.array([1.42,2.42,0])
    s.chain(bez([(2.9,3.6,0),(2.5,3.9,.1),(1.75,3.1,.1),(1.45,2.5,.05)],12),[.34,.34,.34,.35,.36,.37,.39,.42,.46,.52,.58,.62],1,0,.1);s.ell(C0+[0,-.28,.42],(.30,.20,.24),2,0,.05)
    for ring,(n,rr,z0,L0) in enumerate(((12,.60,-.15,1.05),(9,.42,.25,.80))):
        for i in range(n):
            a=-3.05+i*(3.0/(n-1));c=C0+np.array([math.cos(a)*rr,math.sin(a)*rr*.62-.05,z0]);L=L0*r.uniform(.75,1.2);w=.11*math.sin(j*math.pi/3+i*1.3);d=np.array([math.cos(a),math.sin(a)-.45,.08+.2*ring]);d/=np.linalg.norm(d);n_=np.array([-d[1],d[0],0]);q=(-1)**i
            p=[c,c+d*L*.35+n_*(.14*q+w),c+d*L*.70-n_*(.12*q-w),c+d*L+n_*(.16*q+w)];s.chain(bez(p,10),np.linspace(.150,.060,10)*(1+.16*np.sin(np.arange(10)*2.2)),1,0,.09)
    o=s.render(W,H,0,0,60,4,.5);im,m=shade(o,{1:(hx('34082a 621236 922444 bc3c54 dc5c64 f0827a fcaa94 ffccb4 ffe6d6 fff8f0'),.4,1.0),2:(hx('24041c 4a0c2c 741c3c 9c3448'),.1,.8)},dz=.8,edge=.08,tint=.03*np.sin(o['P'][...,1]*26+2*noise(H,W,5,3)));return rgba(im,m)
# ---------------------------------------------------------------- Dubai at dusk
def city():
    n=noise(H,W,30,5);n1=noise(H,W,3,6);HZ=372;v=.10+.80*np.clip(Y/HZ,0,1)**1.25+.04*n+.05*np.sin(Y/9+n*3)*(Y>150);im=ramp(np.clip(v,0,.99),hx('1a1240 2e1c5c 502a74 80397c b04e78 dc6c6c f6946a fdc088 ffe4b4'),.95)
    d=np.hypot(X-214,Y-300);im[d<27]=(255,226,160);k=(d<30)&(d>=27);im[k]=(255,196,120)
    B=np.zeros((H,W),np.uint8);r=np.random.default_rng(9);lights=[]
    def box(x0,y0,x1,c=1):B[y0:HZ,max(0,x0):x1]=np.maximum(B[y0:HZ,max(0,x0):x1],c)
    x=-4
    while x<W:w=r.integers(12,24);box(x,int(r.integers(318,350)),x+w,1);x+=w-2
    for x0,y0,x1 in((8,268,30),(34,296,48),(52,250,70),(140,262,158),(162,286,184),(188,306,200),(268,276,288)):box(x0,y0,x1,2)
    B[256:262,11:27]=2;B[244:250,57:65]=2;B[236:250,60:62]=2;cv2.fillPoly(B,[np.array([(140,262),(158,246),(158,262)])],2)
    for y0,h in((330,20),(286,16),(246,13),(208,10),(172,7),(140,5),(112,3),(84,2),(58,1)):box(104-h,y0,104+h+(1 if h>2 else 0),3)      # the tall stepped tower
    for y0,h in((300,18),(262,14),(224,11),(188,8),(152,6)):B[y0:HZ,104-h:104]=3
    p=bez([(236,HZ),(262,330),(262,276),(238,238)],20);cv2.fillPoly(B,[np.concatenate([p,[(236,238),(232,226),(234,HZ)]]).astype(np.int32)],4);B[262:266,226:256]=4            # the sail
    C={1:hx('4a2a5c 6a3a6c 8a4c74'),2:hx('241644 38205a 502e6e'),3:hx('180f38 2a1a50 46306e 6e5090'),4:hx('2a1c50 48326e 745898 b090b8')}
    for c,p in C.items():
        k=B==c;im[k]=ramp(np.clip(.45+.08*n1-.35*((X%16)/16-.3)*(c<3)+.0009*(Y-250)+(.20*np.sin(X*1.6) if c==3 else 0),0,.99),p,.8)[k]
    e=(B>0)&(np.roll(B,1,1)!=B);im[e]=np.minimum(255,im[e].astype(int)+44)
    for y in range(90,HZ-4,5):
        for x in range(2,W-2,4):
            if B[y,x]>0 and B[y,x+1]==B[y,x] and r.random()<(.20 if B[y,x]>1 else .10):lights.append((x,y));im[y:y+2,x:x+2 if B[y,x]<3 else x+1]=(255,214,130) if r.random()<.75 else (190,230,240)
    k=Y>=HZ;q=2*HZ-Y;rf=im[np.clip(HZ-(Y-HZ)*1.5,0,HZ-1).astype(int),np.clip(X+3*np.sin(Y*.9),0,W-1).astype(int)];im[k]=(rf*.62+np.array([20,16,50])*.4).astype(np.uint8)[k];im[HZ:HZ+2]=(30,18,50);return im,lights
def tapecase():
    s=S();s.box((0,0,0),(1.05,1.0,.40),.34,1,0);s.ell((0,.05,.50),(.72,.72,.16),2,0,.03);s.box((.55,-.95,0),(.75,.16,.36),.10,3,0,.05);s.ell((0,.05,.64),(.20,.20,.10),3,0,.03);o=s.render(92,92,0,0,38,3,.5);return rgba(*shade(o,{1:(hx('5a2c04 8c4c08 c47c14 eeb02c ffd860 fff2b0 ffffff'),.5,1.1),2:(hx('1a1626 2e2840 4a4460 706a88 a8a4bc e4e4f0'),.5,1.0),3:(hx('14101e 262034 3c3650 625c7a 9a96b0'),.4,1.0)},dz=.7,edge=.2))
def padlock(op):
    s=S();y=.62 if op else .0;s.box((0,-.55,0),(.98,.76,.36),.20,1,0);p=[(-.58,.0,0),(-.58,.75+y,0)]+[(-.58*math.cos(a),.75+y+.60*math.sin(a),0) for a in np.linspace(.3,math.pi-.3,9)]+[(.58,.75+y,0),(.58,(.0 if not op else .52),0)];s.chain(p,[.17]*len(p),2,1,.02);s.ell((0,-.45,.40),(.17,.17,.12),3,0,.02);s.box((0,-.75,.36),(.07,.24,.10),.03,3,0,.02);o=s.render(100,150,0,.22,36,3,.5);return rgba(*shade(o,{1:(hx('0a3c38 0e5e56 189084 34beaa 78e0cc c8fcf0 ffffff'),.55,1.05),2:(hx('2a3040 4c566a 76839a a0adc0 c4cfdc dde5ec ffffff'),.6,1.05),3:(hx('04141a 08242a 0c343a'),.2,.9)},dz=.6,edge=.2))
def things():
    o=[]
    s=S();s.cone((0,1.55,0),(0,-1.5,0),.42,.40,1);s.cone((0,1.5,0),(0,2.05,0),.52,.48,2,0,.04);q=s.render(70,84,0,.2,19,3,.4);m=q['m'].copy();m[(m==1)&(q['P'][...,1]<.35)]=3;m[(q['m']==1)&(np.abs(q['P'][...,1]-.75)<.32)]=4;q['m']=m;o.append(rgba(*shade(q,{1:(hx('30506e 4e7694 7a9fb8 aac8d8 d6eaf0 ffffff'),.6,1.05),2:(hx('4a1c50 743080 a250ac cc84d0 f0c4ee'),.5,1.05),3:(hx('3c0408 6a0a14 a01822 cc3a34 f06a50'),.5,1.0),4:(hx('a0adc0 dde5ec ffffff'),.1,1.1)},dz=.7,edge=.2)))
    s=S();s.cone((0,1.2,0),(0,-1.15,0),.92,.68,1);s.ell((0,1.2,0),(.80,.13,.80),3,0,.0);s.cone((.35,1.0,.2),(.95,2.35,.0),.075,.075,2);q=s.render(70,84,0,.35,24,3,.4);m=q['m'].copy();m[(m==1)&(q['P'][...,1]<.72)]=4;q['m']=m;o.append(rgba(*shade(q,{1:(hx('4e7694 7a9fb8 aac8d8 d6eaf0 ffffff'),.6,1.05),2:(hx('a83038 e05a50 ffa088'),.5,1.05),3:(hx('b06014 e89a2c ffd070'),.3,1.1),4:(hx('7a3208 b45a10 e08a20 f8b844 ffe08c fff8d8'),.6,1.05)},dz=.7,edge=.2)))
    s=S();s.at(rotm(0,0,-28));s.cone((0,1.5,0),(0,-.4,0),.30,.40,1,0,.1);s.box((0,-.95,0),(.85,.36,.34),.22,1,0,.25);s.box((0,-1.30,0),(.78,.12,.28),.10,2,0,.05);s.chain(bez([(0,1.6,0),(.1,2.3,0),(-.9,2.6,0)],8),[.11]*8,3,0,.03);q=s.render(70,84,-.05,.35,21,3,.4);o.append(rgba(*shade(q,{1:(hx('4c566a 8390a6 b8c4d2 dde5ec f8fbfc ffffff'),.5,1.05),2:(hx('0e3a4a 1c6c80 3cacb8 9ae4e0'),.5,1.05),3:(hx('14182a 2c3450 56628a'),.3,1.0)},dz=.7,edge=.2)));return o
def glass():
    """small glass of tea from above"""
    h=w=84;y,x=np.mgrid[0:h,0:w]-41.5;d=np.hypot(x,y);a=np.zeros((h,w,3),np.uint8);l=-(x+y)/60;R=lambda k,v,p:a.__setitem__(k,ramp(np.clip(v,0,.99),hx(p),.8)[k])
    R(d<41,.62+.4*l+.10*np.sin(d*1.4),'5a6478 98a4b4 ccd6de f4f8fa ffffff');R(np.abs(d-34)<1.6,.6+.3*l,'8a5a14 d8a034 ffe08c');R(d<25,.70+.5*l,'7a8ca0 b8cad6 eef6fa ffffff');R(d<21.5,.50+.45*l+.05*np.sin(x/3+y/5),'3a0c08 6e1e0c a8401a d87030 ffb060 ffe8b0');k=np.hypot(x+8,y+9)<4;a[k]=(255,238,190);m=d<41;e=(d>=40);a[e&m]=OL;a[np.abs(d-25)<.7]=(40,40,60);return rgba(a,m)
def pen():
    """points down-left; tip at (8,150)"""
    a=np.zeros((160,130,4),np.uint8);tip=np.array([8.,150.]);u=np.array([.62,-.785]);w=np.array([.785,.62])
    for d0,d1,r0,r1,c in((0,12,1,4,(196,170,90)),(12,18,5,6,(230,234,240)),(18,120,7,8,(34,58,130)),(120,128,8,8,(226,190,90)),(128,176,8,6,(24,40,96))):
        z=np.array([tip+u*d0-w*r0,tip+u*d0+w*r0,tip+u*d1+w*r1,tip+u*d1-w*r1]).round().astype(np.int32);cv2.fillPoly(a,[z],(*c,255));cv2.polylines(a,[z],True,(*OL,255),1)
        z=np.array([tip+u*d0-w*r0*.6,tip+u*d0-w*r0*.1,tip+u*d1-w*r1*.1,tip+u*d1-w*r1*.6]).round().astype(np.int32);cv2.fillPoly(a,[z],(*[min(255,i+70) for i in c],255))
    return a
if __name__=='__main__':
    U=pickle.load(open(AD+'womb.pkl','rb'));O=dict(roll=roll(),card=month_card(),prt=print_card(U['us'][0]),table=table(),frond=frond(),tape=tapecase(),lock=[padlock(1),padlock(0)],things=things(),glass=glass(),pen=pen(),city=city(),paper=paper(H,W,8))
    O['ov']=[ovary(q) for q in (0,.12,.3,.5,.75,1.)];O['egg']=[egg(rot=i*30) for i in range(6)];O['fimb']=[fimb(j) for j in range(6)]
    pickle.dump(O,open(AD+'props.pkl','wb'))
    ov=lambda i:(lambda a,f:(a.__setitem__(f[...,3]>0,f[...,:3][f[...,3]>0]),a)[1])(O['ov'][i].copy(),O['fimb'][0])
    show([O['table'],ov(0),ov(3),O['city'][0]],D+'tmp/p1.png',k=1.5);show([O['card'][0],O['prt'],O['tape'],O['lock'][0],O['lock'][1]]+O['things']+[O['glass'],O['pen'],O['egg'][0]],D+'tmp/p2.png',k=2,cols=6);show([ov(0),ov(5)],D+'tmp/p3.png',k=1.6)
