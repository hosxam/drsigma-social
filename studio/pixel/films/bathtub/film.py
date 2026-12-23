import sys;sys.path[:0]=['/home/claude/px/vid/bathtub','/home/claude/px']
from sim import *
import functools
A='/home/claude/px/vid/bathtub/a/';ld=lambda n:pickle.load(open(A+n+'.pkl','rb'))
PN,PA=ld('pal');PA=PA.astype(np.uint8);PI={n:i for i,n in enumerate(PN)}
BG={S:ld(f'bg{S}') for S in(120,240)};FG={S:ld(f'fg{S}') for S in(120,240)};WHL={S:ld(f'wh{S}') for S in(120,240)};CLN={S:ld(f'cl{S}') for S in(120,240)}
WV=ld('waves').astype(np.float32)*.55;FC=ld('faces')
WAT=hx('02142e 05284c 0a3f6c 105c8e 1a7dac 2ca0c4 50c0d6 82dbe4 b6eff0 e2fbf8 ffffff').astype(np.uint8);NIT=hx('04061c 0a0f30 121a48 1c2860 28387a 384c92 4c64a8 6880bc 90a4d2 c0cee8 eef4fc').astype(np.uint8)
BV=np.tile(B8,(VH//8+1,VW//8+1))[:VH,:VW];SXG,SYG=np.meshgrid(np.arange(VW)+.5,np.arange(VH)+.5)
OLN=(20,6,20)
def rp(v,p,b,d=.8):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*d),0,len(p)-1).astype(int)]
_r=np.random.default_rng(11);_n=gaussian_filter(_r.standard_normal((256,256)),(5,5),mode='wrap');TEX=(_n/_n.std()).astype(np.float32);_n=gaussian_filter(_r.standard_normal((256,256)),(14,1.6),mode='wrap');STK=(_n/_n.std()).astype(np.float32)
tx=lambda T,x,y:T[np.floor(y).astype(int)&255,np.floor(x).astype(int)&255]
def caus(x,y,t):
    a=tx(TEX,x*85+t*9,y*85-t*5);b=tx(TEX,x*85-t*8+90,y*85+t*6+40);return np.clip(1-np.abs(a-b)*.95,0,1)**2
class Cam:
    def __init__(s,cx,cy,k):
        s.cx,s.cy,s.k=cx,cy,k;s.x=lambda x:VW/2+(x-cx)*k;s.y=lambda y,z=0.:VH/2-(y*CP-z*SP-cy)*k;s.X=cx+(SXG-VW/2)/k;s.Y=cy-(SYG-VH/2)/k
        s.S=120 if k<168 else 240
def draw(v,g,ix,iy,ok,q=1.,off=0.):
    j=np.ix_(iy,ix);p=g['pid'][j];m=(p>0)&ok;c=PA[p,np.clip(np.floor((g['v'][j]*q+off)*11+BV*.8),0,10).astype(int)];c[g['e'][j]]=OLN;v[m]=c[m];return m
def sprite_at(v,c,g,win,x,y,clip=None,q=1.):
    """paste a baked g-buffer sprite whose window origin sits at world x, y' """
    S=c.S;h,w=g['v'].shape;ix=np.floor((c.X[0]-x-win[0])*S).astype(int);iy=np.floor((win[3]-(c.Y[:,0]-y))*S).astype(int);ok=((ix>=0)&(ix<w))[None]&((iy>=0)&(iy<h))[:,None]
    if clip is not None:ok=ok&clip
    if ok.any():draw(v,g,np.clip(ix,0,w-1),np.clip(iy,0,h-1),ok,q)
def ball_(v,x,y,r,p,b=.0):
    x0,x1,y0,y1=max(0,int(x-r-2)),min(VW,int(x+r+3)),max(0,int(y-r-2)),min(VH,int(y+r+3))
    if x1<=x0 or y1<=y0:return
    X,Y=SXG[y0:y1,x0:x1],SYG[y0:y1,x0:x1];d=np.hypot(X-x,Y-y);k=d<r;q=v[y0:y1,x0:x1];q[(d<r+1)&~k]=p[0];q[k]=rp(.55-.35*((X-x)+(Y-y))/r+b,p,BV[y0:y1,x0:x1])[k]
def dropl(v,x,y,r):
    """one big drop: dark upper left inside, light gathered lower right, hard highlight"""
    x0,x1,y0,y1=max(0,int(x-r*1.3-2)),min(VW,int(x+r*1.3+3)),max(0,int(y-r*2.2-2)),min(VH,int(y+r*1.2+3))
    if x1<=x0 or y1<=y0:return
    X,Y=(SXG[y0:y1,x0:x1]-x)/r,(SYG[y0:y1,x0:x1]-y)/r;w=np.where(Y>0,np.sqrt(np.clip(1-Y*Y,0,1)),np.clip(1-(-Y/1.95),0,1)**.62*np.clip(1-.10*Y,0,1.2));k=(np.abs(X)<w)&(Y>-1.95);o=(np.abs(X)<w+1.4/r)&(Y>-1.95-1.4/r)&(Y<1+1.4/r);q=v[y0:y1,x0:x1];q[o]=WAT[0]
    d=np.hypot(X,np.where(Y>0,Y,Y*.6));q[k]=rp(.30+.42*np.clip((X*.6+Y*.8),-.6,1)+.22*np.clip((d-.72)/.28,0,1),WAT,BV[y0:y1,x0:x1])[k];h=k&(np.hypot((X+.36)/.20,(Y+.30)/.32)<1);q[h]=(255,255,255);q[k&(np.hypot(X-.45,Y-.45)<.13)]=(240,255,252)
