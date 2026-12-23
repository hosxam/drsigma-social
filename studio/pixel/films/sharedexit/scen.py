import sys;sys.path.insert(0,'/home/claude/px/vid/sharedexit')
from ppl import *
from secgeo import *
_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
SEC=_l('sec');SCI=_l('sci');ORG=_l('org');PRP=_l('prp');DIN=_l('din');WAR=_l('ward');HAL=_l('hall');XRY=_l('xray');FOOD=_l('food');QP=_l('prop');SEC['df']=[(a!=b).any(-1)&SEC['head'] for a,b in SEC['L']];X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W]
INK=(14,8,22);n1,n2,n6,n20=[noise(H,W,s,i+60) for i,s in enumerate((1,2,6,20))];AMB=(240,170,40);CYA=(40,170,190);VIO=(150,96,220);LIM=(130,180,40)
def shadow(im,m,x,y,sc=1.,rot=0.,off=9,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0)&(BB[:im.shape[0],:im.shape[1]]<.85);im[mm]=(im[mm]*k).astype(np.uint8)
def over(im,d,al=None):m=d['m'] if al is None else d['m']&(BB<al);im[m]=d['im'][m]
def bg(p,gx=110,gy=170,g=.30,b=.34):return ramp(np.clip(b+.06*n20+.02*n2+g*np.exp(-(((X-gx)/120)**2+((Y-gy)/160)**2)),0,.99),hx(p),.9).astype(np.uint8)
NIGHT=bg('12041e 200a30 341246 4e1e60 6c2e7c 8a4696 a868b0');TEALB=bg('03161c 062830 0c3e46 165a60 28787a 44989a 72bab6');SAND=bg('4a1408 70240e 963a18 b85628 d47640 ea9a60 f6be88')
# ------------------------------------------------ the cut
def ang16(dx,dy):return int(round(math.atan2(-dx,-dy)/(2*math.pi)*16))%16
def pill(im,x,y,dx,dy,L,r,k=1.,col=(190,250,246)):
    """clear shell, long axis along (dx,dy)"""
    R=int(L+r+4);x0,x1,y0,y1=max(0,int(x)-R),min(im.shape[1],int(x)+R),max(0,int(y)-R),min(im.shape[0],int(y)+R)
    if x1-x0<3 or y1-y0<3:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);n=math.hypot(dx,dy)+1e-6;u=((xx-x)*dx+(yy-y)*dy)/n;v=(-(xx-x)*dy+(yy-y)*dx)/n;d=np.hypot(np.maximum(np.abs(u)-L,0),v)-r;s=im[y0:y1,x0:x1];b=np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0];big=r>30
    q=(d<0)&(b<.30);s[q]=np.clip(s[q]*.45+np.array(col)*.55,0,255).astype(np.uint8);w=3.4 if big else 1.5;q=np.abs(d+w/2)<w/2;s[q]=col;q=(d>=0)&(d<(2.2 if big else 1.3));s[q]=(10,44,60)
    lx=(xx-x)*.7+(yy-y)*.7;q=(d<-w-1)&(d>-w-1-(r*.22))&(lx<-(r*.62));s[q]=(246,255,252)
def shards(im,x,y,q,R=14,n=8,seed=0):
    if not 0<q<1:return
    for i in range(n):
        a=i*6.283/n+seed;d=R*(.7+1.9*q);cx,cy=x+math.cos(a)*d,y+math.sin(a)*d+R*q*q;w=R*.34*(1-.6*q);p=np.array([[math.cos(a+1.5+q*3+j*2.1)*w,math.sin(a+1.5+q*3+j*2.1)*w] for j in range(3)])+[cx,cy];cv2.fillPoly(im,[p.astype(np.int32)],(214,252,248));cv2.polylines(im,[p.astype(np.int32)],True,(14,60,80),1)
def sc_s(im,x,y,dx,dy,st='sleep',size='s'):
    a,m=SCI[size][st][ang16(dx,dy)];put(im,a,m,x,y)
