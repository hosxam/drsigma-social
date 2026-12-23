"""painted places: riding arena at sunset, gallery wall, shoulder x-ray, ultrasound fan, theatre, CT, switchboard"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from kit import *
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
HERE='/home/claude/px/vid/borrowedache/';X,Y=X_,Y_;BB=np.tile(B8,(H//8+1,W//8+1))[:H,:W];RIM=BB+.5
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
SKY=hx('2a1444 47205c 6c2c6c 943a72 bc4c70 dc6668 f08664 f8a86c fccb84 fee8ac');SAN=hx('3c1c34 5a2c40 7a3e48 9a5450 b86e58 d08a64 e2a876 f0c690 f9e0b2 fff2d4')
def palm(im,x,y,h,s,r,col=(58,22,58),hi=(120,48,84)):
    P=bez([(x,y),(x+3*s,y-h*.5),(x+9*s,y-h)],14)
    for i,(a,b) in enumerate(zip(P,P[1:])):cv2.line(im,tuple(a.astype(int)),tuple(b.astype(int)),col,max(2,int(5-i*.2)));cv2.line(im,(int(a[0])-1,int(a[1])),(int(b[0])-1,int(b[1])),hi,1)
    tx,ty=P[-1]
    for k in range(11):
        a=-math.pi*(k/10)+.0;L=h*.40*(1+.15*r.random());e=(tx+math.cos(a)*L,ty+math.sin(a)*L*.45+L*.42);c=(tx+math.cos(a)*L*.55,ty+math.sin(a)*L*.62-5);q=bez([(tx,ty),c,e],12)
        for i in range(11):
            p=q[i];d=(q[i+1]-q[i]);d/=np.linalg.norm(d)+1e-6;l=(6+3*math.sin(i/11*math.pi))*(1-i/14)
            for sg in(-1,1):cv2.line(im,tuple(p.astype(int)),(int(p[0]+d[0]*l*.6-sg*d[1]*l),int(p[1]+d[1]*l*.6+sg*d[0]*l*.9+2)),hi if sg<0 and i%2 else col,1)
def arena():
    r=np.random.default_rng(5);v=np.clip((Y-20)/250,0,1)**1.15*.93+.03*noise(H,W,30,4)
    cl_=noise(H,W*1,34,8);st=gf(r.standard_normal((H,W)),(3.2,34));st/=st.std();v+=.075*np.clip(st-.35,0,1.6)*(Y<230);v+=.45*np.exp(-np.hypot((X-62),(Y-208)*1.15)/46.);im=ramp(np.clip(v,0,.99),SKY,.9).astype(np.uint8)
    cv2.circle(im,(62,206),19,(255,238,180),-1);cv2.circle(im,(62,206),16,(255,250,214),-1)
    for i,(b,am,wl,c0,c1) in enumerate(((236,14,120,(126,54,104),(190,84,104)),(250,9,76,(92,38,84),(150,62,90)))):
        h=b-am*np.sin(X[0]/wl*6.28+i*2.1)-4*np.sin(X[0]/31+i);k=Y>h;im[k]=c0;e=(Y>h)&(Y<h+4+5*np.sin(X/18+i))&(RIM<.6);im[e]=c1
    for x,h,s in((238,120,1),(266,92,-1),(214,74,-1),(18,84,1),(286,132,1)):palm(im,x,266,h,s,r)
    # tribune roof / stable far left is left out: open desert behind the rail
    g=Y>262;d=np.clip((Y-262)/258,0,1);sv=.66-.20*d+.05*noise(H,W,20,9)+.05*np.sin(Y*.9/(1+d*2)+2*noise(H,W,16,3))*(d<.5);sv+=.14*np.exp(-np.abs(X-62-(Y-262)*.10)/(30+60*d))*(1-d);n=r.random((H,W));sv+=.10*(n>.965)-.12*(n<.03);sd=ramp(np.clip(sv,0,.99),SAN,.9);im[g]=sd[g]
    for i in range(46):                      # hoof prints
        x=r.uniform(0,300);y=285+r.random()**.7*225;s=.35+(y-262)/200.;cv2.ellipse(im,(int(x),int(y)),(int(5*s)+1,int(2.6*s)+1),r.uniform(-20,20),0,360,(150,84,82),-1);cv2.ellipse(im,(int(x),int(y+1)),(int(5*s)+1,int(2.6*s)+1),0,10,170,(246,206,150),1)
    for y,h in((228,7),(248,6)):              # white rail
        im[y+h:y+h+2]=(im[y+h:y+h+2]*.5).astype(np.uint8);im[y:y+h]=(226,196,200);im[y:y+2]=(255,240,226);im[y+h-1]=(150,104,140)
    for x in range(-6,300,58):im[222:276,x if x>0 else 0:x+8]=(214,184,196);im[222:276,max(0,x):max(0,x)+2]=(255,240,226);im[222:276,x+7:x+8]=(136,92,130);im[274:278,max(0,x-2):x+26]=(im[274:278,max(0,x-2):x+26]*.6).astype(np.uint8)
    return im
def soft(im,z,cx,cy,k=.86):
    """the same place, nearer and out of focus, still pixel art"""
    A=np.float32([[z,0,150-z*cx],[0,z,260-z*cy]]);q=cv2.warpAffine(im,A,(W,H),flags=1,borderMode=cv2.BORDER_REPLICATE);q=cv2.GaussianBlur(q,(0,0),4.5)*k;return (np.floor((q+BB[...,None]*16)/14)*14).clip(0,255).astype(np.uint8)
# ------------------------------------------------ the shoulder film: painted as densities on her LEFT shoulder (joint to the right of the chest on the picture)
def xray():
    s=2;hh,ww=300*s,230*s;yy,xx=np.mgrid[0:hh,0:ww].astype(float)/s;r=np.random.default_rng(2)
    def poly(P,n=200):P=np.array(P,float);Q=np.r_[P,P[:1]];u=np.linspace(0,len(P),n);C=np.stack([np.interp(u,range(len(Q)),Q[:,i]) for i in(0,1)],1);C=gf(C,(n/len(P)/3.2,0),mode='wrap');m=np.zeros((hh,ww),np.uint8);cv2.fillPoly(m,[np.round(C*s).astype(np.int32)],1);return m>0
    def bone(m,cort=2.2,den=.30,edge=.30):d=edt(m)/s;return np.where(m,den*np.clip(d/3,0,1)+edge*np.exp(-((d-cort*.55)/(cort*.62))**2),0)
    v=np.zeros((hh,ww));body=poly([(-30,70),(20,48),(70,36),(130,30),(176,44),(206,84),(216,140),(212,200),(208,330),(-30,330)]);d=edt(body)/s;v+=np.where(body,.20*np.clip(d/26,0,1)**.6+.05,0)
    mus=gf(r.standard_normal((hh,ww)),(14,5));v+=.018*mus/mus.std()*body
    lung=poly([(-30,120),(20,108),(62,120),(92,160),(104,220),(108,330),(-30,330)]);v-=.20*gf(lung.astype(float),3)
    for i in range(6):                                # ribs across the lung
        y0=128+i*31;P=[];m=np.zeros((hh,ww),np.uint8);C=bez([(-20,y0-26),(48,y0-24),(98-3*i*0,y0+10+4*i),(112,y0+58)],40);cv2.polylines(m,[np.round(C*s).astype(np.int32)],False,1,int(9*s));v+=bone(m>0,1.4,.07,.13)
    sca=poly([(56,102),(92,92),(120,96),(134,104),(138,128),(133,146),(120,160),(110,196),(96,232),(84,246),(72,226),(60,170),(52,130)]);v+=bone(sca,1.7,.07,.16)
    spine=poly([(52,110),(90,98),(128,82),(150,70),(154,77),(128,96),(92,110),(54,120)]);v+=bone(spine,1.6,.09,.12)
    cor=poly([(112,102),(120,92),(134,92),(141,101),(136,108),(124,107)]);v+=bone(cor,1.8,.12,.20)
    acr=poly([(138,72),(158,62),(180,64),(188,72),(180,79),(156,80)]);v+=bone(acr,1.8,.14,.22)
    cla=poly([(-24,96),(22,84),(66,70),(108,64),(134,62),(147,64),(147,73),(130,75),(104,78),(66,84),(24,98),(-24,110)]);v+=bone(cla,2.3,.16,.26)
    HX=lambda P:[(a-5-2*(b<150),b) for a,b in P]
    hum=poly(HX([(150,94),(166,87),(184,92),(195,105),(198,122),(194,142),(190,170),(188,210),(188,330),(162,330),(162,210),(160,176),(153,152),(145,136),(141,118),(143,103)]),260);v+=bone(hum,2.8,.20,.28);can=poly([(166,180),(175,180),(176,330),(165,330)]);v-=.10*gf(can.astype(float),2)
    tr=gf(r.standard_normal((hh,ww)),(1.4,.9));v+=.022*tr/tr.std()*(hum|sca|acr);v+=.012*r.standard_normal((hh,ww));v=gf(v,.9)[::s,::s];v=np.clip((v-.0)/.86,0,1)**.92
    return v
FILM_=hx('020408 060c14 0c1824 142638 1f384e 2f4e68 456a84 628a a2'.replace('628a a2','628aa2')+' 88aabc b0cad6 d6e6ea f6fcfa')
def goldframe(im,x0,y0,x1,y1,w=17):
    G=hx('2c1206 542808 84480e b4701a d8982c f0bc48 fcd878 fff0b4 fffbe6');yy,xx=np.mgrid[y0-w:y1+w,x0-w:x1+w].astype(float);d=np.minimum(np.minimum(xx-(x0-w),x1+w-1-xx),np.minimum(yy-(y0-w),y1+w-1-yy));top=(np.minimum(xx-(x0-w),yy-(y0-w))<=d+.1);k=d<w;u=np.where((yy-(y0-w)<=d+.1)|(yy-(y0-w)>y1-y0+2*w-2-d-.1),xx,yy)
    pr=.46+.30*np.sin(d/w*math.pi*2.2+.4)*np.where(top,1,-1)+.12*np.sin(u*.62)*((d>4)&(d<12))+.06*np.where(top,1,-1);im2=G[np.clip(np.floor(np.clip(pr,0,.99)*9+np.tile(B8,(xx.shape[0]//8+1,xx.shape[1]//8+1))[:xx.shape[0],:xx.shape[1]]*.7),0,8).astype(int)];im2[(d<1)|((d>=w-1)&(d<w))]=(30,12,8);s=im[y0-w:y1+w,x0-w:x1+w];s[k]=im2[k]
    for cx,cy in((x0-w//2,y0-w//2),(x1+w//2,y0-w//2),(x0-w//2,y1+w//2),(x1+w//2,y1+w//2)):
        for q,c in((11,(40,16,8)),(10,(190,120,34)),(7,(248,206,100)),(4,(150,84,20)),(2,(255,244,190))):cv2.circle(im,(cx,cy),q,c,-1)
def gallery():
    r=np.random.default_rng(1);v=.30+.05*noise(H,W,24,3)+.05*(np.floor(X/20)%2);v+=.42*np.exp(-((X-150)/90)**2-((Y-220)/170)**2)
    im=ramp(np.clip(v,0,.99),hx('12081c 1e0e2c 2e163e 422052 5a2e68 76407e 925692 ae72a4'),.9).astype(np.uint8);k=Y>430;w=ramp(np.clip(.30+.25*np.exp(-((X-150)/80)**2)+.06*np.sin(X*.2+3*noise(H,W,12,5)),0,.99),hx('1c0c10 341618 502420 70362a 904c36 b06844'),.8);im[k]=w[k];im[424:434]=(206,170,150);im[424:426]=(250,226,200);im[433]=(60,24,30);return im
# ------------------------------------------------ ultrasound: her left flank. spleen, kidney, diaphragm, and the black stripe that should not be there
US=hx('030405 0a0d10 14191d 20272c 2f383e 414c53 58646b 748088 939fa6 b4bfc4 d5dde0 f6fafa')
def usfan(t,fluid):
    AX,AY=135,26;x,y=np.meshgrid(np.arange(270.),np.arange(400.));dx,dy=x-AX,y-AY;R=np.hypot(dx,dy);th=np.arctan2(dx,dy);fan=(np.abs(th)<.76)&(R>34)&(R<322);i=int(t*12)%6;return x,y,R,th,fan,i
_sp=[(lambda n:n/n.std())(gf(np.random.default_rng(40+i).standard_normal((400,270)),(1.0,1.7))) for i in range(6)];_sp0=(lambda n:n/n.std())(gf(np.random.default_rng(60).standard_normal((400,270)),(1.6,2.6)))
def ultra(t,fl,br=0.):
    """returns 400x270 grey picture; fl 0..1 how wide the black stripe is"""
    x,y,R,th,fan,i=usfan(t,fl);oy=3*math.sin(t*2.0);sp=_sp0*.8+_sp[i]*.35;g=.20+.075*sp+.05*np.sin(R*.13+sp)
    def el(cx,cy,a,b,ro):c,s=math.cos(ro),math.sin(ro);u=(x-cx)*c+(y-cy-oy)*s;w=-(x-cx)*s+(y-cy-oy)*c;q=np.hypot(u/a,w/b)*(1+.035*np.sin(np.arctan2(w,u)*3+1));return q,u,w
    q,u,w=el(122,150,88,45,.30);S=q<1;g[S]=(.37+.045*sp)[S];k,u2,w2=el(184,234,62,31,.42);K=(k<1)
    f=5+13*fl;gap=(np.hypot(0,0),);d_s=(q-1)*50;F=(q>=1)&(d_s<f*1.35*(.45+.75*np.clip((w/45)+.5,0,1)))&(fl>.02);g[K]=(.24+.045*sp)[K];kk=k<.52;g[kk]=(.62+.12*sp)[kk];g[(k>.96)&(k<1.06)]=.72
    F&=(k>1.05);sub=(q>=1)&(d_s<f*.9)&(w<0)&(u<30)&(fl>.02);F|=sub;g[F]=(.015+.012*sp)[F];g[(q>.965)&(q<1.02)]=.66
    dq,ud,wd=el(118,152,112,66,.30);D=(np.abs(dq-1)<.030)&(ud<34)&(wd<20);g[D]=.93;up=(dq>1.03)&(ud<40)&(wd<10);g[up]=(.10+.05*sp+.10*(np.sin(R*.42)>.75))[up]
    for a0 in(-.52,.40):sh=(np.abs(th-a0)<.055)&(R>66);g[sh]*=.42
    g*=np.clip(1.25-R/420,0,1.2);g[~fan]=0;e=fan&((R<38)|(R>319)|(np.abs(th)>.752));g[e]=np.maximum(g[e],.30);g=np.where(fan,np.clip(g*1.55-.03,0,.99),0);return g,dict(sp=(122,150+oy),fl=(int(118+58*0),int(150+oy+49)),F=F,k=(184,234+oy),fan=fan)