def pop(x):return 1-math.cos(min(1,x)*math.pi*1.35)*math.exp(-3*x) if x<1.2 else 1.
CLP=[(-1.18,-2.6,0),(-.62,-2.9,1),(-.08,-2.75,2)]
def world(t,cx,cy,k,wheel=None,drops=False,clin=0.,line=True,dim=1.,tapk=None,gate=None):
    """the whole place at time t: square, bath, real water, pipes. returns (frame, camera)"""
    c=Cam(cx,cy,k);S=c.S;v=np.zeros((VH,VW,3),np.uint8);G,F=BG[S],FG[S];h,w=G['v'].shape;ix=np.clip(np.floor((c.X[0]-WX0)*S).astype(int),0,w-1);iy=np.clip(np.floor((WY1-c.Y[:,0])*S).astype(int),0,h-1);al=np.ones((VH,VW),bool)
    j=np.ix_(iy,ix);p=G['pid'][j];up=(c.Y>-.95*CP);q=G['v'][j]*np.where(up,.84,1.)-np.where(up&(p!=PI['sky']),.03,0);v[:]=PA[p,np.clip(np.floor(q*11+BV*.8),0,10).astype(int)];v[G['e'][j]]=OLN
    if up.any():                                   # palms sway a little, clouds of dust in the light
        for i in range(16):
            a=(t*.05+i*.137)%1;x=int(c.x(-1.4+2.8*((i*.37+a*.3)%1)));y=int(c.y(.9-1.1*((i*.61+a)%1)))
            if 0<=x<VW and 0<=y<VH:v[y,x]=(255,240,214)
    for i,(x,z,b) in enumerate(CLP):
        u=(clin-i*.30)/.45
        if u>0:
            y=sy(-.95,z);e=pop(u);ok=(c.Y>y-.03);sprite_at(v,c,CLN[S]['F'][b],CLN[S]['win'],x,y-1.05*(1-e),ok)
    L=level(t);n=int(cl(t*30,0,N_-1));H_=WV[n];hx_=lambda x,z:H_[np.clip((-z/DXg).astype(int),0,GZ-1),np.clip(((x+1.12)/DXg).astype(int),0,GX-1)]
    fgm=draw(v,F,ix,iy,al);inn=F['inn'][j];wy=F['wy'][j]
    if line:
        k1=inn&(np.abs(wy-LINE)<.0125);v[k1]=rp(.52+.1*np.sin(c.X*40),PA[PI['red']],BV)[k1]
    # ---- water: a cut face at z=0 and the free surface behind it
    if c.y(L)<VH+60 and c.y(-DP)>-10:
        X,Y=c.X,c.Y;yf=Y/CP;hf=hx_(X,0*X);body=(yf<L+hf*CP)&(yf>yin(X,0*X)+.004)&(np.abs(X)<AX)
        z0=(L*CP-Y)/SP;h1=hx_(X,np.clip(z0,-BZ,0));z=((L+h1)*CP-Y)/SP;top=(z>-BZ)&(z<=.0)&(rr(X,z)<1)&(yin(X,np.clip(z,-BZ,0))<L)&~body;z=np.clip(z,-BZ,0)
        if top.any():
            e=DXg;dx=(hx_(X+e,z)-hx_(X-e,z))/(2*e);dz=(hx_(X,z+e)-hx_(X,z-e))/(2*e);a=.60-1.0*dx+.75*dz+.10*(z/BZ)+.035*tx(TEX,X*120+t*7,z*260+t*3);a+=.32*(np.clip(-dx*.8+dz*.6-.11,0,1)>.05);im=rp(a,WAT,BV);v[top]=im[top]
            sh=top&(rr(X,z)>.955);v[sh]=(v[sh]*.72).astype(np.uint8)
        if body.any():
            d=(L-yf)/.62;fw=np.where(inn,F['v'][j],.8);cs=caus(X+.02*np.sin(Y*9+t*2),Y*1.25,t);a=.60-.34*d+.17*cs*(1-.5*d)+.35*(fw-.80)+.05*np.sin((X*.8+Y*.45)*17+t*.7)*np.clip(1-d,0,1);im=rp(a,WAT,BV);v[body]=im[body]
            if line:k1=body&inn&(np.abs(wy-LINE)<.0125);v[k1]=(v[k1]*.55+np.array([196,40,60])*.45).astype(np.uint8)
            e=body&(yf>L+hf*CP-1.6/k);v[e]=(236,255,252);e=body&(yf<=L+hf*CP-1.6/k)&(yf>L+hf*CP-3.2/k);v[e]=WAT[6]
            # drift towards the drain
            for i in range(26):
                a=(t*(.16+.10*(qdie(t)+qcur(t)))+i*.618)%1;s=-1 if i%2 else 1;r0=.25+.65*((i*.37)%1);x=DX+s*r0*(1-a)**1.4;y=-DP+.03+(.06+.30*((i*.29)%1))*(1-a)**.8;px,py=int(c.x(x)),int(c.y(y))
                if 0<=px<VW-2 and 0<=py<VH and body[py,px]:v[py,px:px+2]=WAT[8]
            q=qin(t-.2)                             # bubbles pulled down by the stream
            for i in range(int(46*q**.7)):
                a=(t*(.9+.4*((i*.31)%1))+i*.618)%1;s=((i*.754)%1-.5)*2;dp=(.10+.30*q)*math.sin(math.pi*min(1,a*1.02))*(.5+.5*((i*.43)%1));x=MOUTH[0]+s*(.03+.16*a);px,py=c.x(x),c.y(L-dp);ip,jp=int(px),int(py)
                if 0<=ip<VW and 0<=jp<VH and body[jp,ip]:
                    r=(.011+.012*((i*.57)%1))*k
                    if r<1.6:v[jp:jp+2,ip:ip+2]=WAT[9]
                    else:cv2.circle(v,(ip,jp),int(r),WAT[8].tolist(),1);v[jp-int(r*.4),ip-int(r*.4)]=(255,255,255)
    # ---- the stream from the tap
    y0=c.y(MOUTH[1],MOUTH[2]);y1=c.y(L,MOUTH[2]);xs=c.x(MOUTH[0]);S_=2.2 if not drops else 1.
    if y1>0 and y0<VH:
        ys=np.arange(max(0,int(y0)-1),min(VH,int(y1)+1))
        if not drops:
            f=(ys-y0)/k;qv=np.array([qin(t-a/2.2) for a in f]);w=.062*np.sqrt(qv)/(1+1.6*np.clip(f,0,9))**.22*k
            for y,u,w0,q in zip(ys,f,w,qv):
                b=.10*tx(TEX,np.array(7.),np.array(u*150-t*330))*w0+.05*w0*math.sin(u*34-t*21);xc=xs+b*.5;a,e=int(round(xc-w0)),int(round(xc+w0))
                if e<=a:e=a+1
                x=np.arange(max(0,a),min(VW,e+1))
                if len(x)==0:continue
                n_=(x-xc)/max(w0,.8);vv=.62-.26*n_-.30*np.clip(np.abs(n_)-.62,0,1)+.17*tx(STK,x*(62/k)+20,np.full(len(x),u*62-t*150));v[y,x]=rp(vv,WAT,BV[y,x])
                if a-1>=0:v[y,a-1]=WAT[1]
                if e+1<VW:v[y,e+1]=WAT[1]
        q=qin(t-.35);foam=.055+.075*q                  # foam ring and thrown droplets
        for i in range(int(30*q**.6)+4):
            a=(t*1.9+i*.618)%1;th=i*2.4;x=c.x(MOUTH[0]+foam*(.4+a)*math.cos(th));y=c.y(L+.01,MOUTH[2]+foam*(.4+a)*math.sin(th)*.9)
            if not drops and 0<=x<VW-1 and 0<=y<VH-1:s=2 if k>168 else 1;v[int(y):int(y)+s,int(x):int(x)+s+1]=(255,255,255) if i%3 else WAT[8]
        for i in range(int(22*q**.8)):
            if drops:break
            per=.42+.2*((i*.37)%1);a=((t+i*.291)%per);vx=((i*.618)%1-.5)*.75;vy=.75+.75*((i*.43)%1)*q**.4;x=MOUTH[0]+vx*a;y=L+vy*a-2.6*a*a
            if y>L-.01:
                px,py=int(c.x(x)),int(c.y(y,MOUTH[2]));s=max(1,int(k/95))
                if 0<=px<VW and 0<=py<VH:v[py:py+s,px:px+s]=(236,255,252)
    # ---- wheel
    a=(wheel if wheel is not None else WA(t));f=int(round((a%(math.pi/2))/(math.pi/2)*10))%10;W_=WHL[S];ix2=W_['win'];sprite_at(v,c,W_['F'][f],(0,0,0,ix2[3]-ix2[2]),ix2[0],ix2[2])
    if c.y(-.70)<VH:pipes(v,c,t)
    return v,c
