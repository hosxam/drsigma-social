import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/glaucoma')
from kit import *
import kit
import eyef as EF
from sec import Eye,cin
G='/home/claude/px/vid/glaucoma/';BK=pickle.load(open(G+'bk.pkl','rb'));B3=pickle.load(open(G+'b3d.pkl','rb'));D=BK['D'];PL=BK['P'];SKIN,SCL=BK['SK'],BK['SC']
from states import ST as ES
for k_ in D:
    e_=ES[k_[:-1]];s_,x_,y_=(92,-175,745) if k_[-1]=='c' else (30,52,240)
    for n_,h_ in(('p',e_.hole>.5),('p2',False)):q_=e_.path(hole=h_);D[k_][n_]=np.stack([x_+q_[:,0]*s_,y_-q_[:,1]*s_],1)
C,DUR=cues('glaucoma',dict(look=('look at',0,-.08),side=('from the side',0,-.05),made=('fluid is made',0,-.08),flows=('it flows',0,-.05),leaves=('and it leaves',0,-.05),corner=('in this corner',0,-.05),her=('in her eye',0,-.08),never=('she never',0,-.05),lights=('then the lights',0,-.08),opens=('her pupil opens',0,-.05),bunch=('the iris bunches',0,-.08),plugs=('and it plugs',0,-.05),tap=('but the tap',0,-.08),climbs=('so the pressure',0,-.05),normal=('normal is',0,-.05),hers=('hers',0,.10),red=('her eye goes',0,-.08),hard=('and hard',0,-.05),rain=('she sees',0,-.08),pound=('her head',0,-.08),vom=('and she',0,-.05),scan=('they scan',0,-.10),nobody=('but nobody',0,-.08),stuck=('the pupil is',0,-.08),dont=('and whatever',0,-.05),dil=('dilate it',0,-.05),deeper=('that pushes',0,-.08),bring=('bring the',0,-.08),drops=('drops',0,-.05),acet=('and acetazolamide',0,0),laser=('then a laser',0,-.08),tiny=('makes a tiny',0,-.0),way=('a new way',0,-.05),again=('the lights go',1,-.08),this=('and this time',0,-.08)),tail=1.05)
WAT=hx('062a4a 0f6aa8 2ea8e6 7fdcff e6fbff');TB=np.tile(B8+.5,(66,38))[:H,:W]
def ball(r,pal=WAT,line=(4,16,34)):
    n=int(r)+2;y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);d=np.hypot(x,y)/r;nz=np.sqrt(np.clip(1-d*d,0,1));v=.30+.45*(-x*.5-y*.7)/r+.35*nz;b=np.tile(B8,(6,6))[:2*n+1,:2*n+1];a=pal[np.clip((v*len(pal)+b*.5),0,len(pal)-1).astype(int)];a[d>1-.5/r]=line;h=((x+r*.38)**2+(y+r*.42)**2)<max(.8,r*.2)**2;a[h]=(255,255,255);return a,d<=1+.45/r
BL={r:ball(r) for r in(2.6,3.2,7,8)};BLH=ball(8,hx('3a0a1a 8a1a34 d83a50 ff8a80 ffe6dc'));BLh=ball(3.2,hx('3a0a1a 8a1a34 d83a50 ff8a80 ffe6dc'))
def stamp(im,b,x,y):
    a,m=b;n=a.shape[0]//2;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x-n),max(0,y-n),min(W,x+n+1),min(H,y+n+1)
    if x0>=x1 or y0>=y1:return
    k=m[y0-y+n:y1-y+n,x0-x+n:x1-x+n];im[y0:y1,x0:x1][k]=a[y0-y+n:y1-y+n,x0-x+n:x1-x+n][k]
def at(P,q):f=cl(q)*(len(P)-1);i=int(min(f,len(P)-2));return P[i]+(P[i+1]-P[i])*(f-i)
def flow(im,P,t,n,rate,r,both=False,qb=1.,q0=0.,qm=9.):
    for i in range(n):
        q=(t*rate+i/n)%1
        if q<q0 or q>qm:continue
        if qb<1:q=q*qb
        x,y=at(P,q);x+=.8*math.sin(t*3+i*2);b=BL[r] if q<.78 or r>4 else BL[2.6];stamp(im,b,x,y)
        if both:stamp(im,b,x+1,480-y)
def blk(P,cy):return (int(np.argmin(np.abs(P[:,1]-cy)))+7)/len(P)
def pile(im,key,n,t,r,hot=0.,lab=None):
    L=PL[key]
    for i,(x,y) in enumerate(L[:int(n)]):
        if lab is not None and lab[y,x] not in(3,5,4):continue
        j=.9*hot;stamp(im,(BLH if r>4 else BLh) if hot>.5 and (i*7)%5==0 else BL[r],x+j*math.sin(t*23+i*1.7),y+j*math.cos(t*19+i*2.3))
def gauge(v,t,t0,val,x=12,y=28,alarm=None):
    """small tonometer read-out, always the same place"""
    if t<t0:return
    y=int(lp(-56,y,ss(t,t0,t0+.16)));w,h=104,50;al=val>30 if alarm is None else alarm;c=(70,240,170) if val<22 else (255,186,70) if val<36 else (255,80,92)
    if y<2:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(150,164,172);v[y:y+h,x:x+w]=(8,22,28);v[y:y+2,x:x+w]=c;txt(v,(x+6,y+5),'PRESSURE',SK,(170,214,214));txt(v,(x+w-6,y+21),str(int(round(val))),VT(32),(255,220,220) if al and int(t*8)%2 else c,'rm')
    v[y+38:y+44,x+6:x+w-6]=(34,52,58);e=int((w-12)*cl(val/80));v[y+38:y+44,x+6:x+6+e]=c;m=x+6+int((w-12)*15/80);v[y+35:y+47,m:m+2]=(230,240,240)
