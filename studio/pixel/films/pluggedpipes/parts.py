import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
sys.path.insert(0,'/home/claude/px/vid/saltykiss')
from facep import paint
AD='/home/claude/px/vid/pluggedpipes/a/';_l=lambda n:pickle.load(open(n if n[0]=='/' else AD+n+'.pkl','rb'))
X,Y=X_,Y_;BT=np.tile(B8+.5,(66,38))[:H,:W];spr=M.spr
TEAL=(20,170,140);BLUE=(50,120,230);AMB=(240,160,40);PLUM=(150,60,160)
PI=_l('pipe');PR=_l('props');BOY=_l('boy');BA=_l('baby');PAL=BA.pop('PAL')
def sh(im,m,dy,dx,f=.6):
    s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def rp(v,p,a=.8):return ramp(np.clip(v,0,.99),hx(p),a)
# ------------------------------------------------ lung tissue behind the pipes: rounded air sacs
def tissue(pal,seed,line,w=W):
    r=np.random.default_rng(seed);h=560;g=36;P=[]
    for j,y in enumerate(range(-20,h,g)):
        for x in range(-20,W+40,g):P.append((x+(j%2)*g/2+r.uniform(-8,8),y+r.uniform(-8,8),r.uniform(-60,60)))
    P=np.array(P);d=np.stack([(X-a)**2+(Y-b)**2+c for a,b,c in P],-1);i=d.argsort(-1)[...,:2];d1=np.take_along_axis(d,i[...,:1],-1)[...,0];d2=np.take_along_axis(d,i[...,1:2],-1)[...,0];e=(np.sqrt(np.maximum(d2,0))-np.sqrt(np.maximum(d1,0)));q=P[i[...,0]];dx,dy=X-q[...,0],Y-q[...,1]
    v=.50-.016*(dx*.7+dy*.9)*-1*-1-.0011*(dx*dx+dy*dy)+.05*noise(H,W,2,seed)+.05*noise(H,W,30,seed+1);v-=.12*np.clip(np.hypot(X-150,(Y-250)*.6)/200,0,1);im=rp(v,pal,.9);k=e<4.2;im[k]=rp(.45+.2*noise(H,W,4,seed+2),line,.8)[k];im[(e>=4.2)&(e<5.6)]=(8,10,20);return im
TB=tissue('06181c 0a2a30 0f4046 165a5e 237a7a 3c9c96 6cc0b4',3,'2a1c30 54304a 8a4a60 b87078')
TP=tissue('150a24 24123a 381c52 4e2a6a 683c84 865aa0 aa84be',8,'30101e 5c2034 90384a c06468')
# ------------------------------------------------ pipes
SCL,CY0,CP,SP=1.2,292,math.cos(math.radians(17)),math.sin(math.radians(17))
A0,AW=math.radians(-9),math.radians(50);BY=(-242,-198,-154,-110,-66,-22,22,66,110,150.)
def ri(y,s,w=0.):
    g=math.exp(-((y-5)/105.)**2);return max(3.,52*(1-s*.5*g)*(1-s*.36*g)-w*18)
def ro(y,s):return 74*(1-s*.5*math.exp(-((y-5)/105.)**2))
def sc_(x,y,z,k=SCL,cx=150,cy=CY0):return cx+x*k,cy-(y*CP-z*SP)*k,y*SP+z*CP
def paste(im,d,x0=0,wob=1.):
    a,m=d['im'],d['m']
    if x0==0 and m.shape[1]==W:
        sh(im,m,10,9,.5);im[m]=a[m]
    else:
        z=im[:,x0:x0+m.shape[1]];s=np.roll(np.roll(m,8,0),7,1)&~m;z[s]=(z[s]*.5).astype(np.uint8);z[m]=a[m]
def vis(d,x,y,z,x0=0):
    x,y=int(x)-x0,int(y);
    return 0<=x<d['z'].shape[1] and 0<=y<H and z>d['z'][y,x]
def ball(im,x,y,r,pal,line=(8,14,50)):M.blob(im,x,y,r,r,pal,line)
def mkball(r,pal,line):
    n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,hx(pal),line);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