def WA(t):   # wheel angle: clockwise = closing
    if t<C['pic']:return -2.1*ss(t,.06,.80)
    return -2.1*ss(t,C['down']-.15,C['down']+.85)
def pipes(v,c,t):
    X,Y=c.X,c.Y/CP;k=c.k;tot=qdie(t)+qcur(t);op=cl((qdie(t)-.05)/.70);cl_=1-op
    def run(a,b,fill,sp,p=WAT,full=0.):
        a,b=np.array(a),np.array(b);d=b-a;l=np.hypot(*d);d=d/l;s=(X-a[0])*d[0]+(Y-a[1])*d[1];n=(X-a[0])*d[1]-(Y-a[1])*d[0]      # n>0 : right of the flow
        ins=(s>=-.0)&(s<=l)
        if abs(d[0])<.2:
            w=RP*(.30+.70*fill**.7) if full<=0 else RP;w=w*(1+.10*tx(TEX,0*s+9,s*110-t*sp*110));m=ins&(np.abs(n)<np.minimum(w,RP));e=ins&(np.abs(n)<np.minimum(w,RP)+1.2/k)&(np.abs(n)<RP)&~m;q=n/np.maximum(w,.01)
        else:
            up=n if d[0]<0 else -n;up=-up if d[1]>0 else up;up=(Y-(a[1]+(X-a[0])*d[1]/d[0]));hh=-RP*1.08+2.16*RP*np.clip(.12+.62*fill+full,0,1)+.010*np.sin(s*46-t*sp*30);m=(np.abs(n)<RP)&(s>-.06)&(s<l+.06)&(up<hh);e=(np.abs(n)<RP)&(s>-.06)&(s<l+.06)&(up>=hh)&(up<hh+1.5/k);q=n/RP;v[e]=(236,255,252);e=e&False
        a_=.60-.22*q-.25*np.clip(np.abs(q)-.7,0,1)+.17*tx(STK,n*160+30,s*62-t*sp*62);im=rp(a_,p,BV);v[m]=im[m];v[e]=p[1]
    J=(DX,-1.12)
    run((DX,-.725),J,tot,2.2);run(J,(NX[1],-1.40),max(.05,qdie(t)),1.8*(.35+.65*op),full=.75*cl_);run(J,(NX[0],-1.40),qcur(t),1.8)
    run((NX[0],-1.40),(NX[0],-1.84),qcur(t),2.2)
    run((NX[1],-1.40),(NX[1],-1.60),qdie(t),.5+1.7*op,full=1. if cl_>.75 else 0)
    # falling into the two canals
    for i,(cx,p,f) in enumerate(((NX[0],WAT,qcur(t)),(NX[1],NIT,qdie(t)))):
        yb=-2.50;w=(.014+.055*f**.75);s=-1.60-Y if i else -1.84-Y
        w_=w*(1+.12*tx(TEX,0*s+30*i,s*110-t*240));y0=-1.60 if i else -1.84;m=(Y<y0)&(Y>yb)&(np.abs(X-cx)<w_);q=(X-cx)/w_;ed=(Y<y0)&(Y>yb)&(np.abs(X-cx)<w_+1.3/k)&~m;v[ed]=p[1];im=rp(.58-.24*q+.17*tx(STK,(X-cx)*160+30,s*62-t*140),WAT if not i else WAT,BV);v[m]=im[m]
        wv=.010*np.sin((X-cx)*34-t*5)+.012*np.exp(-np.abs(X-cx)/.08)*np.sin(np.abs(X-cx)*70-t*17)*(.3+f);m=(np.abs(X-cx)<.30)&(Y<yb+wv)&(Y>-2.62);im=rp(.42+.5*(Y+2.62)+.20*np.clip(np.sin((X-cx)*40+t*3+Y*90),0,1),p,BV);v[m]=im[m];e=m&(Y>yb+wv-1.5/k);v[e]=p[9]
        for j in range(int(5+12*f)):
            a=(t*2.2+j*.618)%1;px,py=int(c.x(cx+((j*.754)%1-.5)*.34*a)),int(c.y(yb+.34*a*(1-a)*(.4+f)))
            if 0<=px<VW-1 and 0<=py<VH-1:v[py:py+2,px:px+2]=p[10]
    # gate: a brass slide valve; the medicine box pushes it shut
    x=NX[1];g=RP*2*op;gx=x-RP+.024+(g-.0)*.86
    def R_(x0,x1,y0,y1,pal,a,ol=True):
        m=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);o=(X>x0-1.2/k)&(X<x1+1.2/k)&(Y>y0-1.2/k)&(Y<y1+1.2/k)&~m
        if ol:v[o]=OLN
        im=rp(a+.24*(Y-(y0+y1)/2)/(y1-y0)+.06*np.sin(X*90),PA[PI[pal]],BV);v[m]=im[m]
    for y0,y1 in((-1.565,-1.535),(-1.665,-1.635)):R_(x-.135,x+.135,y0,y1,'brass',.62)
    x1=x+.17+.55*0+(gx-(x-RP+.024));R_(gx,gx+.30,-1.632,-1.568,'steel',.72)
    m=(X>gx)&(X<gx+.014)&(Y>-1.632)&(Y<-1.568);v[m]=(255,255,255)
    # signs under the arches
    for cx,s,col,t0 in((NX[0],'CURED',(40,150,96),C['cured']),(NX[1],'DIED',(84,92,160),C['die'])):
        on=t>=t0 or t<C['pic'];sign(v,c.x(cx),c.y(-2.79),s,col,on,t-t0 if t>C['pic'] else 9)
