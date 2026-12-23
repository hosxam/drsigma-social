"""the front heart artery cut lengthways: a healthy one that can widen, one with plaque in its wall, and the plaque when its cap cracks"""
from kit import *
import kit
_b=kit._b;X,Y=X_,Y_;A_='/home/claude/px/vid/repairclock/a/'
TH=math.radians(20);CX,CY=150,226;U=(X-CX)*math.cos(TH)+(Y-CY)*math.sin(TH);V=-(X-CX)*math.sin(TH)+(Y-CY)*math.cos(TH)
xy=lambda u,v:(CX+u*math.cos(TH)-v*math.sin(TH),CY+u*math.sin(TH)+v*math.cos(TH))
BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];L=(20,3,10)
wv=lambda u:4*np.sin(u/41.)+2*np.sin(u/19.+1);HW=50.;GAP=15.
bump=lambda u:np.exp(-np.abs((np.asarray(u,float)-4)/72.)**3.6)*(1+.05*np.sin(np.asarray(u)/9.))
top=lambda u,hw,pl:-hw+wv(u)+9*pl*np.exp(-(np.asarray(u,float)/60.)**4)
low=lambda u,hw,pl:hw+wv(u)-pl*(2*HW-9-GAP)*bump(u)
n2,n3,n7,n1=noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,1,8)
def put_(im,k,pal,v,d=.7):q=ramp(np.clip(v,0,.99),hx(pal),d);im[k]=q[k]
def wall(im,d,s,up):
    """layers outward from the lumen edge. d distance, s along"""
    q=(s/24)%1
    k=(d>0)&(d<=9);put_(im,k,'6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6',.62+.2*np.cos((q-.5)*2*np.pi)-.045*d+.03*n2);nu=k&(np.abs(q-.5)<.21)&(np.abs(d-4.8-1.2*np.cos((q-.5)*6))<2.2);im[nu]=(96,40,104);im[nu&(d<4.6)]=(166,98,164);im[k&(q<.06)&(d>1.4)]=(96,20,40);im[k&(d<1.6)]=(255,230,218)
    e=11+1.8*np.sin(s*.55);k=(d>9)&(d<=13.5);im[k]=(74,14,34);im[k&(np.abs(d-e)<1.25)]=(255,214,160);im[k&(np.abs(d-e+.8)<.5)]=(255,244,214)
    k=(d>13.5)&(d<=34);w=np.sin(d*1.10+1.7*np.sin(s*.06)+n7*.8);put_(im,k,'2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8',.47+.24*w+.07*n2-.010*(d-13));c=np.floor((d*1.10+1.7*np.sin(s*.06)+n7*.8)/(2*np.pi));nn=k&(np.sin(s*.17+c*2.3)>.86)&(w>.15);im[nn]=(84,26,78);im[nn&(w>.75)]=(150,78,140)
    k=(d>34)&(d<=36.4);im[k]=(58,10,28);im[k&(np.sin(s*.5)>-.2)]=(238,178,130)
    k=(d>36.4)&(d<=50);put_(im,k,'4a2418 7a4428 a86c40 cc9a64 e8c896 faeccc',.52+.27*np.sin(d*.85+2.4*np.sin(s*.045+1)+1.4*n7)+.05*n2);im[np.abs(d-50.3)<.9]=(24,8,20)
def vasa(im,pts,hw):                                     # the wall's own tiny vessels
    for u,v in pts:x,y=xy(u,v+wv(u));cv2.circle(im,(int(x),int(y)),5,L,-1);cv2.circle(im,(int(x),int(y)),4,(226,110,96),-1);cv2.circle(im,(int(x),int(y)),2,(120,14,28),-1);im[int(y)-1,int(x)-1]=(255,150,130)
def heartmuscle(dead):
    pal='1c0408 3a0a12 641420 942630 bc443e dc6a56 f0967a' if not dead else '100a18 1e1428 30203a 463250 5e4866 7a6480 98849a'
    a=-.22;u=U*math.cos(a)+V*math.sin(a);w=-U*math.sin(a)+V*math.cos(a);b=(w+5*np.sin(u/47.)+3*np.sin(u/21.+w/60.))/18.;f=b%1;row=np.floor(b);v=.22+.56*np.sin(np.pi*f)**.8+.05*n2+.10*np.sin(u*1.25+row)*(f>.12)*(f<.88);im=ramp(np.clip(v,0,.99),hx(pal),.75).copy();im[f<.07]=L;dk=((u+row*37)%74)<1.8;im[dk&(f>.07)]=(46,8,22) if not dead else (20,12,30);im[(((u+row*37-1.8)%74)<1.4)&(f>.07)]=(250,176,140) if not dead else (140,122,146)
    nu=((((u+row*37-38)%74)-0)/9.);nu=np.where(nu>4.1,nu-74/9.,nu);k=(nu**2+((f-.5)/.23)**2)<1;im[k]=(86,34,96);im[k&(((nu+.3)**2+((f-.40)/.13)**2)<.6)]=(150,92,158);return im
