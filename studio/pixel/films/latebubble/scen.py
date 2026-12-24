import sys;sys.path.insert(0,"/home/claude/px")
"""painted sets and moving pieces of the late bubble film"""
import sys;sys.path.insert(0,"/home/claude/px")
from kit import *
import kit
AD='/home/claude/px/vid/latebubble/a/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
AN=_l('anat');LOOK=_l('look');FC=_l('face');BO=_l('body')
sys.path.insert(0,'/home/claude/px/vid/pe')
from facepe import paint
PI2=2*math.pi;RIM=BM;BB=np.tile(B8,(H//8+1,W//8+1))[:H,:W];RN=np.random.default_rng(21).random((120,4))
INK=(24,14,34);GOLDC=(255,208,84);BER=(206,52,112)
n1,n3,n8,n24=noise(H,W,1.2,3),noise(H,W,3,5),noise(H,W,8,6),noise(H,W,24,7)
def dith(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def R_(v,pal,d=.8):return ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d)
def win(x,y,r,rr=None):
    rr=rr or r;x0,x1,y0,y1=max(0,int(x-r)),min(W,int(x+r)+1),max(0,int(y-rr)),min(H,int(y+rr)+1);return (slice(y0,max(y0,y1)),slice(x0,max(x0,x1)))
def gl(im,x,y,r,col=(255,220,130),a=.9):
    s=win(x,y,r);d=np.hypot(X[s]-x,Y[s]-y)/r;k=RIM[s]<np.clip(1-d,0,1)**1.4*a;Q=im[s];Q[k]=(Q[k]*.45+np.array(col)*.55).astype(np.uint8)
def shadow(im,x,y,rx,ry,k=.55,a=.6):
    s=win(x,y,rx,ry);m=(((X[s]-x)/rx)**2+((Y[s]-y)/ry)**2<1)&(RIM[s]<a);Q=im[s];Q[m]=(Q[m]*k).astype(np.uint8)
def rect(im,x0,y0,x1,y1,c,ol=INK,w=2):
    cv2.rectangle(im,(int(x0),int(y0)),(int(x1),int(y1)),tuple(int(q) for q in c),-1)
    if ol is not None:cv2.rectangle(im,(int(x0),int(y0)),(int(x1),int(y1)),ol,w)
def poly(im,P,c,ol=INK,w=2):
    P=np.round(np.array(P)).astype(np.int32);cv2.fillPoly(im,[P],tuple(int(q) for q in c))
    if ol is not None:cv2.polylines(im,[P],True,ol,w)
def fillr(im,x0,y0,x1,y1,pal,v0=.7,v1=.4,tex=.04,ol=INK,ax=0):
    """lit panel: ramped, textured, outlined"""
    x0,y0,x1,y1=[int(q) for q in(x0,y0,x1,y1)];h,w=im.shape[:2];x0c,y0c,x1c,y1c=max(0,x0),max(0,y0),min(w,x1),min(h,y1)
    if x1c<=x0c or y1c<=y0c:return
    yy,xx=np.mgrid[y0c:y1c,x0c:x1c];u=(yy-y0)/max(1,y1-y0) if ax==0 else (xx-x0)/max(1,x1-x0);v=v0+(v1-v0)*u+tex*n3[yy%H,xx%W]+tex*.6*n1[yy%H,xx%W];p=hx(pal) if isinstance(pal,str) else pal;im[y0c:y1c,x0c:x1c]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+B8[yy%8,xx%8]*.8),0,len(p)-1).astype(int)]
    if ol is not None:cv2.rectangle(im,(x0,y0),(x1,y1),ol,2)
MINT='1c4a48 2f6c66 4a9084 6eb2a0 98d0bc c0e6d4 e0f6ea f8fffa';PEA='5a2434 8c4048 c0665c e4907a f8b898 ffdabe fff0e0';PLUM='140a22 22123a 341c54 4a2a70 664090 8a62b0 b494d0';CRM='7a6a5c a89880 d0c2a4 ece0c6 f8f0dc fffaf0'
# ------------------------------------------------------------ ultrasound
class Scan:
    def __init__(s,w,h,ax,ay,r0,r1,ha,cx,cy,k):
        s.w,s.h,s.cx,s.cy,s.k,s.ax,s.ay,s.r1,s.ha=w,h,cx,cy,k,ax,ay,r1,ha;y,x=np.mgrid[0:h,0:w].astype(float);s.x,s.y=x,y;s.r=np.hypot(x-ax,y-ay);s.a=np.arctan2(x-ax,y-ay);s.M=(s.r>r0)&(s.r<r1)&(np.abs(s.a)<ha)
        nn=lambda q,sd:cv2.resize(noise(H,W,q,sd),(w,h));g=nn(9,31);g2=nn(20,32);u=(s.r-r0)/(r1-r0)
        E=.30+.07*g2+.05*g+.05*np.sin(s.r*.22/k*.6+g*1.5);E*=(1.08-.45*u)
        # womb on the left with its bright stripe
        dx,dy=x-(cx-88*k),y-(cy-6*k);q=np.radians(24);U=(dx*np.cos(q)+dy*np.sin(q))/(58*k);V_=(-dx*np.sin(q)+dy*np.cos(q))/(34*k);d=np.hypot(U,V_);E=np.where(d<1,.25+.03*g,E);E=np.where(np.abs(d-1)<.05,.62,E);E=np.where((d<.72)&(np.abs(V_+.04*g)<.13),.70,E)
        for bx,by,br in((70,92,20),(20,118,17),(-34,104,21),(96,40,15),(-96,84,18)):
            d=np.hypot(x-cx-bx*k,(y-cy-by*k)*1.5)/(br*k);E=np.where((d<1)&(y<cy+by*k),.60-.30*d*0,E);E=np.where((np.abs(x-cx-bx*k)<br*k*.8)&(y>cy+by*k),E*.55,E)
        s.E=E;s.ov=np.hypot((x-cx-4*k)/(48*k),(y-cy+2*k)/(33*k));s.dc=np.hypot(x-cx,y-cy);s.g=g
        rng=np.random.default_rng(8);s.S=[]
        for i in range(5):
            z=np.hypot(*[gaussian_filter(rng.standard_normal((h,w)),(.55,1.15)) for _ in(0,1)]);s.S.append((z/z.mean()).astype(np.float32))
        s.bay=dith(h,w)-.5;s.pal=hx('04060a 0c1016 181e26 28303a 3c4650 56626c 74818a 98a4aa bcc6c8 e0e6e4 fbfdf8')
    def img(s,t,R,sweep=True):
        """R = radius of the black circle in px of this picture"""
        k=s.k;E=s.E.copy();o=np.maximum(0,R-20*k);dov=np.where(s.dc<R+13*k,.9,s.ov);E=np.where(dov<1,.34+.04*s.g,E);e=np.abs(s.ov-1)<.045;E=np.where(e&(s.dc>R),.60,E)
        for a,b,r in((-26,-8,5.5),(24,10,4.5),(-10,17,4)):
            d=np.hypot(s.x-s.cx-a*k,s.y-s.cy-b*k);z=d<r*k;E=np.where(z&(s.dc>R),.05,E)
        if R>1:
            ang=np.arctan2(s.cx-s.ax,s.cy-s.ay);da=np.abs(s.a-ang)*np.hypot(s.cx-s.ax,s.cy-s.ay);dist=np.hypot(s.cx-s.ax,s.cy-s.ay);E=np.where((da<R*.92)&(s.r>dist),E*1.62+.06,E)     # brighter behind clear fluid
            ny=np.abs(s.y-s.cy)/np.maximum(R,1);wall=np.abs(s.dc-R)<max(1.1,1.5*k);E=np.where(s.dc<R,.012+.03*np.exp(-np.maximum(0,s.y-s.cy+R)/(5*k)),E);E=np.where(wall,.62+.35*ny,E)
        v=E*(.42+.58*s.S[int(t*10)%5]);im=s.pal[np.clip(np.floor(np.clip(v,0,.99)*11+s.bay*.7),0,10).astype(int)]
        if sweep:
            a=-s.ha+2*s.ha*((t*.55)%1);kk=(s.a>a-.05)&(s.a<a)&(E>.08);im[kk]=np.clip(im[kk].astype(int)+np.array([0,34,30]),0,255)
        im[~s.M]=(5,8,12);return im.astype(np.uint8)
