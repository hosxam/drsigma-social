"""cot from above, drip in front of it, blood, cells, brain, tubes, arm"""
import sys;sys.path[:0]=['/home/claude/px/vid/thirstycells','/home/claude/px']
from kit import *
A_='/home/claude/px/vid/thirstycells/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];ker=lambda n:np.ones((n,n),np.uint8)
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),ker(n))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),ker(n))>0
def sh(im,m,dy,dx,f=.6):s=np.roll(np.roll(m,dy,0),dx,1)&~m;im[s]=(im[s]*f).astype(np.uint8)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def R(im,k,v,p,d=.8):p=hx(p) if isinstance(p,str) else p;im[k]=ramp(np.clip(v,0,.99),p,d)[k]
def sp(im,s,x,y):
    a,m=s;h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));x1,y1=max(0,x0),max(0,y0);x2,y2=min(im.shape[1],x0+w),min(im.shape[0],y0+h)
    if x2<=x1 or y2<=y1:return
    q=m[y1-y0:y2-y0,x1-x0:x2-x0];im[y1:y2,x1:x2][q]=a[y1-y0:y2-y0,x1-x0:x2-x0][q]
def ball(r,p,l=(16,6,24)):
    n=int(r*2+7)|1;a=np.zeros((n,n,3),np.uint8);a[:]=(1,2,3);M.blob(a,n//2,n//2,r,r,hx(p),l);return a,(a!=(1,2,3)).any(-1)
n2,n6,n14,n30=[noise(H,W,a,b) for a,b in((2,3),(7,4),(14,5),(30,6))]
WB=[ball(r,'06285a 1458a8 3c98e4 90d0fa eefaff',(4,20,50)) for r in(2.4,3.4,4.6)];GB=[ball(r,'5a2c02 a05c0a e4a020 fcd860 fffbd8',(50,22,2)) for r in(2.6,3.6,5.0)]
def cube(r,seed):
    """a salt crystal: real cube, three lit faces"""
    g=np.random.default_rng(seed);a,b,c=g.uniform(.3,1.2),g.uniform(.35,.9),g.uniform(-.4,.4);Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]]);Ry=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);Rz=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);Q=Rz@Rx@Ry
    n=int(r*4)+7;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);P=hx('46587c 7088b0 a4bcd8 d0e2f2 f0f8fe ffffff');F=[]
    for ax in range(3):
        for s in(1,-1):
            N=np.zeros(3);N[ax]=s;u=np.zeros(3);u[(ax+1)%3]=1;w=np.zeros(3);w[(ax+2)%3]=1;nn=Q@N
            if nn[2]>0:F.append((np.array([(Q@(N+i*u+j*w))[:2] for i,j in((1,1),(1,-1),(-1,-1),(-1,1))])*r*np.array([1,-1])+n/2,nn))
    pts=np.concatenate([f for f,_ in F]).astype(np.float32);hl=cv2.convexHull(pts).astype(np.int32);cv2.polylines(im,[hl],True,(24,30,60),2 if r<7 else 3);yy,xx=np.mgrid[0:n,0:n]
    for f,nn in F:
        v=.28+.72*max(0,float(nn@np.array([-.48,.60,.64])));k=np.zeros((n,n),np.uint8);cv2.fillPoly(k,[f.astype(np.int32)],1);k=k>0;q=np.clip(v+(-.012*(xx-n/2)-.012*(yy-n/2))*(8/r),0,.99);im[k]=P[np.clip((q*6+np.tile(B8,(n//8+1,n//8+1))[:n,:n]*.8).astype(int),0,5)][k]
        cv2.polylines(im,[f.astype(np.int32)],True,(236,246,255),1)
    cv2.polylines(im,[hl],True,(24,30,60),1);return im,(im!=(1,2,3)).any(-1)
CUB=[[cube(r,i) for i in range(5)] for r in(3.2,4.6,6.6)];CBIG=cube(52,3)
def redc(r,tilt,rot_):
    n=int(r*2+7)|1;yy,xx=np.mgrid[0:n,0:n]-n//2;c_,s_=math.cos(rot_),math.sin(rot_);p=xx*c_+yy*s_;q=(-xx*s_+yy*c_)/max(.32,math.cos(tilt));u=np.hypot(p,q)/r;m=u<1;h=(np.sqrt(np.clip(1-u*u,0,None))*(.35+1.1*u*u))*r*.75;gy,gx=np.gradient(cv2.GaussianBlur(h.astype(np.float32),(0,0),.8));l=np.clip((.48*gx+.6*gy+.64)/np.sqrt(gx**2+gy**2+1),0,1);v=np.clip(.10+.80*l-.10*(u<.42),0,.99);im=hx('3a040c 780c1a b01c26 dc3c36 f46e54 ffb094')[np.clip((v*6+np.tile(B8,(n//8+1,n//8+1))[:n,:n]*.7).astype(int),0,5)].astype(np.uint8);o=dil(m)&~m;im[o]=(26,2,10);return im,m|o
RC=[redc(r*1.45,t_,a) for r,t_,a in((11,.2,0),(11,.8,.5),(11,1.1,1.4),(12,.5,2.2),(10,1.2,2.8),(11,.0,0),(9,.9,.9),(10,.6,1.8))];RCS=[redc(7.2,t_,a) for t_,a in((.2,0),(.9,.6),(1.1,1.5),(.5,2.3))]
# ------------------------------------------------ baby
BA=pk('baby');PAL=BA.pop('PAL');TAB=np.zeros((256,16,3));NN=np.ones(256)
for i,p in PAL.items():NN[i]=len(p);TAB[i]=p[np.minimum(np.arange(16),len(p)-1)]
def bcol(d,T=None):pid,v=d['pid'],d['v'];n=NN[pid];l=np.clip(np.floor(np.minimum(v/255.,.999)*n+(BM-.5)*.75),0,n-1).astype(np.intp);return (TAB if T is None else T)[pid,l].astype(np.uint8),pid!=255
BC={k:[bcol(d) for d in L] for k,L in BA.items()};SKP={k:[(d['pid']==30)|(d['pid']==31) for d in L] for k,L in BA.items()}
ARM=[bcol(d) for d in pk('arm')]
def pale(a,k,s):
    if s<=0:return a
    a=a.copy();g=(a[k]@np.array([.35,.5,.15]))[:,None];a[k]=np.clip(a[k]*(1-s)+(g*np.array([.90,.97,1.12])+np.array([14,18,30]))*s,0,255).astype(np.uint8);return a
def baby(im,kind,i,t,dx=0,dy=0,br=.006,cold=0.,rot=0.,cy=500,sc=1.):
    a,m=BC[kind][i];a=pale(a,SKP[kind][i],cold);A=cv2.getRotationMatrix2D((150,260),rot,sc);A=np.diag([1.,1+br*math.sin(t*3.4)])@A;A[0,2]+=dx;A[1,2]+=cy*(-br*math.sin(t*3.4))+dy
    a=cv2.warpAffine(a,A,(W,H),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;sh(im,m,8,7,.66);im[m]=a[m];return m
# ------------------------------------------------ the cot from above: cream sheet, honey rails, terracotta tiles
def _cot(x0,x1,y0,y1):
    s=34.;u=(X%s)/s;w=(Y%s)/s;i=np.floor(X/s)+7*np.floor(Y/s);v=.46+.07*np.sin(i*12.9)-.16*(u+w-1)*.7+.05*n2+.10*n30;im=ramp(np.clip(v,0,.99),hx('2c0c0c 561a14 86301e b04c2c d06c40 e8946a f8bc98'),.9);g=(u<.05)|(w<.05);im[g]=(44,14,16)
    k=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);sh(im,k,12,10,.5);fold=noise(H,W,30,8);v=.66+.10*np.sin((X*.35+Y)/34+3*fold)+.06*np.sin((X-Y*.3)/13+3*fold)+.03*n2+.03*((X.astype(int)//2+Y.astype(int)//2)%2);R(im,k,v,'8c6450 b48c70 d4b090 ecd2b2 f8e8d0 fffaf0',.8)
    for jy in range(0,16):
        for jx in range(0,10):
            x,y=int(jx*36+(jy%2)*18+4),int(jy*32+12)
            if x0+16<x<x1-16 and y0+16<y<y1-10:
                for d in range(-3,4):
                    for a,b in((y+d,x),(y,x+d)):
                        if 0<=a<H and 0<=b<W:im[a,b]=(216,120,76) if abs(d)>1 else (184,76,48)
    WD='4a200c 7a3c14 ac6224 d48c3c ecb464 fcdc9c'
    for a,b,c,d,ver in((x0-9,x0+5,y0-9,y1+9,1),(x1-5,x1+9,y0-9,y1+9,1),(x0-9,x1+9,y0-9,y0+6,0),(x0-9,x1+9,y1-6,y1+9,0)):
        k=(X>=a)&(X<b)&(Y>=c)&(Y<d);q=(X-a)/(b-a) if ver else (Y-c)/(d-c);g=noise(H,W,3,9) ;sh(im,k,7,6,.6);R(im,k,.92-.75*np.abs(q-.32)*1.3-.18*q+.05*n2+.05*np.sin((X if ver else Y)*2.1+4*n14),WD,.8);im[dil(k)&~k]=(34,12,6)
        for z in(range(int(c)+24,int(d)-16,30) if ver else range(int(a)+26,int(b)-16,30)):
            z=int(z);y,x=(z,int((a+b)/2)) if ver else (int((c+d)/2),z)
            if 3<y<H-4 and 3<x<W-4:cv2.circle(im,(x,y),3,(70,30,10),-1);im[y-2:y,x-2:x]=(255,230,170)
    return im
COT=_cot(4,262,20,498);COTW=_cot(40,262,66,470)
def _quilt():
    s=30.;i=np.floor(X/s);j=np.floor(Y/s);u=(X%s)/s-.5;w=(Y%s)/s-.5;o=np.zeros((H,W,3),np.uint8);c=((i+2*j)%4);ht=1-(np.abs(u*2)**4+np.abs(w*2)**4)*.6;l=.55+.25*ht-.30*(u+w)+.05*n2+.05*n14
    for q,p in enumerate(('3a0c10 7a1c1e b43a30 dc6648 f49c74 ffd0ac','5a3404 966010 cc901e ecbc44 fadc84 fff4cc','04282c 0c4c50 1a7a78 3aa8a0 7cd4c8 c4f4ea','8c6450 b48c70 d4b090 ecd2b2 f8e8d0 fffaf0')):R(o,c==q,l+(.10*(np.abs(((X+Y)%10)-5)<1.5) if q%2==0 else .12*(np.hypot(u,w)<.16)),p,.8)
    e=(np.abs(u)>.47)|(np.abs(w)>.47);o[e]=(o[e]*.45).astype(np.uint8);return o
QUI=_quilt()
def blanket(im,y0,x0=66,x1=236,y1=466,t=0.):
    e=y0+5*np.sin(X/21.)+3*np.sin(X/8.);k=(Y>e)&(Y<y1)&(X>x0+3*np.sin(Y/17.))&(X<x1+3*np.sin(Y/15.));bd=((X-150)/60)**2;v=1.08-.34*np.abs(X-140)/90;sh(im,k,8,8,.6);im[k]=np.clip(QUI[k]*v[k][:,None],0,255).astype(np.uint8);h=k&(Y<e+15);R(im,h,.72-.03*(Y-e)+.05*n2+.06*np.sin(X/5.),'8c6450 b48c70 d4b090 ecd2b2 f8e8d0 fffaf0',.7);im[(dil(k)&~k)]=(40,14,14);im[k&(np.abs(Y-e-15)<1)]=(120,70,50)
# ------------------------------------------------ the drip
CX=206;CT,CB=112,226                                   # chamber top, bottom
def cyl(im,x0,x1,y0,y1,pal,tint=0.,ol=(12,16,30)):
    k=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1);u=(X-x0)/(x1-x0);R(im,k,.86-1.25*np.abs(u-.30)**1.2-.12*u+.04*n2+tint,pal,.7);im[dil(k)&~k]=ol;return k
PLW='38486c 6c80a0 a4b6cc d2deea f2f8fc ffffff';PLG='04282c 0c4c50 1a7a78 3aa8a0 7cd4c8 c4f4ea'
def tubeline(im,x,y0,y1,sway=0.):
    ys=np.arange(int(y0),int(y1),6);p=[np.stack([x+sway*np.sin((ys-y0)/max(1,(y1-y0))*3.14),ys],1).round().astype(np.int32)]
    for w,c in((11,(20,34,66)),(8,(110,158,196)),(5,(160,206,232)),(1,(246,254,255))):cv2.polylines(im,p,False,c,w)
def glass(im,k,f,c):im[k]=np.clip(im[k]*f+np.array(c)*(1-f),0,255).astype(np.uint8)
SAG=np.zeros((H,W),bool)
def drip(im,t,flow,drops,lvl=.40,roll=0.,top=None,cx=None):
    """flow 0..1 a running stream; drops: list of times when a drop lets go; roll 0 open(up)..1 shut(down)"""
    if top is None:tubeline(im,CX,0,70)
    cyl(im,CX-9,CX+9,66,84,PLW);cyl(im,CX-27,CX+27,84,CT-10,PLG);cyl(im,CX-31,CX+31,CT-14,CT,PLW)
    k=(Y>=CT)&(Y<CB)&(np.abs(X-CX)<29-np.clip(Y-(CB-14),0,None)*.95);u=(X-CX)/29.;glass(im,k,.42,(150,196,214));L=CB-lvl*(CB-CT)
    # moving surface: rings from the last drop
    age=min([t-d-FALL for d in drops if t>=d+FALL] or [9]);a=2.4*math.exp(-age*5) if flow<.5 else 1.6;sf=L+a*np.sin(np.abs(X-CX)/3.2-age*22 if flow<.5 else X/2.7+t*30);w=k&(Y>sf);v=.52-.35*np.abs(u-.1)+.10*(1-(Y-L)/50)+.06*np.sin((X+Y*.6)/6+t*3)+.05*n6;R(im,w,v,'0a3c78 1868b0 3c98dc 80c8f2 c8ecfc',.8);e=np.hypot((X-CX)/28.,(Y-L)/4.5);q=k&(e<1);R(im,q,.75-.2*e+.12*np.sin(e*9-age*16),'2c80c4 6cb8ec b0e0fa f0fcff',.7)
    im[k&(np.abs(u+.62)<.07)]=(244,252,255);im[k&(np.abs(u+.44)<.025)]=(214,236,246);im[k&(np.abs(u-.80)<.04)]=(190,226,240);im[dil(k)&~k]=(16,26,50);im[k&(Y<CT+2)]=(60,90,120)
    cyl(im,CX-5,CX+5,CT,CT+13,PLW);ny=CT+13
    if flow>.02:
        z=(Y>=ny)&(Y<L+3)&k;wd=1.2+4.4*flow+.9*np.sin(Y/5.-t*46);c=CX+.9*np.sin(Y/9.-t*31);s=z&(np.abs(X-c)<wd)&(BM<flow*1.6);R(im,s,.85-.09*(X-c+2),'1868b0 3c98dc 80c8f2 e4f8ff ffffff',.7);o=z&(np.abs(X-c)>=wd)&(np.abs(X-c)<wd+1)&(BM<flow*1.6);im[o]=(14,60,120)
        r=np.random.default_rng(int(t*30)//2)
        for i in range(int(16*flow)):x=CX+r.uniform(-20,20);y=L-r.uniform(0,16)*(1-abs(x-CX)/24);sp(im,WB[0],x,y)
        for i in range(int(8*flow)):sp(im,WB[i%2],CX+16*math.sin(i*2.4+t*9),L+8+(i*7+t*90)%30)
    else:
        for d in drops:
            q=t-d
            if -.55<q<=0:g=ss(q,-.55,0);r=1.5+4.*g;M.blob(im,CX,ny+r*.9+2*g,r*.9,r*1.15,hx('1458a8 3c98e4 90d0fa eefaff'),(4,20,50))
            elif 0<q<FALL:
                y=ny+6+(L-ny-6)*(q/FALL)**1.8;M.blob(im,CX,y,4.6,6.4,hx('1458a8 3c98e4 90d0fa eefaff'),(4,20,50))
            elif FALL<=q<FALL+.28:
                z=(q-FALL)/.28
                for i in(-1,0,1):sp(im,WB[0 if i else 1],CX+i*15*z,L-(16 if i else 24)*math.sin(3.1*z))
    cyl(im,CX-8,CX+8,CB,CB+12,PLW);tubeline(im,CX,CB+12,CLY-32);tubeline(im,CX,CLY+44,540)
FALL=.26;CLY=330
def clamp(im,roll):
    k=cyl(im,CX-17,CX+13,CLY-34,CLY+46,PLW);sl=(np.abs(X-CX-3)<6)&(Y>CLY-26)&(Y<CLY+38);R(im,sl,.35-.02*(X-CX)+.05*n2,'0c1428 1c2a48 34486c 5a7094',.7);im[(np.abs(X-CX-3)<2)&(Y>CLY-26)&(Y<CLY+38)]=(150,196,222)
    y=CLY-14+38*roll;d=np.hypot(X-CX-11,Y-y);q=d<14;a=np.arctan2(Y-y,X-CX-11)+roll*5.;v=.80-.022*(X-CX-11)-.026*(Y-y)-.26*(np.abs(((a*12/6.283)%1)-.5)<.20)*(d>4);R(im,q,v,'4a1404 7a2808 b8480e e87424 fca858 ffdca4',.7);im[dil(q)&~q]=(40,10,6);return y
HD=pk('hand')
def hand(im,q,y,dx=0.,dy=0.):
    """gloved hand holds the clamp; thumb tip sits on the wheel at height y"""
    d=HD[int(cl(q)*3+.5)];tx,ty=d['tt'];x0=int(CX+20-tx+dx);y0=int(y-ty-6+dy);return d,x0,y0
def lay(im,d,x0,y0,which):
    m=d['m'] if which=='all' else d['th'];h,w=m.shape;a,b=max(0,y0),min(H,y0+h);c,e=max(0,x0),min(W,x0+w)
    if b<=a or e<=c:return
    q=np.zeros((H,W),bool);q[a:b,c:e]=m[a-y0:b-y0,c-x0:e-x0]
    if which=='all':sh(im,q,9,8,.62)
    im[a:b,c:e][q[a:b,c:e]]=d['im'][a-y0:b-y0,c-x0:e-x0][q[a:b,c:e]]
def hero(t,flow,drops,roll,hq=.55,hx_=0.,lid=0,lvl=.40,kind='awake',bdx=-62,cold=0.,held=True,base=None):
    im=(COT if base is None else base).copy();i=(int(t*2.2)%4)*2+lid if kind=='awake' else lid;baby(im,kind,i,t,bdx,14,cold=cold);drip(im,t,flow,drops,lvl,roll)
    y=CLY-14+38*roll
    if held:d,x0,y0=hand(im,hq,y,hx_);lay(im,d,x0,y0,'all');clamp(im,roll);lay(im,d,x0,y0,'th')
    else:clamp(im,roll)
    return im
# ------------------------------------------------ bag of saline
def bag(im,t,f,x=CX,y0=26,y1=222,sq=0.):
    c=(y0+y1)/2;hh=(y1-y0)/2;w=60-sq*7*np.exp(-((Y-c)/40)**2);k=((np.abs(X-x)/w)**4+(np.abs(Y-c)/hh)**7)<1;sh(im,k,12,12,.55);glass(im,k,.35,(176,206,224));L=y0+22+(1-f)*(y1-y0-50)+1.8*np.sin(X/9.+t*9);q=k&(Y>L);v=.66-.30*np.abs((X-x+14)/60.)+.08*np.sin((X+Y*.4)/11+t*2.4)+.06*n14+.04*n2;R(im,q,v,'1c5c9c 3c8ccc 74bcec b4e0fa e8f8ff',.8);im[q&(Y<L+2)]=(244,252,255)
    im[k&(np.abs(X-x+w*.80)<2)&(np.abs(Y-c)<hh*.75)]=(250,254,255);o=dil(k,5)&~k;R(im,o,.8-.006*(Y-y0),PLW,.6);im[dil(k,7)&~dil(k,5)]=(14,24,48);cv2.ellipse(im,(int(x),y0+11),(13,5),0,0,360,(14,24,48),-1);cv2.ellipse(im,(int(x),y0+12),(10,3),0,0,360,(170,110,80),-1)
    a,b=int(x-44),int(y0+58);im[b:b+62,a:a+88]=(250,252,250);cv2.rectangle(im,(a,b),(a+88,b+62),(14,40,80),1);im[b+4:b+9,a+5:a+84]=(26,122,120);txt(im,(int(x)+1,b+30),'SALINE',VT(32),(14,34,70),'mm')
    for i in range(3):im[b+44+i*5:b+46+i*5,a+10:a+(76 if i!=1 else 62)]=(150,168,190)
    for i in range(8):q=int(y0+44+i*17);im[q:q+2,int(x+46):int(x+(56 if i%2 else 53))]=(30,70,120)
def shockset(t,q0,f):
    """the bag runs fast into him"""
    im=COT.copy();baby(im,'limp',int(t*1.6)%2,t,-62,14,cold=.42*(1-.6*f));tubeline(im,CX,216,268);
    k=(Y>=262)&(Y<336)&(np.abs(X-CX)<24-np.clip(Y-326,0,None));glass(im,k,.4,(150,196,214));L=312;w=k&(Y>L+1.5*np.sin(X/2.7+t*30));R(im,w,.6-.3*np.abs((X-CX)/24.)+.05*n6,'0a3c78 1868b0 3c98dc 80c8f2 c8ecfc',.8);c=CX+np.sin(Y/9.-t*31);s=k&(Y<L)&(np.abs(X-c)<4.6+.8*np.sin(Y/5.-t*46));R(im,s,.85-.09*(X-c+2),'1868b0 3c98dc 80c8f2 e4f8ff ffffff',.7);im[k&(np.abs(X-CX+16)<2)]=(244,252,255);im[dil(k)&~k]=(16,26,50);cyl(im,CX-26,CX+26,256,264,PLW);cyl(im,CX-7,CX+7,336,346,PLW);tubeline(im,CX,346,540)
    for i in range(9):
        y=346+((i*23+t*260)%180);cv2.line(im,(CX,int(y)),(CX,int(y)+7),(255,255,255),2)
    bag(im,t,1-.62*f,sq=.5+.5*math.sin(t*7) if f>0 else 0);return im
# ------------------------------------------------ blood, close up
_br=np.random.default_rng(11);PLS=ramp(np.clip(.42+.10*n30+.08*n14+.04*n2-.22*np.abs(X/300-.45),0,.99),hx('1c0308 40081a 6a1024 922032 b43a40 cc5c50'),.95)
WTR=ramp(np.clip(.50+.10*n30+.08*n14+.04*n2-.22*np.abs(X/300-.45),0,.99),hx('260a18 4c1a30 763048 9c4c5e bc7078 d89a94'),.95)
RP=[(_br.uniform(0,300),_br.uniform(0,600),_br.uniform(.75,1.25),int(_br.integers(8))) for _ in range(46)];SP=[(_br.uniform(0,300),_br.uniform(0,600),_br.uniform(.8,1.2),int(_br.integers(3)),int(_br.integers(5)),_br.uniform(0,1)) for _ in range(150)];WP=[(_br.uniform(0,300),_br.uniform(0,600),_br.uniform(.8,1.3),int(_br.integers(3)),_br.uniform(0,1)) for _ in range(150)]
def flowxy(x,y,v,t,sp_):return x+7*math.sin(t*1.3+y*.05),(y+t*sp_*v)%600-40
def wallv(im,t,side=1):
    for s in(0,1):
        e=(14+4*np.sin(Y/29.+s*2)) if s==0 else (300-(14+4*np.sin(Y/29.+s*2)));k=(X<e) if s==0 else (X>e);q=np.abs(X-e);R(im,k,.85-.055*q+.05*n2+.05*np.sin(Y/9.),'3a0c18 6e1c2c a63a44 d2645e f0947e fcc4a4',.8);im[np.abs(X-e)<1.2]=(24,4,12);w=(q>5)&(q<11)&k&(((Y+s*20)%52)<26);im[w]=(110,64,160);im[(np.abs(Y%52-2)<1)&k]=(60,10,24)
def blood(t,salt,water,thin=0.,sp_=60,extra=None):
    im=np.where((BM<thin)[...,None],WTR,PLS).astype(np.uint8);nr=int(46*(1-.35*thin))
    for x,y,v,i in RP[:nr]:x,y=flowxy(x,y,v,t,sp_);sp(im,RC[i],x,y)
    for x,y,v,i,q in WP:
        if q<water:x,y=flowxy(x,y,v,t,sp_*1.1);sp(im,WB[i],x,y)
    for x,y,v,i,j,q in SP:
        if q<salt:x,y=flowxy(x,y,v,t,sp_*.9);sp(im,CUB[i][j],x,y)
    wallv(im,t);return im
# ------------------------------------------------ the two walls of cells
CE=pk('cells');SZ=CE['S']
def ix(s,n):return int(np.clip(np.interp(s,SZ,np.arange(len(SZ)))+.5,0,n-1))
_v=np.random.default_rng(4);VS=[(_v.uniform(8,60),_v.uniform(0,580),_v.uniform(.8,1.25),int(_v.integers(2)),int(_v.integers(5)),_v.uniform(0,1)) for _ in range(70)];VR=[(_v.uniform(10,58),_v.uniform(0,580),_v.uniform(.85,1.2),int(_v.integers(4))) for _ in range(15)];VW_=[(_v.uniform(8,60),_v.uniform(0,580),_v.uniform(.8,1.3),int(_v.integers(3)),_v.uniform(0,1)) for _ in range(70)]
CN=[(132,112,33),(184,206,34),(126,300,35),(182,396,34),(196,58,27),(126,484,30),(190,500,26)];BN_=[(112,196),(112,70),(138,132),(166,206),(194,140),(136,270),(110,334),(166,344),(138,408),(110,472),(192,276),(222,212)]
FX=[(int(_v.integers(12)),_v.uniform(-22,22),_v.uniform(0,1),_v.uniform(-14,14),_v.uniform(.8,1.2),_v.uniform(0,6.28),_v.uniform(.3,.8)) for _ in range(150)]
GP=[(_v.uniform(0,6.28),_v.uniform(.52,.90),int(_v.integers(2)),_v.uniform(0,1)) for _ in range(34)]
def scene_c(kind,t,s,salt,water,out=0.,gold=0.,thin=0.,sp_=70,ins=0.):
    """out>0 water leaves the cells for the blood; out<0 it rushes in; gold 0..1 particles; ins beads inside cells"""
    L=CE[kind];im=L[ix(s+.006*math.sin(t*3),len(L))].copy()
    if thin>0:k=(X<62)&(BM<thin*.8);im[k]=np.clip(im[k]*.55+np.array([190,130,140])*.45,0,255).astype(np.uint8)
    fl=lambda x,y,v:(x+3*math.sin(t*1.7+y*.07),(y+t*sp_*v)%580-30)
    for x,y,v,i in VR:sp(im,RCS[i],*fl(x,y,v))
    for x,y,v,i,q in VW_:
        if q<water:sp(im,WB[i],*fl(x,y,v*1.1))
    for x,y,v,i,j,q in VS:
        if q<salt:sp(im,CUB[i][j],*fl(x,y,v*.9))
    P=[(a,b) for a,b,_ in CN] if kind=='field' else BN_;Rr=[r for *_,r in CN] if kind=='field' else [33]*12
    for c,(x,y) in enumerate(P):
        for j,(a,r,z,q) in enumerate(GP[:14]):
            a+=t*.25*(1 if j%2 else -1);px,py=x+Rr[c]*s*r*.92*math.cos(a),y+Rr[c]*s*r*.92*math.sin(a)
            if px<88:continue
            if q<ins*s:sp(im,WB[z],px,py)
            if gold>0 and GP[13-j][3]<gold:sp(im,GB[z],x+Rr[c]*s*GP[13-j][1]*math.cos(a+1.3),y+Rr[c]*s*GP[13-j][1]*math.sin(a+1.3)) if x+Rr[c]*s*GP[13-j][1]*math.cos(a+1.3)>90 else None
    n=int(abs(out)*len(FX))
    for c,dy,p0,oy,v,a,r in FX[:n]:
        x,y=P[c%len(P)];p=(p0+t*1.15*v)%1
        if out>0:p=1-p
        # p 0 in the blood, 1 inside the cell
        sx=34+dy*.8;ex,ey=x+Rr[c%len(P)]*r*s*math.cos(a)*.7,y+Rr[c%len(P)]*r*s*math.sin(a)*.7;k=p*p*(3-2*p);sp(im,WB[1 if abs(dy)<12 else 2],sx+(ex-sx)*k,(y+oy*2+dy)+(ey-(y+oy*2+dy))*k+3*math.sin(p*9+a))
    return im
def bigcell(t,s,gold=0.,water=1.,glow=0.):
    L=CE['big'];i=ix(s,len(L));im=L[i].copy();D=CE['bigD'][i]
    if glow>0:k=(D>13)&(BM<glow*(.24+.10*math.sin(t*8)));mix(im,k,(255,214,110),.4)
    g=np.random.default_rng(9);cx,cy=150,252;n=30
    for j in range(n):
        a,r,q=g.uniform(0,6.28),g.uniform(.60,.93),(j+.5)/n;a+=.18*math.sin(t*.9+j);x,y=cx+112*s*r*math.cos(a),cy+112*s*r*math.sin(a);y1,x1=int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))
        if D[y1,x1]<16:r*=.78;x,y=cx+112*s*r*math.cos(a),cy+112*s*r*math.sin(a)
        k=ss(gold*1.25,q,q+.22)
        for u in range(3):                                                # water held close to each particle
            b=u*2.09+t*1.2+j;w=(q*.7+u*.1)
            if w<water:rr=lp(16,8.5,k);sp(im,WB[1 if u else 2],x+rr*math.cos(b),y+rr*math.sin(b))
        if k>0:sp(im,GB[2 if j%3==0 else 1],lp(cx+11+44*math.cos(a),x,k),lp(cy-4+44*math.sin(a),y,k))
    return im
def beadsout(im,t,k,s,d=1):
    g=np.random.default_rng(3)
    for j in range(int(60*k)):
        a,p0,v=g.uniform(0,6.28),g.uniform(0,1),g.uniform(.8,1.3);p=(p0+t*.9*v)%1
        if d<0:p=1-p
        r=112*s*.8+150*p;sp(im,WB[j%3],150+r*math.cos(a),252+r*math.sin(a))
# ------------------------------------------------ brain inside a blue ghost of his head
BR_=asset('brain_front')
def _ghost():
    im=ramp(np.clip(.34+.12*n30+.05*n2+.30*np.exp(-((X-150)**2+(Y-200)**2)/14000),0,.99),hx('0c0618 180c2e 2a164a 402468 5a3888'),.9);d=BA['face'][2];m=d['pid']!=255;v=d['v']/255.;e=dil(m)&~er(m,3);R(im,m,.12+.50*v,'08142c 0e2a52 184a80 2c74ac 54a4d2 98d4ee',.9);im[e]=(170,232,250);return im,m
GH,GHM=_ghost()
def brainv(t,k,s=1.,out=1.):
    im=GH.copy();g=np.random.default_rng(8)
    for x0 in(118,182):
        p=[np.array([(x0,520),(x0+2*np.sign(150-x0),420),(x0+6*np.sign(150-x0),350),(x0+10*np.sign(150-x0),225)],np.int32)]
        for w,c in((13,(30,4,12)),(10,(140,26,40)),(5,(212,74,70))):cv2.polylines(im,p,False,c,w)
        for i in range(12):y=520-(i*23+t*60)%285;sp(im,CUB[0][i%5],x0+np.sign(150-x0)*np.interp(y,[225,350,420,520],[10,6,2,0])+2*math.sin(i*2),y)
    m=put(im,BR_['im'],BR_['m'],150,BRY,BRS*s)
    for j in range(int(80*k)):
        a,p0,v=g.uniform(0,6.28),g.uniform(0,1),g.uniform(.8,1.2);p=(p0+t*.95*v)%1;x,y=150+70*math.cos(a),BRY+48*math.sin(a);tx=(128 if x<150 else 172)+g.uniform(-3,3);q=p*p;sp(im,WB[j%3],lp(x,tx,ss(p,0,.7)),lp(y,430,q))
    return im
BRY,BRS=163,.70
# ------------------------------------------------ bowel with water and a little salt leaving
BE=asset('belly')
def _bow():
    im=ramp(np.clip(.30+.12*n30+.05*n2+.22*np.exp(-((X-150)**2+(Y-230)**2)/20000),0,.99),hx('12060e 260c1c 40162c 5e2440 7e3654'),.9);put(im,BE['im'],BE['m'],150,250,1.12);return im
BOW=_bow()
def bowel(t,k):
    im=BOW.copy();g=np.random.default_rng(6)
    for j in range(int(130*k)):
        x,p0,v=g.uniform(76,228),g.uniform(0,1),g.uniform(.8,1.25);p=(p0+t*.62*v)%1;y=170+360*p;sp(im,WB[j%3],x+10*math.sin(p*7+j),y)
    for j in range(int(9*k)):x,p0=g.uniform(90,215),g.uniform(0,1);p=(p0+t*.6)%1;sp(im,CUB[1][j%5],x+8*math.sin(p*7+j),170+360*p)
    return im
# ------------------------------------------------ blood tubes on a rack; his level a little lower each time
def _rackbg():return ramp(np.clip(.36+.12*n30+.05*n2-.0004*(Y-260),0,.99),hx('120a28 201440 34225e 4c3680 6a50a2'),.9)
RKB=_rackbg()
def tubes(t,q,vals):
    im=RKB.copy();k=(Y>330)&(Y<372);xs=[52,116,180,244]
    for i,x in enumerate(xs):
        a=cl(q*len(xs)-i);y0=int(lp(-190,150,1-(1-a)**3))
        if a<=0:continue
        b=(np.abs(X-x)<17)&(Y>y0)&(Y<y0+225)&~((Y>y0+208)&(np.hypot(X-x,Y-y0-208)>17));glass(im,b,.45,(176,206,224));L=y0+62+1.5*math.sin(t*4+i);w=b&(Y>L)&(np.abs(X-x)<14)&(Y<y0+220);R(im,w,.66-.032*np.abs(X-x+5)-.0004*(Y-L)+.04*n2,'2c0410 5c0a1a 921824 c43034 e85e50',.8);im[w&(Y<L+3)]=(240,120,104);im[b&(np.abs(X-x+11)<1.6)]=(250,254,255);im[dil(b)&~b]=(14,14,34)
        cyl(im,x-19,x+19,y0-10,y0+20,'2a0c52 4a1a86 7434bc a060e0 cc9cf8 f0dcff')
        for j in range(int(18*vals[i])):sp(im,CUB[0][j%5],x-8+(j*7)%17,L+12+(j*31+t*6)%120)
    sh(im,k,10,0,.6);R(im,k,.80-.015*(Y-330)+.05*n2+.05*np.sin(X/3.+4*n14),'4a200c 7a3c14 ac6224 d48c3c ecb464 fcdc9c',.8);im[(np.abs(Y-330)<1)|(np.abs(Y-372)<1)]=(30,10,6);return im
# ------------------------------------------------ screen things
def hud(v,t,t0,x,y=28,tx='SODIUM',lab=None):
    """the score: how salty his blood is. x 0..1"""
    if t<t0:return
    y=int(lp(-40,y,ss(t,t0,t0+.18)));x0,w,h=14,242,34;a,b=max(0,y),y+h
    if b<4:return
    v[a+3:b+3,x0+3:x0+w+3]=(6,4,12);v[a:b,x0:x0+w]=(16,14,34);v[a:max(a,y+2),x0:x0+w]=(232,184,68)
    if y<2:return
    txt(v,(x0+8,y+18),tx,VT(32),(240,246,255),'lm');bx,bw=x0+92,140;u=np.arange(bw)/bw
    for yy in range(y+11,y+25):
        for z in range(28):
            p=(z+.5)/28;c=(60,120,220) if p<.25 else (60,200,130) if p<.45 else (240,176,50) if p<.66 else (232,60,60);on=p<=x;c=c if on else tuple(int(q*.24) for q in c);v[yy,bx+z*5:bx+z*5+4]=c if yy>y+12 else tuple(min(255,int(q*1.25)+(20 if on else 0)) for q in c)
    k=int(bx+x*bw);v[y+7:y+28,k-1:k+2]=(255,255,255);v[y+7:y+28,k-2]=v[y+7:y+28,k+2]=(10,10,20)
def bars(v,q,A,y=28):
    """A: (text, value 0..1, colour)"""
    w=242;x0=14;h=24*len(A)+8;y=int(lp(-60,y,ss(q,0,.18)));
    if y<2:return
    v[y+3:y+h+3,x0+3:x0+w+3]=(6,4,12);v[y:y+h,x0:x0+w]=(16,14,34);v[y:y+2,x0:x0+w]=(232,184,68)
    for i,(s,a,c) in enumerate(A):
        yy=y+17+i*24;txt(v,(x0+8,yy),s,VT(32),(240,246,255),'lm')
        for z in range(16):p=(z+.5)/16;v[yy-6:yy+6,x0+140+z*6:x0+145+z*6]=c if p<=a else tuple(int(j*.22) for j in c)
def dial(v,p,x=74,y=128,r=50):
    """two days go round: sun and moon, the ring fills once"""
    yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);b=BM[:VH,:VW];v[(d<r+7)]=(20,10,24);k=d<r+5;an=(np.arctan2(xx-x,-(yy-y))/6.2832)%1;v[k&(an<=p)]=(250,196,70);v[k&(an>p)]=(84,60,96);day=.5+.5*math.cos(p*4*math.pi);k=d<r-4;v[(d<r-2)]=(20,10,24);c=np.clip(.25+.6*day-(yy-y)/r*.10,0,.99);P=hx('141040 28246c 4a4a9c 7a90cc a8d0ee d4eefa');v[k]=P[np.clip((c*6+(b-.5)*.8).astype(int),0,5)][k]
    for o,s in((0,1),(math.pi,0)):
        a=p*4*math.pi+o;sx,sy=x+(r-16)*math.sin(a),y-(r-16)*math.cos(a);q=np.hypot(xx-sx,yy-sy);v[q<8]=(30,16,30);v[q<7]=(255,214,84) if s else (232,236,250)
        if not s:v[(q<7)&(np.hypot(xx-sx-3,yy-sy+2)<5.5)]=(120,124,176)
    for q,w,f in(('48',-6,VT(48)),('HOURS',19,VT(32))):
        for dx,dy in((-2,0),(2,0),(0,-2),(0,2),(1,2),(-1,1),(1,-1),(-1,-1)):txt(v,(x+dx,y+w+dy),q,f,(20,10,34),'mm')
        txt(v,(x,y+w),q,f,(255,250,236),'mm')
def eeg(v,t,y=292,amp=1.):
    x0,x1=14,256;v[y+3:y+59,x0+3:x1+3]=(6,4,12);v[y:y+56,x0:x1]=(14,14,34);v[y:y+2,x0:x1]=(232,60,60);txt(v,(x0+8,y+13),'BRAIN',VT(32),(240,246,255),'lm')
    n=x1-x0-8;s=np.arange(n)/n*1.6+t;w=amp*(9*np.sign(np.sin(s*44))*np.abs(np.sin(s*44))**.5+5*np.sin(s*71)+3*np.sin(s*23));p=[np.stack([x0+4+np.arange(n),np.clip(y+37+w,y+20,y+53)],1).astype(np.int32)];cv2.polylines(v,p,False,(120,30,40),3);cv2.polylines(v,p,False,(255,110,100),1)
def rew(v,q):
    for i in range(3):
        x=96+i*28-int(q*60)%8;P=np.array([(x+22,282),(x,300),(x+22,318)],np.int32);cv2.fillPoly(v,[P+3],(10,6,14));cv2.fillPoly(v,[P],(250,236,200));cv2.polylines(v,[P],True,(20,10,24),2)