@functools.lru_cache(40)
def tw(s,f=32):return int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(f)))
def sign(v,x,y,s,col,on=True,q=9.,w=None,scr=False):
    """enamel plate with two screws, text always at one size"""
    w=(w or tw(s)+18);h=32;x0,y0=int(round(x-w/2)),int(round(y-h/2))
    if y0<0 or y0+h+3>=VH or x0<2 or x0+w+3>=VW:return
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(12,8,16);v[y0-2:y0+h+2,x0-2:x0+w+2]=OLN;b=BV[y0:y0+h,x0:x0+w];g=np.linspace(.12,-.12,h)[:,None]+b*.10
    c=np.array(col if on else (64,58,78));fl=max(0,1-abs(q)*3) if on else 0;v[y0:y0+h,x0:x0+w]=np.clip(c*(1+g[...,None]*1.6)+fl*140,0,255);v[y0+1,x0+1:x0+w-1]=np.minimum(255,c+80);v[y0:y0+h,x0:x0+1]=np.minimum(255,c+60)
    txt(v,(x0+w//2,y0+h//2-1),s,VT(32),(255,252,240) if on else (120,112,134),'mm')
    if scr:
        for sx_ in(x0+5,x0+w-6):
            for sy_ in(y0+5,y0+h-6):ball_(v,sx_,sy_,2.6,PA[PI['brass']])
# ------------------------------------------------ hand, box, magnifier, ruler, paper
CLW=pickle.load(open('/home/claude/px/vid/deadtenants/a/hands.pkl','rb'))['claw']
@functools.lru_cache(60)
def hnd(i,sc,rot,fl):
    d=CLW[i];im,m=d['im'],d['m'].astype(np.float32);
    # sleeve in deep teal so he belongs to this place
    a=im.astype(int);k=(a[...,0]-a[...,2]>70)&(a[...,1]>a[...,0]*.60)&(np.arange(420)[None]>245);g=(a@np.array([.3,.59,.11]))/255;s=ramp(np.clip(g*1.35-.05,0,.99),hx('041a26 083040 0e4a5c 18687a 288896 48a8ae 7cc8c4 b8e4dc'),.8);im=im.copy();im[k]=s[k]
    if fl:im,m=im[:,::-1],m[:,::-1]
    h,w=m.shape;M_=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);n=int(620*sc)+4;M_[0,2]+=n/2-w/2;M_[1,2]+=n/2-h/2
    q=cv2.warpAffine((im*m[...,None]).astype(np.float32),M_,(n,n),flags=cv2.INTER_AREA if sc>.9 else cv2.INTER_LINEAR);a=cv2.warpAffine(m,M_,(n,n),flags=cv2.INTER_LINEAR);k=a>.5;q=np.clip(q/np.maximum(a,.05)[...,None],0,255);b=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n];q=np.floor(q/10+b[...,None]*.7)*10
    e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;q[e&~k]=OLN;gx,gy=(98,178) if not fl else (420-98,178);g=M_@np.array([gx,gy,1.]);return q.clip(0,255).astype(np.uint8),e,(float(g[0]),float(g[1]))
def blit(v,im,m,x,y):
    h,w=m.shape;x,y=int(round(x)),int(round(y));a,b,c_,d=max(0,x),max(0,y),min(VW,x+w),min(VH,y+h)
    if c_>a and d>b:s=(slice(b-y,d-y),slice(a-x,c_-x));q=v[b:d,a:c_];q[m[s]]=im[s][m[s]]
def hand(v,x,y,sc,i=4,rot=0,fl=False):
    im,m,g=hnd(i,round(sc,2),round(rot/3)*3,fl);blit(v,im,m,x-g[0],y-g[1])
def handwheel(v,c,t,a0,app,lea):
    """the hand comes in from the right, holds the rim, turns it clockwise, lets go"""
    u=ss(t,app-.30,app)*(1-ss(t,lea,lea+.35))
    if u<=.01:return
    w=WA(t)-a0;th=.62+w*.52;x=c.x(WH[0]+WR*math.cos(th))+(1-u)*190;y=c.y(WH[1]+WR*math.sin(th),WH[2])+(1-u)*30;hand(v,x,y,max(.40,.60*c.k/200),4 if u>.9 else 1,-w*20-10)
def medbox(v,x,y,s=1.):
    """a box of the new medicine; x,y = its left bottom corner on screen"""
    w,h=int(62*s),int(48*s);x0,y1=int(x),int(y);y0=y1-h
    if x0<1 or x0+w+12>=VW or y0<10 or y1>=VH-3:
        if x0>=VW-2 or y0<10:return
    T=Image.fromarray(v);d=ImageDraw.Draw(T);e=int(10*s);d.polygon([(x0,y0),(x0+e,y0-e),(x0+w+e,y0-e),(x0+w,y0)],fill=(255,252,240),outline=OLN);d.polygon([(x0+w,y0),(x0+w+e,y0-e),(x0+w+e,y1-e),(x0+w,y1)],fill=(150,132,150),outline=OLN);d.rectangle((x0,y0,x0+w,y1),fill=(240,232,220),outline=OLN);d.rectangle((x0+1,y1-int(15*s),x0+w-1,y1-1),fill=(232,96,70));d.rectangle((x0+1,y0+1,x0+w-1,y0+2),fill=(255,255,250))
    cx,cy=x0+w//2,y0+int(17*s);r=int(8*s);L=int(12*s);d.rounded_rectangle((cx-L-r//2,cy-r,cx+L+r//2,cy+r),r,fill=(255,255,255),outline=OLN);d.pieslice((cx-L-r//2,cy-r,cx-L-r//2+2*r,cy+r),90,270,fill=(232,96,70),outline=OLN);d.rectangle((cx-L-r//2+r,cy-r+1,cx,cy+r-1),fill=(232,96,70));d.line((cx,cy-r,cx,cy+r),fill=OLN);d.line((cx-L,cy-r+3,cx+L-2,cy-r+3),fill=(255,226,214));v[:]=np.array(T)
    q=v[max(0,y0):y1,max(0,x0):x0+w];n=TEX[:q.shape[0],:q.shape[1]];q[n>1.3]=(q[n>1.3]*.93).astype(np.uint8)