def column(v,t,t0,val,n1=None,n2=None,x=206):
    """tall gauge: fluid level against the normal mark"""
    u=ss(t,t0,t0+.2)
    if u<=0:return
    x=int(lp(VW+10,x,u));y0,y1,w=74,338,44;Q=v[:,max(0,x-6):min(VW,x+w+8)]
    I=Image.fromarray(v);d=ImageDraw.Draw(I);S.panel(d,(x-6,y0-36,x+w+8,y1+10),(26,40,50),(120,140,150),(12,18,24),(8,8,14));d.rectangle((x+4,y0,x+w-12,y1),fill=(8,20,28),outline=(150,164,172));v[:]=np.array(I)
    c=hx('0a5040 12906c 34d49c b0ffdc') if val<22 else hx('7a4a08 c88414 ffba46 fff0c0') if val<36 else hx('600a18 b01c30 ff5060 ffd0c8');yv=lambda q:int(y1-2-(y1-y0-6)*q/70.);top=yv(val)+int(1.5*math.sin(t*9));X=slice(x+6,x+w-13);h=y1-1-top
    if x<VW-w and h>0:
        k=np.linspace(0,1,w-19)[None]+0*np.arange(h)[:,None];z=ramp(np.clip(.78-.62*np.abs(k-.32),0,.99),c,.7);v[top:y1-1,X]=z;v[top:top+2,X]=c[3]
        for i in range(7):
            q=(t*.5+i/7)%1;yy=int(lp(y1-6,top+6,q))
            if yy>top+3:v[yy:yy+2,x+9+(i*5)%16:x+11+(i*5)%16]=c[3]
        for g in range(0,71,10):v[yv(g),x+w-11:x+w-6]=(150,164,172)
        txt(v,(x+w//2+1,y0-34),str(int(round(val))),VT(32),tuple(int(q) for q in c[2]),'ma')
        if n1 and t>n1:
            y=yv(15);v[y-1:y+2,x-4:x+w+4]=(18,16,24);v[y,x-4:x+w+4]=(120,255,200);tag(v,x-10,y,'NORMAL 15',(120,255,200),'rm')
        if n2 and t>n2:y=yv(60);v[y-1:y+2,x-4:x+w+4]=(18,16,24);v[y,x-4:x+w+4]=(255,200,200);tag(v,x-10,y,'HERS 60',(255,110,116),'rm')
def tag(v,x,y,s,col=(236,240,232),an='mm',f=None):
    txt(v,(x,y),s,f or VT(32),col,an,(8,8,14))
def small(v,p,x,y,s,t,t0):
    if t>=t0:X,Y=p(x,y);txt(v,(X,Y),s[:int((t-t0)*40)],SK,(255,250,236),'mm',(14,8,14))
def front(t,rp,red=0.,haze=0.,dark=0.,squint=0.,blink=None,look=(0,0),amb=1.):
    if blink is None:q=(t%2.9)-2.2;blink=max(0,1-abs(q)/.09) if abs(q)<.09 else 0
    j=(.8*math.sin(t*1.7)+(1 if int(t*2.3)%3==0 else 0)+look[0],.6*math.sin(t*1.1)+look[1]);im=EF.front(SKIN,SCL,rp,red,haze,blink,squint,j[0],j[1],1. if dark<.5 else 0.)
    return EF.grade(im,dark,amb)
def clunk(t,ts):
    """light switch: bright flicker, then dark"""
    q=t-ts
    if q<0:return 0.
    return 1. if q<.05 else .35 if q<.09 else 1.
def pupil(t,ts,a,b):
    q=t-ts-.12;return a if q<0 else lp(a,b,1-math.exp(-q*3.6))+.8*math.sin(q*9)*math.exp(-q*2)
_bd=bgd('080a14 0e1220 161c30 212a44',3,(110,220,120))
def globe(t,a):
    im=_bd.copy();r=np.random.default_rng(4)
    for i in range(26):
        x=(r.uniform(0,W)+t*r.uniform(3,9))%W;y=(r.uniform(0,H)+6*math.sin(t+i))%H;im[int(y),int(x)]=(70,90,130)
    u=ss(t,a+.35,C['side']+.62);f=B3['globe'][int(round(u*10))];xg=lp(150,164,u);y=238+3*math.sin(t*2.2);put(im,f[0]['im'],f[0]['m'],xg,y);g=np.zeros_like(im);m=put(g,f[1]['im'],f[1]['m'],xg,y);im[m]=np.clip(im[m]*.62+g[m]*.42,0,255).astype(np.uint8)
    hx_=int(lp(128,72,u));hy=int(y-26);cv2.ellipse(im,(hx_,hy),(max(3,int(9*(1-.6*u))),12),0,0,360,(250,252,255),-1);cv2.ellipse(im,(hx_,hy),(max(3,int(9*(1-.6*u)))+1,13),0,0,360,(190,214,226),1);return im
def cur(k,s='c'):return D[k+s]
def corner_split(t,a):
    v=(cur('A0','f')['im'][40:40+VH,30:30+VW]*.30).astype(np.uint8)
    for j,(k,y0,nm,col,bw) in enumerate((('N',22,'WIDE',(140,255,214),.0),('A0',198,'HERS',(255,130,130),.42))):
        d=cur(k);im=d['im'].copy();P=d['p2'];flow(im,P,t,20 if j==0 else 16,.13 if j==0 else .07,7);e=Eye(1.5,3.5,.05) if j==0 else Eye(1.5,2.9,.42);r=5.02;f=lambda z:(-175+z*92,745-r*92);A,B=f(float(cin(r))+.02),f(float(e.fr(np.float64(r)))-.02);q=ss(t,a+.35+.35*j,a+.7+.35*j)
        if q>0:
            x0,x1=int(A[0]),int(lp(A[0],B[0],q));y=int(A[1])
            for th,c in((5,(16,10,20)),(2,(255,255,255) if j==0 else (255,90,100))):cv2.line(im,(x0,y),(x1,y),c,th)
            for xx in(x0,x1):cv2.line(im,(xx,y-7),(xx,y+7),(16,10,20),5);cv2.line(im,(xx,y-6),(xx,y+6),(255,255,255) if j==0 else (255,90,100),2)
        z=1+.05*ss(t,a,a+3);w_,h_=int(270/z),int(166/z);cx,cy=158,250;c=im[cy-h_//2:cy-h_//2+h_,cx-w_//2:cx-w_//2+w_];v[y0:y0+166]=cv2.resize(c,(270,166),interpolation=0);v[y0-2:y0]=v[y0+166:y0+168]=(150,164,172);tag(v,10,y0+6,nm,col,'la')
    return v
# ---- street at night, seen through a swollen cornea
def street():
    im=ramp(np.clip(.12+.75*(Y_/300)+.05*noise(H,W,18,4),0,.99),hx('060818 0c1028 141a3c 1e2650 2c3464 40447a'),.9);r=np.random.default_rng(8);I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for x0,x1,top,c in((-4,58,150,(16,16,34)),(40,96,196,(22,22,44)),(210,262,186,(20,20,42)),(244,304,120,(14,14,30)),(96,124,232,(26,28,52)),(180,212,226,(26,28,52))):
        d.rectangle((x0,top,x1,330),fill=c,outline=(8,8,18))
        for y in range(top+10,318,15):
            for x in range(x0+7,x1-7,11):
                if r.random()<.38:d.rectangle((x,y,x+5,y+7),fill=[(214,160,80),(170,120,70),(96,120,160)][int(r.integers(3))])
    d.polygon([(120,318),(182,318),(330,524),(-30,524)],fill=(28,30,50));d.polygon([(0,330),(120,318),(-30,524),(-4,524)],fill=(40,42,66));d.polygon([(300,330),(182,318),(330,524)],fill=(40,42,66))
    for i in range(6):y=332+i*i*6;w=1+i;d.polygon([(151-w,y),(151+w,y),(151+w*1.6,y+8+i*4),(151-w*1.6,y+8+i*4)],fill=(170,170,150))
    for x,y,b,w in((66,150,470,5),(232,176,440,4),(118,262,350,2),(184,262,350,2)):s=1 if x<150 else -1;d.line((x-s*20*w/5,b,x-s*20*w/5,y-6),fill=(10,10,20),width=w);d.line((x-s*20*w/5,y-6,x,y-6),fill=(10,10,20),width=max(2,w-1))
    im=np.array(I);k=(Y_>330)&(TB<.10);im[k]=np.clip(im[k].astype(int)+24,0,255);return im
STR=street();LAMP=[(66,150,62,0),(232,176,50,1),(118,262,24,2),(184,262,24,3)]
RBW=hx('7a5cff 4a7cff 38b8f0 40dc8c c8ec50 ffd23c ff9434 ff4a50')
def halo(im,x,y,R,k,w=.62):
    d=np.hypot(X_-x,Y_-y);g=(d<R*.55)&(TB<.62*(1-d/(R*.55)));im[g]=np.clip(im[g]*.3+np.array([255,236,186])*.75,0,255).astype(np.uint8);q=(d-R*.62)/(R*.42);m=(q>=0)&(q<1)&(TB<k*w*np.sin(np.pi*np.clip(q,0,1))**.5);im[m]=(im[m]*.28+RBW[np.clip(q*8,0,7).astype(int)][m]*.76).astype(np.uint8);c=d<max(3,R*.13);im[c]=(255,252,236)
def night(t,a):
    im=STR.copy();q=ss(t,a+.05,a+.7)
    ly=lp(316,338,cl((t-a)/3));sp=lp(9,26,cl((t-a)/3));L=[(x,y,R*(1+.05*math.sin(t*5+i)),1) for x,y,R,i in LAMP]+[(150-sp-14,ly,lp(12,34,cl((t-a)/3)),1),(150+sp-14,ly,lp(12,34,cl((t-a)/3)),1)]
    for x,y,R,_ in L:halo(im,x,y,max(4,R*(.35+.65*q)),q)
    for x,y,R,_ in L[:2]:
        k=(np.abs(X_-x)<R*.35)&(Y_>380)&(Y_<470)&(TB<.28*(1-np.abs(X_-x)/(R*.35)))&(np.sin(Y_*.9+t*6)>-.2);im[k]=(im[k]*.4+np.array([250,214,140])*.6).astype(np.uint8)
    k=TB<.16*q;im[k]=(im[k]*.6+np.array([170,186,214])*.4).astype(np.uint8);return im
_hb=bgd('140a14 24101e 38182a 502338',6,(150,200,130))
def headache(t,a):
    im=_hb.copy();p=((t-a)*1.75)%1;b=math.exp(-p*5);h=B3['head'];g=ss(t,C['vom'],C['vom']+.35);dy=36*g+3*math.sin(t*2);cx,cy=150,262+dy;m=put(im,h['im'],h['m'],cx,cy,1.+.018*b,-7*g+1.2*math.sin(t*3),None,((120,170,90),.13+.12*g))
    ex,ey=cx+(110-150)-6*g,cy+(187-180)-3*g
    for sx in(0,88):                          # squeezed lids: dark lash line
        x=ex+sx;P=[(x-15,ey+0),(x-6,ey+4),(x+5,ey+4),(x+14,ey+0)];cv2.polylines(im,[np.round(bez(P,10)).astype(np.int32)],False,(34,12,16),3);[cv2.line(im,(int(x+i),int(ey+4)),(int(x+i*1.2),int(ey+9)),(34,12,16),1) for i in(-10,-5,0,5,10)]
    d=np.hypot((X_-ex)/1.2,Y_-ey);k=m&(d<34)&(TB<(.34+.36*b)*(1-d/34));im[k]=np.clip(im[k]*np.array([1.05,.45,.45])+np.array([46,0,6]),0,255).astype(np.uint8)
    for i in range(3):                       # pain waves from the eye and brow
        q=(p+i/3)%1;R=26+q*150;w=(np.abs(np.hypot(X_-ex,(Y_-ey+26))-R)<3.2*(1-q)+.8)&(TB<.85*(1-q));im[w]=(255,int(70+110*(1-q)),70)
    if g>0:                                  # steel bowl
        y0=int(lp(560,404,g));I=Image.fromarray(im);D_=ImageDraw.Draw(I);D_.ellipse((60,y0-20,240,y0+22),fill=(150,166,176),outline=(16,16,26));D_.ellipse((70,y0-14,230,y0+15),fill=(56,66,78),outline=(16,16,26));D_.pieslice((62,y0-70,238,y0+86),2,178,fill=(120,136,148),outline=(16,16,26));D_.ellipse((70,y0-14,230,y0+15),fill=(50,58,70));D_.arc((62,y0-18,238,y0+20),20,170,fill=(226,236,242),width=3);im=np.array(I);k=(np.hypot((X_-150)/88,(Y_-y0-8)/78)<1)&(Y_>y0+22)&(im[...,2]>140);z=ramp(np.clip(.62-.0050*(X_-104)-.003*(Y_-y0)+.30*np.exp(-((X_-98-(Y_-y0)*.18)/9)**2),0,.99),hx('2e3a48 4a5a68 6a7c8a 8c9ea8 b0c0c8 d6e2e6 ffffff'),.8);im[k]=z[k]
    return im
BR=asset('brain_side')
def ct():
    im=ramp(np.clip(.45+.18*(1-Y_/520)+.02*noise(H,W,1,3),0,.99),hx('2a3844 3a4c5a 4e6472 667e8c 8298a4'),.9);d=np.hypot(X_-150,Y_-214);k=d<146;a=np.arctan2(Y_-214,X_-150);v=.40-.26*np.cos(a-.75)+.20*np.sin((d-104)/42*np.pi)-.16*(np.abs((a*180/np.pi)%30-15)>14.2)
    ring=ramp(np.clip(v,0,.99),hx('5a6a78 8494a0 aabac2 ccd8dc e6eef0 ffffff'),.8);im[k]=ring[k];im[(d>=144)&(d<147)]=(16,18,28);k=d<104;im[k]=ramp(np.clip(.30-.002*d+.06*noise(H,W,10,5),0,.99),hx('04080e 081420 0c2232 123246'),.9)[k];im[(d>=102)&(d<105)]=(16,18,28);im[(d>=105)&(d<108)]=(60,200,220);k=(d>112)&(d<118)&(np.abs((a*180/np.pi)%10-5)<1.6);im[k]=(40,52,66);k=(d>136)&(d<138);im[k]=(70,84,98);k=Y_>372;im[k]=ramp(np.clip(.5-.3*(Y_-372)/150,0,.99),hx('1c2834 2a3a48 3a4e5e'),.9)[k]
    I=Image.fromarray(im);D_=ImageDraw.Draw(I);S.panel(D_,(92,300,208,330),(70,120,130),(130,190,196),(36,70,80),(14,18,28));return np.array(I)
CT=ct()
def scan(t,a):
    im=CT.copy();put(im,BR['im'],BR['m'],138,206,.66);an=(t-a)*3.4;
    for s in(0,math.pi):
        x,y=150+124*math.cos(an+s),214+124*math.sin(an+s);cv2.circle(im,(int(x),int(y)),13,(16,18,28),-1);cv2.circle(im,(int(x),int(y)),11,(60,200,220) if s==0 else (60,70,84),-1);cv2.circle(im,(int(x)-3,int(y)-3),4,(230,255,255) if s==0 else (120,134,148),-1)
    q=((t-a)*.9)%1;x=lp(64,236,q);d=(np.hypot(X_-150,Y_-214)<100)&(Y_<299);k=d&(np.abs(X_-x)<2);im[k]=(150,255,250);k=d&(X_<x)&(X_>x-34)&(TB<.4*(1-(x-X_)/34));im[k]=np.clip(im[k]*.6+np.array([40,150,160])*.6,0,255).astype(np.uint8);return im
_nb=bgd('04080e 08121e 0e1e2e 162c40',9,(210,250,90))
def noeye(t,a):
    im=_nb.copy();sc=1.5;bx,by=20,190;b=grey(BR['im'],.55);b=(b*.62).astype(np.uint8);put(im,b,BR['m'],bx,by,sc);ex,ey=bx+(237-135)*sc,by+(136-105)*sc;p=((t-a)*1.7)%1;s,c=B3['red']
    for i in range(2):q=(p+i/2)%1;w=(np.abs(np.hypot(X_-ex,Y_-ey)-(26+q*70))<2.6*(1-q)+.7)&(TB<.9*(1-q));im[w]=(255,80,84)
    put(im,s['im'],s['m'],ex,ey,.56*(1+.04*math.exp(-p*5)));g=np.zeros_like(im);m=put(g,c['im'],c['m'],ex,ey,.56);im[m]=np.clip(im[m]*.6+g[m]*.5,0,255).astype(np.uint8);return im
def bottle(im,x,y,cap,band,drop=None):
    """dropper bottle, nozzle down at x,y"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,16,28);d.polygon([(x-4,y),(x+4,y),(x+9,y-20),(x-9,y-20)],fill=(236,242,244),outline=ol);d.rectangle((x-15,y-31,x+15,y-20),fill=cap,outline=ol);d.rectangle((x-12,y-29,x-7,y-22),fill=tuple(min(255,c+70) for c in cap));d.polygon([(x-15,y-31),(x+15,y-31),(x+24,y-44),(x-24,y-44)],fill=(224,232,236),outline=ol);d.rectangle((x-24,y-112,x+24,y-44),fill=(224,232,236),outline=ol);d.rectangle((x+13,y-111,x+23,y-45),fill=(176,190,200));d.rectangle((x-20,y-110,x-15,y-46),fill=(255,255,255));d.rectangle((x-24,y-96,x+24,y-60),fill=band,outline=ol);d.rectangle((x+13,y-95,x+23,y-61),fill=tuple(int(c*.72) for c in band));d.ellipse((x-8,y-88,x+8,y-68),fill=(250,250,246),outline=ol);im[:]=np.array(I)
def drop(im,x,y,r=5):
    k=np.array([(x,y-r*2.1),(x+r*.9,y-r*.2),(x-r*.9,y-r*.2)],np.int32);cv2.fillPoly(im,[k],(4,16,34));stamp(im,BL[7] if r>5 else ball(r),x,y);cv2.line(im,(int(x),int(y-r*1.8)),(int(x),int(y-r*.4)),(127,220,255),2)
def tablet(im,x,y,r):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,16,28);d.ellipse((x-r,y-r*.62+5,x+r,y+r*.62+5),fill=(176,184,196),outline=ol);d.ellipse((x-r,y-r*.62,x+r,y+r*.62),fill=(244,244,238),outline=ol);d.line((x-r*.6,y-r*.30,x+r*.6,y+r*.30),fill=(176,184,196),width=2);d.arc((x-r+3,y-r*.62+2,x+r-3,y+r*.62-2),170,280,fill=(255,255,255),width=2);im[:]=np.array(I)
def torch(im,x,y):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(18,16,28);u=np.array([.80,.60]);n=np.array([-.60,.80]);o=np.array([x,y],float);q=lambda a,b:tuple((o+u*a+n*b).tolist())
    d.polygon([q(0,-11),q(0,11),q(18,8),q(18,-8)],fill=(196,206,216),outline=ol);d.polygon([q(18,-8),q(18,8),q(150,8),q(150,-8)],fill=(58,68,92),outline=ol);d.polygon([q(18,-7),q(18,-3),q(150,-3),q(150,-7)],fill=(126,142,176));d.polygon([q(44,-8),q(44,8),q(50,8),q(50,-8)],fill=(20,150,138));d.polygon([q(-3,-10),q(-3,10),q(2,11),q(2,-11)],fill=(255,250,214),outline=ol);im[:]=np.array(I)
HZ=(float(Eye(2.9,2.9,.62,1.).mid(np.float64(4.75))),4.75);HP=(-175+HZ[0]*92,745-HZ[1]*92)
def redcor(im,k,lab):
    """tight, angry chamber: red dither on the inner cornea"""
    m=(lab==1)&(TB<k);im[m]=(im[m]*.45+np.array([255,60,70])*.55).astype(np.uint8)
def frame(t):
    c=C
    if t<c['look']:                                   # 1 lights out, pupil opens, pressure climbs
        s=.22;dk=clunk(t,s);rp=pupil(t,s,17,40);red=ss(t,.72,1.4);im=front(t,rp,red,.45*red,dk*(1-.12*red),0,0. if t<c['look'] else None,amb=1+.25*red)
        v,p=view(im,*keys(t,[(0,(148,250,1.10)),(s,(148,250,1.10)),(s+.12,(148,244,1.17)),(c['look'],(148,240,1.36))]));gauge(v,t,.42,lp(15,60,ss(t,.6,c['look']-.2)));LB(v,t,.10,c['look']-.04,'WHY CAN A DARK','ROOM BLIND HER?')
        if t>1.1 and int(t*7)%2==0:edge(v,(224,30,50))
    elif t<c['made']:                                 # 2 the globe turns
        a=c['look'];im=globe(t,a);v,p=view(im,*keys(t,[(a,(150,238,1.10)),(c['side']+.35,(150,238,1.12)),(c['made'],(74,238,1.9))]));LB(v,t,a+.15,c['side']-.04,'THE FRONT','OF HER EYE',None,CY);LB(v,t,c['side'],c['made']-.05,'SEEN','FROM THE SIDE',None,CY)
    elif t<c['her']:                                  # 3 where the fluid goes
        a=c['made'];d=cur('A0','f');im=d['im'].copy();P=d['p2'];q=(t-a);n=34
        for i in range(n):
            u=q*.17+.30-i/n*1.0;u=u%1 if q>3.2 or u<0 and q>5 else u
            if u<0 or u>=1:continue
            x,y=at(P,u);stamp(im,BL[3.2] if u<.80 else BL[2.6],x,y+.8*math.sin(t*3+i));stamp(im,BL[3.2] if u<.80 else BL[2.6],x+1,480-y)
        for j in(-1,1):                                # the tap glows
            if t<c['flows']:k=(np.hypot(X_-203,Y_-(240-j*162))<26)&(d['lab']==8)&(TB<.35+.25*math.sin(t*9));im[k]=np.clip(im[k].astype(int)+70,0,255)
        if t>c['corner']-.1:k=(d['lab']==11)&(TB<.45+.45*math.sin(t*10));im[k]=(120,255,190)
        v,p=view(im,*keys(t,[(a,(150,240,1.10)),(a+.45,(158,230,1.14)),(a+1.1,(190,120,2.05)),(c['flows']-.05,(190,120,2.05)),(c['flows']+.8,(150,196,1.7)),(c['leaves']-.05,(140,190,1.7)),(c['corner']-.05,(150,110,2.3)),(c['her'],(150,104,2.45))]))
        LB(v,t,a+.3,c['flows']-.05,'FLUID IS MADE','BEHIND THE IRIS',p(203,84),CY);LB(v,t,c['flows'],c['leaves']-.05,'IT FLOWS','THROUGH THE PUPIL',p(128,212),CY);LB(v,t,c['leaves'],c['her']-.05,'AND OUT','THROUGH THE DRAIN',p(162,66),GRN)
    elif t<c['lights']:                               # 4 her corner is narrow
        a=c['her'];v=corner_split(t,a);LB(v,t,a+.1,c['never']-.05,'HER CORNER','IS NARROW');LB(v,t,c['never'],c['lights']-.05,'SHE NEVER KNEW','')
    elif t<c['bunch']:                                # 5 lights go down
        a=c['lights'];s=a+.62;dk=clunk(t,s);im=front(t,pupil(t,max(s,c['opens']-.35),17,34),0,0,dk,0,0.);v,p=view(im,*keys(t,[(a,(148,250,1.10)),(s,(148,250,1.12)),(c['opens'],(148,242,1.3)),(c['bunch'],(148,240,1.75))]));gauge(v,t,a,15);LB(v,t,a+.1,c['opens']-.05,'THE LIGHTS','GO DOWN',None,BLU);LB(v,t,c['opens'],c['bunch']-.05,'HER PUPIL OPENS','',p(148,240),GOLD)
    elif t<c['tap']:                                  # 6 the iris plugs the drain
        a=c['bunch'];u=ss(t,a+.15,c['plugs']+.35);k=int(round(u*8));d=cur('A%d'%k);im=d['im'].copy();P=d['p2'];hit=c['plugs']+.35;qb=1. if u<.8 else blk(P,745-0)
        if u<.75:flow(im,P,t,18,.10*(1-u),7)
        else:pile(im,'c',9*ss(t,hit-.3,c['tap']),t,8,.4);pile(im,'cp',10*ss(t,hit-.2,c['tap']),t,7)
        dx,dy=shake(t-hit,4)
        if t>hit-.05:
            k_=(d['lab']==11)&(TB<.45+.35*math.sin(t*11));im[k_]=(255,70,70)
        v,p=view(im,*keys(t,[(a,(150+dx,262+dy,1.10)),(c['plugs'],(150+dx,256+dy,1.18)),(hit+.1,(158+dx,236+dy,1.5)),(c['tap'],(158,236,1.58))]));gauge(v,t,a,15 if t<hit else lp(15,24,(t-hit)/max(.1,c['tap']-hit)));LB(v,t,a+.05,c['plugs']-.05,'THE IRIS','BUNCHES UP',p(-175+92*3.35,745-92*4.75),GOLD);LB(v,t,c['plugs'],c['tap']-.05,'IT PLUGS','THE DRAIN',p(-175+92*3.72,745-92*5.62))
    elif t<c['red']:                                  # 7 the tap still runs
        a=c['tap'];d=cur('A8','f');im=d['im'].copy();P=d['p2'];K=cl((t-a)/(c['hers']+.4-a));flow(im,P,t,20,.42,2.6,True,blk(P,240));n=len(PL['f']);pile(im,'fp',lp(20,90,K),t,2.6,K);pile(im,'f',lp(22,n,K**.9),t,3.2,K);redcor(im,.42*K*(.6+.4*math.sin(t*8)),d['lab'])
        if t<c['climbs']+.3:k=((np.hypot(X_-203,Y_-78)<26)|(np.hypot(X_-203,Y_-402)<26))&(d['lab']==8)&(TB<.45+.3*math.sin(t*10));im[k]=np.clip(im[k].astype(int)+80,0,255)
        val=keys(t,[(a,(24,)),(c['climbs'],(28,)),(c['normal'],(44,)),(c['hers'],(50,)),(c['hers']+.4,(60,))])[0];j=1.3*K*math.sin(t*37);v,p=view(im,*keys(t,[(a,(176+j,130,1.75)),(c['climbs']-.1,(176+j,134,1.7)),(c['climbs']+.45,(166+j,240,1.10)),(c['red'],(166+j,240,1.12))]))
        if t<c['climbs']:gauge(v,t,a,val)
        column(v,t,c['climbs']+.1,val,c['normal'],c['hers']+.1);LB(v,t,a+.05,c['climbs']-.05,'BUT THE TAP','IS STILL RUNNING',p(203,84),CY);LB(v,t,c['climbs']+.15,c['normal']-.05,'FLUID PILES UP','')
        if val>45 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['rain']:                                 # 8 red, hard
        a=c['red'];r=ss(t,a,a+.9);dx,dy=shake(t-c['hard']-.55,5);im=front(t,31,.35+.65*r,.25+.55*r,0,.5*ss(t,c['hard'],c['hard']+.3),0. if t<a+1.2 else None)
        q=t-c['hard']-.55
        if q>0:
            for i in range(3):
                z=q*1.6-i*.22
                if 0<z<1:k=(np.abs(np.hypot((X_-148),(Y_-240)*1.2)-(50+z*90))<3*(1-z)+.6)&(TB<.9*(1-z));im[k]=(255,236,220)
        v,p=view(im,*keys(t,[(a,(148,240,1.8)),(c['hard'],(148,240,1.45)),(c['rain'],(148,244,1.3))]));v=np.roll(v,(int(dy),int(dx)),(0,1));gauge(v,t,a,60);LB(v,t,a+.05,c['hard']-.05,'RED','AND HAZY',p(96,246));LB(v,t,c['hard'],c['rain']-.05,'HARD','AS A STONE',p(150,262),(120,110,130))
    elif t<c['pound']:                                # 9 rainbows
        a=c['rain'];im=night(t,a);v,p=view(im,*keys(t,[(a,(110,210,1.5)),(a+.9,(150,236,1.14)),(c['pound'],(150,250,1.10))]));gauge(v,t,a,60,154);LB(v,t,a+.15,c['pound']-.05,'RAINBOWS ROUND','THE LIGHTS',p(66,150),(140,80,240))
    elif t<c['scan']:                                 # 10 headache, vomiting
        a=c['pound'];im=headache(t,a);p_=((t-a)*1.75)%1;v,p=view(im,*keys(t,[(a,(130,220,1.4)),(c['vom'],(146,240,1.2)),(c['vom']+.4,(150,290,1.12)),(c['scan'],(150,290,1.12))]));gauge(v,t,a,60);LB(v,t,a+.1,c['vom']-.05,'POUNDING','HEADACHE',None);LB(v,t,c['vom'],c['scan']-.04,'VOMITING','',None,GRN,88)
        if p_<.18:edge(v,(224,30,50))
    elif t<c['nobody']:                               # 11 the wrong organ
        a=c['scan'];im=scan(t,a);v,p=view(im,*keys(t,[(a,(150,240,1.10)),(c['nobody'],(146,232,1.22))]));LB(v,t,a+.1,c['nobody']-.04,'THEY SCAN','HER BRAIN',None,CY)
    elif t<c['stuck']:
        a=c['nobody'];im=noeye(t,a);v,p=view(im,*keys(t,[(a,(140,240,1.10)),(a+.9,(166,238,1.5)),(c['stuck'],(170,238,1.62))]));x=card(v,t-a+.2,'SCAN','THE BRAIN',40);cross(v,t-a-.25,*x);LB(v,t,a+.35,c['stuck']-.04,'NOBODY CHECKS','HER EYE',p(20+102*1.5,190+46))
    elif t<c['dont']:                                 # 12 torch: pupil does not move
        a=c['stuck'];s=math.sin((t-a)*2.6);lx,ly=148+70*s,240+10*math.cos((t-a)*2.6);im=front(t,31,1,.75,0,.25,0.);im=(im*.52).astype(np.uint8) if True else im;d=np.hypot(X_-lx,(Y_-ly)*1.15);src=front(t,31,1,.6,0,.25,0.);k=(TB<np.clip(1.5-d/52,0,1));im[k]=np.clip(src[k]*1.12+10,0,255).astype(np.uint8);torch(im,lx+62,ly+58)
        v,p=view(im,*keys(t,[(a,(148,246,1.22)),(c['dont'],(148,242,1.5))]));gauge(v,t,a,60);LB(v,t,a+.05,c['dont']-.05,'PUPIL STUCK','HALF OPEN',p(140,250),GOLD)
    elif t<c['deeper']:                               # 13 never dilate
        a=c['dont'];im=front(t,31,1,.75,0,.2,0.);by=lp(-10,172,ss(t,a,a+.35));bottle(im,148,by,(200,40,56),(214,60,70));q=((t-a-.45)*1.1)
        if 0<q<1:drop(im,148,lp(by+8,226,q*q),6)
        v,p=view(im,*keys(t,[(a,(148,262,1.10)),(c['deeper'],(148,262,1.15))]));x=card(v,t-a-.15,'DILATING','DROPS',280);cross(v,t-max(a+.75,c['dil']-.55),*x);LB(v,t,c['dil']-.42,c['deeper']-.04,'NEVER DILATE IT','')
    elif t<c['bring']:                                # 14 deeper
        a=c['deeper'];u=ss(t,a+.25,a+.95);d=cur('A%d'%(8+int(round(2*u))));im=d['im'].copy();pile(im,'cp',34,t,7,.8);dx,dy=shake(t-a-.9,5)
        L=d['lab'];PC_=(L==5);k=(L==11)&(TB<.5+.35*math.sin(t*12));im[k]=(255,70,70)
        for i in range(3):
            q=((t-a)*1.5+i/3)%1;x,y=lp(196,166,q),lp(318,282,q);k_=np.array([(x-4,y-4),(x+2,y+20),(x+9,y+9),(x+20,y+2)],np.int32);cv2.fillPoly(im,[k_],(255,226,120));cv2.polylines(im,[k_],True,(40,14,10),1)
        v,p=view(im,*keys(t,[(a,(156+dx,250+dy,1.25)),(c['bring'],(160+dx,238+dy,1.62))]));gauge(v,t,a,60);LB(v,t,a+.05,c['bring']-.05,'IT PUSHES THE','PLUG IN DEEPER',p(-175+92*3.6,745-92*5.5));edge(v,(224,30,50)) if int(t*6)%2==0 else 0
    elif t<c['laser']:                                # 15 bring it down
        a=c['bring'];d=cur('A8','f');im=d['im'].copy();P=d['p2'];K=1-ss(t,c['drops']+.3,c['laser']-.1);val=lp(24,60,K);flow(im,P,t,16,.16,2.6,True,blk(P,240));n=len(PL['f']);pile(im,'fp',lp(26,90,K),t,2.6,K);pile(im,'f',lp(26,n,K),t,3.2,K);redcor(im,.4*K*(.6+.4*math.sin(t*8)),d['lab'])
        by=lp(-20,146,ss(t,c['drops']-.35,c['drops']));g=t-c['drops']
        if t>c['drops']-.4:bottle(im,52,by,(20,150,138),(40,176,160))
        if g>0:
            q=(g*1.5)%1
            if q<.75:drop(im,52,lp(by+8,214,(q/.75)**2),5)
            else:
                z=(q-.75)*4;cv2.ellipse(im,(56,220),(int(4+14*z),int(3+22*z)),0,100,260,(190,240,255),2)
        s=c['acet']
        if t>s-.1:
            for i in range(2):q=cl((t-s-.18*i)/.3);tablet(im,(27,30)[i],lp(560,(298,330)[i],1-(1-q)**2),15)
        v,p=view(im,*keys(t,[(a,(150,240,1.10)),(c['drops']-.35,(150,240,1.10)),(c['drops'],(130,240,1.10)),(c['laser'],(130,244,1.10))]));column(v,t,a-.1,val,a);LB(v,t,a+.05,c['drops']-.05,'BRING THE','PRESSURE DOWN',None,GRN);LB(v,t,c['drops'],s-.06,'EYE DROPS','',None,GRN,40 if False else 366);LB(v,t,s,c['laser']-.05,'AND','ACETAZOLAMIDE',None,GRN,366)
    elif t<c['again']:                                # 16 laser makes a new way
        a=c['laser'];z=c['tiny']+.25;w=c['way'];
        if t<z:k='A8'
        elif t<z+.75:k='H%d'%min(2,int((t-z)/.25))
        else:k='R%d'%min(6,int(ss(t,z+.75,z+1.85)*6.99))
        d=cur(k);im=d['im'].copy();P=d['p'];HQ=(-175+float(ES[k].mid(np.float64(4.75)))*92,HP[1])
        if t<z+.75:pile(im,'cp',34,t,7,.4)
        else:
            q=t-z-.75;pile(im,'cp',lp(34,0,cl(q/1.6)),t,7,0.,np.where(cv2.erode(np.isin(d['lab'],(3,4)).astype(np.uint8),np.ones((9,9)))>0,3,0));flow(im,P,t,20,.20,7,qm=.34+q*.62)
        if a+.35<t<z+.8:                              # beam through the clear cornea
            g=cl((t-a-.35)/.12);x0,y0=0,HP[1]+58;x1,y1=lp(x0,HP[0],g),lp(y0,HP[1],g);on=t>z-.15
            for th,co in((11,(110,10,30)),(6,(255,50,70)),(2,(255,236,226))) if on else ((2,(255,60,70)),):cv2.line(im,(int(x0),int(y0)),(int(x1),int(y1)),co,th)
            if on:
                r=np.random.default_rng(int(t*30));x,y=HP
                for i in range(18):an=r.uniform(0,6.28);l=r.uniform(8,34);cv2.line(im,(int(x+5*math.cos(an)),int(y+5*math.sin(an))),(int(x+l*math.cos(an)),int(y+l*math.sin(an))),[(255,250,220),(255,200,90),(255,120,60)][i%3],1)
                cv2.circle(im,(int(x),int(y)),int(8+4*math.sin(t*50)),(255,250,230),-1)
            else:cv2.circle(im,(int(HP[0]),int(HP[1])),9,(255,60,70),1);cv2.circle(im,(int(HP[0]),int(HP[1])),2,(255,200,200),-1)
        dx,dy=shake(t-z,3);v,p=view(im,*keys(t,[(a,(150+dx,262+dy,1.10)),(z,(140+dx,286+dy,1.4)),(z+.75,(140,290,1.55)),(w,(144,280,1.45)),(c['again'],(150,256,1.14))]));gauge(v,t,a,24 if t<z+.75 else lp(24,15,ss(t,z+.75,w+.8)));LB(v,t,a+.1,w-.05,'A LASER MAKES','A TINY HOLE',p(*HQ) if t>z+.6 else None);LB(v,t,w,c['again']-.05,'A NEW','WAY OUT',p(*HQ),GRN)
    elif t<c['this']:                                 # 17 lights down again
        a=c['again'];s=a+.36;dk=clunk(t,s);im=front(t,pupil(t,s,17,38),0,0,dk,0,0.);v,p=view(im,*keys(t,[(a,(148,250,1.10)),(s,(148,250,1.12)),(c['this'],(148,240,1.42))]));gauge(v,t,a,15);LB(v,t,a+.1,c['this']-.05,'LIGHTS DOWN','AGAIN',None,BLU)
    else:                                             # 18 it gets through, then the loop
        a=c['this'];e=DUR-.42;u=ss(t,a+.1,a+.8);d=cur('D%d'%int(round(u*7)));im=d['im'].copy();flow(im,d['p'],t,22,.26,7);im2=im
        v,p=view(im,*keys(t,[(a,(150,256,1.14)),(a+1.1,(154,246,1.34)),(e,(154,240,1.42))]));gauge(v,t,a,15);LB(v,t,a+.1,e-.03,'THIS TIME','IT GETS THROUGH',p(-175+92*3.70,745-92*5.62),GRN)
        if t>e:w=(t-e)/.42;v2,_=view(front(0,17,0,0,0,0,0.),148,250,1.10);v=mosaic(v if w<.4 else v2,max(0,1-abs(w-.4)/.4))
    return cuts(v,t,C,['look','made','her','lights','bunch','tap','red','rain','pound','scan','nobody','stuck','dont','deeper','bring','laser','again','this'])
if __name__=='__main__':main('glaucoma',frame,DUR,sys.argv)
