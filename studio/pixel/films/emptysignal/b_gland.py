"""milk sacs, their pipes and the swollen cushions between them: ray-marched, cut open at z0; 8 swelling levels"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptysignal')
from r3 import *
import film3 as F3,time
W,TH,SC=300,900,50.;yy,xx=np.mgrid[0:TH,0:W].astype(float)
WAL=hx('3a0c2c 641c44 90345a b85472 d87c8a eea6a2 fac8b8 fee2d0 fff2e6 ffffff');CUS=hx('300a2c 541a44 7c305e a04a78 c06a90 d88aa6 eaaaba f6c8ce fee0de fff4ee');HOT=hx('30040e 5a0814 8a101c b41e26 d43a34 ea5c46 f6825e fca884 fed0b0 ffeeda');BK=hx('100414 1c0820 2a0e2c 3a163a 4c2048')
MLK=hx('7468a0 978bbc b8aed0 d4cce0 eae4ea f8f4ee fffcf6 ffffff')
PATH=[[(70,112),(82,170),(116,232),(146,300)],[(160,78),(160,150),(153,220),(146,300)],[(238,146),(224,204),(182,256),(146,300)],[(44,268),(66,330),(106,380),(144,420)],[(256,290),(238,350),(192,398),(144,420)],[(146,300),(140,360),(144,420),(162,500),(138,592),(160,684),(140,780),(150,900)]]
def smooth(p,n):
    p=np.array(p,float);t=np.linspace(0,len(p)-1,n);q=np.stack([np.interp(t,range(len(p)),p[:,j]) for j in(0,1)],1);k=max(1,n//len(p)//2);return np.stack([gaussian_filter(np.pad(q[:,j],20,mode='reflect',reflect_type='odd'),k)[20:-20] for j in(0,1)],1)
PT=[smooth(p,26) for p in PATH[:5]]+[smooth(PATH[5],64)]
CL=[(70,112),(160,78),(238,146),(44,268),(256,290)]
SACS=[]
r=np.random.default_rng(5)
for i,(cx,cy) in enumerate(CL):
    d=PT[i][5]-PT[i][0];a0=math.atan2(d[1],d[0]);n=6
    for k in range(n):
        a=a0+math.radians(52)+math.radians(256)*k/(n-1);R_=35+r.uniform(-2,3);SACS.append((cx+R_*math.cos(a),cy+R_*math.sin(a),17.5+r.uniform(-1.5,1.5),i))
SQ=[(505,34),(596,36),(690,36),(360,30)]
def rad(i,j,s):
    """lumen radius in px along pipe i at sample j; s swelling"""
    x,y=PT[i][j]
    if i<5:u=j/25;return lp(9.5,4.6,s*ss1(u,.15,.6)) if u>.12 else 12.
    q=max(math.exp(-((y-a)/b)**2) for a,b in SQ);return lp(17.,lp(8.,2.6,q),s)
lp=lambda a,b,k:a+(b-a)*k
def ss1(x,a,b):k=min(1,max(0,(x-a)/(b-a)));return k*k*(3-2*k)
def dist2(s,extra=0.):
    d=np.full((TH,W),1e9);u=np.zeros((TH,W))
    for i,p in enumerate(PT):
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];off={0:0,1:0,2:0,3:120,4:120,5:0}[i];U=(L-L[-1]+off if i<5 else L)
        for j in range(len(p)-1):
            for w in(0,.5):
                q=p[j]*(1-w)+p[j+1]*w;x0,x1,y0,y1=max(0,int(q[0]-60)),min(W,int(q[0]+60)),max(0,int(q[1]-60)),min(TH,int(q[1]+60))
                if x1<=x0 or y1<=y0:continue
                e=np.hypot(xx[y0:y1,x0:x1]-q[0],yy[y0:y1,x0:x1]-q[1])-lp(rad(i,j,s),rad(i,j+1,s),w)-extra;k=e<d[y0:y1,x0:x1];d[y0:y1,x0:x1][k]=e[k];u[y0:y1,x0:x1][k]=lp(U[j],U[j+1],w)
    sid=np.full((TH,W),-1)
    for n,(x,y,rr,i) in enumerate(SACS):e=np.hypot(xx-x,yy-y)-rr*(1+.10*s)-extra;k=e<d;d[k]=e[k];sid[k]=n;u[k]=-260
    return d,u,sid
WT=4.6
def pack():
    d,_,_=dist2(0.,WT);d=np.clip(d,0,None);O=[];r=np.random.default_rng(2);f=d.copy();pad=60
    while True:
        k=np.minimum(f,33);m=k.max()
        if m<5.5 or len(O)>170:break
        ys,xs=np.nonzero(k>m-.6);j=r.integers(len(ys));x,y=xs[j],ys[j];O.append((x,y,m));f=np.minimum(f,np.hypot(xx-x,yy-y)-m*.93)
    return O
CU=pack();D0=dist2(0.,WT)[0];_g=gaussian_filter(D0,3);GY,GX=np.gradient(_g);_n=np.hypot(GX,GY)+1e-6;GX/=_n;GY/=_n
def build(s):
    o=S();Z=lambda x,y,z=0.:((x-150)/SC,-y/SC,z)
    o.box((0,-9,-1.5),(3.2,9.2,.3),.05,3,0,0)
    # cushions
    q=np.random.default_rng(9);ds=dist2(s,WT)[0]
    for x,y,m in CU:
        i,j=min(TH-1,max(0,int(y))),min(W-1,max(0,int(x)));dl=max(0,ds[i,j]-D0[i,j])*(D0[i,j]<m*1.35);x-=GX[i,j]*dl*.62;y-=GY[i,j]*dl*.62;g=((1+.14*s)*m+dl*.50)/SC;o.ell(Z(x,y,-.42+.10*s+q.uniform(-.05,.05)),(g*1.08,g*1.08,g*(.92+.16*s)+.12),2,1,.05)
    # the tree : walls, then carve, then cut the front away
    zc=.12;w=WT/SC;K=.10
    for i,p in enumerate(PT):
        st=1 if i<5 else 2
        for j in range(0,len(p)-st,st):o.cone(Z(*p[j]),Z(*p[j+st]),rad(i,j,s)/SC+w,rad(i,j+st,s)/SC+w,1,2,K)
    for x,y,rr,i in SACS:g=rr*(1+.10*s)/SC;o.ell(Z(x,y),(g+w,)*3,1,2,.06);o.cone(Z(x,y),Z(*CL[i]),.17+w,.20+w,1,2,.06)
    for i,p in enumerate(PT):
        st=1 if i<5 else 2
        for j in range(0,len(p)-st,st):o.cone(Z(*p[j]),Z(*p[j+st]),rad(i,j,s)/SC,rad(i,j+st,s)/SC,1,2,.03,1)
    for x,y,rr,i in SACS:g=rr*(1+.10*s)/SC;o.ell(Z(x,y),(g,)*3,1,2,.03,1);o.cone(Z(x,y),Z(*CL[i]),.15,.18,1,2,.03,1)
    o.box((0,-9,zc+2),(9,20,2),.0,1,2,0,1)
    return o
def bake(s):
    o=build(s).render(W,TH,0,-9,SC,2.4,.35);m=o['m'];n=noise(TH,W,2,4);n1=noise(TH,W,1.1,7);n9=noise(TH,W,40,3);d,u,sid=dist2(s);an=np.zeros((TH,W))
    im,M=shade(o,{1:(WAL,.34,1.02),2:(CUS,.26,.98),3:(BK,0,1.)},dz=.8,edge=.12,ol=(34,4,24),tint=np.where(m==2,.045*n+.03*n1,.02*n1));im=im.astype(float)
    ih,_=shade(o,{1:(WAL,.34,1.0),2:(HOT,.30,1.02),3:(BK,0,1.)},dz=.8,edge=.12,ol=(44,2,12),tint=np.where(m==2,.045*n+.03*n1+.03,.02*n1))
    w=np.clip(s*1.15+.18*n9,0,1);k=(np.tile(B8+.5,(TH//8+1,W//8+1))[:TH,:W]<w)&(m==2);im[k]=ih[k]
    # tiny vessels over the cushions
    v=np.abs(noise(TH,W,9,11));e=(m==2)&(v<.05)&(o['N'][...,2]>.45);im[e]=im[e]*.62+np.array([150,16,40])*.38
    lum=(m==1)&(d<-.4);rim=(m==1)&(d>=-.4)&(o['N'][...,2]>.9)
    # one layer of cells with a nucleus each around every cut wall
    for n_,(x,y,rr,i) in enumerate(SACS):
        k=rim&(sid==n_);a=np.arctan2(yy-y,xx-x)*13/(2*np.pi);f=a-np.floor(a);z=k&(f<.10);im[z]=im[z]*.55+np.array([120,30,70])*.45;z=k&(np.hypot((f-.55)*8,d-2.1)<1.5);im[z]=(112,48,132)
    k=rim&(sid<0);f=(u/7.5)%1;z=k&(f<.13);im[z]=im[z]*.6+np.array([120,30,70])*.4;z=k&(np.hypot((f-.55)*7,d-2.1)<1.5);im[z]=(112,48,132)
    # milk inside
    sh=np.clip(.30+.46*np.clip(o['N']@LK,0,1)+.022*np.clip(-d,0,10)+.03*n-.22*(d>-1.8),0,.99);ml=F3.ramp(sh,MLK,.8);tn=im.copy()
    return dict(im=np.clip(im,0,255).astype(np.uint8),lum=lum,ml=ml.astype(np.uint8),u=u.astype(np.float32),sid=sid.astype(np.int8),d=d.astype(np.float32),cus=m==2,s=s)
if __name__=='__main__':
    t=time.time();q=[float(a) for a in sys.argv[1:]]
    if q:
        L=[bake(a) for a in q];v=[]
        for a in L:b=a['im'].copy();b[a['lum']]=a['ml'][a['lum']];v.append(b)
        cv2.imwrite(D+'t/gl.png',np.concatenate(v,1)[...,::-1]);print(time.time()-t,len(CU))
    else:
        L=[]
        for i in range(8):L.append(bake(i/7));print(i,time.time()-t,flush=True)
        pickle.dump(L,open(AD+'gland.pkl','wb'),4)