def fat():
    im=cells(H,W,31,27,hx('6a4410 9a6a1c c8942e e8bc4c f8da7e fff0b8'),(84,48,14),14,rot=.3)[0].astype(np.uint8);k=(n7>1.0);return im
def outside(dead=False):
    im=np.where((V<0)[...,None],fat(),heartmuscle(dead)).astype(np.uint8);return im
CAPS=[(118,[(-190,108),(-120,120),(-40,112),(40,126),(120,114),(200,124)]),(158,[(-190,156),(-110,170),(-30,160),(60,176),(140,162),(210,172)]),(210,[(-150,206),(-60,220),(30,208),(110,226),(210,214)])]
CP=[]
for _,P in CAPS:
    q=np.array(P,float);u=np.linspace(q[0,0],q[-1,0],160);CP.append(np.array([xy(a,np.interp(a,q[:,0],gaussian_filter(q[:,1],.0))+6*math.sin(a/17.)) for a in u]))
def capill(im,dead):
    for P in CP:
        p=[P.round().astype(np.int32)];cv2.polylines(im,p,False,L,9);cv2.polylines(im,p,False,(232,120,104) if not dead else (120,92,120),7);cv2.polylines(im,p,False,(110,14,30) if not dead else (52,24,56),4)
def lumen(im,k,t_,l_):
    c=(t_+l_)/2;h=np.maximum((l_-t_)/2,1);r=(V-c)/h;put_(im,k,'1c040e 3a0814 5e101e 84202c a83438 c85048',.60-.44*np.abs(r)**1.7+.05*n3+.08*np.sin(U/7.+n7)*(np.abs(r)>.35),.9)
def build(hw,pl,dead=False):
    im=outside(dead).copy();capill(im,dead);t_,l_=top(U,hw,pl),low(U,hw,pl);bt=hw+wv(U);dt=t_-V;s=U*(1+(hw-HW)*.004)
    k=(dt>0)&(dt<=51);w=im.copy();wall(w,dt,s,True);im[k]=w[k];db=V-bt;k=(db>0)&(db<=51);w=im.copy();wall(w,db,s+11,False)
    if pl:                                                # the inner lining runs over the plaque, so below it the wall starts at the elastic layer
        q=bump(U)>.06;w2=w.copy();im[k&~q]=w[k&~q];kk=k&q;im[kk]=w[kk];z=kk&(db<9);put_(im,z,'5a1c30 8a3444 b45a5c d88a7e f2bca4',.5+.25*np.sin(U*.5+db)+.06*n2)
    else:im[k]=w[k]
    if pl:
        pk=(V>l_)&(V<=bt)&(bump(U)>.03);d=V-l_;B=(bt-l_)
        # fibrous cap: bundles of collagen that follow the surface, spindle cells between them
        put_(im,pk,'7a2c40 a8505a d07e7a ecaa9a fad2c0 fff0e4',.56+.24*np.sin(d*1.35+1.2*np.sin(U*.07)+n7*.6)+.05*n2);nn=pk&(np.sin(U*.21+np.floor(d/4.6)*2.1)>.90)&(np.sin(d*1.35+1.2*np.sin(U*.07)+n7*.6)>.1);im[nn]=(104,40,96)
        capw=13-5.5*np.exp(-((U+34)/14.)**2)+1.2*n7;core=pk&(d>capw)&(V<bt-3)&(np.abs(U-4)<66+3*n7);ed=np.minimum(d-capw,bt-3-V)
        fo=cells(H,W,13,12,hx('6a4410 9a6c1e c89a38 ecc662 fbe49a fff6d0'),(96,54,20),5,nuc=(2.6,2.2,[(96,50,40),(140,84,60),(180,120,90)],.6))[0].astype(np.uint8);im[core]=fo[core]
        nec=core&((((U-6)/43.)**2+((V-(l_+bt)/2-4)/(np.maximum(B/2-15,1)))**2)<1+.12*n7);put_(im,nec,'7a5418 b08430 dcb452 f4da88 fff0bc fffbe6',.50+.12*n3+.10*n1);im[nec&(n1>1.55)]=(150,96,40)
        r=np.random.default_rng(4)                        # cholesterol clefts and flecks of calcium
        ys,xs=np.nonzero(nec)
        for i in range(int(26*pl) if len(ys)>400 else 0):
            j=r.integers(len(ys));a=r.uniform(-.5,.5)+TH;l=r.uniform(5,11);p=np.array([(xs[j]-l*math.cos(a),ys[j]-l*math.sin(a)),(xs[j],ys[j]-1.8),(xs[j]+l*math.cos(a),ys[j]+l*math.sin(a)),(xs[j],ys[j]+1.8)]).round().astype(np.int32);cv2.fillPoly(im,[p],(255,254,240));cv2.polylines(im,[p],True,(170,120,60),1)
        for i,(u,v) in enumerate(((-38,40),(-28,47),(34,42),(44,36),(10,48)) if pl>.8 else ()):
            x,y=xy(u,v);p=cv2.ellipse2Poly((int(x),int(y)),(8-i%3,5),20+i*30,0,360,60);cv2.fillPoly(im,[p],(226,226,232));cv2.polylines(im,[p],True,(120,110,130),1);cv2.line(im,(int(x)-3,int(y)-2),(int(x)+1,int(y)-2),(255,255,255),1)
        e=core&(ed<1.3);im[e]=(110,50,30)
        # lining of the plaque
        q=((U*1.05)/22)%1;k=pk&(d<6.5);put_(im,k,'6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6',.68+.2*np.cos((q-.5)*2*np.pi)-.05*d);nu=k&(np.abs(q-.5)<.2)&(np.abs(d-3.8)<1.8);im[nu]=(110,50,112);im[k&(q<.06)&(d>1.4)]=(96,20,40);im[pk&(d<1.6)]=(255,234,222);im[pk&(np.abs(d-6.8)<.7)]=(130,40,60)
    k=(V>=t_)&(V<=l_);lumen(im,k,t_,l_);im[np.abs(V-t_)<.9]=(44,4,16);im[np.abs(V-l_)<.9]=(44,4,16)
    vasa(im,((-104,-hw-43),(-30,-hw-44),(70,-hw-43),(-92,hw+44),(52,hw+43),(128,hw+44)),hw);return im
