import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from man import *
import thr as TH
from thr import shade,prep
pj=lambda c,X,w=W,h=H:(lambda q:(q[...,0]*c['ppm']+w/2,h/2-q[...,1]*c['ppm'],q[...,2]))((np.asarray(X,float)-c['c'])@c['R'].T)
TH.MU=hx('1c0818 38102a 5e1c3a 88304a b04a5c cc6a70 e08c86 f0b0a0 fad0bc fff0e2');TH.RD_=hx('1a0310 3c081e 6a0f2c 98203a c23646 de5254 f27a6a fea48c ffceb4 fff0e2')
TH_={k:prep(d) for k,d in pk('thr').items()}
CR_,CK_,VS_,BN_,VW_,PR_,CE_,HD_=[pk(n) for n in('carousel','check','vessel','bench','view','props','cells','hand')];WK,ST_,GV,BED,GLS=[pk(n) for n in('work','still','give','bed','glass')]
X,Y=X_,Y_;TL=np.tile(B8+.5,(66,38))[:H,:W];INK=(14,8,22)
def ln(im,p,q,c,w=1):cv2.line(im,(int(round(p[0])),int(round(p[1]))),(int(round(q[0])),int(round(q[1]))),c,w)
def stamp(im,s,x,y,sc=1.,z=None,zb=None,al=1.,fl=False,rot=0.):
    """sprite dict or (im,m), centred; z tested against the scene depth"""
    a,m=(s['im'],s['m']) if isinstance(s,dict) else s
    if fl:a,m=a[:,::-1],m[:,::-1]
    if sc!=1. or rot:
        h,w=m.shape;n=int(math.hypot(h,w)*sc)+4 if rot else 0;hh,ww=(n,n) if rot else (max(1,int(round(h*sc))),max(1,int(round(w*sc))));A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=ww/2-w/2;A[1,2]+=hh/2-h/2;a=cv2.warpAffine(a,A,(ww,hh),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(ww,hh),flags=0)>0
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    S=(slice(y0+b0,y0+b1),slice(x0+a0,x0+a1));k=m[b0:b1,a0:a1].copy()
    if z is not None:k&=zb[S]<z
    if al<1:k&=TL[:k.shape[0],:k.shape[1]]<al
    r=im[S];r[k]=a[b0:b1,a0:a1][k]
