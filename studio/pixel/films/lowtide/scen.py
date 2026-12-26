"""places and things of the film: the bay with its tide, the tide-glass score, dial, clock, nerves, vessel, pool"""
import sys;sys.path[:0]=['/home/claude/px/vid/lowtide','/home/claude/px']
from kit import *
import kit;_b=kit._b
from common import arr,tick,ring,rope,spline
from scipy.ndimage import gaussian_filter
A_='/home/claude/px/vid/lowtide/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
SIDE,TOP,FACE,MAP,ORG,SPI=ld('side'),ld('top'),ld('face'),ld('map'),ld('org'),ld('spine')
X,Y=X_,Y_;BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
INK=(18,14,34);MINT=(70,220,190);GO=(255,190,70);HOT=(255,92,84);AQ=(96,210,230)
def spr(im,q,x,y,al=1.,mul=None):
    a,m=q[:2];h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));ya,yb,xa,xb=max(0,y0),min(im.shape[0],y0+h),max(0,x0),min(im.shape[1],x0+w)
    if ya>=yb or xa>=xb or al<=0:return
    s=(slice(ya-y0,yb-y0),slice(xa-x0,xb-x0));D=(slice(ya,yb),slice(xa,xb));k=m[s]>0
    if al<1:k=k&(BB[ya%8:ya%8+yb-ya,xa%8:xa%8+xb-xa]<al)
    p=a[s][k];im[D][k]=p if mul is None else u8(p*np.array(mul))
def ball(im,x,y,r,p,l=INK):
    if r+1<x<W-r-1 and r+1<y<H-r-1:_b(im,int(round(x)),int(round(y)),r,p,l)
def along(P,u):i=cl(u)*(len(P)-1.001);j=int(i);return P[j]+(P[j+1]-P[j])*(i-j)
F64=VT(64)
# ------------------------------------------------ the bay
HZ=150
_n1,_n2,_n3,_n4=nz(22,3,3.6),nz(7,8,3.2),nz(3,31,3.5),nz(1.2,41)
def _sky():
    v=.10+.78*(Y/HZ)**1.2+.05*_n1+.10*np.clip(_n1-.4,0,1)*(Y<HZ);im=ramp(np.clip(v,0,.99),hx('2e7fae 4c9cc0 78bccc a6d6d2 d2e8d0 f6ecc4 ffdcA0 ffc488'.lower()),.9).astype(np.uint8);k=(_n1>.75)&(Y<120)&(BB<.75);im[k]=(255,248,232)
    h=HZ-(16+10*np.sin(X/37.+1)+7*np.sin(X/14.))*np.clip((X-150)/90,0,1)-9*np.clip((70-X)/70,0,1);k=(Y>h)&(Y<=HZ);im[k]=ramp(np.clip(.5+.2*_n2-.01*(Y-h),0,.99),hx('2c5a72 3f7486 588e96 78a8a6'),.9)[k];return im
def _sand():
    p=np.clip((Y-HZ)/(H-HZ),0,1);w=np.sin(np.maximum(Y-HZ,0)**.72*3.1+2.2*_n1+X/40.+1.3*np.sin(X/23.));v=.60+.13*w*(.4+p)+.06*_n2+.05*_n4*.4-.10*(1-p);im=ramp(np.clip(v,0,.99),hx('6a4630 8c6444 b08860 ccaa7c e2c89a f2e0b8 fdf2d6'),.85).astype(np.uint8)
    pool=(_n1+.5*np.sin(X/31.+Y/19.)>1.05)&(Y>210);im[pool]=ramp(np.clip(.5+.3*_n2,0,.99),hx('3a8ca4 66b4c0 a0d8d4 d8f2e6'),.9)[pool];im[pool&~np.roll(pool,2,0)]=(120,86,58)
    r=np.random.default_rng(4)
    for i in range(34):
        x,y=r.uniform(6,294),r.uniform(230,500);s=1+2.4*(y-HZ)/350;c=[(240,120,104),(250,236,214),(120,150,150),(196,120,150)][i%4];cv2.ellipse(im,(int(x),int(y)),(int(2*s),int(1.3*s)),0,0,360,(80,54,44),-1);cv2.ellipse(im,(int(x),int(y)-1),(int(1.7*s),int(1.1*s)),0,0,360,c,-1)
    return im