SNIP=('a0','a1','a2','a1')
_r=np.random.default_rng(5);BU=_r.uniform(0,1,80);BO=_r.uniform(-.8,.8,80);BF=_r.uniform(0,6.28,80)
def cut(t,cx,cy,d=0.,hot=0.,bile=0.,flow=1.):
    """300 x 520 window of the cut; d 0..1 how far the pipes are blown up, hot 0..1 how much of the gland is on fire; returns im, dx, dy"""
    x0=int(cl(round(cx-W/2),0,TW-W));y0=int(cl(round(cy-H/2),0,TH-H));s=(slice(y0,y0+H),slice(x0,x0+W));li_=int(round(cl(d)*5));A,B=SEC['L'][li_];im=A[s].copy()
    if hot>0:
        f=SEC['f'][s]+.02*math.sin(t*9);k=f<hot*1.12;im[k]=B[s][k];e=(np.abs(f-hot*1.12)<.012)&SEC['df'][li_][s]&(BB<.6);im[e]=(255,226,140)
    Rc=rcb(d)
    for i in range(80):      # bile motes ride down the pipe
        u=(BU[i]+bile)%1;j=int(u*109);p=CB[j];nx,ny=(CB[min(109,j+1)]-CB[max(0,j-1)]);n=math.hypot(nx,ny)+1e-6;o=BO[i]*(Rc[j]-4);x=p[0]-ny/n*o+1.3*math.sin(t*1.6+BF[i])-x0;y=p[1]+nx/n*o-y0
        if 1<x<W-3 and 1<y<H-3:
            if i%3==0:im[int(y):int(y)+2,int(x):int(x)+2]=(246,255,170)
            else:im[int(y),int(x)]=(220,246,110)
    return im,x0,y0
def track(u):
    """u 0..1 along the pancreas pipe, 1..1.35 the short shared pipe, then out into the bowel"""
    if u<=1:P=PD;v=u
    elif u<=1.35:P=CH;v=(u-1)/.35
    else:
        q=u-1.35;d0=CH[-1]-CH[-4];d0=d0/np.hypot(*d0);return CH[-1]+d0*q*150+np.array([0,60*q*q]),d0
    a,b=pt(P,max(0,v-.02)),pt(P,min(1,v+.02));return pt(P,v),(b-a)/(np.hypot(*(b-a))+1e-6)
def stone_at(u):
    """u 0..1 down the bile pipe, 1..2 down the shared pipe, 2 = wedged in the door"""
    if u<=1:return pt(CB,u)
    return pt(CH,min(1.,(u-1)*.60)) if u<=2 else pt(CH,.60+min(.4,(u-2)))+np.maximum(0,u-2.4)*np.array([-90.,120.])
def stone(im,x,y,rot,k='st0_19'):
    f=PRP[k];a,m=f[int(rot)%len(f)];shadow(im,m,x,y,1.,0,5,.6);put(im,a,m,x,y)
def chips(im,x,y,t,n=6,seed=0,col=((255,210,140),(236,140,80),(255,236,190)),R=16):
    for i in range(n):
        u=(t*2.6+i*.37+seed*.21)%1;a=i*2.4+seed;xx=int(x+math.cos(a)*R*u*1.6);yy=int(y+math.sin(a)*R*u+18*u*u);s=2 if u<.6 else 1
        if 1<xx<W-3 and 1<yy<H-3:im[yy:yy+s+1,xx:xx+s+1]=INK;im[yy:yy+s,xx:xx+s]=col[i%3]
# awake scissors at work in the gland : (x,y,dx,dy)
GLP=[(296,222,-.2,-1.),(352,316,.9,.5),(278,372,-.3,1.),(392,176,.3,-1.),(346,408,.5,.9),(406,372,1.,.2),(240,452,-.4,.9),(316,472,.2,1.),(410,470,.7,.7)]
def gang(im,t,x0,y0,k,out=1.):
    """k = how many are at work; each comes out of the pipe and starts on a lobule"""
    for i,(x,y,dx,dy) in enumerate(GLP):
        q=cl(k-i)
        if q<=0:continue
        j=int(np.hypot(PD[:,0]-x,PD[:,1]-y).argmin());p=PD[j]*(1-q)+np.array([x,y])*q;w=t*7+i*1.9;b=2.6*math.sin(w*.5)*(q>=1);xx,yy=p[0]+dx*b-x0,p[1]+dy*b-y0
        if -20<xx<W+20 and -20<yy<H+20:
            st=SNIP[int(w)%4] if q>=1 else 'a1';sc_s(im,xx,yy,dx,dy,st,'m')
            if q>=1:chips(im,xx+dx*24,yy+dy*24,t+i*.3,7,i,R=20)
