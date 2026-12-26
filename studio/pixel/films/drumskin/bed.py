"""the bedroom at midnight: bed, quilt, bedside table with the drawer, lamp, clock, moonlit window. ppm 320, 440x600"""
from boy5 import *
T_='t' in sys.argv;AO=5 if T_ else 18
BW,BHH=480,600
WC5=camera(-5,12,380,(.16,.27,0))
MT=-.055;ZW5=-.44;NX=.60;NY=.02   # mattress top, wall, bedside table centre and top
def W1(n,o):pickle.dump(o,open(HERE+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def bwalls():
    P=[(BX(-1.2,1.6,-.9,1.6,ZW5-.06,ZW5),None,Q['nwall'],'wall','wall'),(BX(-1.2,1.6,-.72,-.66,ZW5-.06,1.6),None,Q['pine'],'wood','floor')]
    P.append((cat(BX(-.40,.36,-.5,.27,ZW5+.02,ZW5+.07),BX(-.45,-.39,-.6,.34,ZW5+.01,ZW5+.09),BX(.34,.40,-.6,.34,ZW5+.01,ZW5+.09),BX(-.45,.40,.25,.30,ZW5+.01,ZW5+.085)),None,Q['pine'],'wood','head'))
    # window left, high up
    x0,x1,y0,y1=-.62,-.16,.56,1.12;P.append((cat(BX(x0-.03,x1+.03,y0-.045,y0,ZW5,ZW5+.05),BX(x0-.03,x1+.03,y1,y1+.03,ZW5,ZW5+.03),BX(x0-.03,x0,y0,y1,ZW5,ZW5+.03),BX(x1,x1+.03,y0,y1,ZW5,ZW5+.03),BX((x0+x1)/2-.010,(x0+x1)/2+.010,y0,y1,ZW5,ZW5+.02),BX(x0,x1,(y0+y1)/2-.010,(y0+y1)/2+.010,ZW5,ZW5+.02)),None,Q['white'],'x','win'))
    P.append((BX(x0,x1,y0,y1,ZW5,ZW5+.004),None,Q['sky'],'x','pane'))
    # clock
    cx,cy=.31,.80;P.append((cyl((cx,cy,ZW5),(cx,cy,ZW5+.045),.150,60),None,Q['red'],'gloss','clock'));P.append((cyl((cx,cy,ZW5+.045),(cx,cy,ZW5+.048),.126,60),None,Q['white'],'flatc','cface'))
    return P
def matt():return [(rbox(-.38,.38,MT-.20,MT,-.36,1.02,.05,6),None,Q['white'],'cloth','matt'),(rbox(-.41,.41,MT-.40,MT-.18,-.37,1.05,.02,3),None,Q['pine'],'wood','frame')]
def pillow(x=0.,y=.045,z=-.30,tilt=-28):
    g=np.linspace(-1,1,40)
    def f(s):
        def h(u,v):a,b=u*2-1,v*2-1;q=(max(0,1-abs(a)**3.2)*max(0,1-abs(b)**2.6))**.45;return (a*.27*(1-.10*b*b),s*.085*q+.006*math.sin(a*7+b*4)*q,b*.17*(1-.08*a*a))
        return grid(h,40,30)
    m=cat(f(1),f(-1));R0=np.array([[1,0,0],[0,math.cos(math.radians(tilt)),-math.sin(math.radians(tilt))],[0,math.sin(math.radians(tilt)),math.cos(math.radians(tilt))]]);v=m.vertices.copy();return (trimesh.Trimesh(v@R0.T*np.array([1,1,1])+np.array([x,MT+y+.02,z]),m.faces,process=False),np.asarray(v),Q['white'],'cloth','pil')
def quilt(z0=.05,rise=1.,x1=.52,legs=(.085,-.085),z1=1.30,flat_=0.,edge=.018,body=None):
    """height field: legs under it, falls over both bed sides"""
    r=np.random.default_rng(3)
    def f(u,v):
        z=z0+(z1-z0)*u;x=(v*2-1)*.52;ax=abs(x);h=0
        for lx in legs:h=max(h,.105*rise*math.exp(-((x-lx)/.075)**2)*(1 if z<.42 else max(.35,1-(z-.42)/.35)))
        if body:h=max(h,body(x,z))
        w=.010*math.sin(z*23+x*9)*math.exp(-(ax/.4)**4)+.008*math.sin(x*31-z*11);y=MT+.030+h+w+edge*math.exp(-((z-z0)/.035)**2)
        if z>1.0:kz=min(1,(z-1.0)/.30);y=y-.30*kz;z=1.0+.06*math.sin(min(1,kz*1.7)*1.57)+.010*math.sin(x*26)*kz
        if ax>.39:k=(ax-.39)/.13;y=min(y,lp(y,MT-.30,k**1.0));x=math.copysign(.39+.055*math.sin(min(1,k*1.6)*1.57)+.012*math.sin(z*28)*k,x)
        if u<.001:y-=.02
        return (x,y,z)
    m=grid(f,110,130);uv=np.array([[(v*2-1)*.52,0,z0+(z1-z0)*u] for u in np.linspace(0,1,110) for v in np.linspace(0,1,130)]);return (m,uv,Q['quilt'],'cloth','quilt')
def fold(z0=.05):
    """turned-back sheet edge"""
    f=lambda u,v:((v*2-1)*.41,MT+.060+.030*math.sin(u*3.14)+.010*math.sin(v*40)*.4+.075*sum(math.exp(-(((v*2-1)*.41-l)/.075)**2) for l in(.085,-.085)),z0-.035+.10*u);m=grid(f,14,70);return (m,None,Q['white'],'cloth','fold')
def table(op=0.,lampon=True):
    """bedside table; drawer pulled out by op (m)"""
    x0,x1=NX-.17,NX+.17;zb,zf=-.40,-.04;P=[(cat(rbox(x0-.015,x1+.015,NY-.028,NY,zb,zf+.02,.008,4),BX(x0,x0+.02,NY-.60,NY-.028,zb,zf),BX(x1-.02,x1,NY-.60,NY-.028,zb,zf),BX(x0,x1,NY-.60,NY-.03,zb,zb+.02),BX(x0,x1,NY-.225,NY-.205,zb,zf),BX(x0,x1,NY-.60,NY-.55,zb,zf-.01)),None,Q['pine'],'wood','table')]
    P.append((cat(BX(x0+.022,x1-.022,NY-.200,NY-.034,zf-.012+op,zf+.012+op),BX(x0+.03,x0+.042,NY-.195,NY-.07,zb+.03+op,zf+op),BX(x1-.042,x1-.03,NY-.195,NY-.07,zb+.03+op,zf+op),BX(x0+.03,x1-.03,NY-.195,NY-.185,zb+.03+op,zf+op),BX(x0+.03,x1-.03,NY-.195,NY-.07,zb+.03+op,zb+.04+op)),None,Q['teal'],'wood','drawer'))
    P.append((cat(ball((NX,NY-.115,zf+.030+op),(.019,.019,.016)),cyl((NX,NY-.115,zf+.01+op),(NX,NY-.115,zf+.03+op),.008)),None,Q['must'],'gloss','knob'))
    P.append((BX(x0+.022,x1-.022,NY-.54,NY-.235,zf-.012,zf+.008),None,Q['teal'],'wood','drawer2'));P.append((ball((NX,NY-.38,zf+.022),(.019,.019,.016)),None,Q['must'],'gloss','knob2'));return P
def lampm(x=NX+.05,z=-.24):
    th=np.linspace(0,2*np.pi,48,endpoint=False);b=loft([np.stack([x+q*np.sin(th),np.full(48,NY+y),z+q*np.cos(th)],1) for q,y in((.055,0),(.058,.012),(.030,.03),(.040,.07),(.030,.115),(.010,.13),(.010,.17))]);s=loft([np.stack([x+q*np.sin(th),np.full(48,NY+y),z+q*np.cos(th)],1) for q,y in((.115,.155),(.068,.31))]);return [(b,None,Q['coral'],'gloss','lbase'),(s,None,Q['moon'],'flatc','shade')]
LX,LY,LZ=NX+.05,NY+.22,-.10
B5=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def quiltpaint(d):
    nm=np.array(d['names']+[''])[d['pid']];A=d['A'];im=d['im'];h,w=nm.shape;b=B5(h,w);k=(nm=='quilt')&~d['e']
    if not k.any():return d
    v=.07+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];g=.135;i=np.floor(A[...,0]/g).astype(int);j=np.floor(A[...,2]/g).astype(int);u=A[...,0]/g-i-.5;q=A[...,2]/g-j-.5;s=(i*3+j*5)%4
    for n,p in enumerate(('quilt','must','white','grass')):m=k&(s==n);im[m]=Q[p][np.clip(np.floor(np.clip(v+(.04 if p!='white' else .1),0,.999)*11+b*.8),0,10).astype(int)][m]
    st=k&(np.maximum(np.abs(u),np.abs(q))>.455);im[st]=(im[st]*.62).astype(np.uint8);r=np.hypot(u,q)
    a=np.arctan2(u,q);star=r<.33*(.45+.55*np.abs(((a/(2*np.pi)*5)%1)-.5)*2);m=k&(s==0)&star;im[m]=np.clip(im[m]*.35+np.array([255,236,200])*.65,0,255);m=k&(s==3)&(r<.27)&~(np.hypot(u-.12,q+.06)<.22);im[m]=np.clip(im[m]*.35+np.array([252,220,110])*.65,0,255);m=k&(s==1)&(((u+q)*4%1)<.42);im[m]=(im[m]*.70).astype(np.uint8);m=k&(s==2)&star;im[m]=np.clip(im[m]*.3+np.array([60,110,190])*.7,0,255);return d
def night(d,k=1.,lampk=1.):
    """blue night, warm pool of the lamp"""
    X=d['X'];h,w=d['m'].shape;im=d['im'].astype(float);nm=np.array(d['names']+[''])[d['pid']];m=nm=='wall'
    if m.any():                                      # glow stars on the wall
        r=np.random.default_rng(12)
        for i in range(44):
            sx,sy,s=r.uniform(-.75,1.05),r.uniform(.30,1.25),r.uniform(.010,.022);u,v=X[...,0]-sx,X[...,1]-sy;q=np.hypot(u,v)
            if (-.70<sx<-.08 and .48<sy<1.2) or math.hypot(sx-.31,sy-.80)<.19:continue
            a=np.arctan2(u,v);z=m&(q<s*(.45+.55*np.abs(((a/(2*np.pi)*5)%1)-.5)*2));im[z]=np.array([196,220,130])
    p=nm=='pane'
    if p.any():
        u,v=(X[...,0]+.39)/.23,(X[...,1]-.84)/.28;sk=hx('0a1038 101a50 1a2a70 2c4294 4a62b4');im[p]=sk[np.clip((2.4-1.6*v+B5(h,w)).astype(int),0,4)][p];z=p&(np.hypot((X[...,0]+.28),(X[...,1]-.98))<.060)&~(np.hypot((X[...,0]+.255),(X[...,1]-.995))<.050);im[z]=(255,246,206)
        r=np.random.default_rng(2)
        for i in range(16):q=proj_(d,np.array([r.uniform(-.6,-.18),r.uniform(.6,1.1),ZW5]));y_,x_=int(q[1]),int(q[0]);
    im=im*np.array([.66,.70,.98])
    dd=np.sqrt((X[...,0]-LX)**2+((X[...,1]-LY)*.9)**2+((X[...,2]-LZ)*.9)**2);g=np.clip(1.12-dd/1.05,0,1)*d['m']*lampk;g=np.floor(g*7+B5(h,w)+.5)/7;im=im*(1+g[...,None]*np.array([.95,.58,.02]))+g[...,None]*np.array([30,16,0]);z=nm=='shade';im[z]=np.clip(im[z]*.4+np.array([255,226,150])*.72,0,255)
    d['im']=im.clip(0,255).astype(np.uint8);return d
def proj_(d,X):return proj(WC5,X,BW,BHH)
def go(parts,cam,w=BW,h=BHH,f=None,aon=None,edge=.014,**k):return night(quiltpaint(shot5(parts,cam,w,h,f=f,aon=aon or AO,edge=edge,**k)))
SITB=dict(sc=.60,sx=.86,rroot=(0,0,0),root=(0,.022,0),hipL=(-84,0,-6),hipR=(-84,0,6),knL=(4,0,0),knR=(4,0,0),waist=(4,0,0),neck=(4,0,0),shL=(-24,0,-10),shR=(-24,0,10),elL=(-50,-30,0),elR=(-50,30,0))