DRUG=[mkball(r,'0a1e7a 1a4ad8 4c8cff a4d0ff ffffff',(4,8,44)) for r in(2.6,3.4,4.4)]
AIR=[mkball(r,'5aa0c0 a8dcec e4faff ffffff',(20,40,70)) for r in(1.6,2.3)]
def mkcell(r,seed):
    n=int(r*3+9)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r*1.2,r,hx('2c1a2c 54384c 806070 a88c94 cab4b4 e8dcd6'),(24,8,20),rot=seed);M.blob(a,n//2+1,n//2,r*.62,r*.42,hx('1c0c2c 34183f 543060 7a5488'),(44,20,54),rot=seed+.6);k=(a!=(1,2,3)).any(-1);return np.dstack([a,k*255]).astype(np.uint8)
CEL=[mkcell(r,s) for r,s in((4.5,.3),(5.6,1.2),(6.6,2.2),(5.0,2.8))]
VS=_l('/home/claude/px/vid/emptychair/a/virus.pkl')
def rec(am,pal):
    a,m=am;v=(a@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(20,20))[:a.shape[0],:a.shape[1]];p=hx(pal);o=p[np.clip((np.clip(v*1.12,0,.99)*len(p)+b*.8).astype(int),0,len(p)-1)].astype(np.uint8);k=v<.10;o[k]=(20,10,30);return np.dstack([o,m.astype(np.uint8)*255])
VIR={k:[rec(q,'1a0a3a 3c1a78 6a34b8 a05ce8 d49cff f8e4ff') for q in VS[k]] for k in('mid','sm')}
_r=np.random.default_rng(4);AP=[(_r.uniform(-1,1),_r.uniform(-.5,.9),_r.uniform(),_r.uniform(.8,1.25),i) for i in range(46)]
def air(im,d,t,s,w,flow,cx=150,k=SCL,x0=0,plug=0.,n=46,vel=150):
    """air going down the pipe; crowds and speeds up where it is narrow; with a plug it can only use the slit on the left"""
    for a,b,q,sp,i in AP[:int(n*(.25+.75*flow))]:
        u=(q+t*vel/420*sp*(.45+.55*flow))%1;y=178-400*u;r=ri(y,s,w)-3
        if plug>0:
            e=112*plug**.7
            if y<e+16 and i%5 and flow<.6:      # most of it is stopped on top of the plug
                y=e+9+7*abs(math.sin(t*5+i*2))+(i%4)*5;x,z=a*r*.8,b*r*.5
            elif abs(y)<e+10:g=ss(e+10-abs(y),0,14);x=lp(a*r*.7,-(ri(y,s,w)+3)+1.2*math.sin(i+t*9),g);z=lp(b*r*.5,16,g)
            else:x,z=a*r*.8,b*r*.5
        else:x,z=a*r*.85,b*r*.6
        X0,Y0,Z0=sc_(x,y,z,k,cx)
        if vis(d,X0,Y0,Z0+4,x0) or (plug>0 and abs(y)<112*plug**.7-4):
            j=math.exp(-((y-5)/70.)**2)*max(s,plug);L=int(3+9*j)
            if L>5:X0,Y0=int(X0),int(Y0);cv2.line(im,(X0,Y0-L),(X0,Y0+2),(24,50,80),3);cv2.line(im,(X0,Y0-L),(X0,Y0+2),(214,246,255),1)
            else:spr(im,AIR[i%2],X0,Y0)
def bandpt(y,s,sd,k=SCL,cx=150):
    a=A0+sd*AW;r=ro(y,s)*.98+2;return sc_(r*math.sin(a),y,r*math.cos(a),k,cx)
def drug(im,t,t0,s,w=0.,k=SCL,cx=150,n=18,plug=0.,stay=9.):
    """blue beads fall in, cross the wall and sit on the muscle rings"""
    for i in range(n):
        q=t-t0-i*.035
        if q<0:continue
        sd=(-1)**i;yb=BY[3+(i//2)%6] if n>8 else BY[5+(i//2)%3];jx=5*math.sin(i*2.7);jy=5*math.cos(i*4.1);u=ss(q,0,.42);a=.5*math.sin(i*1.9);r=ri(yb,s,w)
        x1,y1,_=sc_(a*r*.8,lp(230,yb,u),8,k,cx);x2,y2,_=bandpt(yb,s,sd,k,cx);h=ss(q,.36,.62);x=lp(x1,x2+jx*k*.7,h);y=lp(y1,y2+jy*k*.7,h)
        spr(im,DRUG[(i%3) if k>1 else i%2],x,y)
        if .6<q<.85:cv2.circle(im,(int(x),int(y)),int(5+50*(q-.6)),(150,200,255),1)
_pr=np.random.default_rng(12);PC=[(_pr.uniform(-.75,.8),_pr.uniform(-.92,.92),i) for i in range(22)]
def plugcells(im,t,p,k=SCL,cx=150,fall=None):
    e=112*max(p,.001)**.7
    for a,b,i in PC:
        y=b*104
        if abs(y)>e-9:
            if p<.02 or abs(y)>e+60:continue
        r=22*min(1,.25+.85*p);x=a*r+2;z=math.sqrt(max(0,r*r-(a*r)**2))
        if abs(y)>e-9:continue
        X0,Y0,_=sc_(x,y,z,k,cx);spr(im,CEL[i%4 if k>1 else (0 if i%2 else 3)],X0,Y0+.8*math.sin(t*2+i))
def falling(im,d,t,t0,t1,n=20,k=SCL,cx=150):
    for i in range(n):
        q=(t-t0-(t1-t0)*i/n)/.75
        if 0<=q<1:
            y=lp(190,70*math.sin(i*2.3),q**1.4);x=24*math.sin(i*1.7)*(1-.3*q);X0,Y0,_=sc_(x,y,18,k,cx);A=CEL[i%4];put(im,A[...,:3],A[...,3]>0,X0,Y0,1.,t*200+i*50)
def rings(im,x,y,t,n=3,v=1.7,R=70,col=AMB,y1=None):
    for j in range(n):
        p=(t*v+j/n)%1;r=int(8+R*p)
        for th,c in((4,(60,30,6)),(2,col if p<.65 else tuple(int(z*.6) for z in col))):cv2.ellipse(im,(int(x),int(y)),(r,int(r*.55)),0,20,160,c,th)
# ------------------------------------------------ gauges (screen space)
def flowbar(v,t,val,x=14,y=26,w=242,name='AIRFLOW',t0=-9):
    y=int(lp(-50,y,ss(t,t0,t0+.15)));
    if y<4:return
    h=34;col=(70,240,190) if val>.6 else (250,180,60) if val>.33 else (255,82,84);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,136,150);v[y:y+h,x:x+w]=(10,20,32);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+4),name,SK,(170,210,214));n=(w-12)//11;f=val*n+.35*math.sin(t*7)
    for i in range(n):c=col if i<f else (30,46,62);v[y+16:y+29,x+6+i*11:x+14+i*11]=c
    if val<.33 and int(t*5)%2:v[y:y+h,[x,x+w-1]]=(255,82,84)