def magn(v,x,y,r,z=1.8):
    s=v.copy();d=np.hypot(SXG-x,SYG-y);k=d<r;zz=z-(z-1)*.55*(d/r)**3;ax=np.clip((x+(SXG-x)/zz).astype(int),0,VW-1);ay=np.clip((y+(SYG-y)/zz).astype(int),0,VH-1);v[k]=s[ay,ax][k];k2=k&(np.abs((SXG-x)+(SYG-y)*.9+r*.7)<r*.10);v[k2]=np.minimum(255,v[k2].astype(int)+60).astype(np.uint8)
    u=np.array([.80,.60]);a=(SXG-x)*u[0]+(SYG-y)*u[1];b=(SXG-x)*-u[1]+(SYG-y)*u[0]
    m=(a>r+4)&(a<r+130)&(np.abs(b)<8);v[(a>r+2)&(a<r+132)&(np.abs(b)<10)]=OLN;im=rp(.62-.045*b+.05*np.sin(a*.7),PA[PI['wood']],BV);v[m]=im[m];m=(a>r+4)&(a<r+20)&(np.abs(b)<8);im=rp(.65-.05*b,PA[PI['brass']],BV);v[m]=im[m]
    e=(d>=r-1)&(d<r+9);v[e]=OLN;e=(d>=r)&(d<r+7.5);im=rp(.60-.32*((SXG-x)+(SYG-y))/(1.4*r)*np.where(d<r+3.5,-1,1)+.12,PA[PI['brass']],BV);v[e]=im[e];return u
def ruler(v,c,t,x,y0,L,on=True):
    """wooden ruler standing on the bottom of the bath, a slider sits on the water level"""
    w=.075;X,Y=c.X-x,c.Y/CP;top=y0+1.28;m=(np.abs(X)<w)&(Y>y0)&(Y<top);o=(np.abs(X)<w+1.3/c.k)&(Y>y0-1.3/c.k)&(Y<top+1.3/c.k);v0=v.copy();v[o]=OLN;a=.74-1.6*X+.05*np.sin(X*140+3*np.sin(Y*7));im=rp(a,PA[PI['wood']],BV);v[m]=im[m]
    u=(Y-y0)/.055;f=np.abs(u-np.round(u))*.055<.8/c.k;big=np.round(u)%5==0;k=m&f&(X>np.where(big,-.02,.025));v[k]=(50,20,20)
    und=o&(Y<L);v[und]=(v[und]*.50+v0[und]*.50).astype(np.uint8)
    if not on:return top
    k=(np.abs(X)<w+.045)&(np.abs(Y-L)<.030);v[(np.abs(X)<w+.058)&(np.abs(Y-L)<.044)]=OLN;im=rp(.62-1.2*X+4*(Y-L),PA[PI['red']],BV);v[k]=im[k];return top
def score(v,t):
    """two counters: new cases, and everybody living with it"""
    y0,y1=22,66;a=cl((qin(t)));b=cl((level(t)+DP-.12)/.56)
    for x,w,s,val,col,up in((4,62,'NEW',a,(255,176,64),0),(71,195,'LIVING WITH IT',b,(92,214,230),1)):
        v[y0+3:y1+3,x+3:min(VW,x+w+3)]=(8,6,14);v[y0-1:y1+1,x-1:x+w+1]=OLN;v[y0:y1,x:x+w]=(18,20,40);v[y0:y0+2,x:x+w]=col;txt(v,(x+7,y0-1),s,VT(32),(244,240,232));n=int(round(val*(w-14)))
        v[y1-12:y1-4,x+7:x+w-7]=(44,46,74);v[y1-12:y1-4,x+7:x+7+n]=col;v[y1-12:y1-10,x+7:x+7+n]=tuple(min(255,q+50) for q in col)
        for i in range(x+7,x+w-7,8):v[y1-12:y1-4,i]=(18,20,40)