SKY,SAND=_sky(),_sand()
def _boat():
    h,w=84,132;y,x=np.mgrid[0:h,0:w].astype(float);u=(x-66)/62;top=26+9*(1-np.abs(u)**2.2)*-1+8*(1-u*u);bot=top+34*np.clip(1-np.abs(u)**3.0,0,1)**.55;m=(np.abs(u)<1)&(y>top)&(y<bot);f=(y-top)/np.maximum(bot-top,1);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=lambda v,p:hx(p).astype(float)[np.clip((np.clip(v,0,.99)*len(hx(p))+b*.7).astype(int),0,len(hx(p))-1)]
    a=q(.72-.35*f-.18*u+.08*np.sin(x/3.),'5a1220 8c2430 bc3c40 e06450 f89878 ffd0ac');k=m&(f<.22);a[k]=q(.8-.2*u,'8a94a8 c4ccd8 eef2f4 ffffff')[k];k=m&(np.abs(f-.62)<.05);a[k]=(90,18,34)
    i=(np.abs(u)<.93)&(y>top-6*(1-u*u)-1)&(y<=top);a[i]=q(.35+.2*np.sin(x/5.),'2c1a1c 503028 7c4c38 a87450')[i];m=m|i;k=(np.abs(x-66)<2.4)&(y<34)&(y>1);a[k]=(196,140,88);m|=k;k=(x>69)&(x<69+30*(y-3)/22)&(y>3)&(y<24);a[k]=q(.75-.01*(x-69),'c88a30 ecb850 fcdc84 fff2c0')[k];m|=k
    o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;a[o&~m]=(28,14,30);return u8(a),o
BOAT=_boat()
def bay(t,tide,boat=True,post=True):
    """tide 1 high .. 0 out"""
    im=SKY.copy();k=Y>HZ;im[k]=SAND[k];wl=lp(222,420,tide)+5*np.sin(X/29.+t*1.3)+2.5*np.sin(X/11.-t*2.1);d=wl-Y;sea=k&(d>0);p=np.clip((Y-HZ)/270,0,1)
    w=np.sin(np.maximum(Y-HZ,0)**.62*4.4-t*2.4+1.6*_n1+X/60.)+.5*np.sin(X/(5+16*p)+Y/3.+t*2.);v=.40+.10*w+.05*_n2+.18*(1-p)+.16*np.exp(-d/26.);a=ramp(np.clip(v,0,.99),hx('0c5a78 147a94 2698a8 48b8ba 82d6ca c0eede f2fff4'),.9);im[sea]=a[sea]
    wet=k&(d<=0)&(d>-26);im[wet&(BB<.7)]=u8(im[wet&(BB<.7)]*np.array([.70,.74,.80]))
    f=k&(np.abs(d-2.5-2*np.sin(X/7.+t*3))<2.6);im[f]=(255,255,246);f=sea&(np.abs(d-13-3*np.sin(X/13.-t*2))<1.1)&(BB<.7);im[f]=(226,250,240)
    gl=sea&(np.abs(X-86-8*np.sin(Y/9.+t*2))<(10+22*p))&(_n3+.4*np.sin(t*3+Y)>.7);im[gl]=(255,244,206)
    if post:
        x0=240;im[196:404,x0-9:x0+10]=(26,20,38);im[198:402,x0-7:x0+8]=(236,238,236);im[198:402,x0+3:x0+8]=(186,192,206)
        for i,y in enumerate(range(206,400,16)):im[y:y+(4 if i%2 else 3),x0-7:x0+(8 if i%2==0 else 2)]=(206,60,66) if i%2==0 else (40,60,96)
        for x in range(x0-14,x0+15):
            y0=float(wl[0,min(W-1,x)]);
            if y0<404:
                a_=int(max(200,y0));
                if a_>y0-1 or True:im[int(min(402,max(y0,200)))-2:int(min(402,max(y0,200)))+1,x]=(255,255,246) if y0>205 else im[200,x]
        yy=slice(198,404);z=(np.abs(X-x0)<10)&(Y<404)&(Y>198)&(Y<wl-2)&(BB<.55)&(Y>wl-60);im[z]=u8(im[z]*.45+np.array([38,152,168])*.55)
    if boat:
        bx,by=126,338;fl=ss((float(wl[0,bx])-352)/40,0,1);y=by+lp(6,float(wl[0,bx])*0+(-6),fl)+fl*3*math.sin(t*2.2);an=lp(-15,2.5*math.sin(t*1.7),fl);e=(((X-bx-4)/62)**2+((Y-y-24)/8)**2<1)&(BB<.7);im[e]=u8(im[e]*.6);put(im,BOAT[0],BOAT[1],bx,y,1.12,an)
        if fl>.02:z=(Y>y+20)&(Y<y+44)&(np.abs(X-bx)<74)&(BB<.9*fl);im[z]=np.where(np.arange(3)<9,a[z],im[z]).astype(np.uint8);z=(np.abs(Y-y-20-2*np.sin(X/6.+t*4))<1.3)&(np.abs(X-bx)<70)&(fl>.4);im[z]=(255,255,246)
    return im