# crack: a ragged split through the thin shoulder of the cap, into the fatty core
UC=-34.
def crackmask(q):
    l_=low(U,HW,1);d=V-l_;jag=2.4*np.sin(V*.9)+1.6*np.sin(V*.41+1);w=(1.2+8.5*q)*np.clip(1-d/(4+34*q),0,1)**.6;return (np.abs(U-UC-jag*q-d*.25)<w)&(d>-1)&(d<4+34*q),d
def clotfield():
    r=np.random.default_rng(6);x,y=xy(UC+4,low(UC,HW,1)-1);du,dv=U-UC-4,V-(low(UC,HW,1));d=np.sqrt((du/np.where(du>0,1.9,.95))**2+(dv*1.05)**2);return d+4.0*n7*.5+1.0*n3
def clottex():
    im=cells(H,W,10,9,hx('2c0410 520a18 86162a b42a30 d84c40 f08668'),(28,2,10),21)[0].astype(np.uint8);r=np.random.default_rng(3)
    for i in range(150):
        x,y=r.uniform(20,280),r.uniform(90,330);a=r.uniform(0,3.14);l=r.uniform(12,30);P=bez([(x,y),(x+l*math.cos(a)+r.uniform(-6,6),y+l*math.sin(a)),(x+2*l*math.cos(a+.3),y+2*l*math.sin(a+.3))],8).round().astype(np.int32);cv2.polylines(im,[P],False,(70,20,20),2);cv2.polylines(im,[P],False,(250,214,140),1)
    for i in range(260):_b(im,r.uniform(20,280),r.uniform(90,330),r.uniform(1.8,3.0),hx('5a3a70 8a64a0 b894c8 e0c8ec fff4ff'),(40,14,50))
    return im
LV=np.linspace(46,68,9)
def make():
    f=A_+'art.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o=dict(h=[build(h,0) for h in LV],p=build(HW,1),g=[build(HW,q) for q in(.08,.22,.38,.54,.70,.85)],pd=build(HW,1,True),cf=clotfield().astype(np.float32),ct=clottex());pickle.dump(o,open(f,'wb'));return o
AR=make()
# ---- blood: steady tables so that cells speed up where the pipe is narrow
_us=np.linspace(-200,200,801)
def table(hw,pl):w=low(_us,hw,pl)-top(_us,hw,pl);s=np.r_[0,np.cumsum((w[1:]+w[:-1])/2*np.diff(_us))]/ (2*HW);return s
TB={0:table(HW,0),1:table(HW,1)}
def sc_(s,f):
    h,w=s.shape[:2];return cv2.resize(s,(max(3,int(round(w*f))),max(3,int(round(h*f)))),interpolation=0)
