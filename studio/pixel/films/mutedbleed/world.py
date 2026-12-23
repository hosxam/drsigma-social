"""places and pieces for the muted bleed"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mutedbleed')
from kit import *
import kit
from facepe import paint
A_='/home/claude/px/vid/mutedbleed/a/';_l=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
X,Y=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];BV=BB[:VH,:VW];L=(20,3,10)
VY,VX=np.mgrid[0:VH,0:VW].astype(float)
n1,n2,n4,n9,n26=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,4,5),noise(H,W,9,4),noise(H,W,26,2)
RN=np.random.default_rng(8).random((300,8));dim=lambda v,k:(v*k).astype(np.uint8);MINT=(60,214,180);SKYB=(70,150,235)
rp=lambda v,p,d=.8:ramp(np.clip(v,0,.99),hx(p) if isinstance(p,str) else p,d).astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,dx=7,dy=7,k=.5,al=.8):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x+dx-w/2;A[1,2]+=y+dy-h/2;q=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;q&=BB<al;im[q]=(im[q]*k).astype(np.uint8)
_bc={}
def bead(im,x,y,r,pal='06302c 0c5a50 189684 3cd0b4 98f2dc effffa'):
    r=int(r);k=(r,pal)
    if k not in _bc:
        yy,xx=np.mgrid[-r-2:r+3,-r-2:r+3]/float(r);d=np.hypot(xx,yy);z=ramp(np.clip(.62-.36*xx-.40*yy-.18*d*d,0,.99),hx(pal),.7).astype(np.uint8);z[d>=1]=L;z[np.hypot(xx+.35,yy+.4)<.22]=(255,255,255);_bc[k]=(z,d<1+1.3/r)
    z,m=_bc[k];x0,y0=int(x)-r-2,int(y)-r-2;h=2*r+5;a,b=max(0,-x0),max(0,-y0);c,d=min(h,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a or d<=b:return
    s=im[y0+b:y0+d,x0+a:x0+c];mm=m[b:d,a:c];s[mm]=z[b:d,a:c][mm]
def cell(im,x,y,r,a,fl,pal=((70,8,18),(190,34,40),(232,74,64),(255,160,140))):
    if not(-14<x<im.shape[1]+14 and -14<y<im.shape[0]+14):return
    c=(int(x),int(y));R_=(max(2,int(r)),max(2,int(r*fl)));g=math.degrees(a);cv2.ellipse(im,c,(R_[0]+1,R_[1]+1),g,0,360,L,-1);cv2.ellipse(im,c,R_,g,0,360,pal[1],-1);cv2.ellipse(im,(c[0]-1,c[1]-1),(max(1,R_[0]-2),max(1,R_[1]-2)),g,0,360,pal[2],-1);cv2.ellipse(im,c,(max(1,int(R_[0]*.45)),max(1,int(R_[1]*.42))),g,0,360,pal[0] if fl<.6 else pal[1],-1);im[max(0,min(im.shape[0]-1,c[1]-R_[1]//2-1)),max(0,min(im.shape[1]-1,c[0]-2))]=(255,214,200)
# ------------------------------------------------------------ her and her sister
FA=_l('face');_fc={}
def person(i,o=.95,worry=.2,smile=.1,gaze=(0,0),pale=0.,flush=.2):
    k=(i,round(o,1),round(worry,1),round(smile,1),round(gaze[0]/.08),round(gaze[1]/.08),round(pale,1))
    if k not in _fc:
        f=FA[i]
        if len(_fc)>90:_fc.pop(next(iter(_fc)))
        _fc[k]=paint(f['im'],f['P'],f['face'],max(.05,k[1]),k[2],(k[4]*.08,k[5]*.08),1.,0.,k[3],0.,flush,k[6])
    return _fc[k],FA[i]['m']
def puts(im,a,m,dx,dy,line=(14,8,26)):
    """paste a full-size sprite moved by whole pixels, with a dark outline"""
    dx,dy=int(round(dx))-(m.shape[1]-W)//2,int(round(dy));A=np.float32([[1,0,dx],[0,1,dy]]);q=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE if dy<0 else cv2.BORDER_CONSTANT);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if line:e=(cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0);im[e]=line
    im[mm]=q[mm];return mm
def bgf(seed,pal,gx,gy,gr=80,k=0):
    im=bgd(pal,seed,(gx,gy,gr)).astype(np.uint8)
    for i in range(k):
        x,y,r=int(RN[i,0]*W),int(RN[i,1]*330),int(5+RN[i,2]*12);z=(np.hypot(X-x,Y-y)<r)&(BB<.45);im[z]=np.minimum(255,im[z].astype(int)+np.array([60,40,14])).astype(np.uint8)
    return im
DUSK=bgf(5,'1a0e22 3a1a30 66303a 94503c c07a48 e4aa66 fad896',60,130,95,16);NIGHT=bgf(6,'060816 0c1230 16204e 24326e 384c90 5872b2 86a0d2',230,100,90);CLIN=bgf(7,'0a1c1e 12322e 1c4e46 2a6e60 429282 6cb6a2 a4d8c6',60,120,90)
def bigface(t,bg,o=.95,worry=.2,smile=.1,gaze=(0,0),pain=0.,pale=0.,blink=True,side=1):
    if blink and (t%2.6)>2.46:o=.05
    a,m=person(0,o,worry,smile,gaze,pale)
    if pain>0:                                              # red heat over the head
        P=FA[0]['P'];d=np.hypot((P[...,0]-(.030 if side>0 else -.004))/(.042 if side>0 else .075),(P[...,1]-.790)/(.032 if side>0 else .040));z=m&FA[0]['face']&(BB<np.clip(1.3-d,0,1)*pain);a=a.copy();a[z]=(a[z]*.40+np.array([246,52,60])*.60).astype(np.uint8)
    im=bg.copy();puts(im,a,m,0,8+1.6*math.sin(t*2));return im
def burst(im,t,cx,cy,q,r0=70,amp=1.,cols=((255,255,255),(255,236,150),(255,150,90))):
    """jagged star of light behind the head"""
    if q<=0:return
    th=np.arctan2(Y-cy,X-cx);r=np.hypot(X-cx,(Y-cy)*.92);k=np.floor(t*15);sp=np.abs(((th*13/np.pi+.7*np.sin(k*2.1))%2)-1);sp2=np.abs(((th*7/np.pi+k*.37)%2)-1);R=(r0+150*amp*(sp**2.2)+60*amp*sp2**3)*q
    for c,f,b in zip(cols[::-1],(1.18,1.0,.74),(.6,.85,1.1)):z=(r<R*f)&(BB<b);im[z]=c
# ------------------------------------------------------------ the kitchen at dusk
def _kitchen():
    im=rp(.42+.05*n26+.025*n2+.02*n1+.22*np.exp(-((X-60)**2+(Y-110)**2)/26000)-.10*(X/W),'1e0c14 401a1e 6a3024 944a2c ba6c3a d8924e f0bc78 fce0aa')
    # tiles, low
    for y in range(206,330,26):im[y:y+2]=(im[y:y+2]*.62).astype(np.uint8);im[y+2]=np.minimum(255,im[y+2].astype(int)+18)
    for j,y in enumerate(range(206,330,26)):
        for x in range(6+13*(j%2),W,26):im[y:y+26,x:x+1]=(im[y:y+26,x:x+1]*.66).astype(np.uint8)
    # window with the last light
    x0,x1,y0,y1=10,104,42,196;w=im[y0:y1,x0:x1];yy=(Y[y0:y1,x0:x1]-y0)/(y1-y0);xx=X[y0:y1,x0:x1];v=.12+.80*yy**1.25+.05*n26[y0:y1,x0:x1]+.05*np.sin(yy*30+n26[y0:y1,x0:x1]*2);s=ramp(np.clip(v,0,.99),hx('2a1a54 4a2a74 7e3a80 b84a72 e66a54 f89a4a ffc862 fff0a8'),.9);w[:]=s
    d=np.hypot(xx-44,Y[y0:y1,x0:x1]-172);w[d<13]=(255,246,196);z=(d<22)&(BB[y0:y1,x0:x1]<.5);w[z]=(255,216,120)
    for px,h in((26,64),(84,46)):
        for i in range(h):im[y1-1-i,px+int(3*math.sin(i/22.)):px+3+int(3*math.sin(i/22.))]=(38,18,48)
        for a in np.linspace(-2.9,-.2,8):
            q=bez([(px+3,y1-h),(px+3+13*math.cos(a),y1-h+14*math.sin(a)-5),(px+3+25*math.cos(a),y1-h+14*math.sin(a)+9)],8);cv2.polylines(im,[q.astype(np.int32)],False,(38,18,48),2)
    im[y1-10:y1,x0:x1]=(38,18,48)
    for a,b,c,e in((x0-6,y0-6,x1+6,y0),(x0-6,y1,x1+6,y1+7),(x0-6,y0,x0,y1),(x1,y0,x1+6,y1),(55,y0,59,y1),(x0,112,x1,116)):im[b:e,a:c]=(96,52,40);im[b:b+1,a:c]=(176,110,76);im[e-1:e,a:c]=(44,20,24)
    # shelf and jars, right
    for sy in(112,186):
        im[sy:sy+7,206:300]=(104,58,38);im[sy:sy+1,206:300]=(214,146,92);im[sy+7:sy+13,206:300]=(im[sy+7:sy+13,206:300]*.55).astype(np.uint8)
    for x,y,w_,h,p in((214,112,20,34,'0e2a30 1a4a52 2c7078 4a9ca0 86cccc d8f4f0'),(240,112,24,26,'3a1410 6a2418 9c3c22 cc6034 ee9458 ffd2a0'),(270,112,20,40,'2a2408 544a10 86761c b8a434 e2d068 fbf2b4'),(218,186,26,30,'2c1234 4e2058 78347e a454a6 ce86cc f2c8ec'),(252,186,18,42,'10203c 1c3a66 305c96 5088c4 88b8e4 d4ecfc'),(276,186,22,28,'3a2410 684420 9a6c34 c89850 e8c480 fdf0c8')):
        z=(X>=x)&(X<x+w_)&(Y>=y-h)&(Y<y);im[(X>=x-1)&(X<=x+w_)&(Y>=y-h-1)&(Y<y)]=(24,10,18);u=(X-x-w_/2)/(w_/2);im[z]=ramp(np.clip(.52-.34*u-.10*(u*u)+.05*n1,0,.99),hx(p),.8)[z];im[y-h-5:y-h,x+2:x+w_-2]=(70,40,30);im[y-h-5:y-h-4,x+2:x+w_-2]=(190,130,90)
    return cv2.GaussianBlur(im,(3,3),0)
KIT=_kitchen()
SY0,SY1=304,374                                              # back rim and front rim of the basin
def _sink():
    im=np.zeros((H,W,3),np.uint8);m=Y>=SY0-14
    c=rp(.66+.05*n26+.03*n1+.10*(n9>1.1)-.12*(n9<-1.4),'2c2432 4e4256 746880 9c90a6 c2b8c8 e2dce2 faf6f4');im[m]=c[m]     # stone top
    im[SY0-14:SY0-12]=(255,250,240)
    k=(Y-SY0)/(SY1-SY0);xl=20+8*(1-k);xr=280-8*(1-k);b=(k>0)&(k<1)&(X>xl)&(X<xr);im[(k>-.06)&(k<1.05)&(X>xl-4)&(X<xr+4)]=(30,26,42);v=.30+.30*np.clip(k,0,1)-.22*np.clip((24-(X-xl))/24,0,1)+.10*np.clip((26-(xr-X))/26,0,1)-.20*np.clip((.30-k)/.30,0,1)+.04*n1+.03*np.sin(Y*1.7);im[b]=rp(v,'141826 262e42 3e4a62 5e6e88 8696ae b4c2d2 e2ecf4')[b]
    d=np.hypot((X-168)/20,(Y-352)/7.);im[d<1.15]=(24,26,40);im[d<1]=(112,126,146);im[d<.7]=(16,16,28)
    for i in range(6):a=i*math.pi/3;im[int(352+3*math.sin(a)),int(168+9*math.cos(a)):int(168+9*math.cos(a))+2]=(120,134,154)
    im[SY1+3:SY1+5]=(250,246,240);q=Y>452;im[q]=(im[q]*.6).astype(np.uint8);im[452:454]=(24,18,32);return im,m
SNK,SNM=_sink()
def tap_(im):
    """steel swan neck on the left, spout over the basin"""
    p=bez([(36,300),(32,176),(60,150)],20);p=np.concatenate([p,bez([(60,150),(104,140),(106,196)],20)]);P=[np.round(p).astype(np.int32)]
    for w,c,o in((15,(16,12,26),0),(12,(66,76,98),0),(8,(140,154,176),-1),(3,(244,250,255),-3)):cv2.polylines(im,[P[0]+[o,0]],False,c,w)
    cv2.rectangle(im,(97,192),(115,205),(16,12,26),-1);cv2.rectangle(im,(99,193),(113,203),(120,134,156),-1);cv2.rectangle(im,(100,193),(103,203),(236,244,252),-1)
    cv2.ellipse(im,(36,300),(19,8),0,0,360,(16,12,26),-1);cv2.ellipse(im,(36,298),(16,6),0,0,360,(150,164,186),-1);cv2.line(im,(48,266),(68,256),(16,12,26),9);cv2.line(im,(48,266),(67,257),(176,190,208),5);cv2.circle(im,(68,256),6,(16,12,26),-1);cv2.circle(im,(68,256),4,(226,70,60),-1)
HD=_l('hand');CUP0=HD['cup'][0];CUX,CUY=106,288                 # where the cup is held
_hx,_hy=CUX+150-HD['cc'][0],CUY+170-HD['cc'][1]
def _shards():
    d=CUP0;ys,xs=np.nonzero(d['m']);r=np.random.default_rng(6);s=np.stack([r.choice(xs,15),r.choice(ys,15)],1);D=np.argmin(((np.stack([xs,ys],1)[:,None]-s[None])**2).sum(-1),1);o=[]
    for i in range(15):
        k=D==i
        if k.sum()<14:continue
        x0,x1,y0,y1=xs[k].min(),xs[k].max()+1,ys[k].min(),ys[k].max()+1;n=int(max(x1-x0,y1-y0)*1.5)+4;a=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),bool);ox,oy=(n-(x1-x0))//2,(n-(y1-y0))//2;a[ys[k]-y0+oy,xs[k]-x0+ox]=d['im'][ys[k],xs[k]];m[ys[k]-y0+oy,xs[k]-x0+ox]=True;e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a[e]=(a[e]*.35+np.array([240,250,250])*(.55 if i%2 else .1)).astype(np.uint8);o.append((a,m,(x0+x1)/2-150,(y0+y1)/2-170))
    return o
SHD=_shards();HIT=.30;FALL=56
def shards(im,q):
    """pieces fly, bounce once, come to rest in the basin"""
    for i,(a,m,ox,oy) in enumerate(SHD):
        r=RN[i+20];vx=(ox*5+(r[0]-.5)*260);vy=-120-230*r[1];g=1150;fl=344+18*r[2];y0=CUY+FALL+oy*.6;x0=CUX+ox;tl=(-vy+math.sqrt(vy*vy+2*g*max(2,fl-y0)))/g
        if q<tl:x,y=x0+vx*q,y0+vy*q+.5*g*q*q;rt=q*(r[3]-.5)*1100
        else:
            p=q-tl;v2=70+50*r[4];t2=2*v2/g;x=x0+vx*tl+vx*.25*min(p,t2);y=fl-(max(0,v2*p-.5*g*p*p) if p<t2 else 0);rt=tl*(r[3]-.5)*1100+min(p,t2)*300
        x=40+abs(x-40) if x<40 else x;x=262-abs(x-262) if x>262 else x;shadow(im,m,x,y,.9,rt,2,5,.5) if q>tl else 0;put(im,a,m,x,y,.9,rt)
    if q<.55:
        for i in range(34):
            r=RN[i+60];vx=(r[0]-.5)*420;vy=-140-330*r[1];x,y=CUX+vx*q,CUY+FALL+10+vy*q+560*q*q
            if y<372 and q<.2+.4*r[2]:cv2.circle(im,(int(x),int(y)),1+(r[3]>.6),(226,244,255) if i%3 else (96,196,206),-1)
def stream(im,t,y0,y1,w=4):
    z=(Y>y0)&(Y<y1)&(np.abs(X-CUX-.8*np.sin(Y*.16-t*26))<w);v=.62-.10*(X-CUX)+.14*np.sin(Y*.35-t*40);im[z]=rp(v,'2a6e9a 52a4cc 8ed2ec cdf2fc ffffff')[z]
    for i in range(10):p=(t*3+i/10)%1;a=RN[i,1]*6.28;cv2.circle(im,(int(CUX+22*p*math.cos(a)),int(y1-9*math.sin(math.pi*p))),1,(226,246,255),-1)
def kitchen(t,q=None,o=.95,worry=.1,smile=.15,mode='hold',gaze=(0,0),water=0.,star=0.,pain=0.,lift=0.,sis=False,hand=True):
    """q = seconds since the cup slipped"""
    im=KIT.copy()
    for i in range(14):x,y=int((RN[i,0]*W+t*5*(RN[i,2]-.3))%W),int((RN[i,1]*280+t*7)%290);im[y,x]=(255,226,160)
    burst(im,t,150,146,star,62)
    if (t%2.6)>2.46 and o>.4:o=.05
    a,m=person(1,o,worry,smile,gaze);dx=0 if not sis else -72
    if pain>0:P=FA[1]['P'];d=np.hypot((P[...,0]+.004)/.075,(P[...,1]-.792)/.040);z=m&FA[1]['face']&(np.pad(BB,((0,0),(0,m.shape[1]-W)),mode='wrap')<np.clip(1.3-d,0,1)*pain);a=a.copy();a[z]=(a[z]*.42+np.array([246,52,60])*.58).astype(np.uint8)
    if sis:b,bm=person(2,.95 if ((t+1.1)%2.9)<2.76 else .05,0.,1.,(-.3,0));puts(im,b,bm,58,30+1.5*math.sin(t*2.3+1))
    puts(im,a,m,dx,26+1.5*math.sin(t*2)+(3*math.sin(t*40)*math.exp(-(q-HIT)*5) if q is not None and q>HIT else 0));im[SNM]=SNK[SNM]
    if sis:return im
    if water>0:stream(im,t,204,352 if not hand else CUY-30)
    tap_(im)
    if not hand:return im
    d=HD['grip'];hy=_hy+lift
    if q is None or q<=0:z_=((((X-128)/62)**2+((Y-356)/11)**2)<1)&(BB<.7);im[z_]=(im[z_]*.5).astype(np.uint8);put(im,d['im'],d['m'],_hx,hy)
    else:
        if q<HIT:k=q/HIT;c=HD['cup'][min(6,int(k*7))];z_=((((X-CUX-14)/(30+14*k))**2+((Y-356)/9)**2)<1)&(BB<.7);im[z_]=(im[z_]*.5).astype(np.uint8);put(im,c['im'],c['m'],CUX,CUY+FALL*k*k)
        else:shards(im,q-HIT)
        d=HD['open'][min(3,int(q/.05))];w_=ss(q,.10,HIT+.10);put(im,d['im'],d['m'],_hx+74*w_+4*math.sin(t*37)*(q>HIT),_hy-44*w_+3*math.sin(t*29)*(q>HIT))
    return im
# ------------------------------------------------------------ the tablet in her palm
PALMBG=bgf(9,'0e0a20 1c1638 2e2656 443a78 60569a 847cba b0a8d8',90,150,110)
def _tab(w=58,h=36):
    y,x=np.mgrid[0:h+12,0:w+8]-np.array([(h+12)/2,(w+8)/2])[:,None,None];u=np.abs(x)/(w/2);v=np.abs(y+3)/(h/2);d=(u**2.4+v**2.4)**(1/2.4);dd=(u**2.4+(np.abs(y-3)/(h/2))**2.4)**(1/2.4);m=(d<1)|(dd<1);im=np.zeros(m.shape+(3,),np.uint8);im[m]=(166,158,178);z=d<1;val=.80-.010*x-.012*y-.30*np.clip((d-.80)/.2,0,1);b=np.tile(B8,(9,12))[:m.shape[0],:m.shape[1]];p=hx('8a7e98 b4aabc d6d0d8 ece8ea faf8f6 ffffff');q=p[np.clip(np.floor(np.clip(val,0,.99)*6+b*.7),0,5).astype(int)];im[z]=q[z];s=z&(np.abs(x+1)<1.3)&(np.abs(y+3)<h*.36);im[s]=(150,142,166);s=z&(np.abs(x-1.2)<.8)&(np.abs(y+3)<h*.36);im[s]=(255,255,255);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(40,24,40);return im,m|e
TAB=_tab()
def palm(t,q):
    im=PALMBG.copy();P=HD['palm'];dy=-120*ss(q,.62,1.0)+2*math.sin(t*3);dy+=70*(1-ss(q,-.05,.12));shadow(im,P['m'],150,262+dy,1.,0,14,12,.5);put(im,P['im'],P['m'],150,262+dy)
    k=cl(q/.20);y=lp(60,266,k*k) if k<1 else 266-16*abs(math.sin((q-.20)*17))*math.exp(-(q-.20)*8);y+=dy if k>=1 else 0
    if k>=1:shadow(im,TAB[1],150,y+4,1.,-24,4,6,.55)
    put(im,TAB[0],TAB[1],150,y,1.,-24+90*(1-k));return im
# ------------------------------------------------------------ head of glass, brain tipping up to show its base
TI=_l('tilt');BASE=_l('base');MID=_l('mid');CLO=_l('close');FLD=np.load(A_+'field.npy').astype(np.float32)
XB=bgd('04060f 080e22 0e1a3c 16305e 24508a',4,(150,250,110)).astype(np.uint8)
def _ghost(d):
    g=(d['im']@np.array([.3,.59,.11]))/255.;m=d['m'];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);v=ramp(np.clip(g*.85,0,.99),hx('081232 0e2150 143470 1c4e92 2a70b2 46a0d0 86d8ee'),.8).astype(np.uint8);v[e]=(120,226,250);return v,m
GH=[_ghost(x['g']) for x in TI if x['g'] is not None]
def tilt(t,k,gl=1.,leak=0.):
    i=int(round(cl(k)*11));d=TI[i];im=XB.copy();g=gl*(1-ss(k,.12,.42))
    if g>0 and i<len(GH):a,m=GH[i];z=m&(BB<.62*g);im[z]=a[z]
    e=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;im[e]=(10,8,26);im[d['m']]=d['im'][d['m']]
    if g>0 and i<len(GH):a,m=GH[i];z=m&(BB<.08*g);im[z]=a[z]
    if leak>0:
        p=.5+.5*math.sin(t*7);r=np.hypot(X-168,(Y-272)*1.1);z=(r<34+10*p)&(BB<leak*(1.1-r/(44+10*p)));im[z]=(im[z]*.35+np.array([255,40,44])*.65).astype(np.uint8)
        q=(t*1.1)%1;cv2.circle(im,(168,272),int(14+50*q),(255,96,84),2 if q<.5 else 1)
    return im
def fd(P):i=np.clip(((.1-P[...,2])/.2*200),0,199).astype(np.float32);j=np.clip((P[...,0]+.1)/.2*200,0,199).astype(np.float32);return cv2.remap(FLD,j,i,cv2.INTER_LINEAR)
for d in CLO:
    yy_,xx_=np.nonzero(d['kind']==2);cx_,cy_=xx_.mean(),yy_.mean();j_=np.argmax((xx_-cx_)*.62+(yy_-cy_)*.78);d['cen']=(cx_,cy_);d['tip']=(cx_+(xx_[j_]-cx_)*.74,cy_+(yy_[j_]-cy_)*.74)
for d in [BASE,MID]+CLO:
    sc_=300/d['view']['s']/.135;d['D']=fd(d['P'])+(.0022*n9+.0010*n4)*sc_*.8;d['g']=(d['im']@np.array([.3,.59,.11]))/255.
    e=cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0;q=XB.copy();q[e]=(10,8,26);q[d['m']]=d['im'][d['m']];d['bg']=q
BLD=hx('22030a 4a0812 780e1a a61a20 cc3230 ea5a48 ff947a ffd0ba')
def film_(d,f,t,k=.74):
    """blood under the thin outer membrane: follows the furrows, lets the brain show through"""
    im=d['bg'].copy()
    if f<=0:return im
    D=d['D'];z=d['m']&(D<f);ed=z&~(cv2.erode(z.astype(np.uint8),np.ones((3,3)))>0)&(BB<.7)&d['m'];v=.10+.72*d['g']+.045*n4+.05*np.sin(n9*2.2+t*2.2+D*160);r=ramp(np.clip(v,0,.99),BLD,.8);a=np.where(d['kind']>0,.34,np.clip(k+.14-3.6*D,.40,.88))[...,None];im[z]=(im*(1-a)+r*a)[z].astype(np.uint8);im[ed]=(255,120,96)
    s=z&(np.abs(n9+.35*np.sin(t*.9+X/60.)-.9)<.055)&(d['kind']==0);im[s]=np.minimum(255,im[s].astype(int)+80).astype(np.uint8);return im   # wet shine of the membrane
def puff(im,t,x,y,dirs,pw=1.,n=34,R_=90,s=1.):
    """spurts from the tear, in time with the pulse"""
    for i in range(n):
        r=RN[i+100];p=(t*1.9+r[0])%1;a=dirs[0]+(r[1]-.5)*dirs[1];l=R_*p**.7*(.5+.7*r[2])*pw*(.75+.25*math.sin(t*8));cell(im,x+l*math.cos(a),y+l*math.sin(a)+10*p*p,(7.5-3*p)*s,t*4*(r[3]-.5)+i,.45+.5*abs(math.sin(i+t*3)))
def sac(t,burst_=None,f=0.):
    """close on the berry; it swells with every beat, then gives way at its tip"""
    b=.5+.5*math.sin(t*7.4)
    if burst_ is None or burst_<0:u=b if burst_ is None else 1.;d=CLO[int(round(u*3))];im=d['bg'].copy()
    else:d=CLO[max(0,3-int(burst_/.10))];im=film_(d,f,t)
    x,y=d['tip']
    if burst_ is not None and burst_>-.45:                    # the thin spot reddens and splits
        q=cl((burst_+.45)/.45);w=int(3+9*ss(q,.5,1)) if burst_<0 else 13;P=np.array([(x-w,y-w*.9),(x-w*.2,y-w*.35),(x+w*.1,y-w*.9),(x+w*.55,y),(x+w*.9,y+w*.7),(x+w*.1,y+w*.45),(x-w*.35,y+w*.9),(x-w*.5,y+w*.1)],np.int32);cv2.polylines(im,[P],True,(255,206,180),3);cv2.fillPoly(im,[P],(60,4,14))
    if burst_ is not None and burst_>=0:puff(im,t,x,y,(.75,2.2),min(1,burst_*5),40,130,1.15)
    return im,(x,y),d
# ------------------------------------------------------------ a blister on a tyre
def _tyre():
    im=rp(.40+.10*n26+.06*n1+.03*n2,'141018 241e2a 3a3240 564c58 7a6e76 a2969a')      # road
    cx,cy=150,470;r=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);RB_=hx('0a0a12 181824 28283a 3c3c54 545472 747496 a0a0c0 dcdcf0');R0=372
    return im,r,a,RB_,R0
_TY=_tyre()
def tyre(t,k):
    im=_TY[0].copy();r,a,p,R0=_TY[1:];b=a+t*.10;m=r<R0;tr=(np.abs(((b*30)%1)-.5)<.36);v=.27+.03*n1+.02*n2;v=np.where(r>R0-30,.44+.20*tr-.34*(~tr)+.03*n1,v+.16*np.exp(-((r-(R0-52))/13)**2)+.10*np.exp(-((r-(R0-150))/9)**2)-.12*np.exp(-((r-(R0-36))/4)**2)-.10*np.exp(-((r-(R0-138))/4)**2)+.05*(np.sin(b*170)>.4)*(np.abs(r-(R0-160))<7))
    v+=.14*np.exp(-(((a+2.05)/.35)**2))
    bx,by=158+2*math.sin(t*3),204;R=46*k;d=np.hypot((X-bx)/1.18,Y-by)/max(R,1);q=(d<1)&(k>.04);nx,ny=(X-bx)/1.18/max(R,1),(Y-by)/max(R,1);nz=np.sqrt(np.clip(1-d*d,0,1));vv=.20+.52*np.clip(-.5*nx-.62*ny+.6*nz,0,1)+.75*np.clip(-.5*nx-.6*ny+.63*nz,0,1)**24+.02*n1;s=(d>=1)&(d<1.35)&(nx+ny>-.2)&m;v=np.where(s,v*.55,v);v=np.where(q,vv,v);im[m]=ramp(np.clip(v,0,.99),p,.8)[m];im[(np.abs(r-R0)<1.4)]=(4,4,8);im[np.abs(d-1)<1.4/max(R,1)]=(4,4,8) if k>.04 else 0
    return im,(bx,by,R*1.18)
# ------------------------------------------------------------ through the layers: skull, dura, thin membrane, fluid, artery, brain
def _layers():
    dl=84+4*np.sin(X/47.)+2*np.sin(X/19.);al=dl+16+1.5*np.sin(X/31.+1)                     # under-side of the dura; the thin membrane
    pi_=330+9*np.sin(X/36.+.6)+4*np.sin(X/15.);b=(Y>pi_).astype(np.float32)
    for xs,w,dp in((60,15,150),(236,13,130)):q=np.clip((Y-318)/dp,0,1);b[(np.abs(X-xs-6*np.sin(Y/27.))<w*np.sqrt(1-q))&(Y<318+dp)]=0
    br=cv2.GaussianBlur(b,(0,0),5)>.5;di=cv2.distanceTransform(br.astype(np.uint8),cv2.DIST_L2,5);im=np.zeros((H,W,3),np.uint8)
    bone=Y<dl-26;v=.60+.05*n2+.04*n1-.40*(n4>.85)-.22*(np.abs(n4-.85)<.18)-.15*np.clip((Y-(dl-40))/14,0,1);im[bone]=rp(v,'2a1a18 5a4030 8c6c4c b89a70 d8c096 f0e2c0 fffaea')[bone]
    du=(Y>=dl-26)&(Y<dl);v=.52+.16*np.sin((Y-dl)*.95+1.6*np.sin(X/23.)+n9*.7)+.05*n1-.012*(Y-dl+13);im[du]=rp(v,'3a141c 6a2c34 9c5452 c88474 e8b49c fce0c8')[du];im[np.abs(Y-(dl-26))<1]=L;im[np.abs(Y-dl)<1]=L
    ga=(Y>=dl)&(Y<al-3);im[ga]=(40,16,30)
    cx=br&(di<46);v=.46+.07*n2+.05*n1+.16*np.exp(-((di-4)/5)**2)-.06*(np.abs(di-24)<2)+.08*n9*.3;im[cx]=rp(v,'2c1020 582238 88404e b46a6c d6968c f0c2b2 fde6da')[cx];wm=br&(di>=46);v=.60+.07*np.sin((X+Y*.6)*.33+n9*1.4)+.05*n2;im[wm]=rp(v,'5a3a3a 8c6a5c b89a80 dcc6a4 f4e8cc fffaec')[wm]
    r=np.random.default_rng(4);ys,xs=np.nonzero(cx&(di>8)&(di<40))
    for i in range(80):
        j=r.integers(len(ys));x,y=xs[j],ys[j];cv2.fillPoly(im,[np.array([(x,y-4),(x+3,y+3),(x-3,y+3)],np.int32)],(120,44,70));im[y,x]=(255,214,196)
        cv2.line(im,(x,y-4),(x+r.integers(-3,4),y-11),(150,72,90),1)
    pm=br&(di<2.4);im[pm]=(255,206,190);im[(cv2.dilate(br.astype(np.uint8),np.ones((3,3)))>0)&~br]=L
    sp=(Y>=al+2)&~br;ar=(np.abs(Y-al)<2.6);return im,sp,ar,al,br
LIM_,SPC,ARM_,ALY,BRM=_layers()
AYC=lambda x:196+7*np.sin(np.asarray(x)/44.);AR0=25;AW=10
_ad=np.abs(Y-AYC(X));ALU=_ad<AR0;AWL=(_ad>=AR0)&(_ad<AR0+AW);SCX,SCY,SCR=206.,247.,23.
_sd=np.hypot(X-SCX,(Y-SCY)*.94)+1.4*np.sin(np.arctan2(Y-SCY,X-SCX)*5);NK=(np.abs(X-SCX)<11)&(Y>AYC(X)+AR0-3)&(Y<SCY);SLU=(_sd<SCR)|NK;SWL=((_sd<SCR+6)|((np.abs(X-SCX)<17)&(Y>AYC(X)+AR0)&(Y<SCY)))&~SLU&~ALU
ALU|=SLU;AWL=(AWL&~SLU)|SWL;ART_=ALU|AWL;SPF=SPC&~ART_;TEAR=(SCX+9,SCY+SCR+3)
_q=cv2.distanceTransform((~ALU).astype(np.uint8),cv2.DIST_L2,5)
_w=.44+.24*np.sin(_q*1.25+n9*.4)+.05*n1-.10*(Y>AYC(X));WALL=rp(_w,'3a0a16 6a1a26 9c3038 cc5650 ee8c78 ffc4ae ffeade');WALL[(_q<2.5)&AWL]=(255,206,184)
LUMN=rp(.50-.30*np.clip((_ad/AR0),0,1)**2*(Y<230)+.05*n4,'3a0612 5c0c1a 86161f b02a2c d04a40')
_td=np.hypot(X-TEAR[0],(Y-TEAR[1])*1.0);_td=np.where(Y<AYC(X)-AR0,np.minimum(np.hypot(X-TEAR[0]-60,(Y-AYC(X)))+120,_td+70),_td)
SDF=_td/_td[SPF].max()+.030*n9+.012*n4
CSF_=rp(.40+.10*n26+.10*n9*.5+.10*np.exp(-((Y-120)/30)**2),'06183a 0c2f66 165596 2c84c4 62b8e6 b0e4fa')
_tb=np.random.default_rng(11);TRAB=[bez([(x,float(ALY[0,int(np.clip(x,0,299))])+2),(x+_tb.uniform(-14,14),130),(x+_tb.uniform(-22,22),_tb.uniform(150,172))],10) for x in range(6,300,17)]+[bez([(x,float(AYC(x))+38),(x+_tb.uniform(-12,12),275),(x+_tb.uniform(-18,18),338)],10) for x in list(range(4,176,19))+[256,276,294]]
_tm=np.zeros((H,W),np.uint8)
for q in TRAB:cv2.polylines(_tm,[q.astype(np.int32)],False,1,1)
_tm=(_tm>0)&SPF
# pain nerve: runs in the dura, its endings sit on the artery
NT=bez([(-10,66),(60,78),(150,62),(310,74)],60);NB_=[bez([(x0,72),(x0+a,112),(x1,float(AYC(x1))-AR0-AW-1)],24) for x0,a,x1 in((34,-12,22),(62,10,58),(98,-10,94),(128,14,132),(168,-8,168))]
END=[tuple(q[-1]) for q in NB_]
def nerve(im,t,pain):
    hot=np.array([255,196,70]);cold=np.array([150,140,120]);c=tuple(int(x) for x in cold*(1-pain)+hot*pain);dk=tuple(int(x*.5) for x in c);lt=tuple(min(255,int(x*1.15+20)) for x in c)
    for q,w in [(NT,7)]+[(b,4) for b in NB_]:cv2.polylines(im,[q.astype(np.int32)],False,(40,16,14),w+3);cv2.polylines(im,[q.astype(np.int32)],False,dk,w);cv2.polylines(im,[(q-[1,1]).astype(np.int32)],False,c,max(1,w-2));cv2.polylines(im,[(q-[1,2]).astype(np.int32)],False,lt,1)
    for x,y in END:
        for a in(-2.6,-1.57,-.5):cv2.line(im,(int(x),int(y)-3),(int(x+9*math.cos(a)*-1),int(y+1+abs(3*math.cos(a)))),(40,16,14),4);cv2.line(im,(int(x),int(y)-3),(int(x+9*math.cos(a)*-1),int(y+1+abs(3*math.cos(a)))),c,2)
        bead(im,x,y-2,5,'4a2408 8a4a10 d08a20 f8c448 ffec9c fffbe0' if pain>.4 else '2a2628 4a4648 6e6a6c 9a9694 c4c0ba e8e6e0')
    if pain>.03:
        for i in range(int(3+22*pain)):                      # signals running to the brain
            r=RN[i+200];b=NB_[i%5];p=(t*2.4*(.8+.4*r[0])+r[1])%1;s=np.concatenate([b[::-1],NT[int(np.clip((b[0][0]+10)/320*59,0,59)):]]);x,y=s[min(len(s)-1,int(p*len(s)))];cv2.circle(im,(int(x),int(y)),5,(255,70,50),-1);cv2.circle(im,(int(x),int(y)),3,(255,240,170),-1)
        for x,y in END:
            for j in range(3):
                a=RN[j,2]*6+t*9+x;l=8+9*pain*abs(math.sin(t*13+x+j));cv2.line(im,(int(x+6*math.cos(a)),int(y-3+6*math.sin(a))),(int(x+l*math.cos(a)),int(y-3+l*math.sin(a))),(255,236,150),1)
def layers(t,blood,pain,beads=0.,leak=1.):
    im=LIM_.copy();im[SPF]=CSF_[SPF];im[_tm]=(150,206,236)
    b=SPF&(SDF<blood*1.12);v=.50+.09*n4+.09*np.sin(n9*2+t*2.4)+.05*n1-.10*np.clip((SDF-blood*1.12+.08)/.08,0,1);r=ramp(np.clip(v,0,.99),hx('2c040c 540a14 861420 b42428 dc4438 fa7c60'),.9);im[b]=r[b];im[b&_tm]=(236,120,104);e=b&(SDF>blood*1.12-.014);im[e]=(255,140,112)
    for i in range(46):                                     # cells drifting in it, always outside the brain
        q=RN[i+40];x=(q[0]*330+t*9*(q[2]-.5)*2)%330-15;y=112+q[1]*216+3*math.sin(t*1.5+i);xi,yi=int(np.clip(x,0,299)),int(y)
        if SPF[yi,xi] and SDF[yi,xi]<blood*1.12-.05:cell(im,x,y,6.5,t*(q[3]-.5)*2+i,.4+.5*abs(math.sin(i+t*.8)))
    im[AWL]=WALL[AWL];im[ALU]=LUMN[ALU]
    for i in range(34):
        q=RN[i+80];l=q[1]*2-1;x=(q[0]*340+t*80*(1.2-.6*abs(l)))%340-20;cell(im,x,float(AYC(x))+l*17,8,t*(q[3]-.5)*3+i,.42+.5*abs(math.sin(i*1.7+t)))
    for i in range(6):a=t*2.2+i*1.05;r_=5+9*((i*.618)%1);cell(im,SCX+r_*math.cos(a),SCY+r_*.95*math.sin(a),6.5,t*1.3+i*2.1,.45+.45*((i*.37)%1))
    ed=(cv2.dilate(ART_.astype(np.uint8),np.ones((3,3)))>0)&~ART_&SPC;im[ed]=L
    tx,ty=TEAR
    if leak>0:
        P=np.array([(tx-9,ty-11),(tx+8,ty-14),(tx+13,ty+3),(tx+3,ty-2),(tx-4,ty+5)],np.int32);cv2.fillPoly(im,[P],(96,10,20));cv2.polylines(im,[P],True,(255,206,180),1)
        for i in range(26):
            q=RN[i+120];p=(t*1.5+q[0])%1;a=1.35+(q[1]-.5)*1.9;l=66*p**.75*(.6+.6*q[2]);x,y=tx+l*math.cos(a)*(1+p),min(ty-6+l*math.sin(a),float(328+4*math.sin(i)));cell(im,x,y,8.5-3*p,t*3*(q[3]-.5)+i,.45+.5*abs(math.sin(i+t*3)))
    nerve(im,t,pain)
    im[ARM_]=(178,232,226);im[ARM_&(BB<.5)]=(104,176,186);z=np.abs(Y-ALY+1.6)<.6;im[z]=(240,255,252)
    if beads>0:
        for i in range(20):                                  # drug: comes with the blood, crosses the wall, sits on the nerve endings
            q=RN[i+150];x1,y1=END[i%5];k=cl(beads*1.9-.9*q[0]);a=q[1]*6.28;xt,yt=x1+(7+3*q[2])*math.cos(a),y1-6+6*math.sin(a)
            if k<=0:continue
            if k<.55:u=k/.55;x,y=lp(-14,x1,u),float(AYC(lp(-14,x1,u)))+(q[3]-.5)*26
            else:u=ss(k,.55,1);x,y=lp(x1,xt,u),lp(float(AYC(x1))+(q[3]-.5)*26,yt,u)
            bead(im,x,y+.8*math.sin(t*5+i),5)
    return im
# ------------------------------------------------------------ the amplifier: PAIN knob, LEAK lamp
def _amp():
    im=rp(.40+.05*n26+.05*np.sin(Y*2.3+n1*1.2)+.12*np.exp(-((X-90)**2+(Y-80)**2)/16000),'0c0a1a 1a1830 2c2a4a 444266 626086 8886a8 b6b4ce')
    im[0:14]=(16,12,26);im[14:16]=(170,168,196)
    for x,y in((22,34),(278,34),(22,352),(278,352)):cv2.circle(im,(x,y),7,(12,10,22),-1);cv2.circle(im,(x,y),5,(150,150,176),-1);cv2.line(im,(x-3,y-3),(x+3,y+3),(40,38,60),2)
    cv2.rectangle(im,(34,268),(266,344),(12,10,22),-1);cv2.rectangle(im,(37,271),(263,341),(30,28,50),-1);cv2.rectangle(im,(37,271),(263,273),(8,6,16),-1);txt(im,(150,50),'PAIN',VT(48),(12,10,22),'mm');txt(im,(149,48),'PAIN',VT(48),(255,246,226),'mm');txt(im,(56,306),'LEAK',VT(48),(255,246,226),'lm');return im
AMP=_amp();KC=(150,158);KR=56
def amp(t,p,leak=1.):
    """p pain 0..1"""
    im=AMP.copy();x0,y0=KC
    for i in range(21):
        u=i/20;a=math.radians(135+270*u);on=u<=p+.01 and p>.02;c=((70,214,150) if u<.4 else (255,206,80) if u<.7 else (255,74,66)) if on else (54,52,80);x,y=x0+80*math.cos(a),y0+80*math.sin(a);cv2.circle(im,(int(x),int(y)),6,(10,8,18),-1);cv2.circle(im,(int(x),int(y)),4,c,-1)
        if on:im[int(y)-2,int(x)-2]=(255,255,255)
    s=np.hypot(X-x0-9,Y-y0-12)<KR+3;im[s]=(im[s]*.45).astype(np.uint8);r=np.hypot(X-x0,Y-y0);th=np.arctan2(Y-y0,X-x0);an=math.radians(135+270*p);rr=KR+2.2*np.sign(np.sin((th-an)*18));k=r<rr;v=.36+.30*(-(X-x0)*.5-(Y-y0)*.7)/KR+.03*n1;v=np.where(r<KR-11,.50+.26*np.cos((th-2.3)*2)*.5+.18*(-(X-x0)*.5-(Y-y0)*.7)/KR+.02*np.sin(r*2.2),v);im[k]=rp(v,'0e0c18 201c30 3a3450 5c5678 8a84a4 beb8d0 f0ecf8')[k];im[np.abs(r-rr)<1.2]=(8,6,14);im[np.abs(r-KR+11)<1]=(16,12,26)
    a,b=(x0+14*math.cos(an),y0+14*math.sin(an)),(x0+48*math.cos(an),y0+48*math.sin(an));cv2.line(im,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(16,8,16),10);cv2.line(im,(int(a[0]),int(a[1])),(int(b[0]),int(b[1])),(255,96,72) if p>.4 else (90,226,170),6)
    lx,ly=210,307;pu=.55+.45*math.sin(t*9);r=np.hypot(X-lx,Y-ly)
    if leak:z=(r<62)&(BB<(.75*pu)*(1.15-r/62));im[z]=np.clip(im[z]*.5+np.array([255,36,40])*.6,0,255).astype(np.uint8)
    im[r<30]=(12,8,18);im[r<27]=(150,148,176);k=r<23;v=.44+.20*pu*leak+.30*(-(X-lx)*.5-(Y-ly)*.7)/23+.03*n1;im[k]=rp(v,'3a040c 6e0a16 aa1420 e02a30 ff5a50 ffa08a ffe6d8' if leak else '141018 261c24 3a2c34 54424a 746068 9c8a90 cabcc0')[k];k=np.hypot(X-lx+8,(Y-ly+10)*1.3)<5;im[k]=(255,255,255);return im
def hud(v,t,p,leak,t0=-9,x=12,y=24):
    """small copy of the panel: pain bar, leak lamp"""
    y=int(lp(-60,y,ss(t,t0,t0+.18)))
    if y<0:return
    w,h=246,32;v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(120,116,150);v[y:y+h,x:x+w]=(18,16,32);txt(v,(x+7,y+h//2+1),'PAIN',VT(32),(255,246,226),'lm')
    for i in range(11):
        a=x+62+i*8;u=i/10;on=u<p-.001;v[y+8:y+25,a:a+6]=((70,214,150) if u<.4 else (255,206,80) if u<.7 else (255,74,66)) if on else (46,44,70)
    v[y+3:y+h-3,x+151:x+152]=(80,76,110);txt(v,(x+159,y+h//2+1),'LEAK',VT(32),(255,246,226),'lm');c=(x+226,y+h//2);pu=.5+.5*math.sin(t*9)
    if leak:cv2.circle(v,c,13,(110+int(50*pu),16,26),-1)
    cv2.circle(v,c,10,(10,6,14),-1);cv2.circle(v,c,8,((255,60+int(50*pu),54) if leak else (60,48,60)),-1);cv2.circle(v,(c[0]-3,c[1]-3),2,(255,236,230) if leak else (110,96,110),-1)
# ------------------------------------------------------------ two curves
def gpan(im,x0,y0,w,h,f,k,pal,line,name,t,hot=False):
    """rock under a curve; f(u)->0..1; k how far time has run"""
    im[y0-3:y0+h+3,x0-3:x0+w+3]=(14,10,24);im[y0:y0+h,x0:x0+w]=(20,20,44);im[y0:y0+h:16,x0:x0+w]=(32,34,66);im[y0:y0+h,x0:x0+w:16]=(32,34,66);z=np.zeros((H,W),bool);z[y0:y0+h,x0:x0+w]=True;u=(X-x0)/w;fy=f(np.clip(u,0,1));top=y0+h-8-(h-30)*fy;g=z&(u<k)&(Y>top);d=Y-top;v=.66-.42*np.clip(d/h,0,1)+.05*n2+.04*n1+.07*np.sin(d*.30+n9*1.2)+.10*(d<6);im[g]=rp(v,pal)[g];uu=np.linspace(0,min(k,1),240);P=np.stack([x0+uu*w,y0+h-8-(h-30)*f(uu)],1).round().astype(np.int32)
    if k>.01:
        cv2.polylines(im,[P],False,(14,8,20),7);cv2.polylines(im,[P],False,line,4);cv2.polylines(im,[P-[1,1]],False,(255,250,236),1);x,y=P[-1];r=int(8+3*math.sin(t*12));cv2.circle(im,(int(x),int(y)),r+2,(14,8,20),-1);cv2.circle(im,(int(x),int(y)),r,line,-1);cv2.circle(im,(int(x),int(y)),4,(255,255,255),-1)
    txt(im,(x0+8,y0+7),name,VT(32),(255,246,226))
SLOPE=lambda u:.04+.90*np.clip((u-.08)/.80,0,1)**1.25+.012*np.sin(u*40)
def WALLF(x):return lambda u:.04+.95*np.clip((u-x)/.028,0,1)+.012*np.sin(u*70)*(u>x+.03)
GBG=bgd('0c0820 181038 281c58 3e2e7c',8,(150,150,120)).astype(np.uint8)
ROCK1='1c1a4a 2e2c74 4844a0 6c68c8 9a98e6 ccccfa';ROCK2='3a0614 6a0e1e a01c28 d63a38 f8705a ffb89a'
def curves(t,k1,k2,wall=.60):
    im=GBG.copy();gpan(im,38,40,224,144,SLOPE,k1,ROCK1,(150,146,255),'MIGRAINE',t)
    if k2 is not None:gpan(im,38,204,224,150,WALLF(wall),k2,ROCK2,(255,84,72),'THIS ONE',t)
    return im
def cliff(t,k,big=True):
    im=GBG.copy();gpan(im,38,44,224,310,WALLF(.36),k,ROCK2,(255,84,72),'PAIN',t);return im
def dial(v,x,y,R,frac,col=(255,84,72),num=None,hand=True,ticks=12):
    """clock face; frac of a full turn painted from the top"""
    cv2.circle(v,(x+3,y+4),R+4,(6,6,12),-1);cv2.circle(v,(x,y),R+4,(16,12,26),-1);cv2.circle(v,(x,y),R+2,(214,180,110),-1);cv2.circle(v,(x,y),R-1,(16,12,26),-1);cv2.circle(v,(x,y),R-2,(248,242,224),-1)
    if frac>0:cv2.ellipse(v,(x,y),(R-4,R-4),0,-90,-90+360*min(1,frac),col,-1)
    for i in range(ticks):a=i/ticks*2*math.pi;l=.74 if i%3==0 else .84;cv2.line(v,(int(x+(R-4)*math.sin(a)),int(y-(R-4)*math.cos(a))),(int(x+R*l*math.sin(a)),int(y-R*l*math.cos(a))),(30,24,40),3 if i%3==0 and R>30 else 1)
    if hand:a=frac*2*math.pi;cv2.line(v,(x,y),(int(x+R*.72*math.sin(a)),int(y-R*.72*math.cos(a))),(16,12,26),5 if R>30 else 3);cv2.line(v,(x,y),(int(x+R*.70*math.sin(a)),int(y-R*.70*math.cos(a))),(226,48,54),2 if R>30 else 1)
    cv2.circle(v,(x,y),max(2,R//10),(16,12,26),-1)
def watch(v,x,y,R,frac):
    cv2.rectangle(v,(x-6,y-R-16),(x+6,y-R-2),(16,12,26),-1);cv2.rectangle(v,(x-4,y-R-14),(x+4,y-R-2),(214,180,110),-1);dial(v,x,y,R,frac)
# ------------------------------------------------------------ scan
CT_=_l('ct');CTC=CT_['c']
def ctring(t,q,blood=True):
    im=np.full((H,W,3),(6,9,16),np.uint8);s=.80;cy=236;R=np.hypot(X-150,Y-cy);a=cv2.resize(CT_['blood' if blood else 'clear'],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=a.shape[:2];S_=np.zeros_like(im);y0=int(cy-262*s);S_[y0:y0+h,(W-w)//2:(W-w)//2+w]=a;th=(np.arctan2(Y-cy,X-150)+math.pi)/(2*math.pi);k=(((th-.25)%1)<q)&(R<126);im[k]=S_[k];k=(R>=126)&(R<152);v=.45+.25*np.cos((th-.62)*2*np.pi)+.05*n2;im[k]=rp(v,'2e2a4a 4a4670 726e9a a09cc2 ccc8e2 eeecf8 ffffff')[k];im[np.abs(R-126)<1.2]=(10,12,22);im[np.abs(R-152)<1.4]=(150,146,190)
    for i in range(24):b=i/24*2*math.pi+t*7;cv2.circle(im,(int(150+139*math.cos(b)),int(cy+139*math.sin(b))),3,(90,240,255) if i%8<3 else (60,60,100),-1)
    if q<1:b=(q+.25)*2*math.pi-math.pi;cv2.line(im,(150,cy),(int(150+125*math.cos(b)),int(cy+125*math.sin(b))),(120,230,255),2)
    return im
def ctslice(t,blood=1.,glow=0.):
    im=(CT_['blood'] if blood>=1 else CT_['clear']).copy()
    if 0<blood<1:k=CT_['bl']&(BB<blood);im[k]=CT_['blood'][k]
    if glow>0:
        e=(cv2.dilate(CT_['bl'].astype(np.uint8),np.ones((5,5)))>0)&~CT_['bl']&(BB<glow*(.35+.3*math.sin(t*6)))&(np.hypot(X-150,Y-CTC[1])<72)&(cv2.boxFilter(CT_['bl'].astype(np.float32),-1,(9,9))>.25);im[e]=(255,206,90)
    y=int((t*150)%560);
    if y<H:im[y:y+1]=np.minimum(255,im[y:y+1].astype(int)+26)
    return im
# ------------------------------------------------------------ two tubes of spinal fluid
TBG=bgf(12,'180c1c 30182e 502a40 744052 9a5e66 c08a82 e4bea6',150,170,110)
def tubes(t,k,y2):
    """left water-clear; right: straw yellow from old blood. k light behind, y2 how far the second is in"""
    im=TBG.copy()
    for cx,yel,dy in((88,0,0),(212,1,int(-330*(1-y2)))):
        x0,x1,ya,yb=cx-34,cx+34,86+dy,346+dy;R=34.;u=(X-cx)/R;bot=yb-R*(1-np.sqrt(np.clip(1-u*u,0,1)));ins=(np.abs(u)<1)&(Y>ya)&(Y<bot);sh=np.roll(np.roll(ins,10,1),10,0);im[sh&~ins]=(im[sh&~ins]*.5).astype(np.uint8);w=np.sqrt(np.clip(1-u*u,0,1));im[ins]=rp(.40+.22*w-.10*u,'2a2a4c 4a5078 7884a8 a8b8d2 d6e4f0 ffffff')[ins]
        lev=ya+58+1.6*np.sin(X*.12+t*4);l=ins&(Y>lev)&(np.abs(u)<.90);v=.46+.34*w-.20*u+.03*n2+.10*k*np.sin(Y*.02+t);im[l]=rp(v,'5a3c04 8c6408 c49414 ecc230 fbe26c fff6b8' if yel else '3c6c8c 68a0bc 9accde c6e8f2 e8f8fc ffffff')[l];s=ins&(np.abs(u)<.9)&((u/.9)**2+((Y-lev)/6)**2<1);im[s]=(255,240,150) if yel else (236,250,255)
        for i in range(7):p=(t*.35+RN[i+cx%7,0])%1;x,y=int(cx-22+44*RN[i,1]),int(lp(yb-24,ya+66,p));cv2.circle(im,(x,y),2,(255,250,200) if yel else (255,255,255),1) if y>4 else 0
        g=ins&(np.abs(u+.62)<.07)&(Y<yb-30)&(Y>ya+10);im[g]=(255,255,255);e=(cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0)&~ins;im[e]=(24,10,24)
        if yb>20:cv2.rectangle(im,(x0-6,ya-14),(x1+6,ya+16),(24,10,24),-1);cv2.rectangle(im,(x0-4,ya-12),(x1+4,ya+14),(196,150,40) if yel else (60,130,190),-1);cv2.rectangle(im,(x0-4,ya-12),(x0+4,ya+14),(250,220,130) if yel else (170,220,250),-1)
    return im