def winbay(t,tide):
    b=bay(t,tide,True,False);b=cv2.resize(b[70:440],(int(300*.74),int(370*.60)),interpolation=0);o=np.zeros((H,W,3),np.uint8);o[:,:]=b[0,0];h=b.shape[0];ww=b.shape[1];o[14:14+h,:ww]=b;o[14:14+h,ww:]=b[:,ww-1-np.arange(W-ww)%ww];o[:14]=o[14];o[14+h:]=o[13+h];return o
# ------------------------------------------------ her room
for q in SIDE+TOP:
    q['c']=u8(q['f'].astype(float)+q['s']*.95);z=q['skin'];q['c'][z]=u8(q['c'][z]*np.array([1.20,1.10,1.02])+[10,6,2])
def screen(im,q,t,f):
    s=np.array(q['scr'],np.float32)
    if s[:,0].min()>W:return
    w,h=120,80;a=np.zeros((h,w,3),np.uint8);a[:]=(8,26,34);a[::16]=(16,52,60);a[:,::16]=(16,52,60);P=np.array([(x,h*.78-h*.52*f(t-(w-x)/w*5)) for x in range(w)],np.int32);cv2.polylines(a,[P],False,(255,110,100) if f(t)<.55 else (90,240,190),4);A=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),s);z=cv2.warpPerspective(a,A,(W,H),flags=0);k=q['lcd'];im[k]=z[k]
def roomside(t,i,tide,f,dim=0.,pale=0.):
    q=SIDE[i];im=q['c'].copy();k=q['sky'];im[k]=winbay(t,tide)[k]
    if pale>0:z=q['skin'];g=im[z]@np.array([.3,.59,.11]);im[z]=u8(im[z]*(1-.5*pale)+g[:,None]*np.array([.98,1.0,1.02])*.5*pale+6)
    if dim>0:im=u8(im*np.array([1-.42*dim,1-.36*dim,1-.20*dim]))
    screen(im,q,t,f);return im