def wave(v,t,x,y,w,h,amp,name,col=None,jx=0):
    col=col or ((255,176,60) if amp>.3 else (70,240,190));x+=int(jx);v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(120,136,150);v[y:y+h,x:x+w]=(14,18,40);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+4),name,SK,(190,206,224));u=np.arange(0,w-8);T=t*3-u/ w*2.2
    en=(.35+.65*np.abs(np.sin(T*1.9)))*(.6+.4*np.sin(T*13.7));A=(h-20)/2*amp*en*np.sign(np.sin(u*2.6+np.floor(t*30)*1.7));A+=(1-amp)*2.4*np.sin(u*.10-t*5);p=np.stack([x+4+u,y+h/2+5+A],1).round().astype(np.int32);cv2.polylines(v,[p],False,tuple(int(c*.45) for c in col),3);cv2.polylines(v,[p],False,col,1)
# ------------------------------------------------ people
TAB=np.zeros((256,16,3));NN=np.ones(256)
for i,p in PAL.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(16),len(p)-1)]
def bcol(d):
    pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BT-.5)*.75),0,n-1).astype(np.intp);return TAB[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()}
def boyimg(a):
    im,m=a['im'].copy(),a['m'].copy()   # knitted collar in front of the neck
    q=((X-150)/37)**2+((Y-292)/15)**2;k=(q<1.45)&(q>.62)&(Y>288);im[k]=rp(.62-.004*(X-120)+.12*np.sin(np.arctan2(Y-292,(X-150)*.45)*30),'0c1638 182a5e 28468c 3c68b4 5c90d2 8cb8e6 bcd8f4',.7)[k];e=((np.abs(q-1.45)<.09)|(np.abs(q-.62)<.06))&(Y>288);im[e]=(10,14,44);m|=k;return im,m