def warp(im,tex,quad,mask=None):
    h,w=tex.shape[:2];A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(quad));a=cv2.warpPerspective(tex,A,(im.shape[1],im.shape[0]),flags=0);m=cv2.warpPerspective(np.ones((h,w),np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0
    if mask is not None:m&=mask
    im[m]=a[m]
def halo(im,x,y,r,c=(70,56,20),k=.6):
    x,y=int(x),int(y);a,b,e,f=max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r)
    if e<=a or f<=b:return
    g=1-np.hypot(X[b:f,a:e]-x,Y[b:f,a:e]-y)/r;q=TL[b:f,a:e]<g*k;s=im[b:f,a:e];s[q]=np.clip(s[q].astype(int)+c,0,255)
def motes(im,t,c=(255,232,180),n=18):
    for i in range(n):x=int((i*47+9*math.sin(t*.7+i)+t*6)%W);y=int((i*83-t*8)%H);im[y,x]=c
def tint(im,c,k):return np.clip(im*(1-k)+np.array(c)*k,0,255).astype(np.uint8)
def ring(v,x,y,r,c,w=2):cv2.circle(v,(int(x),int(y)),max(1,int(r)),INK,w+2);cv2.circle(v,(int(x),int(y)),max(1,int(r)),c,w)
NE=lambda r,i:CE_['ne'][r][int(i)%12]
CX=lambda k,r,i:CE_[k][r][int(i)%12]
def cocci(im,x,y,a,t,r=4,n=5,z=None,zb=None):
    """a chain of round bacteria"""
    for i in range(n):
        u=(i-(n-1)/2)*r*1.7;px,py=int(x+math.cos(a)*u-math.sin(a)*2.2*math.sin(i*1.1+t*5)),int(y+math.sin(a)*u+math.cos(a)*2.2*math.sin(i*1.1+t*5))
        if not(r+1<px<W-r-2 and r+1<py<H-r-2) or (z is not None and zb[py,px]>z):continue
        cv2.circle(im,(px,py),r+1,(24,10,44),-1);cv2.circle(im,(px,py),r,(150,84,206),-1);cv2.circle(im,(px-r//4,py-r//4),max(1,r//2),(204,150,244),-1);im[py-r//2,px-r//2]=(255,240,255)
def germ(im,x,y,i,t,r=15,z=None,zb=None,a=None):
    """one bacterium, a rod or a chain"""
    if i%3==2:cocci(im,x,y,(a or 0)+.35*math.sin(t*3+i),t+i,max(2,r//4),5,z,zb)
    else:stamp(im,CE_['ba'][r][int(round(((a or 0)+.28*math.sin(t*5+i*2))/(math.pi/8)))%16],x,y,z=z,zb=zb)

def ramp_(v,p):h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)].astype(np.uint8)
def ol(s):
    o=cv2.dilate(s['m'].astype(np.uint8),np.ones((3,3)))>0;b=s['im'].copy();b[o&~s['m']]=INK;return b,o
def shd(im,s,x,y,dx=6,dy=5,sc=1.,al=.55):a,m=s if isinstance(s,tuple) else (s['im'],s['m']);stamp(im,(np.zeros_like(a)+np.array([40,30,44],np.uint8),m),x+dx,y+dy,sc,al=al)
LUM=np.array([.3,.59,.11])
# ---------------------------------------------------------------- him, close
_v=cv2.GaussianBlur(VW_['im'],(0,0),2.2);OFF=ramp_(np.clip((_v@LUM)/255.,0,.99),hx('123c3c 1e5a54 2e7a70 4a9a8c 6cb8a8 92d0c4 b6e4dc d6f2ec eefaf6'));del _v
def him(t,o=0.,bulge=None,flush=0.,dy=0.,bg=None,dark=0.,**k):
    im=(OFF if bg is None else bg).copy();motes(im,t);f,m=face(t,o,**k);f=f.copy()
    if flush>0:
        M_=MN[0];b=np.tile(B8+.5,(f.shape[0]//8+1,f.shape[1]//8+1))[:f.shape[0],:f.shape[1]];g=.75*np.exp(-(((np.abs(M_.X)-36)/15)**2+((M_.Y-768)/15)**2))+.35*np.exp(-((M_.X/50)**2+((M_.Y-842)/16)**2));q=m&(b<flush*g);f[q]=np.clip(f[q]*.60+np.array([236,60,50])*.42,0,255).astype(np.uint8)
    if bulge is not None:
        M_=MN[0];cx=41*bulge;g=np.exp(-(((M_.X-cx)/13)**2+((M_.Y-750)/12)**2))*min(1,abs(bulge)*1.4);A=(M_.X-cx)*g*.62*M_.s/1000;B_=-(M_.Y-750)*g*.62*M_.s/1000;f=cv2.remap(f,(M_.xx-A).astype(np.float32),(M_.yy-B_).astype(np.float32),0);l=np.clip(g,0,1);b=np.tile(B8+.5,(f.shape[0]//8+1,f.shape[1]//8+1))[:f.shape[0],:f.shape[1]];kb=min(1,abs(bulge));rr=np.hypot((M_.X-cx)/17,(M_.Y-750)/15);sh=(-(M_.X-cx)*.45+(M_.Y-750)*.8)/14;fo=np.clip(1-rr*rr,0,1)**.7;q=m&(rr<1);f[q]=np.clip(f[q].astype(int)+np.round((sh*44+12)*fo*kb+(b-.5)*12*fo)[q][:,None].astype(int),0,255)
    ff=f[20:540,15:315];mm=m[20:540,15:315];dy=int(round(dy))
    if dy:ff=np.roll(ff,dy,0);mm=np.roll(mm,dy,0);
    if dy<0:ff[dy:]=ff[dy-1:dy];mm[dy:]=mm[dy-1:dy]
    if dy>0:ff[:dy]=ff[dy:dy+1];mm[:dy]=mm[dy:dy+1]
    e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=INK;im[mm]=ff[mm]
    if dark:im=(im*(1-dark)).astype(np.uint8)
    return im

def sore(im,t,k):
    """the soreness glows through the scarf"""
    if k<=0:return
    g=1-np.hypot((X-138)/(70+10*math.sin(t*9)),(Y-372)/46);q=(TL<g*1.1*k)&(g>0);im[q]=np.clip(im[q]*.55+np.array([255,54,44])*.52,0,255).astype(np.uint8)
    for j in range(2):
        r=(t*70+j*30)%60;a=1-r/60
        for i in range(40):
            if (i+int(t*10))%3:b=i/40*2*math.pi;x,y=int(138+math.cos(b)*(70+r)),int(372+math.sin(b)*(44+r*.6));
            else:continue
            if 2<x<W-3 and 2<y<H-3 and a>.3:im[y:y+2,x:x+2]=(255,120,90)
_f,_m=face(0.,.0,blink=False);_c=_f[90:350,25:305].copy();_c[~_m[90:350,25:305]]=(120,196,190);ICO=cv2.resize(_c,(34,34),interpolation=cv2.INTER_AREA);del _f,_c
def hud(v,t,g,hot=0.,y=26,x=11):
    """his calm face next to the number of guards left in the blood"""
    w,h=196,44;v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(12,52,54);cc=(255,96,84) if g<.3 else (255,196,80) if g<.65 else (150,236,200);v[y:y+2,x:x+w]=cc
    a=ICO.copy()
    if hot>0:a=np.clip(a*np.array([1+.12*hot,1-.18*hot,1-.18*hot]),0,255).astype(np.uint8)
    v[y+5:y+39,x+5:x+39]=a;cv2.rectangle(v,(x+4,y+4),(x+39,y+39),INK,1);txt(v,(x+46,y+7),'GUARDS IN HIS BLOOD',SK,(214,240,230));n=g*14
    for i in range(14):
        a=x+46+i*10;v[y+21:y+37,a:a+8]=(8,34,38)
        if i<n-.02 or (i==0 and g>.02):v[y+21:y+37,a:a+8]=cc;v[y+21:y+23,a:a+8]=np.minimum(255,np.array(cc)+50);v[y+27:y+32,a+2:a+6]=(94,44,140)
# ---------------------------------------------------------------- potting table and what lies on it
DP=lambda x,y,z:pj(BN_['cam'],(x,y,z))[:2]
def bench(t,dim=0.):
    im=BN_['im'].copy();motes(im,t,(255,255,240),14)
    q=((X*.7+Y*.35+t*3)%150<26)&(TL<.16);im[q]=np.clip(im[q].astype(int)+30,0,255)
    if dim:g=(im@LUM)[...,None];im=np.clip((im*(1-dim)+g*np.array([.62,.72,.98])*dim)*(1-.32*dim),0,255).astype(np.uint8)
    return im
def _lab(s,col,w=212,h=86):a=np.full((h,w,3),(246,248,250),np.uint8);txt(a,(w//2,int(h*.36)),s,VT(32),(24,30,60),'mm');a[int(h*.60):int(h*.60)+2,w//2-60:w//2+60]=(190,200,208);return a
def _box(s,txt_):
    a,m=ol(s);o=a.copy();q=np.zeros(m.shape,np.uint8);cv2.fillPoly(q,[np.round(s['quad']).astype(np.int32)],1);t_=a.copy();warp(t_,_lab(txt_,0),s['quad'],(q>0)&s['m']);k=(t_.sum(-1)<560)&(q>0);k&=~(np.arange(m.shape[0])[:,None]>s['quad'][:,1].max()-26-(np.arange(m.shape[1])[None]*0));a[k]=t_[k];return a,m
CLO=[_box(s,'CLOZAPINE') for s in PR_['cloz']];MED=[_box(s,'MEDICINE') for s in PR_['med']]
def carton(im,x,y,op=0.,sc=1.,al=1.):s=CLO[int(round(cl(op)*3))];shd(im,s,x,y,8,9,sc);stamp(im,s,x,y,sc,al=al)
HON=[ol(s) for s in PR_['honey']];TUB=ol(PR_['tube']);TUBs=ol(PR_['tubes']);TAB=[ol(s) for s in PR_['tab']];TABs=[ol(s) for s in PR_['tabs']];MAC=ol(PR_['mach']);THM=ol(PR_['therm']);PUS=ol(HD_['push']);PIN=ol(HD_['pin'])
def honey(im,x,y,i=0,sc=.86):shd(im,HON[i],x,y,12,6,sc);stamp(im,HON[i],x,y,sc)
def push(im,x,y,sc=.80):
    """fingertips at x,y"""
    stamp(im,PUS,x+(230-72)*sc,y+(150-205)*sc,sc)
def pinch(im,x,y,sc=.80):
    """tube held upright between finger and thumb, its middle at x,y"""
    hx_,hy_=x+(210-222)*sc,y-46*sc+(190-74)*sc;shd(im,TUB,x,y,14,8,sc);stamp(im,PIN,hx_,hy_,sc);stamp(im,TUB,x,y,sc*.86)
# ---------------------------------------------------------------- the glasshouse with him in it
GREY=[(lambda g:np.clip(g*np.array([.50,.58,.92])+np.array([6,8,26]),0,255).astype(np.uint8))((q['im']@LUM)[...,None]) for q in ST_]
WGR=[(lambda g:np.clip(g*np.array([.50,.58,.92])+np.array([6,8,26]),0,255).astype(np.uint8))((q['im']@LUM)[...,None]) for q in WK]
def bubble(im,x,y,s,a):
    """somebody talking, nobody there : an empty speech bubble"""
    if a<=0:return
    w,h=int(34*s),int(22*s);p=np.zeros((H,W),np.uint8);cv2.ellipse(p,(int(x),int(y)),(w,h),0,0,360,1,-1);d=1 if x<150 else -1;cv2.fillPoly(p,[np.int32([(x+d*w*.35,y+h*.6),(x+d*w*.95,y+h*1.6),(x+d*w*.75,y+h*.3)])],1);k=p>0;o=(cv2.dilate(p,np.ones((5,5)))>0)&(TL<a);im[o]=INK;k&=TL<a;im[k]=(226,232,250)
    for i in(-1,0,1):
        if a>.6:cv2.circle(im,(int(x+i*13*s),int(y)),max(2,int(3.2*s)),(70,74,130),-1)
def voices(t,u):
    q=ST_[int(t*1.1)%2] if len(ST_)>1 else ST_[0];im=GREY[int(t*1.1)%len(ST_)].copy();hx_,hy_=q['head']
    for j in range(5):
        r=170-((t*70+j*34)%170);k=(np.abs(np.hypot(X-hx_,(Y-hy_)*1.0)-r)<1.6)&(TL<.75*min(1,r/60)*(r>38));im[k]=(168,186,240)
    for i,(x,y,s) in enumerate(((52,92,1.),(236,78,1.15),(250,190,.9),(36,196,.8),(150,56,.85))):bubble(im,x+3*math.sin(t*3+i),y+3*math.cos(t*2.6+i*2),s,ss(u,.10+.17*i,.30+.17*i))
    return im
def work(t,k=1.,col=1.):
    """he waters the tomatoes; col 0..1 lets the colour back in from the left"""
    n=len(WK);i=int(round(cl(k)*(n-1)));q=WK[i];im=q['im'].copy();x,y=q['tip']
    if k>.5:
        r=np.random.default_rng(2)
        for j in range(46):
            u=(t*1.9+j/46*3+r.uniform())%1;vx=r.uniform(16,46);xx=x+4+vx*u;yy=y+r.uniform(-5,5)+20*u+96*u*u
            if yy<332 and 3<xx<W-3:im[int(yy):int(yy)+4,int(xx):int(xx)+1]=(232,250,255);im[int(yy):int(yy)+3,int(xx)+1:int(xx)+2]=(120,190,230)
    s=1.2*math.sin(t*1.3)
    q_=((X-Y*.5+s*20)%120<30)&(TL<.13)&(Y<330);im[q_]=np.clip(im[q_].astype(int)+[40,36,14],0,255)
    for j in range(4):   # two white butterflies' worth of life
        if j<2:bx,by=(60+j*150+30*math.sin(t*1.1+j*2))%W,56+j*34+10*math.sin(t*2.3+j);w=1+int(3*abs(math.sin(t*14+j)));im[int(by)-1:int(by)+2,max(2,int(bx)-w):int(bx)+w+1]=(255,252,240)
    if col<1:e=X<lp(-60,340,col)+14*np.sin(Y*.06+t*6);g=WGR[i];im[~e]=g[~e];b=np.abs(X-lp(-60,340,col)-14*np.sin(Y*.06+t*6))<4;im[b&(TL<.8)]=(255,244,190)
    motes(im,t,(255,255,230),22);return im
# ---------------------------------------------------------------- see-through (clothed) man, down to the hip bone
_g=GLS;_v=_g['v'];_h=_v.shape[0];GL_=np.zeros((_h,W,3),np.uint8);GL_[:]=ramp_(np.full((_h,W),.25)+noise(_h,W,34,4)*.07,hx('04211e 083430 0e4a44 14605a'));_m=_g['m'];GL_[_m]=ramp_(np.clip(_v*.92-.05,0,.99),hx('062a2a 0c4442 165e5a 247a72 3a988c 5cb6a8 88d0c2 bee8dc'))[_m];_e=(cv2.dilate(_m.astype(np.uint8),np.ones((3,3)))>0)&~_m;GL_[_e]=(190,255,226);GL_[_g['e']]=(40,120,108)
_k=_g['org']['m'];_q=_k&(np.tile(B8+.5,(_h//8+1,W//8+1))[:_h,:W]<.66);GL_[_q]=np.clip(_g['org']['im'][_q]*np.array([.72,.78,.72])*.9+np.array([4,40,36]),0,255).astype(np.uint8);_e=(cv2.dilate(_k.astype(np.uint8),np.ones((3,3)))>0)&~_k;GL_[_e]=(6,54,54)
for q in('lar','pel'):k=_g[q]['m'];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;GL_[o]=(6,30,30);GL_[k]=_g[q]['im'][k]
GY=lambda y:_h/2-(y-_g['cy'])*860
def path(q):
    P=[(150,GY(.72)),(151,GY(.55)),(157,GY(.38)),(150,GY(.24)),(178,GY(.19)),(206,GY(.135))];u=cl(q,0,.9999)*(len(P)-1);j=int(u);f=u-j;return (lp(P[j][0],P[j+1][0],f),lp(P[j][1],P[j+1][1],f))
def glass(t,y0,q=0.,hit=0.):
    y0=int(np.clip(y0,0,_h-H));im=GL_[y0:y0+H].copy();motes(im,t,(190,255,230))
    for i in range(12,-1,-1):
        z=max(0,q-.022*i);x,y=path(z);y-=y0
        if z<=0:continue
        if i==0:halo(im,x,y,30,(110,90,20),.8);stamp(im,TABs[int(t*10)%4],x,y)
        elif 4<y<H-4:cv2.circle(im,(int(x+3*math.sin(i*2.1)),int(y)),max(1,4-i//4),(255,236,150),-1)
    if hit>0:
        x,y=path(1.);y-=y0
        for j in range(3):
            r=10+110*max(0,hit-.10*j)
            if hit>.10*j:ring(im,x,y,r,(255,226,130))
    return im
# ---------------------------------------------------------------- the marrow carousel
_cb=CR_['b'].astype(np.int16);_cl=[l.astype(np.int16) for l in CR_['L']];_XZ=CR_['X'];CAN,DEK,GEA=[],[],[]
for j,(cx,cy,cz,cr) in enumerate(CR_['car']):
    for L_,nm in((CAN,'can'),(DEK,'deck'),(GEA,'gear')):
        m=CR_[nm][j];yy,xx=np.nonzero(m);p=_XZ[yy,xx];L_.append((yy,xx,np.arctan2(p[:,0]-cx,p[:,2]-cz),np.hypot(p[:,0]-cx,p[:,2]-cz)/cr))
RN=CR_['run'];EXIT=math.radians(45);NS=9
def carousel(t,phi,lamp=(1,1,1),full=1.,stream=1.,day=1.):
    """phi: turning angle; lamp per machine; full: share of seats taken"""
    im=_cb*lp(.52,1.,day)
    for j in range(3):im=im+_cl[j]*(lamp[j]*1.0)
    im=np.clip(im+_cl[3]*lp(.25,1.,day),0,255).astype(np.uint8)
    for j in range(3):
        yy,xx,a,r=CAN[j];k=(((a-phi*(1 if j!=1 else -1))*8/math.pi)%2)<1;s=im[yy[k],xx[k]];im[yy[k],xx[k]]=np.clip(s*np.array([1.02,.50,.44]),0,255).astype(np.uint8)
        yy,xx,a,r=DEK[j];w=((a-phi*(1 if j!=1 else -1))*NS/math.pi)%2;k=(w<.10)|(np.abs(r-.70)<.012);im[yy[k],xx[k]]=(im[yy[k],xx[k]]*.62).astype(np.uint8)
        b=CR_['bulb'][j];im[b]=(255,250,206) if lamp[j]>.5 else (120,92,86)
        if lamp[j]>.3:
            cx,cy,cz,cr=CR_['car'][j]
            for i in range(16):
                a=i*math.pi/8;x,y,z=pj(CR_['cam'],(cx+.79*cr/1.06*math.sin(a),cy+1.065*cr/1.06,cz+.79*cr/1.06*math.cos(a)))
                if math.cos(a+.24)>-.35:halo(im,x,y,int(11*cr),(90,70,16),.55*lamp[j]*(.7+.3*math.sin(t*3+i*.8)))
    r=np.random.default_rng(5);ord_=[(i*5)%NS/NS for i in range(NS)]
    for j in(2,1,0):
        cx,cy,cz,cr=CR_['car'][j];S=[];big=j==0;R_=15 if big else 8;ph=phi*(1 if j!=1 else -1)
        for i in range(NS):
            a=(i*2*math.pi/NS+ph)%(2*math.pi);pr=((a-EXIT)%(2*math.pi))/(2*math.pi) if j!=1 else ((EXIT-a)%(2*math.pi))/(2*math.pi)
            if full<=ord_[i]:continue
            kd='bl' if pr<.36 else 'bn' if pr<.68 else 'ne';x,y,z=pj(CR_['cam'],(cx+.84*cr/1.06*math.sin(a),cy+.13*cr/1.06*1.1,cz+.84*cr/1.06*math.cos(a)));S.append((z,x,y,kd,i,min(1,(full-ord_[i])*NS)))
        for z,x,y,kd,i,al in sorted(S):stamp(im,CX(kd,R_,i*3+t*3),x,y-2+1.5*math.sin(t*5+i),z=z+.10,zb=CR_['z'],al=al)
    # down the slide and into the blood
    st=2*math.pi/NS;f=((phi-EXIT)/st)%1
    for i in range(7,-1,-1):
        u=(i+f)/7.5
        if full<1 and ord_[i]>=full:continue
        if u<1:x,y,z=pj(CR_['cam'],RN[int(u*79)]+np.array([0,.06,0]));stamp(im,CX('ne',11,i*4+u*30),x,y,z=z+.30,zb=CR_['z'])
    for i in range(int(20*stream)):
        u=(t*.30+i*.381)%1;x,y,z=pj(CR_['cam'],(lp(-2.2,2.4,u),-1.86,1.75+.95*((i*.618)%1)));g=i%4==0 and full>.5;stamp(im,CX('ne',11,i+t*4) if g else CX('rb',9,i*3+t*5),x,y,z=z+.2,zb=CR_['z'])
    motes(im,t,(255,240,200));return im
def pills(im,t,a,b,jam):
    """yellow grains roll in from above and wedge under the wheel"""
    for i in range(16):
        q=(t-a-i*(b-a)/20)/.62
        if q<=0:continue
        an=-1.35+2.7*i/15;x1,y1,z1=pj(CR_['cam'],(.43*math.sin(an),.05+.04*(i%2),.43*math.cos(an)));q=min(1,q);x=lp(60+(i*53)%190,x1,q);y=lp(-20,y1,q*q)-26*math.sin(q*math.pi)*(q>.5)*0;stamp(im,TABs[(i+int(t*14)*(q<1))%4],x+(1.5*math.sin(t*60+i) if jam and q>=1 else 0),y,.86)
# ---------------------------------------------------------------- the vessel
VA=math.radians(22);VD=np.array([math.cos(VA),math.sin(VA)]);VN=np.array([-math.sin(VA),math.cos(VA)])
def vessel(t,g,sp=1.):
    """g 0..1 share of guards still alive"""
    im=VS_['im'].copy();r=np.random.default_rng(7)
    for i in range(34):
        u=(r.uniform(0,440)+t*r.uniform(60,105)*sp)%440-220;w=r.uniform(-74,74);p=np.array([150,262])+VD*u+VN*w;stamp(im,CX('rb',(9,14,19)[i%3],i*3+t*5),p[0],p[1])
    for i in range(8):
        u=((i*61+t*22)%400)-200;w=[-44,30,-8,56,-60,14,44,-26][i];p=np.array([150,262])+VD*u+VN*w;a=cl(g*8-[5,1,7,3,0,6,2,4][i])
        if a>0:halo(im,p[0],p[1],34,(60,40,40),.5*a);stamp(im,CX('ne',20,i*3+t*4),p[0],p[1],lp(.7,1.,a),al=max(.14,a))
        if a<1:
            for j in range(22):
                if (j+int(t*4))%2:b=j/22*2*math.pi;ln(im,(p[0]+20*math.cos(b),p[1]+20*math.sin(b)),(p[0]+20*math.cos(b+.2),p[1]+20*math.sin(b+.2)),(255,226,214),1)
    motes(im,t,(255,210,190));return im
# ---------------------------------------------------------------- his throat, close to one tonsil
THP=(226,262)
def throat(t,u,red=.0):
    d=TH_[(0,1,0,2)[int(t*2.2)%4]];im=shade(d,t,4+1.2*math.sin(t*2.1),1+math.sin(t*2.7),1.,30,(red,red),.42);x1,y1=THP
    if u<0:return im
    if u<1:x=lp(50,x1,u)+16*math.sin(u*9);y=lp(110,y1,u*u);q=(np.hypot((X-x1)/(8+26*u),(Y-y1-14)/(3+8*u))<1)&(TL<.6);im[q]=im[q]//2;stamp(im,CE_['ba'][26][int(t*7)%16],x,y)
    else:
        w=u-1;stamp(im,CE_['ba'][26][1+int(1.2*math.sin(t*6))],x1,y1+4*math.exp(-w*3)*math.sin(w*20))
        if w<1.:ring(im,x1,y1+8,10+90*w,(255,220,170))
    return im
# ---------------------------------------------------------------- the checkpoint
CKQ=CK_[0]['sign'];GCAM=CK_[0]['cam']
_sg=np.zeros((44,140,3),np.uint8);_sg[:]=(22,104,92);cv2.rectangle(_sg,(2,2),(137,41),(222,240,226),1);txt(_sg,(70,23),'THROAT',VT(32),(255,250,232),'mm')
for q in CK_:
    a=q['im'].copy();warp(a,_sg,q['sign']);x0,x1=int(q['sign'][:,0].min()),int(q['sign'][:,0].max());q['im']=a;q['im'][q['sky']]=(18,60,66)
def gate(t,op,germs=0,guard=0.,back=0.,near=0.):
    """op 0 barrier down .. 1 up; germs: list of road positions; guard: how solid he is"""
    q=CK_[int(round(cl(op)*(len(CK_)-1)))];im=q['im'].copy();P=[]
    gx,gy,gz=pj(GCAM,(-.66+.10*near,.24,-.72+.70*near))
    if guard<1:
        for j in range(22):
            if (j+int(t*5))%2:b=j/22*2*math.pi;ln(im,(gx+23*math.cos(b),gy+23*math.sin(b)),(gx+23*math.cos(b+.2),gy+23*math.sin(b+.2)),(255,250,220),2)
    for i,x in enumerate(germs or ()):
        z=(.10,-.16,.18,-.04)[i%4];P.append((pj(GCAM,(x,.17+.05*abs(math.sin(t*9+i)),z)),i))
    for (x,y,z),i in sorted(P,key=lambda a:a[0][2]):
        q_=(np.hypot((X-x)/17,(Y-y-13)/6)<1)&(TL<.5);im[q_]=im[q_]*2//3;stamp(im,CE_['ba'][17][(1+int(round(1.4*math.sin(t*8+i))))%16],x,y,z=z+.24,zb=q['z'])
    if guard>0:halo(im,gx,gy,44,(60,54,30),.6*guard);q_=(np.hypot((X-gx)/24,(Y-gy-24)/8)<1)&(TL<.5*guard);im[q_]=im[q_]*2//3;stamp(im,CX('ne',28,t*2),gx,gy+1.6*math.sin(t*5),al=guard)
    motes(im,t,(255,240,210));return im
# ---------------------------------------------------------------- fever down, guards still gone
CB_=bgd('0c2c34 124048 1a565c 247070 388c86',14,(90,200,150)).astype(np.uint8)
def cooled(t,k,u):
    im=CB_.copy();motes(im,t,(190,240,226));x,y=82,250;shd(im,THM,x,y,9,7,.98);stamp(im,THM,x,y,.98);y1,y0=y+112,y-138;h=lp(.90,.34,k);top=int(lp(y1,y0,h));w=7;im[top:y1+10,x-w:x+w+1]=(224,44,52);im[top:y1+10,x-w:x-w+3]=(255,130,120);im[top:top+3,x-w:x+w+1]=(255,170,150)
    for i in range(12):yy=int(lp(y1-6,y0,i/11));im[yy:yy+2,x+9:x+(17 if i%3==0 else 13)]=(20,50,80)
    if k<1:
        for i in range(8):u_=(t*.8+i/8)%1;xx=int(x+(i%2*2-1)*(28+6*math.sin(i*3)));yy=int(lp(110,330,u_));im[yy:yy+10,xx:xx+2]=(150,226,240)
    txt(im,(82,62),'FEVER',VT(32),(255,226,206),'mm');txt(im,(212,62),'GUARDS',VT(32),(206,250,232),'mm')
    # a rack made for guards : every place empty
    for r_ in range(5):
        for c in range(2):
            cx,cy=184+c*56,108+r_*54;cv2.circle(im,(cx+3,cy+4),25,(6,24,30),-1);cv2.circle(im,(cx,cy),25,INK,-1);cv2.circle(im,(cx,cy),24,(28,86,88),-1);cv2.circle(im,(cx+2,cy+2),21,(14,52,58),-1)
            for j in range(18):
                if (j+int(t*4))%2:b=j/18*2*math.pi;ln(im,(cx+17*math.cos(b),cy+17*math.sin(b)),(cx+17*math.cos(b+.22),cy+17*math.sin(b+.22)),(214,240,226),1)
    return im
# ---------------------------------------------------------------- the counting machine
LBK=ramp_(np.clip((cv2.GaussianBlur(VW_['im'],(0,0),4)@LUM)/255.*.9,0,.99),hx('123c3c 1e5a54 2e7a70 4a9a8c 6cb8a8 92d0c4 b6e4dc'));LBK[396:]=ramp_(np.clip(.72-.3*(Y[396:]-396)/124+.03*noise(124,W,3,2),0,.99),hx('5a6c74 7c9098 9cb0b4 bccccc d8e4e0 eef6f2'));LBK[394:397]=INK
def screen(t,u,low):
    a=np.zeros((100,224,3),np.uint8);a[:]=(8,36,40);a[::4]=(10,44,48);r=np.random.default_rng(3)
    if u>0:
        for i in range(24):x=(r.uniform(0,224)+t*18)%240-8;y=r.uniform(10,66);stamp(a,CX('rb',6,i*3+t*4),x,y)
        for i in range(1):
            x=(120+t*18)%240-8;stamp(a,CX('ne',8,t*3),x,38);cv2.rectangle(a,(int(x)-12,26),(int(x)+12,50),(255,240,150),1)
        s=int((t*90)%224);a[2:72,s:s+2]=(150,255,220)
    a[74:]=(6,24,28);stamp(a,CX('ne',11,0),78,87);n=int(lp(0,1.,u)>0.9)
    for i in range(12):a[81:93,96+i*10:104+i*10]=(255,96,84) if i<n else (20,62,64)
    if low>0:cv2.rectangle(a,(42,14),(182,60),(150,18,34),-1);cv2.rectangle(a,(42,14),(182,60),(255,190,170),2);txt(a,(112,38),'TOO LOW',VT(32),(255,240,226),'mm')
    return a
def machine(t,q,u,low=0.):
    """q: the tube goes into its port; u: reading"""
    im=LBK.copy();motes(im,t);x,y=150,254;shd(im,MAC,x,y,10,8);stamp(im,MAC,x,y);s=PR_['mach'];a=im.copy();warp(a,screen(t,u,low),s['quad']+np.array([x-145,y-145]));sc=np.zeros((H,W),bool);m=s['scr'];sc[y-145:y+145,x-145:x+145]=m;im[sc]=a[sc]
    px_,py_=s['port']+np.array([x-145,y-145]);yy=lp(-120,py_-34,1-(1-cl(q/.6))**3) if q<.6 else lp(py_-34,py_+40,ss(q,.6,1.));T_=ol(PR_['tube']) if 0 else TUB;cut=int(py_+6);b=im.copy();stamp(b,T_,px_,yy,.62)
    if q<.6:im=b
    else:im[:cut]=b[:cut];cv2.ellipse(im,(int(px_),cut),(22,6),0,0,180,(8,10,20),4)
    if u>0:x_,y_=int(px_-64),int(py_);halo(im,x_,y_,22,(40,120,60),.6*(.6+.4*math.sin(t*5)))
    return im
def tag(im,x,y,s,col=(208,36,50),rot=0):a=np.zeros((46,112,3),np.uint8);a[:]=col;a[2:4,2:-2]=(255,150,140);cv2.rectangle(a,(0,0),(111,45),INK,2);txt(a,(56,24),s,VT(48),(255,248,236),'mm');stamp(im,(a,np.ones(a.shape[:2],bool)),x,y,rot=rot)
# ---------------------------------------------------------------- people : doctor, ward ; weekly chart
def chart(w,h,n,small=True):
    a=np.full((h,w,3),(250,250,244),np.uint8);a[:int(h*.2)]=(22,116,100);c,r=4,2
    for i in range(c*r):
        x0=int((i%c+.5)*w/c);y0=int(h*.2+(i//c+.5)*h*.8/r);cv2.rectangle(a,(x0-int(w/c*.4),y0-int(h*.17)),(x0+int(w/c*.4),y0+int(h*.17)),(200,212,210),1)
        if i<n:cv2.line(a,(x0-6,y0),(x0-1,y0+6),(20,150,110),3);cv2.line(a,(x0-1,y0+6),(x0+8,y0-7),(20,150,110),3)
    return a
_ch=chart(210,124,3);_ch[:25]=(22,116,100);txt(_ch,(105,13),'BLOOD TESTS',SK,(240,250,244),'mm');
GVI=[]
for q in GV:
    a=q['im'].copy();b=a.copy();warp(b,_ch,q['board']);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[np.round(q['board']).astype(np.int32)],1);k=(k>0)&(a.sum(-1)>640);a[k]=(b[k]*.94).astype(np.uint8);GVI.append(a)
def give(t,k):im=GVI[int(round(cl(k)*(len(GVI)-1)))].copy();motes(im,t,(255,250,230));return im
BDI=np.clip(BED['f']*1.+BED['s']*.8,0,255).astype(np.uint8);BL=np.asarray(BED['line']);MCD=BED['mlcd']
def ward(t):
    im=BDI.copy();q=BED['lcd'];w,h=88,54;s=np.zeros((h,w,3),np.uint8);s[:]=(6,34,38);xs=np.arange(3,w-3);yy=(h*.40-9*np.exp(-(((xs-t*46)%40-20)/2.)**2)+3*np.exp(-(((xs-t*46)%40-28)/4.)**2)).astype(int);cv2.polylines(s,[np.stack([xs,yy],1).astype(np.int32)],False,(130,250,190),1);yy=(h*.75+4*np.sin((xs-t*30)*.22)).astype(int);cv2.polylines(s,[np.stack([xs,yy],1).astype(np.int32)],False,(255,210,110),1);k=im.copy();warp(k,s,q);im[MCD]=k[MCD]
    for i in range(12):
        u=(t*.42+i/12)%1;p=BL[int(u*39)];
        if 3<p[0]<W-3 and 3<p[1]<H-3:cv2.circle(im,(int(p[0]),int(p[1])),3,(10,60,70),-1);cv2.circle(im,(int(p[0]),int(p[1])),2,(150,246,236),-1)
    motes(im,t);return im
def weeks(t,n,tn):
    """one tube for every week of the start"""
    im=bench(t);x0,y0,w,h=48,84,204,244;q=slice(y0+7,y0+h+7),slice(x0+8,x0+w+8);im[q]=(im[q]*.55).astype(np.uint8);im[y0-2:y0+h+2,x0-2:x0+w+2]=INK;im[y0:y0+h,x0:x0+w]=(250,249,240);im[y0:y0+42,x0:x0+w]=(22,116,100);im[y0:y0+3,x0:x0+w]=(120,210,180);txt(im,(x0+w//2,y0+23),'EVERY WEEK',VT(32),(255,252,236),'mm')
    for i in range(7):cx=x0+15+i*29;cv2.rectangle(im,(cx-3,y0-12),(cx+3,y0+8),INK,-1);cv2.rectangle(im,(cx-2,y0-11),(cx+2,y0+7),(190,206,210),-1)
    for i in range(8):
        cx,cy=x0+27+(i%4)*50,y0+93+(i//4)*100;cv2.rectangle(im,(cx-23,cy-46),(cx+23,cy+46),(196,208,204),1)
        if i<n and t>tn(i):
            k=ss(t,tn(i),tn(i)+.12);stamp(im,TUBs,cx-5,cy-4-22*(1-k),.64)
            if t>tn(i)+.08:
                for th,c in((8,INK),(5,(30,176,120))):cv2.line(im,(cx+3,cy+30),(cx+9,cy+38),c,th);cv2.line(im,(cx+9,cy+38),(cx+21,cy+20),c,th)
    return im
if __name__=='__main__':
    a=bench(1);honey(a,150,250);push(a,226,262);b=bench(1);pinch(b,140,230);c=bench(1,.5);[ (shd(c,m,x,y,8,9,.62),stamp(c,m,x,y,.62)) for m,x,y in((MED[0],96,190),(MED[1],196,300))];d=bench(1);carton(d,150,250,.7,.98)
    s=him(1,.0,eye=(.2,.2),worry=1.);sore(s,1.,1.);cz=carousel(1,1.);pills(cz,9.,1.,2.,1)
    o=[him(1.,0.),s,a,b,c,d,voices(1,1.),work(1.,1.,.5),glass(1,560,1.,.3),cz,carousel(1,2.,(0,0,0),.0,.6,0.),vessel(1,1.),vessel(1,.2),throat(1,1.2),gate(1,1.,[-1.6,-.6,.8]),gate(1,0.,[-1.6],1.),cooled(1,.6,0),machine(1,1.,1.,0),machine(1,.4,0.),machine(1,1.,1.,1),give(1,0),give(1,1),ward(1),weeks(9,8,lambda i:i*.1)]
    cv2.imwrite(D_+'t/scen.png',np.concatenate([np.concatenate(o[i:i+8],1) for i in(0,8,16)],0)[...,::-1])
