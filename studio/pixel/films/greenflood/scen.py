"""stage pieces for the green flood"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/greenflood','/home/claude/px/vid/dammedkidney']
from kit import *
import facepe
from facepe import paint as FP,LP as LPP
from kit import _b
Q='/home/claude/px/vid/greenflood/';pk=lambda n,q=Q:pickle.load(open(q+'a/'+n+'.pkl','rb'))
ORG=pk('org');SEC=pk('sec');WAL=pk('wall');FACE=pk('face');BUST=pk('bust');WRD=pk('ward');BAG=pk('bag','/home/claude/px/vid/dammedkidney/')
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];INK=(12,5,20);N0=noise(H,W,9,42);n1,n2,n12=[noise(H,W,s,i+70) for i,s in enumerate((1,2,14))]
FRE=hx('0a2410 14461a 247024 48a02c 80c83c b6e45c e2f698 fbffdc');STG=hx('03140c 06261a 0c3c24 145630 20703a 3a8a44 68a456 a0c078');DRY=hx('12041a 200a2a 32143c 482050 623064 7e4678')
AMB=(240,170,40);GRN=(70,180,60);RED=(214,50,60);BLU=(60,140,220);STN=WAL['stone'];GER=[(np.clip(a.astype(float)@np.array([[.62,.10,.10],[.25,.75,.10],[.75,.12,.72]]),0,255).astype(np.uint8),m) for a,m in SEC['germ']];RBC=SEC['rbc'];CL_=SEC['CL'];US=SEC['US']
pq=lambda v,p,b:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(b-.5)*.8),0,len(p)-1).astype(int)].astype(np.uint8)
def shadow(im,m,x,y,sc=1.,rot=0.,off=8,k=.5):
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+off*.7;A[1,2]+=y-h/2+off;mm=(cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0)&(BB[:im.shape[0],:im.shape[1]]<.85);im[mm]=(im[mm]*k).astype(np.uint8)
def over(im,d,al=None,k=None):
    m=d['m'] if al is None else d['m']&(BB<al)
    if k is not None:m=m&k
    im[m]=d['im'][m]
# pieces lifted from the finished film of the blocked kidney (face with age lines, germ, luggage tag)
_s=open('/home/claude/px/vid/dammedkidney/film.py').read();cutf=lambda a,b:_s[_s.index(a):_s.index(b)]
_K=[cv2.dilate(d['m'].astype(np.uint8),np.ones((3,3)))>0 for d in FACE]
FBG=ramp(np.clip(.30+.07*N0+.32*np.exp(-(((X-20)/110)**2+((Y-120)/170)**2)),0,.99),hx('120824 1e1038 2e1a50 44286c 60408a 8060a6 a88cc4 d4c0e0'),.9)
exec(cutf('def germ(','def stone(').replace('(186,140,240)','(255,150,220)').replace('(30,8,56)','(60,6,44)'));exec(cutf('def _age(','def face('));exec(cutf('def tag(','def bag('))
_f=cutf('def face(','blink=').replace('cl(o)*5)','cl(o)*3)').replace('q=i/5.','q=i/5.');exec(_f)
_SC=facepe.SC.copy();_YS=hx('5a4420 8c6c24 c49a34 e6c04a f4da72 fcee9e')
def her(t,yel=1.,o=0.,eye=.9,shiv=0.,**k):
    facepe.SC=_SC*(1-yel)+_YS*yel;im=face(t,o,eye,k.pop('worry',.9),k.pop('gaze',(.04*math.sin(t*1.3),0)),dx=int(round(3*shiv*math.sin(t*55))),dy=int(round(2*shiv*math.sin(t*39))),**k)
    if yel>0:
        d=FACE[0];q=d['face'];im=im.astype(float);im[q]=im[q]*(1-yel*np.array([-.02,.02,.20]));im=np.clip(im,0,255).astype(np.uint8)
    return im
def blink(t,p=2.3,o=.6):b=max(0,1-abs(((t+o)%p)-.10)/.10);return 1-b
# ------------------------------------------------ ward at night
_sk=ramp(np.clip(.16+.0011*Y+.05*n12,0,.99),hx('050a20 0a1430 122046 1c3060 2c4680 4866a0'),.9).astype(np.uint8)
def ward(k,t,shiv=0.,dark=0.,mn=0.):
    o=WRD[k];w=.95+.05*math.sin(t*2.1);im=np.clip(o['n'].astype(float)*1.0+o['l'].astype(float)*(.95-.5*dark)*w,0,255).astype(np.uint8);s=o['sky'];im[s]=_sk[s]
    if s.any():
        ys,xs=np.where(s);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();r=np.random.default_rng(3)
        for i in range(16):
            x,y=int(r.uniform(x0,x1)),int(r.uniform(y0,y1))
            if s[y,x] and math.sin(t*2+i*2)>-.6:im[y,x]=(220,230,255)
        mx,my=lp(x0,x1,.62),lp(y0,y1,.40)-10*mn;d=np.hypot(X-mx,Y-my);k_=s&(d<13);im[k_]=(250,240,204);k_=s&(np.hypot(X-mx-6,Y-my+3)<11);im[k_]=_sk[k_]
    x,y=[float(a) for a in np.ravel(o['ck'])[:2]];R=o['ckr']
    if y>-R*.4:
        for i in range(12):a=i*math.pi/6;cv2.line(im,(int(x+R*.80*math.sin(a)),int(y-R*.80*math.cos(a))),(int(x+R*.93*math.sin(a)),int(y-R*.93*math.cos(a))),(40,30,60),2 if i%3==0 else 1)
        for a,L,wd in((math.radians(330+6*mn),.5,3),(math.radians(-10+72*mn),.75,2)):cv2.line(im,(int(x),int(y)),(int(x+R*L*math.sin(a)),int(y-R*L*math.cos(a))),(30,20,50),wd)
    if shiv>0:                                     # she and the bed quilt tremble, the room does not
        yy=np.clip((Y-150)/40,0,1)*np.clip((455-Y)/30,0,1)*np.clip(1-(np.abs(X-150)-78)/22,0,1);dx=(2.2*shiv*math.sin(t*58)*yy).round().astype(int);dy=(1.4*shiv*math.sin(t*43)*yy).round().astype(int);im=im[np.clip(Y.astype(int)+dy,0,H-1),np.clip(X.astype(int)+dx,0,W-1)]
    return im
def glow(im,x,y,r,k,col=(255,80,50)):
    d=np.hypot(X-x,(Y-y)*1.1)/r;m=(d<1)&(BB<k*(1-d**1.5));im[m]=np.clip(im[m]*.45+np.array(col)*.62,0,255).astype(np.uint8)
def chip(v,i,q,kind,t,x=12,y0=30):
    """YELLOW / FEVER / PAIN stack"""
    if q<=0:return
    w=114;s=1+.25*max(0,1-q/.12);y=y0+i*40;x=int(lp(-w,x,min(1,q/.10)));x0=max(0,x);v[y+3:y+36,x0+3:x+w+3]=(8,4,14);v[y-1:y+34,x0:x+w+1]=INK;v[y:y+33,x0:x+w]=(244,236,216);v[y:y+3,x0:x+w]=((236,190,40),(236,70,60),(200,50,120))[i];cx,cy=x+17,y+18
    if i==0:cv2.ellipse(v,(cx,cy),(12,8),0,0,360,INK,-1);cv2.ellipse(v,(cx,cy),(10,6),0,0,360,(250,214,70),-1);cv2.circle(v,(cx,cy),4,(70,40,20),-1);v[cy-2:cy,cx-2:cx]=(255,255,255)
    elif i==1:cv2.line(v,(cx,cy-9),(cx,cy+5),INK,8);cv2.circle(v,(cx,cy+6),7,INK,-1);cv2.line(v,(cx,cy-8),(cx,cy+5),(250,250,250),4);cv2.circle(v,(cx,cy+6),5,(230,50,50),-1);cv2.line(v,(cx,cy-4),(cx,cy+5),(230,50,50),2)
    else:
        a=np.array([[cx+(12 if j%2==0 else 5)*math.cos(j*math.pi/8+t*.6),cy+(12 if j%2==0 else 5)*math.sin(j*math.pi/8+t*.6)] for j in range(16)]).round().astype(np.int32);cv2.fillPoly(v,[a],(220,50,90));cv2.polylines(v,[a],True,INK,1);cv2.circle(v,(cx,cy),2,(255,236,220),-1)
    txt(v,(x+34,y+18),kind,VT(32),(30,20,40),'lm')
# ------------------------------------------------ gauges
def hud(v,t,du,bp,q=1.):
    """DUCT PRESSURE up, BLOOD PRESSURE down, both always there"""
    y=int(lp(-60,24,q))
    if y<0:return
    x,w=10,250;v[y+3:y+55,x+3:x+w+3]=(6,3,12);v[y-1:y+53,x-1:x+w+1]=INK;v[y:y+52,x:x+w]=(20,14,40);v[y+25:y+27,x+4:x+w-4]=(50,40,80)
    for j,(n,p,bad) in enumerate((('DUCT PRESSURE',du,du>.6),('BLOOD PRESSURE',bp,bp<.45))):
        yy=y+j*26;txt(v,(x+6,yy+13),n,VT(32),(255,130,116) if bad else (190,230,214),'lm')
        for i in range(8):
            a=x+186+int(i*7.5);on=p*8>i+.3;c=((90,200,110) if not bad else (236,64,60)) if on else (48,38,74);v[yy+6:yy+21,a:a+5]=c;v[yy+6:yy+8,a:a+5]=tuple(min(255,int(z*1.25)) for z in c)
# ------------------------------------------------ organs
_v=.34+.06*n12+.04*n2+.34*np.exp(-(((X-80)/130)**2+((Y-150)/170)**2));PET=ramp(np.clip(_v,0,.99),hx('020c14 041a24 083038 0e464c 1a5e60 2e7a76 50968a'),.9).astype(np.uint8)
def _al(P):P=np.array(P,float);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return lambda u:(float(np.interp(u*l[-1],l,P[:,0])),float(np.interp(u*l[-1],l,P[:,1])))
def organs(t,view='far',glass=1.,duct=1.,k=0,stag=0.,flow=1.,ph=0.,stone=False,gb=1.):
    """k 0,1,2 = how swollen; stag 0..1 = murky green climbing from the bottom up"""
    o=ORG[view];im=PET.copy();m=o['liv']['m']|o['org']['m'];s=np.roll(np.roll(m,11,0),8,1)&~m;im[s]=(im[s]*.42).astype(np.uint8);over(im,o['liv'])
    if glass>0:over(im,o['livg'],glass)
    over(im,o['org']);cb=o['p']['cb'];P=_al([(p[0],p[1]) for p in cb]);i=(0,1,3)[k];yy=lp(cb[-1][1]+10,-20,stag);vis=BB<duct
    for nm in('gb','duct'):
        a=o[nm][i];q=np.roll(np.roll(a['m'],5,0),4,1)&~a['m']&vis;im[q]=(im[q]*.55).astype(np.uint8);over(im,a,None,vis&((BB<gb) if nm=='gb' else True))
        if k and stag>0:over(im,o[nm][i+1],None,vis&(Y>yy+10*(BB-.5)))
    if duct>.8:
        r=3 if view=='near' else 2;L=[P]+[_al(p[::-1]) for p,a in o['p']['tree'][:6]]
        for j,f in enumerate(L):
            for a in range(6 if j==0 else 2):
                u=(a/(6 if j==0 else 2)+ph)%1;x,y=f(u)
                if not(stone and j==0 and u>.80):cv2.circle(im,(int(x),int(y)),r+1,(10,50,16),-1);cv2.circle(im,(int(x),int(y)),r,(236,255,160),-1)
    if stone:x,y=P(.84);a,m=STN['sml'][3];put(im,a,m,x,y,1.0 if view=='far' else 1.8)
    return im,P
# ------------------------------------------------ the cut
SF=dict(L=SEC['L'],O=SEC['O']);_r=np.random.default_rng(5);BU,BO,BF=_r.uniform(0,1,110),_r.uniform(-.82,.82,110),_r.uniform(0,6.28,110)
def at(u,o=0.,R=None):
    j=cl(u)*(len(CL_)-1);k=int(min(j,len(CL_)-2));p=CL_[k]*(1-(j-k))+CL_[k+1]*(j-k);d=CL_[min(k+3,239)]-CL_[max(k-3,0)];d=d/(np.hypot(*d)+1e-6);r=np.interp(j,range(240),R) if R is not None else 20;return p+np.array([-d[1],d[0]])*o*r,d
UST=.80                                             # where the cork sits
def sec(t,cx,cy,d=0.,op=None,front=None,ph=0.,stone=UST,rot=0.,sxy=None,dry=1.,tool=None):
    """front None = fresh bile everywhere; else murky below front (1 = at the stone .. 0 = up in the liver). dry = pipe below the cork empties"""
    f=SF['O'][op] if op is not None else SF['L'][int(round(cl(d)*5))];x0=int(cl(round(cx-W/2),0,420-W));y0=int(cl(round(cy-H/2),0,780-H));s=(slice(y0,y0+H),slice(x0,x0+W));im=f['im'][s].copy();m=f['m'][s];V=f['V'][s];U_=f['U'][s];v=V+.05*n12*(1 if front is not None else .3)+.02*np.sin(t*1.3+U_*30)
    A=pq(v,FRE,BB)
    if front is not None:g=(U_+.03*(BB-.5)+.006*np.sin(X*.3+t*3)>front*US);A=np.where(g[...,None],pq(v-.02,STG,BB),A)
    if dry>0 and stone is not None and stone>=UST-.01:g=(U_>US+.01)&(BB<dry);A=np.where(g[...,None],pq(V*.8,DRY,BB),A)
    im[m]=A[m]
    for i in range(110):
        u=(BU[i]+ph)%1
        if stone is not None and stone>=UST-.01 and u>stone-.03:continue
        p,_=at(u,BO[i],f['R']-4);x,y=p[0]-x0+1.5*math.sin(t*1.5+BF[i]),p[1]-y0+1.5*math.cos(t*1.2+BF[i])
        if 1<x<W-3 and 1<y<H-3:mk=front is not None and u>front*US;im[int(y):int(y)+(2 if i%3==0 else 1),int(x):int(x)+(2 if i%3==0 else 1)]=(150,176,84) if mk else (246,255,176)
    if tool is not None:tool(im,x0,y0)
    if stone is not None or sxy is not None:
        p=sxy if sxy is not None else at(stone)[0];a,mm=STN['big'][int(rot)%24];shadow(im,mm,p[0]-x0,p[1]-y0,.96,0,5,.55);put(im,a,mm,p[0]-x0,p[1]-y0,.96)
    return im,x0,y0,f['R']
def germs(im,x0,y0,t,L,s=.62):
    """L = list of (u,offset,angle)"""
    for i,(x,y,a) in enumerate(L):germ(im,x-x0,y-y0,a,t+i*.7,s,True)
GR=np.random.default_rng(11);GP=[(GR.uniform(.18,.77),GR.uniform(-.75,.75),GR.uniform(0,6.28)) for _ in range(44)]
def crowd(t,n,R,lo=0.):
    o=[]
    for u,of,a in sorted(GP,key=lambda q:-q[0])[:int(n)]:
        p,_=at(u,of,R-7);o.append((p[0]+3*math.sin(t*1.3+a),p[1]+4*math.cos(t*1.1+a*2),a+.6*math.sin(t*1.6+a)))
    return o
def climber(u,i,t,R):
    """u<0 swimming in the gut to the door, 0..1 up past the cork into the still bile"""
    D=SEC['DOOR'];sd=1 if i%2 else -1
    if u<0:
        a=np.array([40+18*(i%4),700-26*(i%5)],float);k=1+u;p=a*(1-k)+D*k+np.array([0,14*math.sin(k*6+i)]);q=D-a
    else:w=.99-u*.55;p,d=at(w,sd*(.78 if .74<w<.86 else .45),np.maximum(R-5,4));q=-d
    return p[0],p[1],math.atan2(q[1],q[0])+.45*math.sin(t*9+i*2)
# ------------------------------------------------ scope
def pipe_(im,P,w,pal,x0=0,y0=0,rings=0,lo=(8,6,14)):
    Pp=[(float(a)-x0,float(b)-y0) for a,b in P];xs,ys=[p[0] for p in Pp],[p[1] for p in Pp];a0,a1,b0,b1=int(max(0,min(xs)-w-3)),int(min(W,max(xs)+w+3)),int(max(0,min(ys)-w-3)),int(min(H,max(ys)+w+3))
    if a1-a0<2 or b1-b0<2:return
    s=(slice(b0,b1),slice(a0,a1));d,T=polyd(X[s],Y[s],Pp);r=im[s];r[d<w+1.6]=lo;m=d<w;gx=np.gradient(d,axis=1) if d.shape[1]>2 else 0*d;gy=np.gradient(d,axis=0) if d.shape[0]>2 else 0*d;v=.22+.45*np.sqrt(np.clip(1-(d/w)**2,0,1))-.26*(gx*.7+gy*.7)*(d/w);
    if rings:v=v-.16*(np.sin(T*rings)>.72)
    r[m]=pq(v,pal,BB[s])[m]
BLK=hx('0a0a12 16161f 262834 3a3e4e 565c70 7c849a acb4c6 e0e6f0');CAT=hx('06283c 0c4c68 167898 2ca8c4 70d4e0 c4f4f4');MET=hx('2a2c38 4c5060 767c90 a4aabc d0d4de f8faff')
LENS=(88,604)
def scope(dn,out,ball=0.,pull=0.):
    """dn 0..1 the black tube comes down the gut; out 0..1 the thin tube goes into the door and up beside the stone; ball = little balloon blown up above it"""
    def f(im,x0,y0):
        ye=lp(330,650,dn);C=bez([(-60,300),(60,345),(84,470),(74,ye)],26) if ye>470 else bez([(-60,300),(20,330),(60,ye*.9),(74,ye)],20);pipe_(im,C,19,BLK,x0,y0,60)
        if dn>.98:
            x,y=LENS[0]-x0,LENS[1]-y0;cv2.rectangle(im,(int(x-13),int(y-22)),(int(x+4),int(y+18)),INK,-1);cv2.rectangle(im,(int(x-11),int(y-20)),(int(x+3),int(y+16)),(76,84,104),-1);cv2.circle(im,(int(x-4),int(y-11)),6,(10,20,40),-1);cv2.circle(im,(int(x-4),int(y-11)),4,(90,190,240),-1);im[int(y-14):int(y-12),int(x-6):int(x-4)]=(255,255,255);cv2.circle(im,(int(x-4),int(y+1)),3,(255,250,210),-1)
            dx,dy=X-x,Y-y;d=np.hypot(dx,dy);g=np.abs(np.arctan2(dy,dx));k=(d<104)&(d>6)&(g<.40)&(BB<.42*(1-d/104));im[k]=np.clip(im[k]*.6+np.array([255,244,200])*.45,0,255).astype(np.uint8)
        if out>0:
            up=[tuple(at(q,.72,SF['O'][0]['R']-4)[0]) for q in np.linspace(.99,.655,16)];L=[(90,612),(118,622)]+up;l=_al(L);n=[l(q) for q in np.linspace(0,out*(1-.62*pull),24)];pipe_(im,n,3.2,CAT,x0,y0)
            if ball>0:
                x,y=n[-1];p,dd=at(np.interp(pull,[0,1],[.655,.94]),0);r=int(3+15*ball*(1-.45*pull));x,y=int(p[0]-x0),int(p[1]-y0);cv2.circle(im,(x,y),r+2,INK,-1);e=np.hypot(X-x,Y-y)/r;k=e<1;im[k]=pq(.62-.34*((X-x)+(Y-y))/r/1.4*.9-.12*e**3,CAT,BB)[k];cv2.circle(im,(int(x-r*.35),int(y-r*.4)),2,(255,255,255),-1)
    return f
def gush(im,x0,y0,t,q,clear=0.):
    """cloudy bile rushes out of the door into the gut"""
    if q<=0:return
    D=SEC['DOOR']-np.array([x0,y0]);r=np.random.default_rng(9)
    d,_=polyd(X,Y,[(D[0]+6,D[1]-4),(D[0]-30,D[1]+26),(D[0]-58,D[1]+80),(D[0]-66,D[1]+190)]);w=9+.0*X+.16*np.maximum(0,Y-D[1])+4*np.sin(Y*.11-t*11)+3*N0;fr=(D[1]+330*q-Y)/60+.25*N0;k=(d<w*min(1,q*1.5)*np.clip(fr+.4,0,1))&(X<D[0]+8)&(BB<fr*1.6)&(X+x0<166);A=pq(.62-.4*(d/np.maximum(w,1))**2+.10*np.sin(Y*.15-t*13+N0*2)+.05*n2,STG if clear<.5 else FRE,BB);im[k]=A[k]
    for i in range(46):
        u=(t*1.5+r.uniform())%1
        if u<q:a=r.uniform(-1,1);x=D[0]-70*u**.8+a*24*u;y=D[1]+190*u**1.3+a*8;R=int(1+3*r.uniform());cv2.circle(im,(int(x),int(y)),R+1,(6,40,20),-1);cv2.circle(im,(int(x),int(y)),R,(150,190,90) if clear<.5 else (220,250,130),-1)
def ring(v,x,y,r,t,t0,col=(255,226,120)):
    for d in(0,.35):
        k=((t-t0-d)%.9)/.9
        if t-t0>d:cv2.circle(v,(int(x),int(y)),int(r*(1+.5*k)),INK,4);cv2.circle(v,(int(x),int(y)),int(r*(1+.5*k)),col,2)
# ------------------------------------------------ the wall, close
def wall(t,k,leak):
    F=WAL['F'];im=F[int(round(cl(k)*9))].copy();r=np.random.default_rng(3)
    for i in range(13):
        ph=r.uniform();x=236+r.uniform(-4,44)+4*math.sin(t+i);y=H+30-((ph+t*.32)%1)*(H+70);a,m=RBC[int(t*7+i*3)%16];put(im,a,m,x+10*k*math.sin(math.pi*cl(y/H)),y,.62)
    for i in range(17):
        x=22+62*r.uniform()+5*math.sin(t*1.4+i);y=20+480*r.uniform()+7*math.cos(t*1.1+i*2);germ(im,x,y,r.uniform(0,6.28)+.6*math.sin(t*1.7+i),t+i,.85,True)
    if leak>0:
        for i in range(12):
            g=WAL['gaps'][(2,4,6)[i%3]];u=leak*2.6-i*.17
            if u<=0:continue
            u=u if u<1.6 else (u-1.6)%1.6+0;x=lp(56,222,cl(u));y=g+2*math.sin(t*8+i);a=.16*math.sin(t*9+i)
            if u>1:x=222+34*cl((u-1)*2)+4*math.sin(i);y=g-300*(u-1);a=-1.45+.2*math.sin(t*7+i)
            if y>-20:germ(im,x+8*k,y,a,t+i,.80,True)
    return im
# ------------------------------------------------ way in, drip bags
_nav=ramp(np.clip(.30+.08*n12+.04*n2+.25*np.exp(-(((X-150)/80)**2+((Y-330)/110)**2)),0,.99),hx('040a18 08162a 0e2640 163a58 225272 3a7090'),.9).astype(np.uint8)
def _wayim():
    im=PET.copy();im=(im*.8).astype(np.uint8);facepe.SC=_SC*.4+_YS*.6;a=FP(BUST['im'],BUST['P'],BUST['face'],0.03,.1,(0,0),1.);m=BUST['m'];s=np.roll(np.roll(m,9,0),7,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);im[m]=a[m];o=ORG['body'];w=o['way'];e=((X-150)/88)**4+((Y-352)/142)**4;gl=m&(e<1);im[gl]=_nav[gl];ed=m&(np.abs(e-1)<.05);im[ed]=(150,220,236)
    d,_=polyd(X,Y,[(p[0],p[1]) for p in w[:6]]);k=m&(d<13)&(Y>w[0][1]-4)&~gl&~BUST['face'];im[k]=_nav[k]
    for n in('gut','pan','gut','liv','duct'):
        if n=='pan':over(im,o[n],None,gl)
        elif n=='liv':over(im,o[n],.80,gl&(X<176))
        else:over(im,o[n],None,(gl|k) )
    q=o['gut']['m']&(Y>300)&(X<176)&gl;im[q&(BB<.55)]=o['gut']['im'][q&(BB<.55)];return im
WAY=None
def way(t,u):
    global WAY
    if WAY is None:WAY=_wayim()
    im=WAY.copy();w=[(p[0],p[1]) for p in ORG['body']['way']];x,y=w[0];f=_al([(x+150,y+34),(x+80,y+20),(x+20,y+4)]+w);P=[f(q) for q in np.linspace(0,max(.02,u),46)];pipe_(im,P,4.4,BLK,0,0,0);x,y=P[-1];cv2.circle(im,(int(x),int(y)),6,INK,-1);cv2.circle(im,(int(x),int(y)),4,(110,210,250),-1);im[int(y)-2:int(y),int(x)-2:int(x)]=(255,255,255);glow(im,x,y,30,.55,(200,240,255));return im,f
def drip(t,q1,q2):
    im=ramp(np.clip(.34+.10*N0+.34*np.exp(-(((X-60)/90)**2+((Y-130)/140)**2)),0,.99),hx('0e0820 1a1038 2a1c54 3e2c74 5a4696 8068b8'),.9).astype(np.uint8);im[60:66,20:280]=(150,160,180);im[66:69,20:280]=INK;im[58:60,20:280]=(230,236,246)
    for q,x,ab,tn in((q1,92,('ANTI-','BIOTIC'),None),(q2,208,('FLUIDS',''),((120,170,255),.30))):
        if q<=0:continue
        s=.76;y=lp(-250,236,1-(1-min(1,q))**3);sw=2.*math.sin(t*2.1+x);m=put(im,BAG['im'],BAG['m'],x,y,s,sw,tint=tn);lx=x+(BAG['lab'][0]-150)*s+1;ly=y+(BAG['lab'][1]-260)*s
        txt(im,(int(lx),int(ly)-(11 if ab[1] else 0)),ab[0],VT(32),(14,70,96),'mm')
        if ab[1]:txt(im,(int(lx),int(ly)+13),ab[1],VT(32),(14,70,96),'mm')
        cy=y+(BAG['cham'][1]-260)*s
        for j in range(8):u=(t*1.0+j/8)%1;_b(im,x+1,cy+44+140*u,3.6,hx('0a3a60 1c7cb0 70c8ec e0f8ff'),(4,14,34))
    return im