BO=[boyimg(a) for a in BOY]
def bl(t,ph=.6,per=2.9):q=(t+ph)%per;return 2 if q<.11 else 1 if q<.17 else 0
def boy(im,t,x=0,y=0,turn=1,lid=None,br=1.):
    a,m=BO[(3 if turn else 0)+(bl(t,.9) if lid is None else lid)];s=1+.006*br*math.sin(t*3);A=np.float32([[1,0,x],[0,s,y+520*(1-s)]]);a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=1);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=1)>0;sh(im,m,9,9,.55);im[m]=a[m]
def baby(im,t,x,y,rot=0.,sc=1.,lid=None,br=1.,rate=6.4,still=False,kind='mid'):
    """br = size of the breathing under the blanket. sprite centre lands on x,y"""
    l=(1 if bl(t) else 0) if lid is None else lid
    a,m=BC[kind][(0 if still else (int(t*2.2)%6)*2)+l] if kind=='mid' else BC[kind][l]
    b=br*math.sin(t*rate);yy=np.clip((Y-(222 if kind=='mid' else 322))/70,0,1)*np.clip((500-Y)/200,0,1);mx=150+(X-150)*(1-.045*b*yy);my=Y+3.6*b*yy+(.8*b);a=cv2.remap(a,mx.astype(np.float32),my.astype(np.float32),0,borderMode=1);m=cv2.remap(m.astype(np.uint8),mx.astype(np.float32),my.astype(np.float32),0,borderMode=0)>0
    A=cv2.getRotationMatrix2D((150,260),rot,sc);A[0,2]+=x-150;A[1,2]+=y-260;a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,8,8,.55);im[m]=a[m];return A
MOM=_l('/home/claude/px/vid/saltykiss/assets_local/mom.pkl')[0]
def _mrec():
    im=MOM['im'].copy();v=(im@np.array([.3,.59,.11]))/255.;hh,ww=v.shape;b=np.tile(B8,(66,51))[:hh,:ww];pid=MOM['pid']
    for i,p in((1,'10283a 163e50 1e5a68 2c7a80 4a9c98 7cbeb0 b2dcca e4f6ea'),(2,'3a1a2c 5c2c40 844458 ac6472 cc8a90 e4b2b0 f6d8d0 fff2ea')):k=pid==i;q=hx(p);im[k]=q[np.clip((np.clip(v*(1.12 if i==1 else .96),0,.99)*len(q)+b*.8).astype(int),0,len(q)-1)][k]
    return im
MOM['im']=_mrec();FB=[int(v) for v in (lambda ys,xs:(ys.min()-2,ys.max()+3,xs.min()-2,xs.max()+3))(*np.nonzero(MOM['face']))]
@functools.lru_cache(100)
def _mom(o,wo,sm):
    z=(slice(FB[0],FB[1]),slice(FB[2],FB[3]));f=MOM['face'][z];r=MOM['im'].copy();b=np.clip(MOM['im'][z]*1.10+6,0,255);r[z]=np.where(f[...,None],paint(b,MOM['P'][z],f,o=o,worry=wo,smile=sm,gaze=(.3,-.3)),MOM['im'][z]);return r
def mom(im,t,x,y,rot=0.,o=.5,wo=0.,sm=.3):
    o=.05 if (t+1.3)%3.3<.12 else o;q=lambda v,n:round(v*n)/n;a=_mom(q(o,8),q(wo,5),q(sm,5));m=MOM['m'];y+=1.2*math.sin(t*2.1);A=cv2.getRotationMatrix2D((250,420),rot,1.);A[0,2]+=x-113;A[1,2]+=y-249
    a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=1);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0,borderMode=1)>0;sh(im,m,7,-6,.62);im[m]=a[m]