def caliper(im,x,y,R,q,lab=True,col=(255,226,80),f=48):
    """crosses fly in and snap on the edges"""
    if q<=0:return
    u=ss(q,0,.16);o=(1-u)*60
    for s in(-1,1):
        a=int(x+s*(R+o));cv2.line(im,(a-6,int(y)),(a+6,int(y)),INK,5);cv2.line(im,(a,int(y)-6),(a,int(y)+6),INK,5);cv2.line(im,(a-5,int(y)),(a+5,int(y)),col,2);cv2.line(im,(a,int(y)-5),(a,int(y)+5),col,2)
    if u>=1:
        for a in range(int(x-R)+8,int(x+R)-6,7):im[int(y):int(y)+2,a:a+4]=col
        if lab:txt(im,(int(x),int(y)-18),'5 CM',VT(f),col,'mm',INK)
# ------------------------------------------------------------ the cut ovary and its bubbles
TH=hx('5a1838 8c2a4c c04c60 e67c7c fab0a0 ffdcc8');GR=hx('32124e 522474 7c3e9c a866c0 d09ae0 f0d0f6');FL=hx('14506a 1f7690 3a9cb0 66c0c6 9cdeda cef4ea f4fff8');EG=hx('8a4a10 c47a1c f0ac34 ffd468 ffeea8 fffbe6')
def fol(im,x,y,R,t=0.,egg=1.,thin=0.,ea=2.2,gap=0.,wr=0.,al=None,q3=0.):
    """one fluid bubble: outer coat, lining cells, clear fluid, egg on its little mound. gap = opening at the top, wr = wrinkled"""
    if R<2:return
    s=win(x,y,R*1.25+6);xx,yy=X[s]-x,Y[s]-y
    if xx.size==0:return
    a=np.arctan2(yy,xx);r=np.hypot(xx,yy);wob=1+.012*np.sin(a*3+t*2.1)+.010*np.sin(a*5-t*1.6)+wr*(.10*np.sin(a*9+1)+.06*np.sin(a*15+2));rr=r/wob
    g=max(1.6,min(R*.30,lp(min(R*.24,11),2.6,thin)));th=max(1.2,lp(min(R*.16,8),2.4,thin));Ri=R-g;Q=im[s];b=dith(H,W)[s]-.5;lt=-(xx*.6+yy*.8)/R
    sh=(np.hypot(xx-5,yy-7)<R+th)&(rr>=R+th);Q[sh]=(Q[sh]*.62).astype(np.uint8)
    op=(gap>0)&(yy<0)&(np.abs(xx+1.2*np.sin(yy*.5))<gap*R*(.16+.42*np.clip(-yy/R,0,1.2)**2))
    def P_(p,v,k,d=.8):Q[k]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*d),0,len(p)-1).astype(int)][k]
    k=(rr<R+th)&(rr>=R)&~op;P_(TH,.52+.30*lt+.07*np.sin(a*R*.9)+.06*n1[s],k)
    k=(np.abs(rr-R-th)<.9)&~op;Q[k]=(56,10,34)
    k=(rr<R)&(rr>=Ri)&~op;ca=np.sin(a*R/2.1+np.floor((R-rr)/3.2)*1.7);cr=np.sin((R-rr)*PI2/3.2);P_(GR,.46+.20*lt+.24*ca*np.abs(cr)+.05*n1[s],k);k&=(ca>.86)&(cr>.3);Q[k]=(60,24,92)
    k=(np.abs(rr-Ri)<.7)&~op;Q[k]=(38,14,60)
    k=(rr<Ri-.4)|(op&(rr<R+th));v=.44-.26*lt+.07*np.sin(xx/R*4+n24[s]*.8+yy/R*2+t*.9)+.012*n1[s];v=v+.30*np.exp(-((rr/Ri-.86)/.10)**2)*(-lt>.25);P_(FL,v,k)
    if Ri>9:
        k=(np.abs(rr-Ri*.80)<max(1.2,Ri*.035))&(np.abs(a+2.35)<.42);Q[k]=(255,255,255);k=(np.hypot(xx+Ri*.30,yy+Ri*.66)<max(1.2,Ri*.05));Q[k]=(255,255,255)
        for i in range(int(min(10,Ri/6))):
            p,q,e,f=RN[i+20];A=p*6.28+t*(.3+.4*q);D=Ri*.78*q**.5;px,py=int(x+D*math.cos(A)),int(y+D*math.sin(A))
            if 0<=px<W-1 and 0<=py<H-1:im[py,px:px+2]=(240,255,250)
    if egg>0:
        er=min(9.,max(2.4,R*.17));ex,ey=x+math.cos(ea)*(Ri-er*1.35),y+math.sin(ea)*(Ri-er*1.35);eggy(im,ex,ey,er*egg,t,ang=ea)
_EC={}
def eggy(im,x,y,r,t=0.,ang=None,free=False):
    """cached: size in half pixels, slow turn in 10 steps"""
    if r<1.5:return
    k=(int(round(r*2)),int(t*.25/PI2*16*10)%10)
    if k not in _EC:
        z=np.zeros((80,80,3),np.uint8);z[:]=(1,2,3);_eggy(z,40,40,k[0]/2,k[1]/10*PI2/max(8,int(k[0]/2*2.4))/.25);_EC[k]=(z,(z!=(1,2,3)).any(-1))
    z,m=_EC[k];x0,y0=int(round(x))-40,int(round(y))-40;a,b,c,d=max(0,y0),min(im.shape[0],y0+80),max(0,x0),min(im.shape[1],x0+80)
    if b<=a or d<=c:return
    q=m[a-y0:b-y0,c-x0:d-x0];im[a:b,c:d][q]=z[a-y0:b-y0,c-x0:d-x0][q]