WALL=None
def wallp():
    global WALL
    if WALL is None:
        x,y=SXG,SYG;a=.34+.05*np.sin(x*.21)*np.sin(y*.105)*2+.10*((np.hypot((x+34*((y//58)%2))%68-34,(y%58-29)*1.1)<17)&(np.hypot((x+34*((y//58)%2))%68-34,(y%58-29)*1.1)>12))-.10*(y/VH)+.12*np.exp(-((x-90)**2+(y-120)**2)/2/110**2)
        im=rp(a,hx('12061e 240e3a 381a54 4e2a6e 684088 865ca2 a880bc'),BV);k=y>372;im[k]=rp(.50-.10*((y-372)/108)-.3*(np.abs(y-374)<2)+.07*np.sin(x*.11+np.sin(y*.3)),PA[PI['wood']],BV)[k];WALL=im.astype(np.uint8)
    return WALL.copy()
def dith(a,b,k):m=BV+.5<k;o=a.copy();o[m]=b[m];return o
def portrait(v,x,y,n,t,ph,alive=False):
    """framed face: young -> grey (died young) ... and then, with the medicine, old"""
    F=[dict(im=f['im'][:,5:-5],m=f['m'][:,5:-5]) for f in FC[n]];h,w=F[0]['m'].shape;H_=h+10;bl=(t*.9+ph)%2.3<.13;x,y=int(x),int(y);v[y-9+7:y+H_+9+7,x-9+7:x+w+9+7]=(v[y-9+7:y+H_+9+7,x-9+7:x+w+9+7]*.45).astype(np.uint8)
    for e,q in((11,None),(10,.45),(7,.74),(4,.92),(2,.35)):
        s=(slice(y-e,y+H_+e),slice(x-e,x+w+e));v[s]=OLN if q is None else rp(q-.28*((SXG[s]-x)/w+(SYG[s]-y)/H_-1),PA[PI['brass']],BV[s])
    s=(slice(y,y+H_),slice(x,x+w));bg=rp(.62-.45*(SYG[s]-y)/H_,PA[PI['teal' if n=='man' else 'dusk']],BV[s]);o=[]
    for old in(0,1):
        f=F[4 if alive and old and not bl else 2*old+(1 if bl else 0)];q=bg.copy();dy=10+int(round(1.2*math.sin(t*2.3+ph)));m=f['m'][:H_-dy];q[dy:dy+m.shape[0]][m]=f['im'][:H_-dy][m];o.append(q)
    g=(o[0]@np.array([.3,.59,.11]))[...,None]*np.array([.50,.48,.62]);k1=ss(t,C['die2']-.15+ph*.1,C['die2']+.22+ph*.1);q=dith_(o[0],g.astype(np.uint8),k1,s);yy=(SYG[s]-y)/H_;e=ss(t,C['old']-.02+ph*.12,C['old']+.62+ph*.12)*1.15-.05
    if t>C['old']-.05:q=np.where((yy<e)[...,None],o[1],q);q[np.abs(yy-e)<.012]=(255,250,220)
    if alive:q=o[1];q=np.clip(q*1.06+4,0,255).astype(np.uint8)
    v[s]=q;k=(np.abs((SXG[s]-x)+(SYG[s]-y)*.7-40)<5);v[s][k]=np.minimum(255,v[s][k].astype(int)+18).astype(np.uint8)
def dith_(a,b,k,s):m=BV[s]+.5<k;o=a.copy();o[m]=b[m];return o
import importlib.util as iu
_s=iu.spec_from_file_location('folk_',"/home/claude/px/vid/guestlist/folk.py");FK=iu.module_from_spec(_s);_s.loader.exec_module(FK)
CRW=[(-.05,452,0),(.13,468,3),(.31,448,2),(.49,470,8),(.67,452,5),(.85,466,9),(1.03,450,7),(.04,512,10),(.22,520,1),(.40,508,6),(.58,522,4),(.76,510,12),(.95,520,0)]
def crowd(v,t,t0,h=118):
    """the people the water stands for: on the square in front of the bath, looking at it, never in it"""
    for i,(x,y,l) in enumerate(CRW):
        u=(t-t0-.06*((i*5)%13))/.28
        if u<=0:continue
        p=FK.person(FK._L[l],h,int(t*1.6+i*.37)%2,'',0,True);yy=y+(1-pop(u))*130;b=p[...,3]>0;hh,ww=b.shape;blit(v,p[...,:3],b,x*VW-ww/2+2,yy-hh)
def motes(v,t):
    for i in range(26):
        a=(t*(.10+.06*((i*.37)%1))+i*.618)%1;x=int(270*((i*.754)%1)+8*math.sin(t*1.3+i));y=int(470*(1-a))
        if 0<=x<VW-1 and v[y,x].sum()<330:v[y:y+1+i%2,x:x+1+i%2]=(236,206,150) if (t*2+i)%1<.7 else (150,120,110)
def gallery(t,t0):
    """same frames as before, all of them old now, and alive"""
    v=wallp()
    for n,x,y,ph in(('man',14,100,0.),('womA',148,100,1.)):portrait(v,x,y+int(round(10*(1-ss(t,t0,t0+1.6)))),n,t,ph,True)
    motes(v,t)
    return v
@functools.lru_cache(2)
def paper_(z):
    w,h=226,292;p=np.zeros((h,w,3),np.uint8);p[:]=rp(.80+.05*TEX[:256,:256].repeat(2,0)[:h,:w],hx('8a7a66 b4a288 d6c6aa ece0c6 f8f0dc'),np.tile(B8,(40,30))[:h,:w]);I=Image.fromarray(p);d=ImageDraw.Draw(I);d.fontmode='1';ink=(34,26,38)
    d.text((w//2,4),'DAILY NEWS',font=VT(48),fill=ink,anchor='ma');d.line((8,50,w-9,50),fill=ink,width=2);d.line((8,54,w-9,54),fill=ink)
    r=np.random.default_rng(4)
    for x0 in(10,84,158):
        for y in range(222,284,6):d.line((x0,y,x0+int(58*r.uniform(.7,1)),y),fill=(128,114,116),width=2)
    d.rectangle((10,62,w-11,212),fill=(252,246,232),outline=ink)
    for y in range(86,212,24):d.line((12,y,w-13,y),fill=(220,206,190))
    d.line((26,74,26,200),fill=ink,width=2);d.line((26,200,w-20,200),fill=ink,width=2);return np.array(I)
CH_=[(26,186),(52,182),(78,184),(104,172),(126,166),(146,142),(164,118),(182,96),(200,78)]
def paper(v,t,t0):
    u=t-t0;p=paper_(0).copy();n=cl((u-.15)/.85)*(len(CH_)-1);i=int(n);P=CH_[:i+1]
    if i<len(CH_)-1:a,b=CH_[i],CH_[i+1];P=P+[(int(lp(a[0],b[0],n-i)),int(lp(a[1],b[1],n-i)))]
    q=[np.array(P,np.int32)]
    if len(P)>1:cv2.polylines(p,q,False,(110,10,30),7);cv2.polylines(p,q,False,(226,44,56),4)
    e=P[-1];cv2.circle(p,e,6+int(2*math.sin(t*9)),(226,44,56),-1);cv2.circle(p,e,2,(255,240,230),-1)
    h,w=p.shape[:2];s=1+.55*(1-ss(u,0,.16));r=-3.5+16*(1-ss(u,0,.18))+.6*math.sin(t*2);M_=cv2.getRotationMatrix2D((w/2,h/2),r,s);M_[0,2]+=135-w/2;M_[1,2]+=222-h/2+1.5*math.sin(t*1.7);m=cv2.warpAffine(np.ones((h,w),np.uint8),M_,(VW,VH),flags=0)>0;q=cv2.warpAffine(p,M_,(VW,VH),flags=0);sh=np.roll(m,(7,6),(0,1))&~m;v[sh]=(v[sh]*.4).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;v[o]=OLN;v[m]=q[m];return v
def arrow(v,x,y,dn,col,s=1.):
    """fat pixel arrow, dn=+1 down -1 up"""
    p=np.array([(-5,-16),(5,-16),(5,0),(13,0),(0,14),(-13,0),(-5,0)],float)*s;p[:,1]*=dn;p=(p+[x,y]).round().astype(np.int32);cv2.fillPoly(v,[p],col);cv2.polylines(v,[p],True,OLN,2)
def glow(v,x,y,r,t,col=(255,236,150)):
    for i in range(2):
        a=(t*1.3+i*.5)%1;cv2.circle(v,(int(x),int(y)),int(r*(1+.35*a)),col if a<.6 else tuple(int(q*.7) for q in col),2)
# ------------------------------------------------ the film
def shot(t):
    c=C;I=lambda a,b:c[a]<=t<c[b]
    if t<c['pic']:
        q=shake(t-.80,3);z=keys(t,[(0,(.36,.42,146)),(1.2,(.34,.38,150)),(2.0,(.14,.10,168)),(3.4,(.06,.02,176)),(4.4,(.06,.02,182))]);z=list(z)
        v,k=world(t,z[0]+q[0]/150,z[1]+q[1]/150,z[2]);handwheel(v,k,t,0,-1,1.05);return v,k
    if t<c['drop']:
        z=keys(t,[(c['pic'],(-.02,-.62,111)),(c['run'],(-.02,-.58,114)),(c['drop'],(.10,-.1,128))]);return world(t,*z)
    if t<c['water']:
        z=keys(t,[(c['drop'],(.36,.24,232)),(c['water'],(.32,.10,246))]);v,k=world(t,*z,drops=True);y0=k.y(MOUTH[1]-.02,-.2);y1=k.y(level(t),-.2);n=.40
        for i in range(-2,3):                       # slow motion: one drop, one new case
            a=(t-c['drop'])/n;u=(a%1+i)*n;e=.10*u*k.k+.5*2.0*u*u*k.k
            if u<0:continue
            y=y0+4+e;r=.050*k.k
            if y<y1:dropl(v,k.x(MOUTH[0]),y,r)
            else:
                w=u-(-.10+math.sqrt(.01+4*(y1-y0-4)/k.k))/2.
                if 0<=w<.5:
                    for j,s in enumerate((1,.62)):cv2.ellipse(v,(int(k.x(MOUTH[0])),int(y1)),(int(8+150*w*s),int(3+46*w*s)),0,0,360,(255,255,252) if w<.25 else WAT[8].tolist(),2 if w<.2 else 1)
                    for j in range(9):
                        vx=(j-4)*26;yy=y1-150*w*(1-abs(j-4)*.12)+420*w*w;
                        if yy<y1:ball_(v,k.x(MOUTH[0])+(j-4)*(5+52*w),yy+(j%2)*5-abs(j-4)*-2,(3.1 if j%2 else 2.2)-3*w,WAT,.25)
        return v,k
    if t<c['year']:
        z=keys(t,[(c['water'],(.06,-.22,150)),(c['every'],(.02,-.36,136)),(c['year'],(.0,-.40,128))]);v,k=world(t,*z);crowd(v,t,c['every']-.12);return v,k
    if t<c['look']:
        z=keys(t,[(c['year'],(.66,.50,190)),(c['down'],(.64,.48,204)),(c['good'],(.52,.36,184)),(c['look'],(.40,.20,170))]);v,k=world(t,*z);handwheel(v,k,t,0,c['year']+.45,c['good']+.0);return v,k
    if t<c['med']:
        z=keys(t,[(c['look'],(.0,-.1,132)),(c['look']+.75,(-.06,-1.05,128)),(c['leave'],(-.08,-1.42,126)),(c['cured'],(-.12,-1.62,130)),(c['die'],(-.12,-1.62,130)),(c['med'],(-.08,-1.60,134))]);return world(t,*z)
    if t<c['but2']:
        z=keys(t,[(c['med'],(.62,-1.62,168)),(c['nocure']-.1,(.58,-1.62,172)),(c['nocure']+.35,(-.42,-1.72,172)),(c['but2'],(-.46,-1.72,176))]);v,k=world(t,*z);y=k.y(-1.665)-(1-min(1,(t-c['med'])/.22)**2)*210;q=t-c['med']-.22
        medbox(v,k.x(NX[1]+.17+.30*0+.13),y+ (0 if q<0 else -10*abs(math.sin(q*14))*math.exp(-q*7))+18,1.0);return v,k
    if t<c['so']:
        v=wallp();y=110+int(round(8*(1-ss(t,c['but2'],c['so']))));portrait(v,14,y,'man',t,.0);portrait(v,148,y,'womA',t,1.);motes(v,t);return v,None
    if t<c['slow']:
        z=keys(t,[(c['so'],(.56,-1.72,176)),(c['nar'],(.56,-1.84,196)),(c['slow'],(.52,-1.86,200))]);q=shake(t-c['nar']-.28,3);v,k=world(t,z[0]+q[0]/200,z[1]+q[1]/200,z[2]);op=cl((qdie(t)-.05)/.70);medbox(v,k.x(NX[1]+.30-RP*2*.86*(1-op)),k.y(-1.665)+18,1.0);return v,k
    if t<c['some']:
        z=keys(t,[(c['slow'],(.05,-.55,111)),(c['runs'],(.05,-.55,113)),(c['rises']-.1,(.05,-.55,114)),(c['rises']+.35,(.02,-.02,150)),(c['some'],(.0,-.06,166))]);v,k=world(t,*z)
        if t>c['runs']-.1 and t<c['rises']+.1:
            b=4*math.sin(t*9);arrow(v,k.x(-.02),k.y(.62)+b,1,(255,176,64),1.35);arrow(v,k.x(-.46),k.y(-1.04)+b*.5,1,(176,168,220),.75)
        if t>c['rises']:
            b=4*math.sin(t*9);arrow(v,k.x(-.62),k.y(level(t))-34+b,-1,(92,214,230),1.2)
        return v,k
    if t<c['those']:
        v,k=world(t,.0,-.02,150);v=(v*.42).astype(np.uint8);paper(v,t,c['some']);return v,None
    if t<c['inc']:return gallery(t,c['those']),None
    if t<c['prev']:
        z=keys(t,[(c['inc'],(.60,.46,176)),(c['incw'],(.62,.48,196)),(c['prev'],(.60,.44,200))]);q=shake(t-c['incw']-.02,3);v,k=world(t,z[0]+q[0]/200,z[1]+q[1]/200,z[2]);u=ss(t,c['incw']-.18,c['incw'])
        if u>0:sign(v,lp(420,min(k.x(.78),VW-tw('INCIDENCE')/2-14),u) if u<1 else min(k.x(.78),VW-tw('INCIDENCE')/2-14),k.y(.20,-.4),'INCIDENCE',(214,112,30),True,t-c['incw'],scr=True)
        return v,k
    if t<c['ispre']:
        z=keys(t,[(c['prev'],(.02,-.16,116)),(c['prevw'],(.0,-.18,121)),(c['ispre'],(.0,-.16,125))]);q=shake(t-c['prevw']-.02,3);v,k=world(t,z[0]+q[0]/120,z[1]+q[1]/120,z[2]);u=ss(t,c['prevw']-.18,c['prevw'])
        if u>0:sign(v,k.x(.02),k.y(-.875)+(1-u)*190,'PREVALENCE',(24,122,160),True,t-c['prevw'],scr=True)
        return v,k
    if t<c['clin']:
        z=keys(t,[(c['ispre'],(.52,.40,170)),(c['watch'],(.46,.36,188)),(c['clin'],(.44,.34,192))]);v,k=world(t,*z);u=ss(t,c['ispre']+.35,c['watch']);x,y=lp(330,k.x(MOUTH[0])+4,u)+3*math.sin(t*2.2),lp(420,k.y(.26,-.2),u)+3*math.cos(t*1.9);d=magn(v,x,y,50);hand(v,x+d[0]*128,y+d[1]*128,.62,4,-18);return v,k
    if t<c['num']:
        z=keys(t,[(c['clin'],(-.10,.10,116)),(c['meas'],(-.12,.06,124)),(c['num'],(-.14,.04,130))]);v,k=world(t,*z,clin=t-c['clin']-.05);u=ss(t,c['meas']-.30,c['meas']+.12);x=.58
        if t>c['meas']-.30:y0=float(yin(x,0.))+.02;top=ruler(v,k,t,x,y0+(1-u)*1.9,level(t)+float(WV[int(t*30),0,int((x+1.12)/DXg)]),u>.97)
        return v,k
    z=keys(t,[(c['num'],(.08,-.10,118)),(c['tapq'],(.10,-.02,124)),(DUR-.35,(.20,.18,134)),(DUR,(.36,.42,146))]);v,k=world(t,*z,wheel=0.)
    if c['tapq']<=t<c['bathq']:glow(v,k.x(.56),k.y(.62,-.3),62,t)
    if c['bathq']<=t<DUR-.45:
        u=(t*1.6)%1;cv2.ellipse(v,(int(k.x(0)),int(k.y(-.30))),(int(k.k*(1.10+.10*u)),int(k.k*(.50+.10*u))),0,0,360,(255,236,150),2)
    handwheel2(v,k,t);return v,k
def handwheel2(v,k,t):
    u=ss(t,DUR-.75,DUR-.25)
    if u>0:th=.62;hand(v,k.x(WH[0]+WR*math.cos(th))+(1-u)*190,k.y(WH[1]+WR*math.sin(th),WH[2])+(1-u)*30,max(.40,.60*k.k/200),1 if u<.9 else 4,-10)
OR=(230,130,30);AQ=(20,140,170)
def frame(t):
    t=min(max(0.,t),DUR-.001);c=C;v,k=shot(t);p=lambda x,y,z=0.:(int(k.x(x)),int(k.y(y,z)))
    if not(c['but2']<=t<c['so'] or c['some']<=t<c['inc']):score(v,t)
    T=[('hook','more','FEWER PEOPLE','CAUGHT IT',None,OR,0),('more','fail','MORE PEOPLE','LIVING WITH IT',None,AQ,0),('fail','pic','DID SOMEBODY','FAIL?',None,RED,0),('pic','run','PICTURE','A BATH',None,AQ,0),('run','drop','THE TAP','IS RUNNING',None,OR,0),
     ('drop','water','EVERY DROP IS','A NEW CASE',None,OR,0),('water','every','THE WATER IS','',None,AQ,76),('every','year','EVERYBODY WHO','HAS IT TODAY',None,AQ,76),('year','good','THIS YEAR','TAP TURNED DOWN',None,OR,0),('good','look','GOOD','',None,GRN,0),
     ('look','leave','LOOK AT','THE DRAIN',None,RED,0),('leave','cured','PEOPLE LEAVE','IN TWO WAYS',None,AQ,76),('cured','die','CURED','',None,GRN,76),('die','med','OR THEY DIE','',None,(110,100,190),76),
     ('med','nocure','A NEW','MEDICINE',None,OR,76),('nocure','but2',"IT DOESN'T",'CURE',None,RED,76),('but2','old','THEY USED TO','DIE YOUNG',None,(110,100,190),0),('old','so','NOW THEY','GROW OLD',None,GRN,0),('so','slow','THE DRAIN','GOT NARROW',None,RED,76),
     ('slow','runs','EVEN WITH','A SLOWER TAP',None,OR,0),('runs','rises','MORE RUNS IN','THAN RUNS OUT',None,OR,0),('rises','some','THE WATER','RISES',None,AQ,0),('some','says','SOMEBODY SEES','THAT LINE',None,RED,0),('those','alive','THOSE ARE','PEOPLE',None,AQ,0),('alive','inc','WHO ARE','STILL ALIVE',None,GRN,0),
     ('inc','newc','THE TAP IS','INCIDENCE',None,OR,0),('newc','prev','NEW CASES','OVER TIME',None,OR,0),('prev','evw','THE BATH IS','PREVALENCE',None,AQ,0),('evw','ispre','EVERYONE WHO','HAS IT RIGHT NOW',None,AQ,0),('ispre','watch','IS PREVENTION','WORKING?',None,OR,0),('watch','clin','WATCH','THE TAP',None,OR,0),
     ('clin','meas','HOW MANY','CLINICS?',None,AQ,0),('meas','num','MEASURE','THE BATH',None,AQ,0),('num','tapq','A NUMBER GOES UP?','ASK',None,RED,0),('tapq','bathq','TAP?','',None,OR,0)]
    for a,b,s1,s2,pt,ac,y in T:LB(v,t,c[a]+.03,c[b]-.03,s1,s2,pt,ac,y or 366)
    LB(v,t,c['bathq'],DUR-.42,'OR BATH?','',None,AQ,366)
    if c['says']<=t<c['those']:
        b=card(v,t-c['says'],'THE EPIDEMIC IS','GETTING WORSE',328)
        if t>c['no']:cross(v,t-c['no'],*b)
    return cuts(v,t,c,['pic','drop','water','year','look','med','but2','so','slow','some','those','inc','prev','ispre','clin','num'])
if __name__=='__main__':main('bathtub',frame,DUR,sys.argv)