_hv=(HA@np.array([.3,.59,.11]))/255.;_hb=np.tile(B8,(HA.shape[0]//8+1,HA.shape[1]//8+1))[:HA.shape[0],:HA.shape[1]]
def rx(v,p,b):p=hx(p);return p[np.clip((np.clip(v,0,.99)*len(p)+b*.8).astype(int),0,len(p)-1)].astype(np.uint8)
def _mhand():
    h,w=HMk.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);al=(xx-150)*.80+(yy-150)*.52;im=rx(_hv*.98-.04,'3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e',_hb);m=HMk.copy();s=(cv2.dilate(HMk.astype(np.uint8),np.ones((25,25)))>0)&(al>58);nr=(xx-150)*-.52+(yy-150)*.80
    v=.50+.13*np.sin(al/5.2+.05*nr*nr/9)+.06*np.sin(al/2.6+1)-.25*np.exp(-(al-58)/5);im[s]=rx(v,'3a1a2c 5c2c40 844458 ac6472 cc8a90 e4b2b0 f6d8d0',_hb)[s];m|=s;o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(34,8,20);e=s&(np.abs(al-59)<1.2);im[e]=(250,226,220);return im,m|o
MH=_mhand()
# ------------------------------------------------ inhaler with spacer
def _spacer():
    """side view, mouthpiece at the right end; origin = lips"""
    a=np.zeros((120,190,3),np.uint8);m=np.zeros((120,190),np.uint8);d=PR['inh2'];put_=cv2.getRotationMatrix2D((150,270),0,.62);put_[0,2]+=34-150;put_[1,2]+=44-270
    ii=cv2.warpAffine(d['im'],put_,(190,120),flags=0);im_=cv2.warpAffine(d['m'].astype(np.uint8),put_,(190,120),flags=0)>0
    yy,xx=np.mgrid[0:120,0:190].astype(float);c=62.;R=np.interp(xx,[56,60,66,142,150,156,158,176],[10,17,19,19,12,8,7,7.5]);k=(np.abs(yy-c)<R)&(xx>56)&(xx<176);b=np.tile(B8,(15,24))[:120,:190];u=(yy-c)/R
    v=.42-.34*u+.38*np.exp(-((u+.55)/.16)**2);p=hx('2c5470 4a80a0 78aec8 a8d4e2 d4f0f6 ffffff');g=p[np.clip((np.clip(v,0,.99)*6+b*.8).astype(int),0,5)];a[k]=g[k]
    e=k&((np.abs(u)>.93)|(np.abs(xx-65)<1.2)|(np.abs(xx-143)<1.2));a[e]=(16,34,66);q=k&(xx>150);p=hx('2a4a9a 4878d0 84b0f0 d0e6ff');a[q]=p[np.clip((np.clip(.55-.4*u,0,.99)*4+b*.8).astype(int),0,3)][q];w=k&(xx<65);a[w]=p[np.clip((np.clip(.45-.4*u,0,.99)*4+b*.8).astype(int),0,3)][w]
    o=(cv2.dilate((k|im_).astype(np.uint8),np.ones((3,3)))>0)&~(k|im_);a[o]=(10,16,40);a[im_&~k]=ii[im_&~k];return a,k|im_|o,k&(xx>68)&(xx<140)&(np.abs(u)<.86)
SPA,SPM,SPC=[np.delete(q,np.s_[84:120],1) for q in _spacer()]
_mr=np.random.default_rng(2);MI=[(_mr.uniform(70,138),_mr.uniform(48,76),_mr.uniform(),i) for i in range(34)]
def spacer(im,x,y,rot,t,mist,press=0.):
    a=SPA.copy()
    if press>0:
        j=int(4*press);z=a[:40].copy();
    for px,py,q,i in MI:
        if q<mist:X0=int(70+(px-70+t*46)%36);Y0=int(py+3*math.sin(t*5+i));cv2.circle(a,(X0,Y0),2 if i%3 else 1,(40,96,230),-1);a[Y0-1,X0-1]=(190,224,255)
    A=cv2.getRotationMatrix2D((140,62),rot,.86);A[0,2]+=x-140;A[1,2]+=y-62;m=cv2.warpAffine(SPM.astype(np.uint8),A,(W,H),flags=0)>0;c=cv2.warpAffine(SPC.astype(np.uint8),A,(W,H),flags=0)>0;a=cv2.warpAffine(a,A,(W,H),flags=0);sh(im,m,7,6,.6);g=c&(BT<.30);im[m&~g]=a[m&~g];im[g]=(im[g]*.5+a[g]*.5).astype(np.uint8)
def puff(im,x,y,q,ang,n=60,pal=((84,140,250),(168,206,255),(240,250,255)),L=90,seed=1):
    """cloud of spray leaving x,y"""
    if not 0<=q<.8:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=ang+r.normal(0,.28);d=L*r.uniform(.3,1)*(1-math.exp(-q*7));s=r.uniform(1.3,5.2)*(.4+q*1.6)*(1-ss(q,.45,.8))
        if s>.8:cv2.circle(im,(int(x+d*math.cos(a)),int(y+d*math.sin(a))),int(s),pal[int(r.integers(3))],-1)
# ------------------------------------------------ living room
def _room():
    n2=noise(H,W,2,3);n9=noise(H,W,40,4);lt=np.exp(-(((X-40)/150)**2+((Y-60)/170)**2));im=rp(.40+.34*lt+.03*n2+.03*np.sin(X/300*2*np.pi*13)-.05*(X/300),'2c4038 446452 648a6c 8eac84 bccca0 e2e6c4 f8f6e0',.9)
    # window light falling across the wall
    for a in(0,46):
        q=(X-20-a)-(Y-40)*.35;k=(q>0)&(q<38)&(Y>34)&(Y<170)&(np.abs((Y-102))>3);im[k]=np.clip(im[k]*1.16+np.array([26,22,4]),0,255).astype(np.uint8)
    # two frames
    for x0,y0,w,h,p in((196,54,64,78,0),(264,82,40,50,1)):
        k=(X>=x0)&(X<x0+w)&(Y>=y0)&(Y<y0+h);s=np.roll(np.roll(k,6,0),5,1)&~k;im[s]=(im[s]*.6).astype(np.uint8);im[k]=(96,52,34);q=(X>=x0+5)&(X<x0+w-5)&(Y>=y0+5)&(Y<y0+h-5);u,v=(X-x0)/w,(Y-y0)/h;sk=rp(.9-.5*v+.03*n2,'c86a50 e8a070 f6cc94 fcecc4 fffbe8',.7) if p==0 else rp(.8-.4*v,'205078 4488b0 88c0d8 d0ecf0',.7);im[q]=sk[q]
        d1=q&(v>.62+.09*np.sin(u*7+p));im[d1]=rp(.5-.4*(v-.6)+.04*n2,'5a3040 8a4c54 b87864 dca67c',.7)[d1]
        if p==0:c=q&(np.hypot(X-x0-40,(Y-y0-28))<9);im[c]=(255,246,206)
        e=k&((X==x0)|(X==x0+w-1)|(Y==y0)|(Y==y0+h-1));im[e]=(30,14,14)
    # sofa
    top=212+6*np.sin(X/300*np.pi);k=Y>top;bv=.56-.0011*(Y-212)+.09*np.sin((X-20)/68*2*np.pi+1.2)+.05*n9*0+.05*n2+.25*np.exp(-((Y-top)/9)**2)+.10*lt;im[k]=rp(bv,'1c1238 30205a 4a3480 6a50a4 8e78c4 b8a6e0 e0d6f6',.9)[k];im[np.abs(Y-top)<1.3]=(20,10,34)
    for x in(16,84,152,220,288):k2=k&(np.abs(X-x-3*np.sin(Y/30))<1.2);im[k2]=(28,16,52)
    for x in(50,118,186,254):
        for y in(262,330):cv2.circle(im,(x,y),4,(28,16,52),-1);cv2.circle(im,(x-1,y-1),2,(150,130,206),-1)
    return im
ROOM=_room()
def motes(im,t,n=26,c=(255,250,214)):
    for i in range(n):
        x=(i*53.7+t*(6+i%5)*(1 if i%2 else -1)+8*math.sin(t+i))%W;y=(i*37.1+t*(5+i%4))%240
        if math.sin(t*2+i*1.7)>-.2:im[int(y),int(x)]=c
# ------------------------------------------------ lungs and the airway tree
LU=asset('lungs');TR=PR['tree'];TIP=TR['tips'][:,:2]
_lb=bgd('060a1c 0c1430 142248 20365e',5,(150,200,110));_ll=_lb.copy();put(_ll,LU['im'],LU['m'],150+.5,14+150*1.2,1.2);_lm=(_ll!=_lb).any(-1)&(Y>62)
def _ghost(c):
    g=(_ll@np.array([.3,.59,.11]))/255.;o=_lb.copy();o[_lm]=rp(g*.62+.10,c,.9)[_lm];e=_lm&~(cv2.erode(_lm.astype(np.uint8),np.ones((3,3)))>0);o[e]=(120,190,210);m=TR['m'];sh(o,m,5,4,.55);o[m]=TR['im'][m];return o
LUNG=_ghost('0a1a30 123048 1c4a62 2c6a7e 4a8c98');GEN=TR['g']
_tr=np.random.default_rng(8);WP=[]
for i in range(40):
    tp=TIP[int(_tr.integers(len(TIP)))];sd=-1 if tp[0]<150 else 1;e=np.array([122,178]) if sd<0 else np.array([188,183]);WP.append((np.array(bez([(150,24),(150,90),(150,150),(150,157)],8)+bez([(150,157),tuple((e+[150,157])/2),tuple(e)],5)) if False else np.array([(150,24),(150,90),(150,156),tuple(e),tuple(e*.45+tp*.55+[0,-6]),tuple(tp)]),_tr.uniform(),_tr.uniform(.8,1.2),i))
def along(P,u):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return np.interp(u*d[-1],d,P[:,0]),np.interp(u*d[-1],d,P[:,1])
def lungs(t,br=1.,virus=None,sick=0.,airn=30):
    s=1+.012*br*math.sin(t*5.5);im=LUNG
    if sick>0:
        im=im.copy();k=TR['m']&(GEN>=5);p=.5+.5*math.sin(t*6);z=im[k].astype(float);im[k]=np.clip(z*(1-.75*sick)+np.array([190+50*p,176+30*p,80])*.75*sick*(z.mean(-1,keepdims=True)/150),0,255).astype(np.uint8)
    im=cv2.warpAffine(im,np.float32([[s,0,150*(1-s)],[0,s,160*(1-s)]]),(W,H),flags=0,borderMode=1)
    if virus is None:
        for P,q,sp,i in WP[:airn]:
            u=(q+t*.55*sp)%1;x,y=along(P,u);spr(im,AIR[1 if u<.5 else 0],x+3*math.sin(i*2)*(1-u),y)
    else:
        for P,q,sp,i in WP:
            u=cl(virus*(1.05+.5*sp)-.42*q,0,1);x,y=along(P,u)
            if u>0:spr(im,VIR['sm'][int(t*8+i)%12],x+5*math.sin(i*2+t*3)*(1-u*.7),y+2*math.cos(t*4+i))
    return im
# ------------------------------------------------ the lining, close up
LI=_l('/home/claude/px/vid/emptychair/a/lining.pkl')
def _lin():
    im=LI['im'].copy();v=(im@np.array([.3,.59,.11]))/255.;lab=LI['lab'];bg=(Y<276+4*np.sin(X*.05+1))
    im[bg]=TP[bg]*0+rp(.34+.10*noise(H,W,22,9)+.25*np.exp(-(((X-150)/100)**2+((Y-120)/90)**2)),'12081c 24102e 3c1a42 5a2a56 80406c',.9)[bg]
    base=im.copy();hole=lab>=0;base[hole]=rp(.42+.14*noise(H,W,4,3)+.0022*(Y-300)+.05*noise(H,W,1,5),'22040c 480a16 7a161e a82c2c cc5444',.9)[hole];e=hole&(np.abs(Y-280-4*np.sin(X*.05+1))<0);C_=[]
    for i,(a,b,g) in enumerate(LI['cells']):
        m=lab==i
        if not m.any():C_.append(None);continue
        ys,xs=np.nonzero(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;a_=im[y0:y1,x0:x1].copy();mm=m[y0:y1,x0:x1];gv=(a_@np.array([.3,.59,.11]))[...,None];dead=np.clip(gv*np.array([.86,.80,.84])*.92+np.array([8,2,10]),0,255).astype(np.uint8);C_.append(dict(a=a_,d=dead,m=mm,x=(x0+x1)/2,y=(y0+y1)/2,g=g))
    return base,C_
LBASE,LC=_lin()
ORD=[9,4,13,7,11,2,15,6,10,1,16,5,12,3,8,14,0,17]
def lining(t,t0,t1):
    im=LBASE.copy();n=len(LC)
    for i,c in enumerate(LC):
        if c is None:continue
        r=ORD.index(i)/n;td=lp(t0,t1,r);q=t-td;h,w=c['m'].shape;x,y=c['x'],c['y']
        if q<0:
            for k in(-4,0,4):
                a=math.sin(t*9-(x+k)*.06)*5;yy=276+4*math.sin((x+k)*.05+1);p=np.array([(x+k,yy),(x+k+a*.4,yy-9),(x+k+a,yy-18)],np.int32);cv2.polylines(im,[p],False,(110,40,80),3);cv2.polylines(im,[p],False,(255,196,206),1)
            put(im,*_pad(c['a'],c['m']),x,y);
        else:
            k=ss(q,0,.18);a=c['d'] if (BT[0,0]<k or q>.08) else c['a'];up=ss(q,.22,1.2);ro_=(-1)**i*(70+13*(i%4))*up
            put(im,*_pad(a,c['m']),x+(-1)**i*16*up+3*math.sin(t*30)*(q<.2),y-(150+8*(i%5))*up-10*max(0,q-1.2),1-.25*up,ro_)
    for j,i in enumerate(ORD[:12]):     # the virus lands first
        c=LC[i]
        if c is None:continue
        td=lp(t0,t1,j/n);u=ss(t,td-.55,td-.10);
        if t<td+.35:spr(im,VIR['mid'][int(t*9+i)%12],c['x']+16*(1-u)*math.sin(t*8+i),lp(20,262,u)-60*ss(t,td,td+.35))
    return im
def _pad(a,m):
    h,w=m.shape;H2,W2=max(h,8),max(w,8);return a,m
# ------------------------------------------------ screen helpers
def tick(v,x,y,r,q,col=(70,240,170)):
    k=cl(q/.18);p=[(x-r,y),(x-r*.3,y+r*.7),(x+r,y-r*.8)];a=cl(k*2.5);b=cl((k-.4)/.6);e1=(int(lp(p[0][0],p[1][0],a)),int(lp(p[0][1],p[1][1],a)))
    for th,c in((8,(6,20,24)),(4,col)):
        cv2.line(v,(int(p[0][0]),int(p[0][1])),e1,c,th)
        if b>0:cv2.line(v,(int(p[1][0]),int(p[1][1])),(int(lp(p[1][0],p[2][0],b)),int(lp(p[1][1],p[2][1],b))),c,th)
def days(v,t,t0,u,x=176,y=26):
    """sun and moon go round, one lamp lights per day; no numbers"""
    x=int(lp(VW+10,x,ss(t,t0,t0+.18)));w,h=80,54
    if x>VW-6:return
    I=np.zeros((h,w,3),np.uint8);n=5;f=u*n;ph=(f%1);day=ph<.5;I[:]=(70,150,200) if day else (20,26,66);I[34:]=(40,100,70) if day else (14,40,46);a=math.pi*((ph*2)%1);cx,cy=int(w/2-32*math.cos(a)),int(33-24*math.sin(a))
    if day:cv2.circle(I,(cx,cy),7,(255,236,130),-1);cv2.circle(I,(cx-1,cy-1),4,(255,252,214),-1)
    else:
        cv2.circle(I,(cx,cy),6,(232,238,250),-1);cv2.circle(I,(cx+3,cy-2),5,(20,26,66),-1)
        for sx,sy in((12,8),(60,12),(38,20),(70,24)):I[sy,sx]=(255,255,255)
    I[34:35]=(10,16,30);I[38:]=(10,18,30)
    for i in range(n):cv2.circle(I,(12+i*14,46),4,(70,240,190) if f>i+.5 else (40,56,74),-1)
    c=min(w,VW-x);v[y-2:y+h+2,max(0,x-2):min(VW,x+w+2)]=(8,8,14);v[y:y+h,x:x+c]=I[:,:c]