# ------------------------------------------------ pressure
def hud(v,p,q=1.,t=0.):
    if q<=0:return
    y=int(lp(-60,24,q));x,w,h=12,246,34
    if y<0:return
    hot=p>.6;v[y+3:y+h+3,x+3:x+w+3]=(8,4,14);v[y-1:y+h+1,x-1:x+w+1]=INK;v[y:y+h,x:x+w]=(30,14,44);v[y:y+2,x:x+w]=(230,60,70) if hot else (60,200,200);txt(v,(x+7,y+3),'PRESSURE',VT(32),(255,120,110) if hot else (150,236,230))
    for i in range(10):
        a=x+118+i*12;on=p*10>i+.05;c=((70,210,190),(120,210,120),(240,200,70),(250,140,50),(240,60,60))[i//2] if on else (58,36,74)
        if on and hot and int(t*8)%2 and i>=int(p*10)-1:c=(255,220,200)
        v[y+8:y+h-7,a:a+9]=c;v[y+8:y+10,a:a+9]=tuple(min(255,int(z*1.25)) for z in c)
# ------------------------------------------------ organs
def _al(P):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return lambda u:(np.interp(u*l[-1],l,P[:,0]),np.interp(u*l[-1],l,P[:,1]))
def beads(im,P,t,n,r,c0,c1,sp=.4,a=0.,b=1.):
    f=_al(P)
    for i in range(n):
        u=a+(b-a)*((i/n+t*sp)%1);x,y=f(u);cv2.circle(im,(int(x),int(y)),r+1,c0,-1);cv2.circle(im,(int(x),int(y)),r,c1,-1);im[int(y)-1,int(x)-1]=(255,255,255)
def organs(t,view='far',glass=0.,hot=0.,bile=1,juice=1,gb=True,pd=1.,cb=1.,src=None):
    o=ORG[view];im=(NIGHT if src is None else src).copy();L=[o['liv'],o['org']]+([o['gb']] if gb else []);m=np.zeros((H,W),bool)
    for d in L:m|=d['m']
    s=np.roll(np.roll(m,11,0),8,1)&~m;im[s]=(im[s]*.42).astype(np.uint8);over(im,o['liv'])
    if glass>0:over(im,o['livg'],glass)
    over(im,o['org'])
    if hot>0:over(im,o['hot'],hot)
    q=o['cb']['m']&(o['org']['m']|~o['liv']['m']|(BB<max(glass,.25)))&(BB<cb);im[q]=o['cb']['im'][q]
    if gb:
        g=o['gb'];s=np.roll(np.roll(g['m'],5,0),4,1)&~g['m'];im[s]=(im[s]*.6).astype(np.uint8);over(im,g)
    over(im,o['pd'],pd);P=o['p'];r=3 if view=='near' else 2
    if bile:beads(im,P['cy'],t,4,r,(40,70,6),(244,255,150));beads(im,P['cb'],t,6,r,(40,70,6),(244,255,150))
    if juice:beads(im,P['pd'],t,11,r,(6,60,80),(214,255,250),.30)
    return im
def ring(v,x,y,r,t,t0,col=(255,226,120)):
    q=t-t0
    for d in(0,.35):
        k=(q-d)%.9/.9
        if q>d:cv2.circle(v,(x,y),int(r*(1+.55*k)),INK,4);cv2.circle(v,(x,y),int(r*(1+.55*k)),col,2)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    p=[(int(x-9*s),int(y)),(int(x-2*s),int(y+8*s)),(int(x+12*s),int(y-10*s))];p=p[:2]+[p[2]] if q>.1 else p[:2]
    for w,c in((int(9*s),INK),(int(5*s),(70,220,140))):cv2.polylines(v,[np.array(p,np.int32)],False,c,max(1,w))
# ------------------------------------------------ inside the pancreas pipe, close
def _duct():
    v=.20+.40*np.exp(-((Y-215)/150.)**2)+.05*n6+.03*n2+.05*np.sin(X*.035+Y*.02+n20);im=ramp(np.clip(v,0,.99),hx('04202e 083a4c 0e5a6c 168292 26aab4 50cccc 8ee8e0'),.9).astype(np.uint8)
    for s,y0 in((-1,66),(1,404)):
        d=(Y-y0-5*np.sin(X*.05+s))*s;k=d>0;im[k]=ramp(np.clip(.56+.16*np.sin(d*.5+.6*n6)+.05*n2-.004*d,0,.99),hx('2a0a30 4c1a4a 742e60 a04a74 c87088 e8a0a0 fcd0bc'),.8)[k];k=(d>0)&(d<9+4*np.sin(X*.22));im[k]=ramp(np.clip(.70+.1*np.sin(X*.44)+.06*n1,0,.99),hx('7a2c50 b45c74 e89c9c ffdcc8'),.6)[k];im[np.abs(d)<1.6]=(24,4,16)
    return im
DUCT=_duct()
def big(im,x,y,st,sc=.72,rot=0.,shell=1.,al=None):
    a,m=SCI['b'][st];put(im,a,m,x,y,sc,rot)
    if shell>0:th=math.radians(rot);pill(im,x,y-2,-math.sin(th),-math.cos(th),34*sc/.72,44*sc/.72)
def zz(v,x,y,t,n=2):
    for i in range(n):
        u=(t*.7+i/n)%1;txt(v,(int(x+10*u+4*math.sin(u*7)),int(y-34*u)),'z' if u<.4 else 'Z',VT(32),(240,250,255),'mm',(20,40,70))
# ------------------------------------------------ inside the bowel, where dinner arrives
def _gut():
    r=np.hypot((X-150)*1.15,(Y-215))+8*n20;v=.60-.45*np.exp(-(r/95.)**2)+.16*np.sin(r*.17+n6*.5)+.05*n2-.0012*(Y-200);im=ramp(np.clip(v,0,.99),hx('1c0620 3a0e34 621a48 8c2e5a b44c6c d47280 ee9e9a fcccba'),.9).astype(np.uint8);return im
GUTB=_gut()
def _fat():
    im=np.zeros((120,150,3),np.uint8);y,x=np.mgrid[0:120,0:150].astype(float);d=(np.abs((x-75)/62)**4+np.abs((y-60)/42)**4);m=d<1;n=noise(120,150,5,3);c,_,_=cells(120,150,13,12,hx('8a5a20 c08a38 e2b458 f6d684 feecb4 fffae0'),(150,96,40),4,warp=n*2,jit=.4,lw=1.);sh=np.clip(1.10-.0022*((x-40)+(y-20)),.62,1.2)[...,None];im=np.clip(c*sh,0,255).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(50,20,10);return im,m|e
FATC=_fat();STK=FOOD['chunk']['steak']
def half(im,A,x,y,sc,gap,rot,seed=0):
    """a chunk falling apart along a jagged cut"""
    a,m=A;h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];c=xx-w/2+4*np.sign(np.sin(yy*.5+seed))+(yy-h/2)*.15
    for s in(-1,1):k=m&(c*s>0);put(im,a,k,x+s*gap,y+gap*.25,sc,rot-s*gap*.6)