def _eggy(im,x,y,r,t=0.,ang=None,free=False):
    """the egg: gold, clear coat, crown of small cells"""
    if r<1.5:return
    n=max(8,int(r*2.4))
    for i in range(n):
        A=PI2*i/n+t*.25;D=r*1.55
        for j in((0,1) if r>4 else (0,)):kit._b(im,x+math.cos(A+j*.2)*(D+j*r*.42),y+math.sin(A+j*.2)*(D+j*r*.42),max(1.3,r*.27),GR[1:],(40,14,64))
    cv2.circle(im,(int(x),int(y)),int(r*1.28),(240,214,250),-1);s=win(x,y,r+1);d=np.hypot(X[s]-x,Y[s]-y);Q=im[s];k=d<r;Q[k]=ramp(np.clip(.62-.035*10/r*((X[s]-x)+(Y[s]-y))*.6+.07*n1[s],0,.99),EG,.9)[k];k=np.abs(d-r)<.7;Q[k]=(120,60,16)
    cv2.circle(im,(int(x+r*.25),int(y+r*.2)),max(1,int(r*.36)),(255,246,206),-1);cv2.circle(im,(int(x+r*.25),int(y+r*.2)),max(1,int(r*.14)),(190,100,40),-1)
FB='04140f 08231b 0e3529 164a39 20624a 2f7c5e'                 # deep bottle green behind all inside views
BGG=bgd(FB,12,(120,170,170))
def motes(im,t,n=26,col=(120,196,158)):
    for i in range(n):a,b,e,f=RN[(i*7+3)%120];x=int((a*W+t*8*(1+e))%W);y=int(b*510+5*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
OX_,OY_,OA,OB=150.,300.,126.,92.
def _ovary():
    im=BGG.copy();x,y=X-OX_,Y-OY_;a=np.arctan2(y/OB,x/OA);e=np.hypot(x/OA,y/OB)/(1+.018*np.sin(a*5+1)+.012*np.sin(a*9));dpt=(1-e)*OB
    k=(np.hypot((x-9)/OA,(y-13)/OB)<1.02)&(e>=1);im[k]=(im[k]*.45).astype(np.uint8)
    sw=np.sin(x*.10+2.2*np.sin(y*.045+n8*.7)+n8*1.4)*np.sin(y*.16+1.6*np.sin(x*.05)+n8);fib=np.sin((x*np.cos(sw)+y*np.sin(sw))*.9+n3*1.2)
    v=.55+.09*fib+.05*n1+.10*sw-.0014*(x+y*1.2);m=e<1;im[m]=R_(v,'5c2236 86384a b45c5e d8867c f0b09a fcd4bc fff0de')[m]
    k=m&(e<.55+.06*n24);im[k]=R_(v-.12+.05*n8,'4a1430 742440 a43e52 cc6664 ea9686 fcc4ae')[k]                # core
    k=m&(e>.945);im[k]=R_(.70-.0016*(x+y)+.05*n1,'7a5a4e ac8872 d4b498 ecd4b8 faead4 fffaee')[k];k=np.abs(e-.945)<.006;im[k]=(120,60,60);k=np.abs(e-1)<.010;im[k]=(30,10,24)
    for vx,vy,r,c in((-26,20,11,0),(6,34,9,1),(34,8,12,1),(-6,-6,7,0),(18,-20,6,1),(-54,12,6,1),(58,30,7,0),(-30,46,6,1)):
        cx,cy=int(OX_+vx),int(OY_+vy);cv2.circle(im,(cx,cy),r+2,(70,10,34),-1);cv2.circle(im,(cx,cy),r,(238,150,130) if c==0 else (150,160,220),-1);cv2.circle(im,(cx+1,cy+1),int(r*.66),(170,20,38) if c==0 else (58,54,150),-1);cv2.circle(im,(cx-1,cy-1),max(1,int(r*.3)),(236,70,60) if c==0 else (104,104,206),-1)
    for i in range(64):                                                    # the store of tiny sleeping eggs under the surface
        p,q,f,g=RN[i+30];A=p*PI2
        if abs(math.sin(A)+.96)<.10:continue
        D=.90-.07*q;cx,cy=OX_+OA*D*math.cos(A),OY_+OB*D*math.sin(A);kit._b(im,cx,cy,2.4+f,hx('7c3e9c a866c0 e0b0ea fbe8fc'),(70,24,60));im[int(cy),int(cx)]=(255,214,100)
    return im
OVB=_ovary()
for q in((66,268,9,1),(92,352,13,1),(226,262,12,1),(238,316,8,1),(196,366,10,1),(60,316,6,1),(150,376,7,0)):fol(OVB,q[0],q[1],q[2],0,1,0,RN[int(q[0])%100][0]*6)
def rootcap(im,x,y,R):
    """ovary skin stretched up the sides of a bubble that bulges out of it"""
# ------------------------------------------------------------ clinic
def _clinic():
    im=np.zeros((H,W,3),np.uint8);im[:]=R_(.62+.10*(1-X/W)+.03*n3+.05*n24-.10*(Y/H),MINT)
    k=((Y.astype(int)%26)<1)|(((X.astype(int)+13*((Y.astype(int)//26)%2))%26)<1);im[k]=(im[k]*.86).astype(np.uint8);k=((Y.astype(int)%26)==1);im[k]=np.clip(im[k].astype(int)+16,0,255)
    # window with evening light on the right, low
    fillr(im,214,300,292,430,'5a2a5c 9c4470 e07468 f8a86c ffd890 fff4c8',.45,.92,.02);[cv2.line(im,(214,y),(292,y),(250,246,232),2) for y in range(306,430,11)];[cv2.line(im,(214,y+2),(292,y+2),(120,90,110),1) for y in range(306,430,11)];cv2.rectangle(im,(211,297),(295,433),INK,2);cv2.rectangle(im,(212,298),(294,432),(244,240,226),2)
    fillr(im,206,432,300,441,CRM,.9,.6)
    # leafy plant on the sill
    fillr(im,236,408,262,433,PEA,.7,.35)
    for i in range(9):
        A=-math.pi/2+(i-4)*.30;P=bez([(249,409),(249+14*math.cos(A),409+14*math.sin(A)),(249+(26+6*(i%3))*math.cos(A),409+(28+7*(i%2))*math.sin(A)+abs(i-4)*3)],9);poly(im,list(P+[0,-2.5])+list(P[::-1]+[0,2.5]),[(40,140,96),(66,170,110),(28,110,84)][i%3],(10,40,34),1)
    return im
CLN=_clinic()
MS=Scan(244,204,122,6,10,206,.74,130,112,.86)                    # the monitor picture
def monitor(im,scr,t,x0=28,y0=40):
    h,w=scr.shape[:2];x1,y1=x0+w,y0+h;shadow(im,x0+w//2+10,y1+16,w*.55,26,.6,.5)
    cv2.rectangle(im,(x0+w//2-16,0),(x0+w//2+16,y0),INK,-1);cv2.rectangle(im,(x0+w//2-13,0),(x0+w//2+13,y0),(196,206,204),-1);cv2.rectangle(im,(x0+w//2-13,0),(x0+w//2-6,y0),(238,244,240),-1)
    cv2.rectangle(im,(x0-12,y0-12),(x1+12,y1+24),INK,-1);fillr(im,x0-10,y0-10,x1+10,y1+22,'70808a a2b0b4 ccd6d4 e8eeea fbfffc',.9,.55,.02,None);cv2.rectangle(im,(x0-3,y0-3),(x1+3,y1+3),INK,-1);im[y0:y1,x0:x1]=scr
    for i in range(5):cv2.rectangle(im,(x0+6+i*20,y1+9),(x0+20+i*20,y1+16),(120,132,136),-1)
    cv2.circle(im,(x1-8,y1+12),4,INK,-1);cv2.circle(im,(x1-8,y1+12),3,(70,230,160) if (t*1.2)%1<.6 else (30,120,90),-1)
def her(im,k,x,y,sc=1.,t=0.):
    a,m=LOOK[k];r=np.roll(np.roll(m,5,0),6,1);put(im,a,m,x,y+1.3*math.sin(t*2.1),sc)
# ------------------------------------------------------------ soap bubble
DUSK=None
def _dusk():
    im=R_(.86-.62*(Y/H)+.05*n24+.02*n3,'2a1850 4c2470 86397e c45a7e ee8a74 fcbc7c ffe2a0');
    for i in range(12):
        p,q,e,f=RN[i+70];x,y,r=int(p*W),int(380+q*130),int(12+30*e);s=win(x,y,r);k=(np.hypot(X[s]-x,Y[s]-y)<r)&(RIM[s]<.34);Q=im[s];Q[k]=np.clip(Q[k].astype(int)+np.array([60,46,40]),0,255)
    return im
DUSK=_dusk()
def soap(im,x,y,R,t,seed=0.,sq=0.):
    """thin film colours that flow, clear in the middle"""
    if R<2:return
    s=win(x,y,R*1.12+2);xx,yy=(X[s]-x)/(R*(1+sq)),(Y[s]-y)/(R*(1-sq));r=np.hypot(xx,yy);k=r<1;z=np.sqrt(np.clip(1-r*r,0,1));th=1.2*yy+.55*np.sin(xx*3+t*1.1+seed)+.30*np.sin(yy*7-t*1.7+xx*4+seed)+1.1*(1-z)**.7*2;c=np.stack([.5+.5*np.cos(PI2*(th*.62+p)) for p in(0.,.33,.66)],-1)
    c=(np.floor(c*5+.5*(dith(H,W)[s][...,None]))/5).clip(0,1)*np.array([190,190,200])+60;al=np.clip(.16+.95*(1-z)**1.5,0,.95);Q=im[s];b=dith(H,W)[s];q=Q*(1-al[...,None]*.55)+c*al[...,None]*.55;hot=b<al*1.05;q=np.where(hot[...,None],Q*.25+c*.75,q);Q[k]=np.clip(q,0,255).astype(np.uint8)[k]
    e=np.abs(r-1)<1.3/R;Q[e]=(255,244,250);e=(np.abs(r-1)<1.3/R)&(xx+yy>.5);Q[e]=(120,70,150)
    if R>8:
        w=(np.abs(xx+.42-.12*yy)<.15)&(np.abs(yy+.45)<.19)&(np.abs(xx+.42-.12*yy)>.02)&(np.abs(yy+.45)>.02);Q[w]=(255,255,255);w=(np.abs(r-.84)<.03)&(np.abs(np.arctan2(yy,xx)-.8)<.35);Q[w]=(255,255,255)
# ------------------------------------------------------------ departures board
def _hall():
    im=R_(.36+.10*n24+.03*n3-.0004*Y,'0c1430 162248 243468 344c8c 5070b0');
    for i in range(7):x=20+i*44;cv2.rectangle(im,(x,0),(x+5,520),(20,30,62),-1);cv2.line(im,(x,0),(x,520),(92,124,190),1)
    fillr(im,0,440,300,520,'2a1c2c 4a3040 74505a a47a74 d0a894',.75,.30,.05)
    for x in range(-200,520,46):cv2.line(im,(150+(x-150)//3+60,440),(x,520),(50,30,44),1)
    return im
HALL=_hall()
FLP=' ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def flaps(im,s,x,y,q,col=(250,244,226),w=15,h=30):
    """split-flap letters; q seconds since this row began to turn (>=.6 settled)"""
    for i,ch in enumerate(s):
        x0=x+i*(w+2);u=q-.05*i;cv2.rectangle(im,(x0,y),(x0+w,y+h),(8,10,18),-1);cv2.rectangle(im,(x0+1,y+1),(x0+w-1,y+h//2),(44,48,62),-1);cv2.rectangle(im,(x0+1,y+h//2),(x0+w-1,y+h-1),(32,35,48),-1)
        c=ch if u>.42 else FLP[(int(max(0,u)*30)*7+i*5+3)%27] if u>0 else ' '
        if c!=' ':txt(im,(x0+w//2+1,y+h//2),c,VT(32),col,'mm')
        cv2.line(im,(x0,y+h//2),(x0+w,y+h//2),(6,8,14),1)
        if 0<u<.42:hh=int(abs(math.sin(u*48))*h/2);cv2.rectangle(im,(x0+1,y+h//2-hh),(x0+w-1,y+h//2),(70,76,96),-1)
def board(t,q0,q1):
    """q0 = seconds since we arrived, q1 = seconds since LATE falls"""
    im=HALL.copy();x0,y0,x1,y1=36,96,264,356
    for x in(70,230):cv2.rectangle(im,(x-3,0),(x+3,y0),INK,-1);cv2.rectangle(im,(x-1,0),(x+1,y0),(150,160,180),-1)
    shadow(im,150,372,150,20,.5,.6);cv2.rectangle(im,(x0-4,y0-4),(x1+4,y1+4),INK,-1);fillr(im,x0-2,y0-2,x1+2,y1+2,'1c2234 2c344c 46506e 6c7898 9ca8c4',.75,.35,.02,None);cv2.rectangle(im,(x0+6,y0+38),(x1-6,y1-8),(14,17,28),-1);cv2.rectangle(im,(x0+4,y0+4),(x1-4,y0+34),(240,180,50),-1);cv2.rectangle(im,(x0+4,y0+4),(x1-4,y0+8),(255,222,120),-1);txt(im,(150,y0+20),'MONTHLY BUBBLE',VT(32),(30,20,34),'mm')
    for i,m in enumerate(('JAN','FEB','MAR','APR')):
        y=y0+46+i*50;late=i==3;flaps(im,m,x0+12,y+4,9);flaps(im,'ON TIME' if not late or q1<0 else ' LATE  ',x0+71,y+4,(9 if not late else q1 if q1>=0 else -1),(120,240,170) if not late else (255,186,70))
        c=(70,220,140) if not late else (255,160,40) if q1>.4 else (60,66,84);cv2.circle(im,(x1-17,y+19),8,(6,8,14),-1);cv2.circle(im,(x1-17,y+19),6,c,-1);cv2.circle(im,(x1-19,y+17),2,(255,255,240),-1)
        if late and q1>.4:gl(im,x1-17,y+19,26,(255,170,50),.6+.2*math.sin(t*6))
    # clock
    cv2.circle(im,(150,50),35,INK,-1);cv2.circle(im,(150,50),32,(246,240,222),-1);[cv2.line(im,(int(150+26*math.cos(a)),int(50+26*math.sin(a))),(int(150+30*math.cos(a)),int(50+30*math.sin(a))),INK,2) for a in np.arange(12)*PI2/12];a=t*3.4;cv2.line(im,(150,50),(int(150+24*math.sin(a)),int(50-24*math.cos(a))),INK,3);cv2.line(im,(150,50),(int(150+15*math.sin(a/12+2)),int(50-15*math.cos(a/12+2))),(190,40,70),4);cv2.circle(im,(150,50),3,INK,-1)
    for i in range(20):a_,b,e,f=RN[i];im[int((b*400+t*8)%430),int((a_*300+t*5)%299)]=(180,196,236)
    return im
# ------------------------------------------------------------ treatment pad
def _desk():
    im=R_(.55+.11*np.sin(X*.05+2*np.sin(Y*.012)+n8*.6)+.05*np.sin(Y*.02+X*.6+n3)+.05*n24,'16403c 22584e 347668 4e9684 74b6a0 a4d4bc');return im
DESK=_desk()
def pad(t,q,stampat):
    """treatment sheet; the stamp comes down at q=stampat"""
    im=DESK.copy();x0,y0,x1,y1=36,110,264,420;shadow(im,160,424,130,22,.5,.7);cv2.rectangle(im,(x0+6,y0+8),(x1+6,y1+8),(16,40,38),-1);cv2.rectangle(im,(x0-1,y0-1),(x1+1,y1+1),INK,-1);im[y0:y1,x0:x1]=R_(.84+.02*n3+.02*n1-.0002*Y,CRM)[y0:y1,x0:x1];fillr(im,x0,y0,x1,y0+44,'3a0e38 6a1c54 a2346e d05a88 f090a8',.75,.45,.02,None);cv2.line(im,(x0,y0+44),(x1,y0+44),INK,2);txt(im,(150,y0+23),'TREATMENT',VT(48),(255,246,234),'mm',(60,14,50))
    for y in range(y0+74,y1-10,34):cv2.line(im,(x0+14,y),(x1-14,y),(160,186,196),1)
    cv2.rectangle(im,(x0+16,y1-34),(x0+30,y1-20),(90,80,100),2);cv2.line(im,(x0+44,y1-22),(x0+130,y1-22),(120,110,130),1)
    # clip and pen
    cv2.rectangle(im,(118,y0-18),(182,y0+6),INK,-1);fillr(im,120,y0-16,180,y0+4,'50606a 8696a0 bccad0 eaf4f6',.95,.4,.02,None);cv2.circle(im,(150,y0-14),8,INK,-1);cv2.circle(im,(150,y0-14),5,(190,204,210),-1)
    for w,c in((13,INK),(9,(46,70,190)),(3,(130,160,250))):cv2.line(im,(270,330),(232,470),c,w)
    cv2.line(im,(231,473),(228,484),(240,200,90),5)
    z=q-stampat
    if z>-.16:
        if z>=0:
            s=np.zeros((90,230),np.uint8);cv2.rectangle(s,(6,12),(223,78),255,5);I=Image.fromarray(s);d=ImageDraw.Draw(I);d.fontmode='1';d.text((115,46),'NOTHING',font=VT(64) if 0 else VT(48),fill=255,anchor='mm');s=np.array(I);k=cv2.resize(s,None,fx=.86,fy=1.2,interpolation=0);h,w=k.shape;A=cv2.getRotationMatrix2D((w/2,h/2),9,1);A[0,2]+=150-w/2;A[1,2]+=270-h/2;m=cv2.warpAffine(k,A,(W,H),flags=0)>0;m&=(n1>-1.5);im[m]=(196,30,70);m2=m&(n3>.9);im[m2]=(232,120,140)
        u=ss(z,-.16,0)-ss(z,.10,.36)
        if u>0:
            x,y=lp(236,150,u),lp(40,232,u)
            cv2.rectangle(im,(int(x-86),int(y+6)),(int(x+86),int(y+30)),INK,-1);fillr(im,x-84,y+8,x+84,y+28,'3a0e1c 7a1c30 b83a48 e4706a',.8,.3,.02,None);poly(im,[(x-34,y+8),(x-16,y-34),(x+16,y-34),(x+34,y+8)],(150,84,56));poly(im,[(x-26,y+6),(x-12,y-30),(x-4,y-30),(x-10,y+6)],(206,136,92),None);cv2.circle(im,(int(x),int(y-46)),22,INK,-1);cv2.circle(im,(int(x),int(y-46)),19,(170,98,64),-1);cv2.circle(im,(int(x-6),int(y-53)),6,(236,176,128),-1)
    return im
# ------------------------------------------------------------ tools that are pushed away
def scalpel(im,x,y,rot=0.):
    """tip at x,y, pointing down-left"""
    a=math.radians(rot);ca,sa=math.cos(a),math.sin(a);T_=lambda P:[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in P]
    poly(im,T_([(0,0),(14,-13),(44,-17),(62,-13),(62,3),(36,3),(16,2)]),(206,222,232));poly(im,T_([(3,0),(16,0),(38,1),(60,1),(60,-3),(20,-4)]),(255,255,255),None);poly(im,T_([(60,-15),(80,-14),(80,4),(60,5)]),(130,150,164));poly(im,T_([(80,-15),(196,-13),(202,-5),(196,4),(80,5)]),(44,140,140));poly(im,T_([(84,-13),(194,-11),(194,-7),(84,-8)]),(130,222,210),None)
    for i in range(9):poly(im,T_([(90+i*7,-6),(93+i*7,-6),(93+i*7,3),(90+i*7,3)]),(20,92,98),None)
def needle(im,x,y,rot,draw):
    """syringe on a long needle, tip at x,y; draw 0..1 fluid pulled in"""
    a=math.radians(rot);ca,sa=math.cos(a),math.sin(a);T_=lambda P:[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in P]
    poly(im,T_([(0,0),(6,-2),(92,-2),(92,2),(6,2)]),(226,236,242),INK,1);poly(im,T_([(90,-6),(104,-8),(104,8),(90,6)]),(240,150,60));L=100;poly(im,T_([(104,-17),(104+L,-17),(104+L,17),(104,17)]),(206,230,236));e=6+(L-18)*draw
    if draw>.02:poly(im,T_([(106,-14),(106+e,-14),(106+e,14),(106,14)]),(102,192,198),None);poly(im,T_([(106,-14),(106+e,-14),(106+e,-9),(106,-9)]),(206,244,234),None)
    poly(im,T_([(106+e,-15),(114+e,-15),(114+e,15),(106+e,15)]),(44,42,60));poly(im,T_([(114+e,-4),(118+e+L*.8,-4),(118+e+L*.8,4),(114+e,4)]),(236,242,246));poly(im,T_([(118+e+L*.8,-15),(124+e+L*.8,-15),(124+e+L*.8,15),(118+e+L*.8,15)]),(236,242,246))
    for i in range(1,9):poly(im,T_([(104+i*11,-17),(105+i*11,-17),(105+i*11,-9),(104+i*11,-9)]),INK,None)
def _strip():
    o=np.zeros((130,190,4),np.uint8);q=np.zeros((130,190,3),np.uint8);m=np.zeros((130,190),np.uint8);cv2.rectangle(m,(8,8),(181,121),255,-1);yy,xx=np.mgrid[0:130,0:190];v=.62+.10*np.sin(xx*.7+yy*.7)*np.sin(xx*.7-yy*.7)-.0012*(xx+yy)+.06*noise(130,190,6,4);p=hx('5a6a80 8698ac b2c0cc d8e2e8 f6fbfd');q[:]=ramp(np.clip(v,0,.99),p,.8);cv2.rectangle(q,(8,8),(181,121),INK,2)
    for r in range(3):
        for c in range(7):
            x,y=24+c*23,28+r*32;cv2.circle(q,(x+1,y+2),10,(96,110,134),-1);cv2.circle(q,(x,y),9,(250,120,150) if r<3 else (255,255,255),-1);cv2.circle(q,(x+1,y+2),7,(224,78,120),-1);cv2.circle(q,(x,y),7,(246,130,160),-1);cv2.circle(q,(x-3,y-3),2,(255,240,246),-1)
    for c in range(7):txt(q,(24+c*23,115),'MTWTFSS'[c],SK,(60,70,96),'mm')
    o[...,:3]=q;o[...,3]=m;return o
STRIP=_strip()
def spr(im,s,x,y,sc=1.,rot=0.):return put(im,s[...,:3],s[...,3]>0,x,y,sc,rot)
# ------------------------------------------------------------ three doors
PW=760
DX=(130,380,630);DCOL=('0a3a2a 14583e 248058 46a878 80d0a0 c8f2d4','5a2a04 8c4a0a c4761a ecA432 fccc68 fff0b8'.lower(),'4a0818 7a1226 b02438 de4a50 f8867c ffc8b8')
def mini(im,x,y,R,kind):
    """porthole: the scan each door is for"""
    cv2.circle(im,(x,y),39,INK,-1);cv2.circle(im,(x,y),36,(214,224,222),-1);cv2.circle(im,(x,y),32,INK,-1);yy,xx=np.mgrid[y-31:y+32,x-31:x+32];d=np.hypot(xx-x,yy-y);m=d<30;v=.36+.16*n1[yy%H,xx%W]+.06*n3[yy%H,xx%W];q=MS.pal[np.clip(np.floor(np.clip(v,0,.99)*11),0,10).astype(int)];b=np.hypot(xx-x,yy-y);q[b<R]=(4,6,10);q[np.abs(b-R)<1.3]=(236,242,240)
    if kind==2:
        for a,c,r in((-9,8,8),(3,12,9),(12,5,6)):k=(np.hypot(xx-x-a,yy-y-c)<r)&(b<R);q[k]=MS.pal[np.clip(6+(n1[yy%H,xx%W]*1.2),4,9).astype(int)][k]
    im[y-31:y+32,x-31:x+32][m]=q[m]
def _corr():
    im=np.zeros((H,PW,3),np.uint8);yy,xx=np.mgrid[0:H,0:PW];nn=np.tile(n24,(1,3))[:,:PW];nf=np.tile(n3,(1,3))[:,:PW]
    im[:]=hx('6a5a86 8a7aa6 aa9cc4 ccc0de e6def0 f8f4fc')[np.clip(np.floor((.62+.05*nn+.03*nf-.0005*yy)*6+np.tile(BB,(1,3))[:,:PW]*.8),0,5).astype(int)]
    cv2.rectangle(im,(0,300),(PW,432),(120,104,160),-1);k=(xx%22<2)&(yy>304)&(yy<430);im[k]=(92,78,130);k=(xx%22==2)&(yy>304)&(yy<430);im[k]=(160,146,196);cv2.rectangle(im,(0,296),(PW,303),(236,228,246),-1);cv2.line(im,(0,304),(PW,304),INK,1);cv2.rectangle(im,(0,424),(PW,434),(64,52,92),-1)
    fl=((xx+(yy-434)*0)//38+(np.log(np.maximum(yy-425,1))*3.2).astype(int))%2;k=yy>=434;c=np.where(fl[...,None]>0,np.array([222,212,234]),np.array([112,92,150]));im[k]=c[k];cv2.line(im,(0,434),(PW,434),INK,2)
    for x in(5,255,505,755):
        for a,b,c in((40,70,(255,244,196)),):cv2.ellipse(im,(x,8),(46,14),0,0,360,INK,-1);cv2.ellipse(im,(x,6),(42,11),0,0,360,c,-1)
    return im
CORR=_corr()
SG=(('5 CM','OR LESS'),('OVER 5','UP TO 10'),('SOLID PARTS','OR BIGGER'))
def inside(i,t,q):
    """what waits behind each door, 124 x 236"""
    h,w=236,124;o=np.zeros((h,w,3),np.uint8);yy,xx=np.mgrid[0:h,0:w]
    P=lambda v,p:(lambda z:z[np.clip(np.floor(np.clip(v,0,.99)*len(z)+B8[yy%8,xx%8]*.8),0,len(z)-1).astype(int)])(hx(p))
    if i==0:                                                      # open air: nothing to do
        o[:]=P(.35+.6*yy/170+.03*n3[:h,:w],'2a7ab8 4aa4d4 84cce8 c0ecf2 f4fcee');cv2.circle(o,(92,40),17,(255,236,150),-1);cv2.circle(o,(90,38),12,(255,252,214),-1)
        for cx,cy,r in((26,54,13),(40,50,16),(56,56,11)):cv2.circle(o,(int(cx+4*math.sin(t*.7)),cy),r,(250,254,255),-1)
        k=yy>150+7*np.sin(xx*.05+1);o[k]=P(.75-.004*(yy-150)+.08*n1[:h,:w],'1a5a34 2c8046 4eaa58 8ad070 ccee98')[k]
        for z in range(3):x=20+z*42;cv2.line(o,(x,170),(x,150),(90,56,40),4);cv2.circle(o,(x,140),15,(24,96,58),-1);cv2.circle(o,(x-3,136),11,(58,152,82),-1)
        cv2.rectangle(o,(34,190),(92,196),(120,70,50),-1);cv2.rectangle(o,(34,178),(92,183),(150,92,64),-1);[cv2.line(o,(x,178),(x,212),(70,40,36),3) for x in(39,87)]
    elif i==1:                                                    # scan again, with the calendar on the wall
        o[:]=P(.60-.0014*yy+.04*n24[:h,:w],'5a3408 8c5818 c88c38 f0c070 fce6b0 fffae0');cv2.rectangle(o,(0,196),(w,h),(130,84,60),-1);cv2.line(o,(0,196),(w,196),INK,2)
        cv2.rectangle(o,(20,98),(104,170),INK,-1);cv2.rectangle(o,(23,101),(101,167),(214,226,226),-1);z=MS.img(t,22*.9,True);z=cv2.resize(z,(70,58),interpolation=0);o[104:162,27:97]=z;cv2.rectangle(o,(52,170),(72,200),INK,-1);cv2.rectangle(o,(55,170),(69,200),(180,196,198),-1);cv2.rectangle(o,(28,186),(96,204),INK,-1);cv2.rectangle(o,(30,188),(94,202),(236,242,240),-1);[cv2.circle(o,(38+j*12,195),3,[(230,80,100),(80,190,170),(90,120,210)][j%3],-1) for j in range(5)]
        cv2.rectangle(o,(12,14),(112,84),INK,-1);cv2.rectangle(o,(14,16),(110,82),(252,248,236),-1);cv2.rectangle(o,(14,16),(110,30),(206,52,112),-1);txt(o,(62,46),'8-12',VT(48),(40,24,60),'mm');txt(o,(62,70),'WEEKS',VT(32),(206,52,112),'mm')
    else:                                                         # the specialist's desk
        o[:]=P(.42-.001*yy+.05*n24[:h,:w],'1a1030 2e1c50 4a3078 7050a0 a482c8 dcc4ee');cv2.rectangle(o,(18,20),(60,82),INK,-1);cv2.rectangle(o,(20,22),(58,80),(120,190,220),-1);cv2.line(o,(39,22),(39,80),(240,246,250),2);cv2.line(o,(20,50),(58,50),(240,246,250),2)
        [cv2.rectangle(o,(74+j*8,40+(j%3)*3),(80+j*8,80),[(210,60,90),(60,160,150),(236,178,70),(100,110,210)][j%4],-1) for j in range(5)];cv2.rectangle(o,(70,80),(118,84),(110,70,60),-1);gl_=np.hypot(xx-92,yy-120);k=(gl_<44)&(dith(h,w)<.55*(1-gl_/44));o[k]=(255,220,140)
        cv2.rectangle(o,(0,168),(w,h),INK,-1);cv2.rectangle(o,(0,170),(w,h),(140,78,66),-1);cv2.rectangle(o,(0,170),(w,177),(206,130,96),-1);cv2.line(o,(92,168),(92,134),(230,190,90),3);poly(o,[(74,134),(110,134),(102,114),(82,114)],(255,206,96));cv2.rectangle(o,(6,184),(118,212),INK,-1);cv2.rectangle(o,(8,186),(116,210),(240,214,140),-1);txt(o,(62,198),'SPECIALIST',VT(32),(40,20,50),'mm') if 0 else txt(o,(62,198),'REFER',VT(32),(40,20,50),'mm')
        cv2.rectangle(o,(16,154),(58,168),(250,246,236),-1);cv2.rectangle(o,(16,154),(58,168),INK,1);cv2.line(o,(22,160),(50,160),(120,120,150),1)
    return o
def doors(t,cx,op):
    """300 wide window of the corridor centred on cx; op = how far each door stands open"""
    x0=int(np.clip(cx-150,0,PW-W));im=CORR[:,x0:x0+W].copy()
    for i,dx in enumerate(DX):
        x=dx-x0
        if x<-140 or x>440:continue
        c=np.zeros((H,W+400,3),np.uint8);c[:,200:200+W]=im;X0,X1,Y0,Y1=x+200-64,x+200+64,196,436;pal=hx(DCOL[i])
        cv2.rectangle(c,(X0-10,Y0-10),(X1+10,Y1+2),INK,-1);fillr(c,X0-8,Y0-8,X1+8,Y1,DCOL[i],.95,.70,.02,None);cv2.rectangle(c,(X0-2,Y0-2),(X1+2,Y1),INK,-1)
        o=op[i]
        if o>.02:
            z=inside(i,t,o);c[Y0+2:Y0+238,X0+2:X0+126]=z;fl=np.zeros((H,W+400),bool);yy,xx=np.mgrid[Y1:H,0:W+400];k=(np.abs(xx-(X0+X1)/2)<62*o+(yy-Y1)*.5)&(np.tile(RIM[Y1:H],(1,3))[:,:W+400]<.5*o);c[Y1:H][k]=np.clip(c[Y1:H][k].astype(int)+np.array([70,60,24]),0,255)
        lf=np.zeros((240,128,3),np.uint8);fillr(lf,0,0,128,240,DCOL[i],.72,.40,.03);[(cv2.rectangle(lf,(a,b),(d,e),tuple(int(q) for q in pal[1]),2),cv2.line(lf,(a,b),(d,b),tuple(int(q) for q in pal[4]),1)) for a,b,d,e in((14,112,114,168),(14,180,114,228))];mini(lf,64,58,(11,20,24)[i],i);cv2.circle(lf,(114,126),6,INK,-1);cv2.circle(lf,(113,125),4,(255,226,130),-1)
        wd=int(round(128*math.cos(o*1.40)));
        if wd>3:
            sh=int(20*math.sin(o*1.40));A=cv2.getPerspectiveTransform(np.float32([[0,0],[128,0],[128,240],[0,240]]),np.float32([[X0,Y0],[X0+wd,Y0-sh],[X0+wd,Y1+sh],[X0,Y1]]));lz=(lf*(1-.35*o)).astype(np.uint8);w_=cv2.warpPerspective(lz,A,(W+400,H),flags=0);m=cv2.warpPerspective(np.ones((240,128),np.uint8),A,(W+400,H),flags=0)>0;c[m]=w_[m];cv2.line(c,(X0+wd,Y0-sh),(X0+wd,Y1+sh),INK,2)
        # sign over the door
        cv2.rectangle(c,(X0-24,100),(X1+24,178),INK,-1);fillr(c,X0-22,102,X1+22,176,CRM,.95,.75,.02,None);cv2.rectangle(c,(X0-22,102),(X1+22,108),tuple(int(q) for q in pal[3]),-1);txt(c,((X0+X1)//2,126),SG[i][0],VT(32),(30,18,44),'mm');txt(c,((X0+X1)//2,155),SG[i][1],VT(32),(30,18,44),'mm')
        im=c[:,200:200+W].copy()
    return im
# ------------------------------------------------------------ home, and the way back in
def _home():
    im=R_(.44+.05*n24+.03*n3+.30*np.exp(-(((X-250)/90)**2+((Y-170)/120)**2)),'1c1436 32205a 523480 7c50a0 b080b8 e8b8b8');k=((X+Y*0).astype(int)%34<2);im[k]=(im[k]*.90).astype(np.uint8)
    cv2.line(im,(258,520),(258,150),INK,7);cv2.line(im,(258,520),(258,150),(196,150,80),3);poly(im,[(222,160),(294,160),(278,104),(238,104)],(255,214,130));poly(im,[(226,158),(244,158),(250,106),(240,106)],(255,244,196),None);gl(im,258,170,110,(255,200,130),.45)
    fillr(im,-10,330,210,520,'0c3844 14565e 247c80 46a4a0 86ccc0',.75,.3,.05);fillr(im,-10,310,210,346,'0c3844 14565e 247c80 46a4a0 86ccc0',.92,.6,.04);fillr(im,14,60,92,132,'1a3a6a 2c5c94 5a8cc0 a4c8e4',.8,.4);cv2.circle(im,(70,82),9,(250,244,210),-1);cv2.rectangle(im,(12,58),(94,134),(230,196,120),3);return im
HOME=_home()
def _er(k):
    """seen from inside: glass doors slide apart on the night outside. k = open"""
    im=np.zeros((H,W,3),np.uint8);im[:]=R_(.72+.03*n3+.04*n24-.0004*Y,'5a7c8a 86a8b2 b4cfd4 dcebea f8fffc');fl=Y>440;im[fl]=R_(.62-.002*(Y-440)+.05*np.sin(X*.2+n8)+.03*n1,'3a5a6a 5c8290 8cb0b8 c0d8da ecf6f4')[fl]
    cv2.rectangle(im,(26,136),(274,446),INK,-1);y,x=np.mgrid[140:444,30:270];o=im[140:444,30:270];o[:]=ramp(np.clip(.30+.4*(y-140)/304+.04*n24[140:444,30:270],0,.99),hx('0a1030 141c4c 24306c 3c4a90 6c74b4'),.8)
    for i in range(26):p,q,e,f=RN[i+50];o[int(q*120),int(p*238)]=(236,240,255)
    for i,(a,b,c) in enumerate(((0,34,110),(34,30,150),(66,40,96),(150,34,130),(186,54,100))):
        cv2.rectangle(o,(a,304-c),(a+b,304),(18,20,50),-1)
        for yy in range(304-c+8,290,14):
            for xx in range(a+5,a+b-6,10):
                if RN[(yy*3+xx)%120][0]>.45:cv2.rectangle(o,(xx,yy),(xx+4,yy+6),(255,210,110),-1)
    for s in(-1,1):
        w=118;xa=int(150+s*(w*k*.86)+(0 if s>0 else -w));p=im[140:444,max(30,xa):min(270,xa+w)]
        p[:]=(p*.62+np.array([150,200,210])*.38).astype(np.uint8);cv2.rectangle(im,(max(30,xa),140),(min(270,xa+w),444),(236,244,246),4);cv2.rectangle(im,(max(30,xa),286),(min(270,xa+w),296),(210,44,60),-1)
    fillr(im,24,66,276,126,'7a0a1a b01c2c de3a44 fa7468',.8,.4,.02);txt(im,(150,96),'EMERGENCY',VT(48),(255,250,240),'mm',(90,6,20));cv2.line(im,(30,72),(270,72),(255,170,160),2);return im
ER=[_er(i/8) for i in range(9)]
# ------------------------------------------------------------ calendar
def _page(m,seed):
    h,w=150,210;o=np.zeros((h,w,3),np.uint8);o[:]=ramp(np.clip(.86+.02*noise(h,w,3,seed),0,.99),hx(CRM),.8);o[:38]=ramp(np.clip(.7-.006*np.mgrid[0:38,0:w][0],0,.99),hx('3a0e38 6a1c54 a2346e d05a88 f090a8'),.8);txt(o,(w//2,20),m,VT(48),(255,246,234),'mm',(60,14,50))
    for r in range(5):
        for c in range(7):
            x,y=9+c*28,46+r*20;cv2.rectangle(o,(x,y),(x+24,y+16),(214,204,196),1);n=r*7+c-seed%5+1
            if 1<=n<=30:txt(o,(x+13,y+9),str(n),SK,(70,54,90),'mm')
    cv2.rectangle(o,(0,0),(w-1,h-1),INK,2);return o
PG=[_page(m,i+3) for i,m in enumerate(('APR','MAY','JUN','JUL','AUG'))]
def calendar(v,t,a,b,x=30,y=26):
    """pages flip up and away between a and b. drawn on the 270x480 frame"""
    n=len(PG)-1;u=cl((t-a)/(b-a))*n;i=min(n-1,int(u));f=u-i;h,w=150,210;v[y+5:y+h+5,x+5:x+w+5]=(v[y+5:y+h+5,x+5:x+w+5]*.4).astype(np.uint8);v[y:y+h,x:x+w]=PG[i+1] if u<n else PG[n]
    if u<n:
        k=ss(f,.15,.95);hh=int(h*math.cos(k*math.pi/2*1.0))
        if hh>2:pg=cv2.resize(PG[i],(w,hh),interpolation=0);v[y:y+hh,x:x+w]=(pg*(1-.35*k)).astype(np.uint8);cv2.line(v,(x,y+hh),(x+w,y+hh),INK,2)
    for j in range(8):xx=x+16+j*25;cv2.rectangle(v,(xx,y-9),(xx+5,y+8),INK,-1);cv2.rectangle(v,(xx+1,y-8),(xx+3,y+7),(206,216,222),-1)
if __name__=='__main__':
    import time
    def T(n,f):
        t=time.time();r=f();print(n,round((time.time()-t)*1000));return r
    a=CLN.copy();s=MS.img(1.,42);caliper(s,130,112,42,1);monitor(a,s,1.);her(a,'wide',118,506,1.,0)
    b=OVB.copy();T('fol',lambda:fol(b,150,214,34,1.,1));c=BGG.copy();T('folbig',lambda:fol(c,150,250,112,1.,0,1.));d=DUSK.copy();T('soap',lambda:soap(d,150,230,96,1.));soap(d,60,90,20,1,2)
    e=T('board',lambda:board(1.,1.,.7));f=pad(1,1,.5);g=pad(1,.44,.5)
    L=[a,b,c,d,e,f];M2=[doors(1.,130,(1,0,0)),doors(1.,380,(0,.5,0)),T('door',lambda:doors(1.,630,(0,1,1))),HOME.copy(),ER[8],g]
    put(M2[3],BO[6][0],BO[6][1],150,300,.95);put(M2[4],BO[4][0],BO[4][1],150,330,.8);scalpel(L[2],150,150,-30);needle(L[3],150,300,-40,.6);spr(M2[4],STRIP,150,400)
    cv2.imwrite('/home/claude/px/vid/latebubble/w/sc.png',np.concatenate([np.concatenate(L,1),np.concatenate(M2,1)],0)[...,::-1]);T('scan',lambda:MS.img(1.,42))
