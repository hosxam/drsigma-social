import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
from man import *
import thr as TH, sec as SE
from thr import shade,prep
from scipy.ndimage import gaussian_filter as gf
TH_={k:prep({q:(v.astype(np.float32) if v.dtype==np.float16 else v) for q,v in d.items()}) for k,d in pk('thr').items()};SEC=pk('sec');SAND=pk('sand')[0];ENT=pk('ent');AIR=pk('air')
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W];INK=(18,8,18)
PUS=SE.PAL['pus']
# ---------- places
def tiles():
    im=np.zeros((H,W,3),np.uint8);s=34;gx,gy=X%s,(Y+8)%s;r=np.random.default_rng(3).uniform(-.07,.07,(40,20));j=r[((Y+8)//s).astype(int),(X//s).astype(int)]
    v=.50+j+.10*np.exp(-((X-60)**2+(Y-120)**2)/2/110**2)*2-.12*Y/H+.06*noise(H,W,9,2)*.5;v=np.where((gx<3)|(gy<3),v+.16,v);v=np.where((gx>s-4)|(gy>s-4),v-.15,v);im[:]=ramp(np.clip(v,0,.99),hx('4a2206 7a3e0a aa6410 cf8c1a e8b02e f6cc52 fce28a fff2c0'),.8);im[(gx<1)|(gy<1)]=(92,48,16)
    # window with blue evening, a shelf with a plant
    im[60:246,-10+232:300]=(60,30,14);im[66:240,238:300]=ramp(np.clip(.2+.6*(Y-66)/174,0,.99),hx('16306a 2a5aa4 4a8cce 86bce6 c4e2f4'),.9)[66:240,238:300];im[150:155,238:300]=(60,30,14)
    im[196:204,0:60]=(96,48,18);im[196:198,0:60]=(190,116,50)
    r=np.random.default_rng(5);cv2.rectangle(im,(14,164),(44,196),(30,18,30),-1);cv2.rectangle(im,(15,165),(43,195),(206,82,60),-1);cv2.rectangle(im,(15,165),(22,195),(236,126,92),-1)
    for i in range(26):
        a=r.uniform(-2.9,-.24);l=r.uniform(16,44);x,y=29+math.cos(a)*l,164+math.sin(a)*l;cv2.line(im,(29,164),(int(x),int(y)),(20,66,40),2);cv2.ellipse(im,(int(x),int(y)),(8,4),math.degrees(a),0,360,(10,36,30),-1);cv2.ellipse(im,(int(x),int(y)),(7,3),math.degrees(a),0,360,[(40,130,66),(66,164,80),(110,196,96)][i%3],-1)
    return im
KB=tiles();CLB=bgd('061420 0a2230 103446 184a5c 226272 2e7c86',4,(150,200,140)).astype(np.uint8)
NGT=bgd('0c0a20 141232 201c4a 302a66 443c86',7,(150,240,120)).astype(np.uint8)
def rod(im,a,b,r0,r1,pal,line=INK):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;n=np.array([-d[1],d[0]]);n=-n if n[1]>0 or (n[1]==0 and n[0]>0) else n;u=(X-a[0])*d[0]+(Y-a[1])*d[1];w=(X-a[0])*n[0]+(Y-a[1])*n[1];r=r0+(r1-r0)*np.clip(u/L,0,1);k=(u>=0)&(u<=L)&(np.abs(w)<=r);e=(u>=-1.5)&(u<=L+1.5)&(np.abs(w)<=r+1.6)
    im[e]=line;im[k]=ramp(np.clip(.46+.42*np.sin(np.clip(w/np.maximum(r,.1),-1,1)*1.35+.25),0,.99),hx(pal) if isinstance(pal,str) else pal,.7)[k]
STE='1c2234 3e4a62 6c7c96 9cacc2 cad6e2 eef4fa ffffff'
def ln(im,p,q,c,w=1):cv2.line(im,(int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c,w)
def arrow(im,x,y,a,s=1.,col=(255,226,96)):
    c,n=np.array([math.cos(a),math.sin(a)]),np.array([-math.sin(a),math.cos(a)]);P=[c*13*s,c*2*s+n*8*s,c*2*s+n*3*s,-c*10*s+n*3*s,-c*10*s-n*3*s,c*2*s-n*3*s,c*2*s-n*8*s];P=np.round(np.array(P)+[x,y]).astype(np.int32);cv2.fillPoly(im,[P],col);cv2.polylines(im,[P],True,(40,16,8),2 if s>.8 else 1)
def dust(im,t,c=(255,240,200)):
    for i in range(18):x=int((i*47+9*math.sin(t*.7+i)+t*6)%W);y=int((i*83-t*8)%H);im[y,x]=c
# ---------- score
def hud(v,t,g,y=26,x=11):
    w,h=172,46;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,26,32);cc=(255,74,88) if g<.38 else (255,186,70) if g<.66 else (70,232,170);v[y:y+2,x:x+w]=cc;txt(v,(x+7,y+7),'MOUTH OPENING',SK,(190,226,226));n=int(round(10*cl(g)))
    for i in range(10):
        a=x+6+i*11;v[y+22:y+38,a:a+9]=cc if i<n else (34,52,60)
        if i<n:v[y+22:y+24,a:a+9]=np.minimum(255,np.array(cc)+60)
    cx,cy=x+w-28,y+25;o=2+12*cl(g);cv2.ellipse(v,(cx,cy),(20,int(o+4)),0,0,360,(8,8,14),-1);cv2.ellipse(v,(cx,cy),(19,int(o+3)),0,0,360,(204,96,92),-1);cv2.ellipse(v,(cx,cy),(15,int(o)),0,0,360,(50,8,20),-1);q=max(1,int(o*.45));v[cy-int(o)+1:cy-int(o)+1+q,cx-9:cx+10]=(250,246,232)
    if g>.5:v[cy+int(o)-3:cy+int(o),cx-7:cx+8]=(226,112,120)
    if g<.38 and int(t*6)%2:v[y-1:y+h+1,x-1]=v[y-1:y+h+1,x+w]=cc
# ---------- kitchen, close
def crumbs(im,t,t0,x,y,seed=1,n=22):
    q=t-t0
    if not 0<=q<.8:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-3.0,-.14);s=r.uniform(60,210);px=int(x+r.uniform(-44,44)+math.cos(a)*s*q);py=int(y+math.sin(a)*s*q+420*q*q);z=int(r.integers(2,5))
        if 2<px<W-6 and 2<py<H-6:im[py-1:py+z+1,px-1:px+z+1]=(80,40,14);im[py:py+z,px:px+z]=[(236,178,84),(252,226,160),(206,140,58)][i%3]
def eat(t,yb,o,pain=0.,gaze=(0,-1.5),sq=0.,rot=0.,dy=0.,smile=0.,squash=0.,eye=.92):
    """yb = where the top of the roll is on the canvas"""
    im=KB.copy();dust(im,t);b=1.2*math.sin(t*2.2);onto(im,t,o,dy=b+dy,eye=(eye,eye),gaze=gaze,worry=pain,brow=(.12*pain,.12*pain),sq=sq,smile=smile);a,m=SAND['im'],SAND['m']
    if yb<500:
        A=cv2.getRotationMatrix2D((200,100),rot,1.);s=1-.10*squash;A[1]*=s;A[0,2]+=150-200;A[1,2]+=yb-26*s;aa=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=INK;im[mm]=aa[mm]
        sh=np.roll(mm,-5,0)&~mm&(Y<yb+40)&(Y>200)&(np.abs(X-150)<90);im[sh]=(im[sh]*.62).astype(np.uint8)
    return im
MO=(150,303)
def spoon(im,x,y,a=80):
    """bowl tip at x,y, handle runs down to the right"""
    a=math.radians(a);d=np.array([math.cos(a),math.sin(a)]);c=np.array([x,y])+d*30;rod(im,c+d*24,c+d*330,4.5,7,STE);n=np.array([-d[1],d[0]]);u=((X-c[0])*d[0]+(Y-c[1])*d[1])/31;w=((X-c[0])*n[0]+(Y-c[1])*n[1])/(20*(1-.16*u));q=np.hypot(u,w);im[q<1.07]=INK;k=q<1;im[k]=ramp(np.clip(.84-.2*q,0,.99),hx(STE),.7)[k];k=q<.84;im[k]=ramp(np.clip(.42+.30*(u*.9+w*.4)+.16*(np.hypot(u+.3,w-.3)<.25),0,.99),hx(STE),.7)[k]
def torch(im,tx,ty,hx_,hy,on=1.,bg=True):
    a=math.atan2(ty-hy,tx-hx_);L=math.hypot(tx-hx_,ty-hy);c,s=math.cos(a),math.sin(a);u=(X-hx_)*c+(Y-hy)*s;w=np.abs(-(X-hx_)*s+(Y-hy)*c);k=(u>0)&(u<L)&(w<7+u*.17)&(TL<.26*(1-u/L*.5)*on);im[k]=np.clip(im[k].astype(int)+[84,84,64],0,255).astype(np.uint8)
    rod(im,(hx_-c*170,hy-s*170),(hx_-c*14,hy-s*14),12,12,'08281e 0e4a38 187058 2c9a78 5cc4a0 a4e6cc e6fbf2');rod(im,(hx_-c*16,hy-s*16),(hx_,hy),15,16,'3a2a14 7a5a28 b88c40 e4be68 fae8a8 fffbe0');cv2.circle(im,(int(hx_),int(hy)),10,(255,252,222),-1);cv2.circle(im,(int(hx_),int(hy)),13,(255,228,140),2)
# ---------- the throat
def thk(p,both=.15,sway=0.):
    if both>.6:return TH_[(0.,1.,(0.,.8,0.,-.8)[int(sway)%4])]
    return TH_[(round(round(cl(p)*10)/10,2),.15,0.)]
def throat(t,p,both=.15,lx=0.,ly=2.,rad=30.,red=(.2,1.),amb=.30,on=1.,ghost=0.):
    lx+=1.2*math.sin(t*2.1);ly+=.9*math.sin(t*2.9);d=thk(p,both,t*2.2);im=shade(d,t,lx,ly,on,rad,red,amb)
    ghost*=cl((p-.04)/.15) if p<.2 and t>30 else 1
    if ghost>0:   # the pocket shows through the lining
        x,y=TH.px(20.5-6.*p,11.,4.);rx,ry=(4+38*p)*(1+.02*math.sin(t*9)),(5+44*p)*(1+.02*math.sin(t*9));u,w=(X-x)/rx,(Y-y)/ry;q=np.hypot(u,w)+.05*np.sin(np.arctan2(w,u)*5+t)+.0;k=(q<1)&(TL<ghost*.86);v=ramp(np.clip(.66-.25*(u*.6+w*.7)-.18*q**3+.06*np.sin(u*9+t*2)*np.sin(w*8-t),0,.99),PUS,.8);im[k]=v[k];e=(np.abs(q-1.03)<.035)&(TL<ghost);im[e]=(255,250,190)
        for i in range(12):
            a=i*2.4+.3*t;r_=.72*math.sqrt((i+.5)/12);cx,cy=x+math.cos(a)*r_*rx,y+math.sin(a*1.1)*r_*ry
            if ghost>.5 and p>.3:cell(im,cx,cy,4)
    return im
def cell(im,x,y,r=5):
    x,y=int(x),int(y);cv2.circle(im,(x,y),r,(120,104,40),-1);cv2.circle(im,(x,y),r-1,(250,248,206),-1);cv2.circle(im,(x-r//3,y-r//4),max(1,r//3),(120,84,150),-1);cv2.circle(im,(x+r//3,y+r//5),max(1,r//3),(98,62,130),-1);im[y-r//2,x-r//2]=(255,255,255)
BUL=TH.px(13.5,11.5,14.)
def needle(im,q,fill=0.,sc=0.):
    """q 0 out .. 1 the tip is in; fill 0..1"""
    tx,ty=lp(BUL[0]-60,BUL[0],q)-2,lp(BUL[1]+170,BUL[1]+4,q);d=np.array([.40,-.917]);P=np.array([tx,ty]);b=P-d*112
    ln(im,b+[3,3],P+[2,3],(60,8,20),2);rod(im,b,P-d*2,2.4,1.0,STE);rod(im,b-d*14,b,8,4,'0a2a5a 1650a0 3a86d6 86bef0 d8eefc');e=b-d*14;f=e-d*170;rod(im,f,e,19,19,'5a7488 88a6b8 b6d0dc dcecf2 f4fafc')
    n=np.array([.917,.40]);u=(X-e[0])*-d[0]+(Y-e[1])*-d[1];w=(X-e[0])*n[0]+(Y-e[1])*n[1];L=6+112*fill;k=(u>3)&(u<L)&(np.abs(w)<15);im[k]=ramp(np.clip(.62-.30*w/15+.05*np.sin(u*.5+w),0,.99),PUS,.8)[k];k=(u>=L)&(u<L+9)&(np.abs(w)<16.5);im[k]=(34,34,48);k=(u>=L+9)&(np.abs(w)<5);im[k]=(232,238,244)
    for i in range(1,12):
        k=(np.abs(u-i*13)<.8)&(w>(4 if i%5==0 else 9))&(w<18);im[k]=(24,40,60)
    k=(np.abs(w+11)<1.6)&(u>4)&(u<166);im[k]=(255,255,255)
def blade(im,q):
    tx,ty=lp(BUL[0]+90,BUL[0]+18,q),lp(BUL[1]+230,BUL[1]+26,q);d=np.array([.16,-.987]);n=np.array([.987,.16]);P=np.array([tx,ty]);rod(im,P-d*330,P-d*52,7,6,STE);Q=np.round([P,P-d*20+n*7,P-d*56+n*6,P-d*56-n*5]).astype(np.int32);cv2.fillPoly(im,[Q],(226,236,244));cv2.polylines(im,[Q],True,INK,2);ln(im,P-d*6+n*2,P-d*50+n*3,(255,255,255),2)
# ---------- the cut
PL=[0,.03,.08,.15,.25,.36,.48,.6,.72,.85,1.]
near=lambda L,q:min(L,key=lambda a:abs(a-q))
def spx(u,v,S=4.3,cx=20.,cy=9.):return (150+(u-cx)*S,260-(v-cy)*S)
def puscells(im,p,t,S=4.3,cx=20.,cy=9.,n=16,r=4):
    if p<.12:return
    P=SE.pocket(p);c=P.mean(0);rx,ry=np.ptp(P[:,0])/2-1.6,np.ptp(P[:,1])/2-1.8
    for i in range(int(n*min(1,p*1.5))):a=i*2.4+.18*t*(1 if i%2 else -1);q=.86*math.sqrt((i+.5)/n);u=c[0]+math.cos(a)*q*rx+.4*math.sin(t*2+i);w=c[1]+math.sin(a)*q*ry+.4*math.cos(t*1.7+i);x,y=spx(u,w,S,cx,cy);cell(im,x,y,r)
def cut_(t,p,c=0.,kind=None):
    if kind=='d':im=SEC[('d',near([0,.05,.15,.3,.5,.75],p))].copy()
    elif c>.1:im=SEC[('c',near([.2,.4,.6,.8,1.],c))].copy()
    else:im=SEC[('p',near(PL,p))].copy()
    puscells(im,p,t)
    for i in range(9):x=(i*41+t*5)%118;y=(i*67+8*math.sin(t+i))%230+120;im[int(y),int(x)]=(90,120,170)
    return im
def heat(im,t,q):
    """inflammation creeping from the pocket into the muscle"""
    x0,y0=spx(28,15);d=np.hypot((X-x0),(Y-y0)*.55);f=q*95;m_=np.zeros((H,W),np.uint8);cv2.fillPoly(m_,[np.array([spx(*q) for q in SE.pocket(1.)]).round().astype(np.int32)],1);k=(d<f)&(X>x0-30)&(X<spx(44.5,0)[0])&(m_==0)&(TL<.50*(1-d/(f+20))+.10*math.sin(t*9)+.12);im[k]=np.clip(im[k]*.45+np.array([255,132,30])*.6,0,255).astype(np.uint8)
    r=np.random.default_rng(2)
    for i in range(26):
        u=(t*r.uniform(.5,1.)+r.uniform())%1;a=r.uniform(-1.15,1.15);l=u*f*1.1;x,y=int(x0+math.cos(a)*l),int(y0+math.sin(a)*l*1.6)
        if 4<x<W-5 and 4<y<H-5 and x<x0+72:cv2.circle(im,(x,y),3,(110,20,6),-1);cv2.circle(im,(x,y),2,(255,206,90),-1)
# close cut with the vessel that runs round the pocket
Z=dict(S=7.6,cx=21.,cy=15.)
RT=SE.crv([(44,-26),(38,-14),(35.2,-3),(34.8,8),(34.4,19),(31,29),(24,34.6),(15,37.5),(8,46),(2,56)],16,False)
TW=[SE.crv([(35,4),(32.8,5.6),(31.4,5.2)],8,False),SE.crv([(34.6,16),(32,16.6),(31.0,15.4)],8,False),SE.crv([(30,30.2),(27.6,28.8),(26.6,27)],8,False),SE.crv([(20,36),(18.8,33.4),(18.2,31.2)],8,False)]
def vess():
    im=SEC[('z',1.)].copy();s=SE.Sec(7.6,21.,15.,1);M=[]
    for w,off in((21,0),(13,1)):
        m=np.zeros((H,W),np.uint8);P=np.array([spx(*q,**Z) for q in RT]).round().astype(np.int32);cv2.polylines(m,[P],False,1,w)
        for q in TW:P=np.array([spx(*a,**Z) for a in q]).round().astype(np.int32);cv2.polylines(m,[P],False,1,12 if w>13 else 7)
        M.append(m>0)
    s.lay(im,M[0],hx('4a0a14 7a1620 aa2a2e d2483e ee7a5e fcb492 ffe0cc'),1.3,.52,.36,.04*s.n1);s.lay(im,M[1],hx('240410 3c0816 58101e 741a26'),1.,.5,-.3,.05*s.n2,(70,8,20));return im
VSB=vess()
def along(P,u):P=np.asarray(P);i=cl(u,0,.9999)*(len(P)-1);j=int(i);return P[j]*(1-i+j)+P[j+1]*(i-j)
def rbc(im,x,y,a=0):
    x,y=int(x),int(y)
    if not(6<x<W-7 and 6<y<H-7):return
    cv2.ellipse(im,(x,y),(6,5),a,0,360,(70,6,16),-1);cv2.ellipse(im,(x,y),(5,4),a,0,360,(218,46,50),-1);cv2.ellipse(im,(x,y),(2,2),a,0,360,(150,18,34),-1);im[y-3,x-3:x-1]=(255,170,150)
def bead(im,x,y,r=4):
    x,y=int(x),int(y)
    if not(8<x<W-9 and 8<y<H-9):return
    cv2.circle(im,(x,y),r+1,(4,30,50),-1);cv2.circle(im,(x,y),r,(48,206,226),-1);cv2.circle(im,(x-1,y-1),max(1,r-2),(188,250,250),-1);im[y-r+1,x-r+2]=(255,255,255)
def blood(t,tab,pile):
    """tab seconds since the tablets arrived; pile 0..1 held at the wall"""
    im=VSB.copy();puscells(im,1.,t,n=26,r=6,**Z)
    for i in range(34):u=(t*.30+i/34)%1;p=along(RT,u);x,y=spx(*p,**Z);o=3*math.sin(i*2.1);rbc(im,x+o,y+o*.5,i*37+t*60)
    for i in range(12):
        u=(t*.34+i/12)%1
        if u<tab*.45:x,y=spx(*along(RT,u),**Z);bead(im,x-2,y+2,5)
    r=np.random.default_rng(6)
    for j,q in enumerate(TW):
        n=int(6*pile)
        for i in range(n):
            u=min(.96-.13*(i//2),(pile*1.6-i*.16));x,y=spx(*along(q,max(0,u)),**Z);bead(im,x+r.uniform(-3,3)+math.sin(t*14+i),y+r.uniform(-3,3)+math.cos(t*12+i),4)
    return im
def rim(im,t,q,p):
    """antibiotic beads sweep the edge of the emptied pocket"""
    P=SE.pocket(max(p,.10));c=P.mean(0)
    for i in range(30):
        a=i/30*2*math.pi+t*1.5;s=lp(60,6+2.5*math.sin(i*3+t*4),ss(q,0,.6));x0,y0=spx(*c);rx,ry=np.ptp(P[:,0])/2*4.3,np.ptp(P[:,1])/2*4.3;x,y=x0+math.cos(a)*(rx+s),y0+math.sin(a)*(ry+s);bead(im,x,y,4)
    r=np.random.default_rng(8)
    for i in range(18):
        h=r.uniform(.2,1.1);k=q<h;x,y=spx(c[0]+r.uniform(-7,7),c[1]+r.uniform(-11,11))
        if k:
            for j in range(3):cv2.circle(im,(int(x+4*j+math.sin(t*6+i)),int(y+2*math.sin(j+i))),3,(40,14,60),-1);cv2.circle(im,(int(x+4*j+math.sin(t*6+i)),int(y+2*math.sin(j+i))),2,(170,110,220),-1)
        elif q<h+.18:cv2.circle(im,(int(x)+4,int(y)),int(4+60*(q-h)),(200,250,250),1)
# ---------- hospital
def ent(t,k):
    d=ENT[int(round(cl(k)*2))];im=d['im'].copy();(x0,y0),(x1,y1)=[(int(a),int(b)) for a,b in d['sign']];im[y0:y1,x0:x1]=ramp(np.clip(.62-.2*(Y-y0)/(y1-y0),0,.99),hx('5a0c18 8a1420 b82030 d83a44'),.6)[y0:y1,x0:x1];im[y0+2:y0+4,x0+2:x1-2]=(250,150,140);I=Image.fromarray(im);D=ImageDraw.Draw(I);D.fontmode='1';D.text(((x0+x1)//2,(y0+y1)//2+1),'HOSPITAL',font=VT(48),fill=(255,250,240),anchor='mm');im[:]=np.array(I)
    dust(im,t);return im
# ---------- airway
def airway(t,q):
    im=NGT.copy();s=AIR['skin'];m=s['m'];g=(s['im']*.62).astype(np.uint8);k=m&(TL<.80);im[k]=g[k];e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(110,200,250)
    L=AIR['lung'];A=AIR['air'];br=.5-.5*math.cos(t*3.2);put(im,L['im'],L['m'],150,260,1.+.02*br,0,.80);put(im,A['im']*0+8,cv2.dilate(A['m'].astype(np.uint8),np.ones((3,3)))>0,150,260);a=np.clip(A['im']*(1.08+.20*math.sin(t*8)*q)+np.array([0,24,30])*q,0,255).astype(np.uint8);put(im,a,A['m'],150,260)
    sy=520/.60;P=[(0,.745),(0,.725),(0,.69),(0,.64),(0,.57),(0,.50)]
    for i in range(16):
        u=(t*.8+i/16)%1;w=max(0,(u-.72)/.28);y=lp(.735,.528,min(1,u/.72))-.024*w;x=.002*math.sin(i*3+t*5)*(1-w)+(-.034 if i%2 else .046)*w-.002;px,py=150+x*sy,260-(y-.62)*sy;mol(im,px,py,OX,3,i+t)
    return im
if __name__=='__main__':
    o=[eat(.3,322,.28,1.,sq=1.),throat(1,.7,ghost=0),throat(1,.8,ghost=1.),cut_(1,1.,1.),blood(1,3,1.),ent(1,1.),airway(1,1.)]
    a=throat(1,1.);needle(a,1,.3);o.append(a);a=cut_(1,.15,0,'d');rim(a,1,.5,.15);o.append(a);a=KB.copy();onto(a,1,.26,worry=1,sq=.8);spoon(a,152,300);o.append(a)
    cv2.imwrite(D_+'t/scen.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)],0)[...,::-1])