# ------------------------------------------------ ultrasound screen
UP=hx('050302 120c06 241a0e 3c2c18 584224 786038 9c8254 c2aa7c e4d2ac fcf4dc')
def _us():
    ax,ay=150.,60.;b=.30+.05*n20+.05*n6;u=(X-150)*math.cos(.42)+(Y-236)*math.sin(.42);w=-(X-150)*math.sin(.42)+(Y-236)*math.cos(.42);R=34*np.clip(1-(u/86)**2,0,1)**.5*(1+.22*u/86);gb=np.abs(w)<R;b+=.5*np.exp(-((Y-118-5*np.sin(X/40.))/2.)**2)+.35*np.exp(-((Y-138)/9.)**2)*(.6+.4*np.sin(X/8.+n20));b=np.where(gb,.015,b);b+=.75*np.exp(-((np.abs(w)-R)/2.2)**2)*(np.abs(u)<87);b+=.18*((w>R)&(w<R+80)&(np.abs(u)<70))
    S=[]
    for uu,r in((52,11),(30,12),(8,9)):
        rr=34*math.sqrt(max(0,1-(uu/86)**2))*(1+.22*uu/86);ww=rr-r+1;x=150+uu*math.cos(.42)-ww*math.sin(.42);y=236+uu*math.sin(.42)+ww*math.cos(.42);S.append((x,y,r))
    for x,y,r in S:
        dx,dy=x-ax,y-ay;L=math.hypot(dx,dy);al=((X-ax)*dx+(Y-ay)*dy)/L;ac=np.abs((X-ax)*dy-(Y-ay)*dx)/L;b=np.where((al>L)&(ac<r*.95*al/L),b*.10,b);d=np.hypot(X-x,Y-y);b=np.where(d<r,.34,b);b=np.where((np.abs(d-r+1.5)<2.4)&(((X-x)*dx+(Y-y)*dy)/L<r*.25),1.3,b)
    an=np.arctan2(X-ax,Y-ay);ds=np.hypot(X-ax,Y-ay);return b,(np.abs(an)<.62)&(ds>44)&(ds<330),ds,S
USB,USF,USD,USS=_us()
SPK=[]
for i in range(4):r_=np.random.default_rng(i+9).standard_normal((H,W));import scipy.ndimage as nd_;g=nd_.gaussian_filter(r_,(1.,1.8));SPK.append(np.abs(g/g.std()))
def monitor(t,on=1.):
    im=TEALB.copy();sp=.6*SPK[0]+.4*SPK[1+int(t*12)%3];v=np.clip(USB,0,1.4)*(.30+.62*sp)*np.clip(1.15-.0014*USD,.5,1.2);v+=.5*np.exp(-((USD-48)/3.)**2);s=np.zeros((H,W,3),np.uint8);s[:]=(6,10,18);f=USF&(USD<44+290*on);s[f]=ramp(np.clip(v,0,.99),UP,.7)[f];k=f&(np.abs(USD-44-(t*300)%290)<1.6);s[k]=np.clip(s[k].astype(int)+50,0,255)
    d=PRP['mon'];shadow(im,d['m'],150,228,1.,0,14);put(im,d['im'],d['m'],150,228);k=(X>24)&(X<276)&(Y>74)&(Y<380);im[k]=(8,10,18);k=(X>27)&(X<273)&(Y>77)&(Y<377);im[k]=s[k];return im