_bk=cv2.resize(cv2.resize(SIDE[0]['c'][120:300,150:290],(17,22),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR)
_v=.52+.10*nz(30,5)+.28*np.exp(-(((X-70)/130)**2+((Y-110)/170)**2));WALLB=ramp(np.clip(_v,0,.99),hx('8a6c50 b0906a d2b286 ead0a0 f8e6bc fff6dc'),.95).astype(np.uint8);WALLB[430:]=ramp(np.clip(_v-.1,0,.99),hx('0e4c5c 166474 227e8c 369aa2 54b4b4'),.95)[430:]
_x=(np.abs(X-232)<54)&(Y>26)&(Y<260);WALLB[_x]=np.roll(SKY,40,0)[_x];_e=((np.abs(np.abs(X-232)-54)<5)&(Y>21)&(Y<265))|((np.abs(X-232)<58)&((np.abs(Y-23)<5)|(np.abs(Y-262)<6)));WALLB[_e]=(238,240,242);WALLB[(np.abs(np.abs(X-232)-60)<1.2)&(Y>20)&(Y<268)]=(90,70,70)
WALLB=cv2.resize(cv2.resize(WALLB,(75,130),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)
# ------------------------------------------------ inside backdrop: under water light
_ry=.5+.5*np.sin((X*.9+Y*.55)/33.+1.2*nz(50,6))
DEEP=ramp(np.clip(.20+.10*nz(30,3)+.20*_ry*np.exp(-Y/330.)+.22*np.exp(-(((X-80)/150)**2+((Y-60)/200)**2)),0,.99),hx('061a2c 0a2a42 103e58 18566e 267486 3e949c'),.95).astype(np.uint8)
def motes(im,t,n=26,c=(150,220,220)):
    r=np.random.default_rng(5)
    for i in range(n):x=(r.uniform(0,W)+7*math.sin(t*.7+i))%W;y=(r.uniform(0,H)-t*r.uniform(5,14))%H;s=1+(i%3==0);im[int(y):int(y)+s,int(x):int(x)+s]=c
# ------------------------------------------------ red cells
def _rbc():
    o=[]
    for k in range(10):
        a=k/10*math.pi;h=w=25;y,x=np.mgrid[0:h,0:w].astype(float);x-=12;y-=12;sq=.45+.55*abs(math.cos(a));c,s=math.cos(a*2+.4),math.sin(a*2+.4);u,v=x*c+y*s,(-x*s+y*c)/sq;r=np.hypot(u,v)/9.6;m=r<1;vv=.66-.30*np.exp(-(r/.42)**2)*(sq>.6)-.022*(x+y)-.25*np.clip(r-.75,0,1);p=hx('4a0814 86141e bc2a2c e44e42 fa8a70 ffd0b8');b=np.tile(B8,(4,4))[:h,:w];im=p[np.clip((np.clip(vv,0,.99)*len(p)+b*.7).astype(int),0,len(p)-1)].astype(np.uint8);e=(r>=1)&(r<1.16);im[e]=(34,4,14);o.append((im,m|e))
    return o
RBCS=_rbc();RBS=[(cv2.resize(a,(15,15),interpolation=0),cv2.resize(m.astype(np.uint8),(15,15),interpolation=0)>0) for a,m in RBCS]
# ------------------------------------------------ the score: a tide glass for her pressure, a line for his heart, always linked
def hud(v,t,P,F,al=1.):
    """P,F functions of time 0..1"""
    if al<=0:return
    dy=int(-90*(1-al));x0,y0,w,h=9,24+dy,252,62
    if y0+h<4:return
    def R(x,y,ww,hh,c):
        a,b=max(0,y),max(0,y+hh)
        if b>a:v[a:b,x:x+ww]=c
    R(x0+3,y0+3,w,h,(8,10,20));R(x0-2,y0-2,w+4,h+4,(196,214,222));R(x0,y0,w,h,(12,26,44))
    if al<.99:return
    p=cl(P(t));f=cl(F(t));txt(v,(x0+7,y0+14),'PRESSURE',VT(32),(226,240,244),'lm');bx,bw=x0+116,130;v[y0+5:y0+25,bx-2:bx+bw+2]=(4,10,20);v[y0+6:y0+24,bx:bx+bw]=(24,48,70);n=int(bw*p);c=((44,176,190),(92,220,216)) if p>.6 else ((214,140,40),(255,200,90)) if p>.34 else ((196,44,56),(255,104,96))
    yy,xx=np.mgrid[0:18,0:bw];wv=n+3*np.sin(yy/2.8+t*6)*(1 if 0<p<.99 else 0);m=xx<wv;z=v[y0+6:y0+24,bx:bx+bw];z[m]=c[0];z[m&(yy<5)]=c[1];z[m&(np.abs(xx-wv+1)<1.6)]=(240,255,252)
    for x in range(bx,bx+bw,13):v[y0+20:y0+24,x]=(160,190,200)
    # his heart: icon beats, the line is the rate
    ry=y0+29;v[ry:y0+h-3,x0+92:x0+w-4]=(6,16,30);v[ry+8:y0+h-3:10,x0+92:x0+w-4]=(18,42,60);c=(255,104,96) if f<.5 else (255,196,90) if f<.72 else (96,240,196)
    b=max(0,1-((PHB(t)%1)*3.2));s=8+2.2*b;yy,xx=np.mgrid[0:29,0:32].astype(float);u,w_=(xx-16)/s,(12-yy)/s;hh=(u*u+w_*w_-1)**3-u*u*w_**3<0;z=v[ry:ry+29,x0+3:x0+35];z[hh]=c;z[hh&(np.hypot(u+.45,w_-.35)<.25)]=(255,240,232)
    txt(v,(x0+37,ry+15),'BABY',VT(32),(226,240,244),'lm');n=w-98;L=[]
    for i in range(0,n,2):
        tt=t-(n-i)/n*5.;g=F(tt);j=.045*math.sin(tt*17)+.035*math.sin(tt*29+1)+.02*math.sin(tt*47);L.append((x0+93+i,int(ry+26-22*cl(g*.92+j*(.4+.6*g)))))
    L=[np.array(L,np.int32)];cv2.polylines(v,L,False,tuple(int(q*.4) for q in c),4);cv2.polylines(v,L,False,c,2);e=L[0][-1];cv2.circle(v,(int(e[0]),int(e[1])),3,(255,255,250),-1)
PHB=lambda t:t*2.
# ------------------------------------------------ dial and clock
def dial(im,x,y,r,val,t,mark=True):
    """val 0..1; low red part on the left"""
    d=np.hypot(X-x,Y-y);k=d<r+9;im[(np.hypot(X-x-5,Y-y-7)<r+9)&~k]=u8(im[(np.hypot(X-x-5,Y-y-7)<r+9)&~k]*.45);g=np.clip(.55-.35*((X-x)+(Y-y))/r/1.4,0,.99);im[k]=ramp(g,hx('2a3446 5a6880 94a2b6 ccd6e0 f8fcff'),.8)[k];im[np.abs(d-r-9)<1]=INK;k=d<r;im[k]=ramp(np.clip(.86-.12*((X-x)+(Y-y))/r,0,.99),hx('c8b48c e8d8b4 faf2da fffdf2'),.7)[k];im[np.abs(d-r)<1.2]=INK
    an=np.degrees(np.arctan2(X-x,-(Y-y)));k=(np.abs(d-r*.78)<r*.07)&(np.abs(an)<130)
    for a,b,c in((-130,-52,(222,62,62)),(-52,-14,(246,180,60)),(-14,130,(40,180,150))):im[k&(an>=a)&(an<b)]=c
    for i in range(14):
        a=math.radians(-130+20*i);cv2.line(im,(int(x+math.sin(a)*r*.60),int(y-math.cos(a)*r*.60)),(int(x+math.sin(a)*r*.68),int(y-math.cos(a)*r*.68)),(40,30,50),2)
    a=math.radians(-124+248*cl(val)+1.4*math.sin(t*13));e=(int(x+math.sin(a)*r*.80),int(y-math.cos(a)*r*.80));b=(int(x-math.sin(a)*r*.2),int(y+math.cos(a)*r*.2));cv2.line(im,(b[0]+2,b[1]+3),(e[0]+2,e[1]+3),(170,150,120),4);cv2.line(im,b,e,INK,5);cv2.line(im,b,e,(200,40,60),2);cv2.circle(im,(int(x),int(y)),int(r*.10)+2,INK,-1);cv2.circle(im,(int(x),int(y)),int(r*.10),(210,220,230),-1)
def clock(v,x,y,r,k,t):
    """ten minutes run past"""
    k=cl(k);cv2.circle(v,(x+4,y+5),r+4,(30,20,40),-1);cv2.circle(v,(x,y),r+5,INK,-1);cv2.circle(v,(x,y),r+3,(232,108,92),-1);cv2.circle(v,(x,y),r-2,(255,250,236),-1)
    if k>0:cv2.ellipse(v,(x,y),(r-6,r-6),0,-90,-90+60*k,(255,190,70),-1)
    for i in range(12):a=i*math.pi/6;cv2.line(v,(int(x+math.sin(a)*(r-9)),int(y-math.cos(a)*(r-9))),(int(x+math.sin(a)*(r-4)),int(y-math.cos(a)*(r-4))),INK,2)
    for a,l,w in((math.radians(-62+5*k),.48,4),(math.radians(60*k),.76,3)):cv2.line(v,(x,y),(int(x+math.sin(a)*r*l),int(y-math.cos(a)*r*l)),INK,w)
    cv2.circle(v,(x,y),3,(206,50,60),-1)
# ------------------------------------------------ nerves outside the sac
GP=hx('5a3400 966008 d6981c fcc83c ffe88c fffbe0');BP_=hx('0a2c5c 145296 2484d0 4cb4f6 96dcff ecfaff');GY=hx('26242e 3e3c4a 5a5868 7a7888 9c9aa8 c0c0ca')
def _nbg():
    v=.50+.10*nz(18,3);c=__import__('film3').cells(H,W,26,22,hx('8a5a14 b8862a dcae4c f0cc74 fae4a4 fff4cc'),(120,72,24),7)[0];im=u8(c*.80);e=66+9*np.sin(Y/70.)+3*np.sin(Y/23.)
    k=X<e;im[k]=ramp(np.clip(.25+.12*nz(20,5)+.08*np.sin(Y/19.+X/7.),0,.99),hx('0a0a24 141638 20264e 303c6a 465a88'),.9)[k];k=np.abs(X-e)<5;im[k]=ramp(np.clip(.6-.05*(X-e),0,.99),hx('5a4a86 8a78b4 baaadc e8def8'),.8)[k];im[np.abs(np.abs(X-e)-5.6)<.8]=(26,12,40)
    f=262+7*np.sin(Y/40.+1);g=np.minimum(np.abs(Y-272)-34,np.abs(Y-392)-30);k=(X>f)&(g>0);im[k]=ramp(np.clip(.50+.18*nz(5,9)+.12*nz(15,2),0,.99),hx('5c1c20 883430 b05a48 cc8264 e2a986 f2ccac'),.9)[k];b=(X>f-1)&(g>0)&((X<f+7)|(g<6));im[b]=ramp(np.clip(.7-.1*nz(3,3),0,.99),hx('7a6448 ae9870 dcc89c f8eed0'),.8)[b];o=(np.abs(X-f+1)<1)&(g>0);im[o]=(30,14,20);o=(X>f)&(np.abs(g)<1);im[o]=(30,14,20);return im
NBG=_nbg()
def bund(j,o):
    y0=(196,316)[j];return spline([(-10,y0-46+o*.5),(60,y0-14+o*.7),(120,y0+10+o),(190,y0+34+o*1.1),(250,y0+62+o),(320,y0+84+o*.9)],22)
BND=[[bund(j,o) for o in(-15,-7.5,0,7.5,15)] for j in(0,1)]
def nerves(t,numb,wet,ph):
    """numb=(gold,blue) 0..1; wet 0..1 clear medicine spreads; ph pulse phase"""
    im=NBG.copy();tip=np.array([150.,404.])
    C=spline([(212,540),(186,490),(160,446),(150,404)],20)
    for j in(0,1):
        pal=(GP,BP_)[j];n=numb[j]
        for P in BND[j]:q=[np.round(P).astype(np.int32)];cv2.polylines(im,q,False,(30,12,26),11)
        for i,P in enumerate(BND[j]):
            col=[tuple(int(z) for z in (pal[a]*(1-n)+GY[a]*n)) for a in(1,2,3,4)]
            for w,c,dy in((8,col[0],0),(6,col[1],0),(4,col[2],-1),(1,col[3],-2)):cv2.polylines(im,[np.round(P+[0,dy]).astype(np.int32)],False,c,w)
            if n<.95:
                for m in range(4):
                    u=(ph*(1 if j else -1)*.8+m/4+i*.137)%1;x,y=along(P,u)
                    if 4<x<296:
                        rr=int(round((5 if n<.5 else 3)*(1-n*.6)));cv2.circle(im,(int(x),int(y)),rr+2,tuple(int(z) for z in pal[3]),-1);cv2.circle(im,(int(x),int(y)),rr,(255,255,240),-1)
    if wet>0:
        R_=240*wet;d=np.hypot((X-tip[0])*1.05,(Y-tip[1]+20)*.72)+14*_n1;k=(d<R_)&(X>72+9*np.sin(Y/70.))&(X<258);g=k&(BB<.46);im[g]=u8(im[g]*.45+np.array([150,226,240])*.55);e=k&(np.abs(d-R_)<2.2);im[e]=(230,252,255)
    q=[np.round(C).astype(np.int32)];
    for w,c in((17,(20,14,34)),(14,(120,160,190)),(10,(186,216,232)),(4,(240,250,255))):cv2.polylines(im,q,False,c,w)
    for s in range(3):p=along(C,.80+.07*s);cv2.circle(im,(int(p[0])+3,int(p[1])),2,(40,70,100),-1)
    cv2.circle(im,(150,402),6,(20,14,34),-1);cv2.circle(im,(150,402),4,(236,248,255),-1)
    if wet>0:
        for i in range(24):
            u=(t*.75+i*.0417*3)%1;a=-1.57+1.25*math.sin(i*2.4);r=(20+190*u)*min(1,wet*1.3);x,y=tip[0]+math.cos(a)*r*.62,tip[1]-8+math.sin(a)*r*1.05
            if 80<x<252 and y>30:cv2.circle(im,(int(x),int(y)),4,(30,80,120),-1);cv2.circle(im,(int(x),int(y)),3,(170,236,250),-1);im[int(y)-1,int(x)-1]=(255,255,255)
    return im
# ------------------------------------------------ the vessel in the leg
_rr=np.random.default_rng(12);NC=64;CX=_rr.uniform(-1,1,NC);CY=np.sort(_rr.uniform(0,1,NC))
def vessel(t,k,sig,flow,pool):
    """k relax 0..1, sig nerve signal 0..1, flow phase, pool 0..1 how much blood lies here"""
    i=int(round(k*10));im,hw=ORG['ves'][i];im=im.copy();n=int(lp(26,NC,pool))
    for j in range(n):
        q=(j*37)%NC;y0=(CY[q]*560-flow*120*(1+.2*math.sin(q)))%560-20;x0=150+5*math.sin(y0/90.);w=float(hw[int(np.clip(y0,0,H-1))])-10;x=x0+CX[q]*max(0,w)
        if pool>0:ys=505-((q*53)%NC)/NC*lp(200,330,pool)+4*math.sin(t*1.6+q);y=lp(y0,ys,pool*.96);w2=float(hw[int(np.clip(y,0,H-1))])-10;x=150+5*math.sin(y/90.)+CX[q]*max(0,w2)*.98+2*math.sin(t*1.1+q*2)
        else:y=y0
        spr(im,RBCS[int(t*3+q*1.7)%10],x,y)
    T=lp(30,15,k)
    for s in(-1,1):
        off=float(np.interp(k,[0,1],[23,66]))+T+20;P=np.stack([150+5*np.sin(np.arange(-10,540,12)/90.)+s*(off+3*np.sin(np.arange(-10,540,12)/37.+1)),np.arange(-10,540,12)],1);q=[np.round(P).astype(np.int32)];c=BP_*sig+GY*(1-sig)
        cv2.polylines(im,q,False,(14,8,34),9)
        for w,a in((6,2),(3,3),(1,4)):cv2.polylines(im,q,False,tuple(int(z) for z in c[a]),w)
        for m in range(7):
            y=30+m*76;x=150+5*math.sin(y/90.)+s*(off+3*math.sin(y/37.+1));xe=x-s*17;cv2.line(im,(int(x),y),(int(xe),y+9),(14,8,34),7);cv2.line(im,(int(x),y),(int(xe),y+9),tuple(int(z) for z in c[2]),4);cv2.circle(im,(int(xe),y+9),6,(14,8,34),-1);cv2.circle(im,(int(xe),y+9),4,tuple(int(z) for z in c[3]),-1)
            if sig>.5:
                u=(t*2.2+m*.3)%1
                if u<.4:cv2.circle(im,(int(xe),y+9),int(6+10*u),(190,236,255),1)
        if sig>.3:
            for m in range(5):u=(t*.9+m/5)%1;p=along(P,u);cv2.circle(im,(int(p[0]),int(p[1])),4,(230,250,255),-1)
    return im
# ------------------------------------------------ the pool under the placenta
def lagoon(t,p,ph):
    """p her pressure 0..1: jets reach the villi, the pool stands high; low p, jets die and the level sinks"""
    lv=lp(330,122,ss_(p));v=.16+.06*nz(24,3);im=ramp(np.clip(v,0,.99),hx('14081c 240e2c 38183c 502650'),.95).astype(np.uint8);wl=lv+4*np.sin(X/24.+t*2)+2*np.sin(X/9.-t*3);k=Y>wl;a=ramp(np.clip(.50+.13*nz(20,8)+.08*np.sin(Y/13.+X/21.-t*1.6)-.0010*(Y-lv)+.10*(p-.5),0,.99),hx('4a0816 78101f a81e2a cc3a36 e8604c fa947a'),.9);im[k]=a[k]
    b,m=ORG['vil'];dr=m&~k;im[m]=b[m];z=dr&(BB<.55);im[z]=u8(im[z]*np.array([.50,.48,.70]));z=m&k&(BB<.30);im[z]=u8(im[z]*.55+np.array([168,30,42])*.45);im[np.abs(Y-wl)<1.6]=(255,176,150)
    b,m=ORG['roof'];im[m]=b[m]
    for j,x0 in enumerate((48,150,252)):
        L=lp(26,210,p);n=int(lp(7,26,p))
        for i in range(n):
            u=(ph*1.3+i/n+j*.31)%1;y=96+L*u;x=x0+7*math.sin(96/14.+j*2)+(3+26*u*u)*math.sin(i*2.6+j)*lp(.45,1,p);spr(im,RBS[(i+int(t*8))%10],x,y,1. if u<.8 else .6)
    r=np.random.default_rng(3)
    for i in range(int(lp(10,44,p))):
        x=(r.uniform(0,W)+10*math.sin(t*1.2+i))%W;y=lv+18+r.uniform(0,1)*(455-lv)+5*math.sin(t*1.7+i*2);spr(im,RBS[(i+int(t*4))%10],x,y)
    return im
def ss_(x):x=cl(x);return x*x*(3-2*x)
