"""places for the legs film: the bay, her face, the opened heart, the gate with two lanes, the ring road, two glass bodies"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/legsup']
from kit import *
import kit
from facepe import paint,LP
from scipy.ndimage import gaussian_filter as G_
A_='/home/claude/px/vid/legsup/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
RT_=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
RIM=RT_(H,W);GRNC=(96,246,176);REDC=(255,84,92);AMB=(255,190,76);GLD=(255,214,96)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def cr(P,n=14,closed=True):
    P=np.asarray(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        a,b,c,d=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(0,i-1)],P[i],P[i+1],P[min(N-1,i+2)]);u=np.linspace(0,1,n,endpoint=False)[:,None];o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
    return np.concatenate(o+([] if closed else [P[-1:]]))
def even(P,n=200):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);return np.stack([np.interp(u,L,P[:,i]) for i in(0,1)],1)
def comet(im,P,u0,L=.12,r=5,col=((120,52,8),(255,160,40),(255,232,130),(255,255,240)),al=1.):
    n=len(P);k=int(L*n)
    for i in range(k,-1,-2):
        j=int(u0*n)-i
        if j<0 or j>=n:continue
        x,y=P[j];f=1-i/max(1,k);cv2.circle(im,(int(x),int(y)),max(1,int(r*(.4+.8*f))),tuple(int(a+(b-a)*f) for a,b in zip(col[0],col[1])),-1)
    if 0<=u0<1:x,y=P[int(u0*n)].astype(int);x,y=int(x),int(y);cv2.circle(im,(x,y),r+4,col[1],1);cv2.circle(im,(x,y),r+1,col[2],-1);cv2.circle(im,(x,y),max(1,r-2),col[3],-1)
# ---------------------------------------------------------------- rhythm
g_=lambda q,m,s,a:a*np.exp(-((q-m)/s)**2)
def wsvt(q):return g_(q,-.024,.009,-.09)+g_(q,0,.0125,1.)+g_(q,.026,.010,-.24)+g_(q,.145,.036,.19)
def wsin(q):return g_(q,-.16,.026,.14)+g_(q,-.026,.010,-.08)+g_(q,0,.0135,1.)+g_(q,.028,.011,-.20)+g_(q,.28,.052,.25)
class Rhythm:
    """explicit list of beats (time, fast?)"""
    def __init__(s,L):s.L=sorted(L);s.T=np.array([q[0] for q in s.L])
    def wave(s,ts):
        y=.012*np.sin(ts*9);a,b=np.searchsorted(s.T,[ts[0]-.6,ts[-1]+.3])
        for q,f in s.L[a:b]:y=y+(wsvt if f else wsin)(ts-q)
        return y
    def since(s,t):i=int(np.searchsorted(s.T,t,'right'))-1;return t-s.T[max(0,i)] if i>=0 else 9.
def trace(v,x,y,w,h,R,t,span,col,lw=1,base=.74,amp=.60):
    n=4;ts=t-span+np.arange(w*n+1)/(w*n)*span;q=R.wave(ts);yy=np.clip(y+h*base-h*amp*q,y+1,y+h-2);P=[np.stack([x+np.arange(w*n+1)/n,yy],1).round().astype(np.int32)];cv2.polylines(v,P,False,tuple(int(k*.36) for k in col),lw+2);cv2.polylines(v,P,False,col,lw);e=P[0][-1];cv2.circle(v,(int(e[0]),int(e[1])),lw+1,(255,255,240),-1);return yy
def panel(v,x,y,w,h,col,grid=8):
    v[y+3:y+h+3,x+3:x+w+3]=(6,8,10);v[y-2:y+h+2,x-2:x+w+2]=(244,236,214);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(8,20,26)
    if grid:v[y:y+h:grid,x:x+w]=(12,40,44);v[y:y+h,x:x+w:grid]=(12,40,44)
    v[y:y+2,x:x+w]=col
def hud(v,t,R,rate,y=26):
    col=REDC if rate=='180' else AMB if rate=='' else GRNC;x,w,h=12,246,46;panel(v,x,y,w,h,col);nw=66 if rate!='NORMAL' else 88;trace(v,x+2,y+3,w-nw-6,h-5,R,t,1.9,col);v[y+2:y+h,x+w-nw:x+w]=(12,26,32);txt(v,(x+w-nw+6,y+5),'HEART RATE',SK,(160,206,200))
    if rate:
        q=R.since(t)<.09;txt(v,(x+w-6,y+30),rate,VT(32),(255,232,226) if rate=='180' and q else col,'rm')
        if rate=='180':cv2.circle(v,(x+w-nw+11,y+30),5 if q else 3,(255,96,104) if q else (150,44,60),-1)
    else:txt(v,(x+w-8,y+30),'...',VT(32),col,'rm')
# ---------------------------------------------------------------- the bay
LEG,STR=pk('legs'),pk('strain');NL=len(LEG)-1
_fl={}
def fv(o,red=0.,dim=1.):
    k=(id(o),round(red*5),round(dim*5))
    if k not in _fl:_fl[k]=np.clip(o['f'].astype(np.int16)*(k[2]/5)+o['s']*(.66*k[2]/5)+o['r']*(k[1]/5),0,255).astype(np.uint8)
    return _fl[k].copy()
def wallscreen(im,o,t,R,col):
    s=np.zeros((90,150,3),np.uint8);s[:]=(6,18,24);s[::10]=(10,38,42);s[:,::10]=(10,38,42);trace(s,3,6,144,58,R,t,1.9,col,2,.80,.66);p=np.array([(3+i,80-int(6*abs(math.sin(t*3.2+i*.10))**1.5)) for i in range(144)],np.int32);cv2.polylines(s,[p],False,(110,190,255),1)
    A=cv2.getPerspectiveTransform(np.array([(0,0),(150,0),(150,90),(0,90)],np.float32),o['lcd'].astype(np.float32));a=cv2.warpPerspective(s,A,(W,H),flags=0);m=o['mlcd'];im[m]=np.maximum(a[m],10)
def bay(o,t,R,col=REDC,red=0.,dim=1.,sh=None):
    im=fv(o,red,dim);wallscreen(im,o,t,R,col);cx,cy=o['pts']['chest'];b=1.6*math.sin(t*(7.5 if col is REDC else 3.2))
    a=np.exp(-(((X-cx)/34.)**2+((Y-cy-4)/16.)**2)).astype(np.float32);im=cv2.remap(im,X.astype(np.float32),(Y+a*b).astype(np.float32),0)
    # dust in the lamp light
    for i in range(16):
        x=90+(i*53)%150+5*math.sin(t*.7+i);y=40+((i*37+t*9)%210);yy,xx=int(y),int(x)
        if (i+int(t*2))%4:im[yy,xx]=np.minimum(255,im[yy,xx].astype(int)+60)
    return im
def legs(k,t,R,col=REDC,**q):return bay(LEG[int(round(cl(k)*NL))],t,R,col,**q)
# ---------------------------------------------------------------- her face
FACE=pk('face')
def _fbg():
    im=cv2.resize(fv(LEG[0])[150:330,95:200],(W,H),interpolation=0);im=cv2.GaussianBlur(im,(0,0),9).astype(float)/255;v=im.mean(-1);return ramp(np.clip(.06+v*.95+.05*noise(H,W,20,4),0,.99),hx('04140f 08241b 0e382a 164e3b 226a50 34876a 4ea588'),.9).astype(np.uint8)
FBG=_fbg()
def face(t,o=0,eye=1.,worry=.4,gaze=(0,0),pale=0.,flush=0.,dy=0,dx=0,sweat=0,rot=0.):
    d=FACE[o];P=d['P'];a=paint(d['im'],P,d['face'],eye,worry,gaze,1.,0.,0.,0.,flush,pale);x,y=P[...,0],P[...,1];sk=d['face']&(P[...,2]>-.045)
    if eye<=.12:                                      # squeezed shut
        for s,ex in((-1,-.0425),(1,.0305)):
            for j,(yy,h) in enumerate(((-.0002,.0011),(.0040,.0007),(-.0044,.0006))):
                k=sk&(np.abs(x-ex)<.0165-.002*j)&(np.abs(y-.7625-yy+.16*(x-ex)*s*(1 if j else 0)-.0025*np.cos((x-ex)*95)*(-1))<h);a[k]=(34,12,18) if j==0 else (a[k]*.62).astype(np.uint8)
    for j,(sx,sy) in enumerate(((-.030,.800),(.020,.805),(.036,.788),(-.048,.752),(.044,.735))[:sweat]):
        yy=sy-.010*((t*.5+j*.37)%1);e=((x-sx)/(.0024-.10*np.clip(y-yy,0,.004)))**2+((y-yy)/.0040)**2;a[sk&(e<1.9)]=(110,70,72);a[sk&(e<1)]=(150,196,226);a[sk&(((x-sx+.0006)/.0011)**2+((y-yy-.0004)/.0018)**2<1)]=(246,252,255)
    im=FBG.copy();A=cv2.getRotationMatrix2D((150,470),rot,1.);A[0,2]+=dx;A[1,2]+=dy;m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE)>0;a=cv2.warpAffine(a,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);ol=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[ol]=(12,6,18);im[m]=a[m];return im
# ---------------------------------------------------------------- the opened heart, real mesh
CU=pk('cut');HBG=ramp(np.clip(.30+.12*noise(H,W,22,6)+.30*np.exp(-((X-160)**2+(Y-290)**2)/15000),0,.99),hx('0c0718 170d2a 26143f 391f58 522f74'),.9).astype(np.uint8);CUT0=np.where(CU['m'][...,None],CU['im'],HBG)
WAYR=even(G_(np.array([(62,530),(66,440),(70,360),(80,300),(100,290),(130,316),(160,330),(174,312),(166,270),(156,230),(150,180),(149,158)],float).repeat(8,0),(6,0),mode='nearest'),300)
_hr=np.random.default_rng(8);CEL=[(_hr.uniform(0,1),_hr.uniform(-1,1),int(_hr.integers(8)),_hr.uniform(0,6.3)) for _ in range(40)]
def _pur(a):o=a.copy();o[...,:3]=np.clip(a[...,:3].astype(float)@np.array([[.62,.14,.42],[.06,.30,.28],[.06,.06,.34]])+np.array([6,0,20]),0,255).astype(np.uint8);return o
RP=[cv2.resize(_pur(a),(11,11),interpolation=0) for a in RB[0]]
DR_=np.clip(1.25-np.hypot((X-158)/62.,(Y-312)/70.),0,1);DL_=np.clip(1.30-np.hypot((X-228)/46.,(Y-314)/62.),0,1);DA_=np.clip(1.2-np.hypot((X-84)/52.,(Y-285)/60.),0,1)
AVN=(122,298)
def cutheart(t,R,travel,sq=1.):
    q=R.since(t);d=.30;b=math.sin(math.pi*cl(q/d))**1.2*sq if q<d else 0.;a=.24*b;c=.55*b-.10;im=cv2.remap(CUT0,(X+(X-178)*a*DR_+(X-228)*c*DL_-(X-84)*.10*b*DA_).astype(np.float32),(Y+(Y-318)*a*DR_+(Y-314)*c*DL_-(Y-285)*.10*b*DA_).astype(np.float32),0)
    for u,w,k,ph in CEL:
        j=int(((u+travel*.22)%1)*299);x,y=WAYR[j];wd=8 if j<90 else 15 if j<200 else 9;M.spr(im,RP[int(k+t*2+ph)%8],x+w*wd,y+3*math.sin(ph+t*2))
    return im
# ---------------------------------------------------------------- the gate with two lanes
_f1=noise(H,W,7,3);_f2=noise(H,W,2,4);_f3=noise(H,W,16,5);DT=lambda k:cv2.distanceTransform(k.astype(np.uint8),cv2.DIST_L2,5)
def mk(P,s=8):k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.round(np.asarray(P)*s).astype(np.int32)],1,shift=3);return k>0
TJ,BJ=(150,128),(150,346)
SLOWP=even(cr([TJ,(116,140),(92,162),(112,184),(82,204),(104,228),(78,250),(102,274),(84,298),(112,324),BJ],14,False),240)
FASTP=even(cr([TJ,(186,142),(212,178),(220,238),(212,296),(186,334),BJ],20,False),240)
INP=even(cr([(56,-20),(70,30),(100,74),(140,100),TJ],20,False),120);INP2=even(cr([(262,-20),(236,40),(190,86),TJ],20,False),120)
OUTP=even(cr([BJ,(152,384),(150,420),(148,452)],20,False),100);OL=even(cr([(148,452),(178,486),(210,540)],20,False),60);OR=even(cr([(148,452),(116,486),(92,540)],20,False),60)
LOOP=np.concatenate([SLOWP,FASTP[::-1]])
MUS=hx('1a0618 34102c 541c40 762c52 963e60 b45870 ce7c86 e6a6a2 f8d2c4');KN=hx('2c1422 552a34 80484a a8705f c89a7c e0c09c f2deC0'.replace('deC0','dec0'));AMP=hx('2a1002 5a2806 8c480c bc7018 e29a34 f8c468 ffe8b0');TEP=hx('02201e 06403c 0c645c 189084 3cb8a6 7cdcc8 c6f6e8')
def paint_(im,m,pal,fib,base=.50,k=5.5,lit=.34):
    d=DT(m);h=np.minimum(d/k,1.);h=G_(np.sqrt(np.clip(1-(1-h)**2,0,1)),.8);gy,gx=np.gradient(h);v=base+lit*2.6*(gx*.62+gy*.78)+.10*fib+.05*_f2+.03*_f3-.10*(1-h);q=ramp(np.clip(v,0,.99),pal,.9);im[m]=q[m];o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[o]=(16,3,10)
def lane(im,P,w,pal,ticks):
    p=[P.round().astype(np.int32)];k=np.zeros((H,W),np.uint8);cv2.polylines(k,p,False,1,w);k=k>0;paint_(im,k,pal,_f1*.3,.60,5,.40);g=np.zeros((H,W),np.uint8);cv2.polylines(g,p,False,1,w-10);g=g>0;d=DT(g);q=ramp(np.clip(.10+.035*np.minimum(d,5)+.05*_f2,0,.99),pal,.7);im[g]=q[g];e=g&~(cv2.erode(g.astype(np.uint8),np.ones((3,3)))>0);im[e]=tuple(int(c) for c in pal[0])
    for i in range(ticks//2,len(P)-1,ticks):x,y=P[i].astype(int);im[y-1:y+1,x-1:x+1]=pal[4]
def _node():
    fib=np.sin((X*.35-Y*.9)*.30+_f1*2.6);im=ramp(np.clip(.40+.12*fib+.05*_f2+.06*_f3+.12*np.exp(-((X-150)**2+(Y-238)**2)/12000),0,.99),MUS,.9).astype(np.uint8)
    ra=mk(cr([(-60,-40),(30,-40),(44,30),(56,92),(48,150),(34,220),(12,280),(-60,300)]));rv=mk(cr([(-60,372),(6,362),(44,392),(72,440),(84,500),(80,560),(-60,560)]));lv=mk(cr([(360,372),(286,380),(244,412),(228,460),(236,560),(360,560)]));la=mk(cr([(360,-60),(270,-60),(262,20),(262,90),(278,170),(300,250),(360,262)]))
    CB_=hx('0c0824 181040 281c5e 3a2c7c 5044a0');CR_=hx('1c040c 380816 580f22 7a1a2c 9a2c38')
    for k,p in((ra,CB_),(rv,CB_),(la,CR_),(lv,CR_)):
        o=(DT(~k)<8)&~k;im[o]=ramp(np.clip(.70+.06*_f2-.03*DT(~k),0,.99),MUS,.9)[o];q=ramp(np.clip(.14+.36*np.clip(DT(k)/40,0,1)+.14*_f3+.07*_f2,0,.99),p,.9);im[k]=q[k];e=(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;im[e]=(20,4,12)
    k=((X-150)/106.)**2+((Y-238)/136.)**2<1+.05*_f1;paint_(im,k,KN,np.sin((X+Y)*.5+_f1*3)*.6,.34,10.)
    for P in(INP,INP2,OL,OR):lane(im,P,20,KN,400)
    lane(im,OUTP,26,KN,400);lane(im,SLOWP,27,AMP,24);lane(im,FASTP,31,TEP,12)
    for x,y in(TJ,BJ):kit._b(im,x,y,19,hx('5a3020 8c5638 bc8458 e0b482 f6dcb0'),(24,8,8));kit._b(im,x,y,11,hx('1c0c10 2c161a 40242a'),(24,8,8))
    return im
NODE=_node()
DOORS=((.47,SLOWP,15),(.52,FASTP,17))
def doors(im,q,hot=0.):
    """two bronze leaves slide across each lane; q 0 open .. 1 shut"""
    for u,P,w in DOORS:
        i=int(u*239);c=P[i];d=P[i+4]-P[i-4];d/=np.hypot(*d)+1e-9;n=np.array([-d[1],d[0]]);R=lambda a,b,l0,l1:np.array([c+n*a+d*l0,c+n*b+d*l0,c+n*b+d*l1,c+n*a+d*l1]).round().astype(np.int32)
        for s in(-1,1):
            a,b=s*lp(w+1,1,q),s*(lp(w+1,1,q)+w);cv2.fillPoly(im,[R(a,b,-10,10)],tuple(int(lp(u_,w_,q)) for u_,w_ in zip((170,130,84),(236,232,222))));cv2.polylines(im,[R(a,b,-10,10)],True,(30,14,10),2);cv2.line(im,tuple((c+n*a-d*6).astype(int)),tuple((c+n*b-d*6).astype(int)),(255,255,250),2);cv2.line(im,tuple((c+n*a+d*4).astype(int)),tuple((c+n*b+d*4).astype(int)),tuple(int(lp(u_,w_,q)) for u_,w_ in zip((120,84,50),(214,40,52))),4)
            pass
            for g in(w+1,):cv2.fillPoly(im,[R(s*g,s*(g+7),-11,11)],(92,60,44));cv2.polylines(im,[R(s*g,s*(g+7),-11,11)],True,(24,10,12),1);cv2.line(im,tuple((c+n*s*(g+1)-d*10).astype(int)),tuple((c+n*s*(g+6)-d*10).astype(int)),(214,164,120),1)
def cells_in(im,t):
    for i in range(12):
        x=14+22*math.sin(i*2.1+t*.6);y=(i*31+t*26)%300-14
        if x<36:M.spr(im,RP[int(i+t*2)%8],x,y)
    for i in range(6):M.spr(im,RB[0][int(i+t*2)%8],288+8*math.sin(i*3+t),(i*47+t*30)%250-10)
def sign(v,x,y,s,bg,t=9.):
    d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+12;h=int(28*ss(t,0,.15));y0=y-h//2
    if h<4:return
    v[y0+2:y0+h+2,x+2:x+w+2]=(12,6,14);v[y0-1:y0+h+1,x-1:x+w+1]=(20,10,18);v[y0:y0+h,x:x+w]=bg
    if h>25:txt(v,(x+w//2,y),s,VT(32),(255,252,240),'mm')
NRV=[even(cr([(330,96),(300,150),(268,176),(246,206),(238,230)],16,False),100),even(cr([(-30,120),(14,170),(38,196),(52,216),(58,226)],16,False),100)]
NVC=((90,60,4),(255,206,40),(255,244,150),(255,255,255))
def nerve(im,P,w=9):
    P=P.astype(np.int32);cv2.polylines(im,[P],False,(40,22,4),w+4);cv2.polylines(im,[P],False,(196,142,30),w);cv2.polylines(im,[P-1],False,(250,214,96),max(2,w-5));cv2.polylines(im,[P-2],False,(255,250,200),1)
def nodeview(t,comets=(),dq=0.,nv=0.,glow=0.,cool=0.):
    im=NODE.copy();cells_in(im,t)
    if cool>0:g=np.exp(-(((X-150)/110.)**2+((Y-238)/130.)**2));m=RIM<g*cool*.9;im[m]=np.clip(im[m]*np.array([.62,.66,.80])+np.array([10,14,40]),0,255).astype(np.uint8)
    doors(im,dq,glow)
    if nv>0:
        for i,P in enumerate(NRV):
            Q=P[:max(3,int(len(P)*cl(nv*1.4)))];nerve(im,Q)
            for j in range(3):comet(im,Q,(t*1.8+j/3+i*.2)%1,.10,4,NVC)
            if nv>.75:
                e=P[-1];kit._b(im,e[0],e[1],9,hx('5a3a08 a87412 e0ac30 fcd868 fff4bc'),(30,16,4));tx=DOORS[1-i][1][int(DOORS[1-i][0]*239)]
                for j in range(8):q=(t*1.9+j/8)%1;cv2.circle(im,(int(lp(e[0],tx[0],q)+6*math.sin(j*2.2)),int(lp(e[1],tx[1],q)+9*math.cos(j*3.1))),2,(150,240,255),-1)
    for P,u,L,r in comets:comet(im,P,u,L,r)
    return im
# ---------------------------------------------------------------- the ring road at night
RC,RR_,RWD=(150,236),86,40
def _road():
    r=np.hypot(X-RC[0],Y-RC[1]);im=ramp(np.clip(.26+.13*_f3+.10*_f1+.05*_f2,0,.99),hx('06241a 0c3826 145034 206a44 308656 48a26a'),.9).astype(np.uint8);road=(np.abs(r-RR_)<RWD/2)|((np.abs(X-RC[0])<20)&(Y<RC[1]-RR_));kerb=((np.abs(r-RR_)<RWD/2+5)|((np.abs(X-RC[0])<25)&(Y<RC[1]-RR_)))&~road
    im[kerb]=np.where((np.floor(np.arctan2(Y-RC[1],X-RC[0])*14)%2>0)[...,None],(196,196,206),(120,120,136)).astype(np.uint8)[kerb];q=ramp(np.clip(.36+.05*_f1+.10*_f2,0,.99),hx('141a30 222a46 343e60 48547c 62709a'),.9);im[road]=q[road];a=np.arctan2(Y-RC[1],X-RC[0]);d=(np.abs(r-RR_)<1.6)&((a*180/np.pi%15)<8);im[d]=(236,226,190);d=(np.abs(X-RC[0])<1.6)&(Y<RC[1]-RR_-24)&((Y%18)<10);im[d]=(236,226,190)
    rr=np.random.default_rng(5)
    for i in range(46):
        x,y=rr.uniform(4,296),rr.uniform(4,516);q=math.hypot(x-RC[0],y-RC[1])
        if abs(q-RR_)<36 or (abs(x-150)<36 and y<RC[1]) :continue
        s=rr.uniform(7,14);cv2.circle(im,(int(x+4),int(y+5)),int(s),(3,8,8),-1);M.blob(im,x,y,s,s,hx('06241a 0c3a28 165438 24704a 3a9064 60b484'),(3,14,10),i)
    kit._b(im,RC[0],RC[1],17,hx('2a3450 44547a 6a7ea6 9cb0cc d8e4f0'),(8,10,22));return im
ROAD=_road();LAMPS=[(RC[0]+126*math.cos(a),RC[1]+126*math.sin(a)) for a in(.35,1.25,2.2,3.0,4.0,5.5)]
_LG=np.zeros((H,W))
for x,y in LAMPS:_LG+=np.exp(-((X-x)**2+(Y-y)**2)/(2*34.**2))
def rlane(a,r=RR_):return RC[0]+r*math.cos(a),RC[1]+r*math.sin(a)
def roadview(t,a,arm,lights=1.,brake=0.):
    """a car angle (clockwise), arm 0 up .. 1 down across the road at angle BARA"""
    im=ROAD.copy().astype(float);L=.85+.75*np.minimum(_LG,1.)
    if lights>0:
        x,y=rlane(a);dx,dy=-math.sin(a),math.cos(a);u=(X-x)*dx+(Y-y)*dy;w=-(X-x)*dy+(Y-y)*dx;L=L+lights*1.0*np.exp(-(w/(8+.34*np.maximum(u,0)))**2)*np.clip(u/10,0,1)*np.exp(-np.maximum(u,0)/46.)
    im=np.clip(im*(np.floor(L*7+RIM)/7)[...,None]*np.array([1.05,1.,.92]),0,255).astype(np.uint8)
    for x,y in LAMPS:cv2.circle(im,(int(x),int(y)),6,(20,20,30),-1);cv2.circle(im,(int(x),int(y)),4,(255,226,140),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(255,255,240),-1)
    x,y=rlane(a);dx,dy=-math.sin(a),math.cos(a);F=lambda pts:np.array([(x+dx*p-dy*q,y+dy*p+dx*q) for p,q in pts]).round().astype(np.int32)
    cv2.fillPoly(im,[F([(17,9),(-17,9),(-17,-7),(17,-7)])+3],(6,8,14));B=[(17,-6),(19,-3),(19,3),(17,6),(-15,8),(-18,5),(-18,-5),(-15,-8)];cv2.fillPoly(im,[F(B)],(232,164,40));cv2.polylines(im,[F(B)],True,(40,16,8),2);cv2.fillPoly(im,[F([(8,-6),(2,-5),(2,5),(8,6)])],(24,44,70));cv2.fillPoly(im,[F([(-8,-5),(-12,-6),(-12,6),(-8,5)])],(24,44,70));cv2.fillPoly(im,[F([(1,-5),(-7,-5),(-7,5),(1,5)])],(250,200,84));cv2.line(im,tuple(F([(0,-4)])[0]),tuple(F([(-6,-4)])[0]),(255,244,190),1)
    for s in(-5,5):p=F([(18,s)])[0];cv2.circle(im,(int(p[0]),int(p[1])),2,(255,255,220) if lights>.3 else (110,110,120),-1);p=F([(-17,s)])[0];cv2.circle(im,(int(p[0]),int(p[1])),3 if brake else 1,(255,60,60) if brake else (150,30,36),-1)
    # the barrier: a striped arm, pivot on the outer kerb
    bx,by=rlane(BARA,RR_+RWD/2+10);k=lp(-1.45,0,arm);ang=BARA+math.pi+k;L_=RWD+16;e=(bx+L_*math.cos(ang),by+L_*math.sin(ang));cv2.line(im,(int(bx+4),int(by+5)),(int(e[0]+4),int(e[1]+5)),(4,8,10),6);cv2.line(im,(int(bx),int(by)),(int(e[0]),int(e[1])),(30,10,14),9)
    for j in range(7):
        p=lambda f:(int(bx+(e[0]-bx)*f),int(by+(e[1]-by)*f));cv2.line(im,p(j/7),p((j+1)/7),(236,56,60) if j%2 else (250,246,236),5)
    cv2.circle(im,(int(bx),int(by)),9,(24,14,20),-1);cv2.circle(im,(int(bx),int(by)),7,(250,150,50),-1);cv2.circle(im,(int(bx)-2,int(by)-2),2,(255,240,200),-1)
    if arm>.9 and int(t*8)%2:cv2.circle(im,(int(bx),int(by)),12,(255,90,90),2)
    return im
BARA=.25*math.pi
# ---------------------------------------------------------------- the standing glass body, clothed
LO=pk('long');LV=LO['skin']['view'];LH,LW=LO['skin']['m'].shape
def lpix(q):q=np.asarray(q,float)[...,:2]-LV['c'][:2];return np.stack([q[...,0]*LV['s']+LV['w']/2,LV['h']/2-q[...,1]*LV['s']],-1)
def _glass(z,m,s,pal,bg):
    h,w=m.shape;zf=G_(np.where(m,z,z[m].min()),1.2);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*s**2);v=np.clip((1-nz)**1.3*.95+.12+.04*noise(h,w,3,8),0,.99);k=ramp(v,hx(pal),.9);im=bg.copy();im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(214,190,255);return im
GP='0d0a24 191440 2a2262 40368c 6256b4 9688dc d8d0fc'
def _long():
    bg=ramp(np.clip(.30+.10*noise(LH,LW,28,4),0,.99),hx('07060f 0d0b1c 15122b 201b3e'),.9).astype(np.uint8);S_=LO['skin'];z,m=S_['z'].astype(float),S_['m'];im=_glass(z,m,LV['s'],GP,bg);dz=np.abs(z-np.roll(z,1,0))+np.abs(z-np.roll(z,1,1));im[m&(dz>.012)]=(160,140,226);d=LO['bone'];q=d['m'];im[q]=(d['im'][q]*.40+np.array([30,22,66])*.6).astype(np.uint8);return im
LONG=_long();VG=[even(lpix(cr([(s*.012,.770),(s*.030,.735),(s*.036,.690),(s*.033,.640),(s*.030,.595),(s*.024+.002,.555),(s*.014,.520),(-.004,.487)],20,False)),200) for s in(-1,1)]
HXY=lpix((.018,.480,0));AVX=lpix((-.004,.485,0))
P1L,P2L=lpix((-.075,.560,0)),lpix((.125,.430,0))
def bodyfront(t,R,on=0.,run=1.,pads_=0.,zq=-1.,red=0.):
    im=LONG.copy();q=R.since(t);y,x,a,m=LO['heart'][int(cl(q/.30)*5.9)];s=im[y:y+a.shape[0],x:x+a.shape[1]];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s[o]=(12,6,12);s[m]=a[m]
    if on>0:
        for i,P in enumerate(VG):
            Q=P[:max(3,int(len(P)*cl(on)))];nerve(im,Q,6)
            for j in range(3):comet(im,Q,(t*1.3*run+j/3+i*.12)%1,.08,4,NVC)
    if pads_>0:
        for i,(p,r,wq) in enumerate(((P1L,-20,((-40,-30),(-90,20),(-130,130))),(P2L,-64,((40,20),(84,70),(110,190))))):
            k=ss(pads_,.35*i,.55+.35*i);y0=lp(p[1]-160,p[1],k)
            if k<=0:continue
            if k>.9:
                w=bez([tuple(p)]+[(p[0]+a,p[1]+b) for a,b in wq],22).astype(np.int32);cv2.polylines(im,[w],False,(14,10,18),6);cv2.polylines(im,[w],False,(236,130,50) if i==0 else (90,130,230),3)
            padL(im,p[0],y0,r,zq>=0)
    if 0<=zq<.22:zig(im,P1L,P2L,t)
    return im
def padL(im,cx,cy,rot,on):
    b=lambda w,h:cv2.boxPoints(((float(cx),float(cy)),(w,h),rot)).astype(np.int32);cv2.fillPoly(im,[b(66,50)+4],(8,6,16));cv2.fillPoly(im,[b(66,50)],(240,240,236));cv2.polylines(im,[b(66,50)],True,(26,20,36),2);cv2.polylines(im,[b(54,38)],True,(255,214,80) if on else (236,130,50),2);q=np.array([(3,-11),(-6,2),(0,2),(-3,11),(7,-3),(1,-3)])+np.array([cx,cy]);cv2.fillPoly(im,[q.astype(np.int32)],(240,150,40));cv2.polylines(im,[q.astype(np.int32)],True,(30,20,40),1)
def zig(im,a,b,t):
    r=np.random.default_rng(int(t*30))
    for j in range(3):u=np.linspace(0,1,10)[:,None];p=np.array(a)*(1-u)+np.array(b)*u;p[1:-1]+=r.normal(0,13,(8,2));p=[p.astype(np.int32)];cv2.polylines(im,p,False,(70,120,255),7 if j==0 else 3);cv2.polylines(im,p,False,(240,250,255),3 if j==0 else 1)
# ---------------------------------------------------------------- the lying glass body, legs raised
GL=pk('glass')
def _lie():
    bg=ramp(np.clip(.30+.10*noise(H,W,28,4)+.14*np.exp(-((X-150)**2+(Y-250)**2)/14000),0,.99),hx('07060f 0d0b1c 15122b 201b3e 30285a'),.9).astype(np.uint8);m=GL['bm'];bg[m]=np.clip(GL['bed'][m]*np.array([.34,.34,.52])+np.array([6,4,16]),0,255).astype(np.uint8);im=_glass(GL['z'].astype(float),GL['m'],228.,GP,bg);o=cv2.dilate(GL['oh'].astype(np.uint8),np.ones((3,3)))>0;im[o]=(10,6,20);im[GL['oh']]=GL['oi'][GL['oh']];return im
LIE=_lie();WAY=[even(p,300) for p in GL['way']];_hp=np.nonzero(GL['hp']);HL=(_hp[1].mean(),_hp[0].mean());TINY=[cv2.resize(a,(7,7),interpolation=0) for a in RP]
def lying(t,R,q,flow=1.):
    """q: how far the front of the rush has come from the feet"""
    im=LIE.copy();b=math.sin(math.pi*cl(R.since(t)/.28)) if R.since(t)<.28 else 0;hx_,hy=HL;k=np.exp(-(((X-hx_)/20.)**2+((Y-hy)/18.)**2));s=.10*ss(q,.7,1.)-.12*b;im=cv2.remap(im,(X-(X-hx_)*s*k).astype(np.float32),(Y-(Y-hy)*s*k).astype(np.float32),0)
    for w,P in enumerate(WAY):
        for i in range(70):
            u=(i/70+t*.75*flow)%1
            if u<q:x,y=P[int(u*299)];M.spr(im,TINY[(i+int(t*4))%8],x+1.6*math.sin(i*2.7),y+2.2*math.cos(i*1.9))
    if q>.95:
        for j in(0,.33,.66):r=((t*1.6+j)%1);cv2.circle(im,(int(hx_),int(hy)),int(16+26*r),(255,int(200-90*r),150),1)
    return im
SW={(255,206,120):(120,226,226),(255,240,200):(224,255,252)}
def syr_(im,x,y,p):
    k=im.copy();syringe(im,x,y,p)
    for a,b in SW.items():m=(im==np.array(a)).all(-1)&(k!=im).any(-1);im[m]=b
def softb(a,k=.55):l=cv2.GaussianBlur(a,(0,0),5)[::3,::3].astype(float)*k;l=np.floor((l+(RIM[:l.shape[0],:l.shape[1],None]-.5)*28)/20)*20;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