RC=RB[0];RS=[sc_(s,.80) for s in RC]
_r=np.random.default_rng(5);CEL=[(_r.uniform(),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28)) for _ in range(150)]
def blood(im,t,tr,hw,pl,n,block=None):
    """tr = distance the blood has moved (px in the wide part)"""
    T_=TB[pl];S_=T_[-1]
    for i,(p,o,k,ph) in enumerate(CEL[:n]):
        s=(p*S_+tr)%S_;u=float(np.interp(s,T_,_us));a,b=float(top(u,hw,pl)),float(low(u,hw,pl));h=(b-a)/2;m=max(0.,h-8);v=(a+b)/2+o*m+(1.3*math.sin(t*3+ph) if m>6 else 0);x,y=xy(u,v)
        if not(-10<x<W+10 and -10<y<H+10):continue
        if block is not None and block[int(cl(y,0,H-1)),int(cl(x,0,W-1))]:continue
        M.spr(im,(RC if h>15 else RS)[int(k+t*2.2+ph)%8],x,y)
OXS=[]
def _ox():
    for r in(2.4,3.0):
        n=9;q=np.zeros((n,n,3),np.uint8);q[:]=(1,2,3);M.blob(q,4,4,r,r,OX,(8,20,40));OXS.append(np.dstack([q,((q!=(1,2,3)).any(-1)*255).astype(np.uint8)]))
_ox()
def oxygen(im,t,rate,sp=1.,start=-200):
    """oxygen riding the small vessels inside the muscle"""
    for j,P in enumerate(CP):
        for i in range(9):
            if (i*.618+j*.21)%1>rate:continue
            u=(i/9+t*.16*sp+j*.13)%1;p=P[int(u*159)];M.spr(im,OXS[i%2],p[0],p[1])
def growing(t,k,tr,n=70):
    if k>=1:return sick(t,tr)
    j=int(cl(k)*6.999);im=(AR['h'][2] if j==0 else AR['g'][j-1]).copy();oxygen(im,t,.7);q=0 if j==0 else (.08,.22,.38,.54,.70,.85)[j-1];blood(im,t,tr,HW,1,n) if False else _bl(im,t,tr,q,n);return im
def _bl(im,t,tr,q,n):
    w=low(_us,HW,q)-top(_us,HW,q);TB[q]=TB.get(q) if q in TB else np.r_[0,np.cumsum((w[1:]+w[:-1])/2*np.diff(_us))]/(2*HW);blood(im,t,tr,HW,q,n)
def healthy(t,o,tr,n=90):
    i=int(round(cl(o)*8));im=AR['h'][i].copy();oxygen(im,t,.5+.5*o,1+1.2*o);blood(im,t,tr,LV[i],0,n);return im
def sick(t,tr,dusk=0.,n=62,crack=0.,clot=0.,ox=.7,sweep=True):
    """dusk 0..1: the muscle past the gap loses its colour"""
    im=AR['p'].copy()
    if dusk>0:
        g=np.clip((U+70)/60.,0,1)*(V>104+wv(U));k=(BB+.10*n7<g*dusk*1.15);im[k]=AR['pd'][k]
    oxygen(im,t,ox,1.);blk=None
    if clot>0:blk=(AR['cf']<clot*62)&(V>top(U,HW,1)-0)&(V<low(U,HW,1)+0)
    blood(im,t,tr,HW,1,n,blk)
    if crack>0:
        k,d=crackmask(crack);e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;e&=~k&(d>0);im[e]=(255,226,206);put_(im,k,'2c020a 5a0814 921822 c43030 ec5a48',.65-.012*d+.08*n3)
        if crack<.98 or clot<.2:                           # fat grains wash out
            for i in range(14):
                q=(t*.9+i/14)%1;u=UC+(120*q)*(.6+.4*math.sin(i));v=float(low(u,HW,1))-3-9*abs(math.sin(i*2.1))*min(1,q*3);x,y=xy(u,v);_b(im,x,y,1.8,hx('9a6c1e ecc662 fff6d0'),(70,40,10)) if crack>.25 and v>float(top(u,HW,1))+2 else None
    if clot>0:
        im[blk]=AR['ct'][blk];e=blk&~(cv2.erode(blk.astype(np.uint8),np.ones((3,3)))>0);im[e]=(30,2,10);e2=blk&~e&~(np.roll(np.roll(blk,2,0),2,1));im[e2]=np.clip(im[e2]*1.25+20,0,255).astype(np.uint8)
    return im
if __name__=='__main__':
    import time;t0=time.time();o=[healthy(0,0,0),healthy(0,1,0),sick(0,0),sick(1,30,1.,ox=.2),sick(0,0,.6,crack=.6),sick(0,0,1.,crack=1,clot=1.,ox=.1)];print((time.time()-t0)/6)
    cv2.imwrite('/home/claude/px/vid/repairclock/t/ar.png',np.concatenate(o,1)[...,::-1])
