"""lumbar spine in the shared body frame, standing on the REAL sacrum (HRA). section coords: y up, z front.
state: S=dict(age=[..5],bul=[..5] mm,her=[..5] mm) ; index 0..4 = L1/2, L2/3, L3/4, L4/5, L5/S1. a 6th/7th fixed disc sits above."""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.ndimage import distance_transform_edt as edt
D='/home/claude/px/vid/horsetail/';X0=.004
ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
NV=10 # vertebra list from below: 0=L5 ..4=L1, 5=T12, 6=T11, 7=T10
TH=np.radians([26,12,2,-5,-9,-11,-11,-10,-8,-5]);S1=(np.array([.138,-.0130]),np.radians(42.5))
AP=np.array([.0172,.0175,.0174,.0170,.0166,.0160,.0154,.0150,.0146,.0142]);HB=np.array([.0270,.0275,.0275,.0270,.0260,.0250,.0235,.0225,.0215,.0210])
WB=np.array([.10,.03,0,-.02,-.03,-.04,-.04,-.04,-.04,-.04])
DH=np.array([.0108,.0120,.0112,.0104,.0094,.0080,.0066,.0060,.0056,.0052])                     # disc below vertebra i
def st(age=(0,0,0,0,0),bul=(0,0,0,0,0),her=(0,0,0,0,0),sq=0.):return dict(age=tuple(age),bul=tuple(bul),her=tuple(her),sq=sq)
YOUNG=st()
def fr(th):return np.array([np.cos(th),np.sin(th)]),np.array([-np.sin(th),np.cos(th)])
def build(S):
    """vertebra frames (c,th) and disc frames, stacked up from the sacrum"""
    age=list(S['age'][::-1])+[.05]*5;bul=list(S['bul'][::-1])+[0]*5;her=list(S['her'][::-1])+[0]*5;fl=age if S.get('fl') is None else list(S['fl'][::-1])+[.05]*5
    p,th=S1[0].copy(),S1[1];V=[];Q=[]
    for i in range(NV):
        h=DH[i]*(1-.50*fl[i])*(1-S.get('sq',0.));tm=(th+TH[i])/2;n,t=fr(tm);w=(th-TH[i])/2                 # wedge: open in front
        q=p+n*h;Q.append(dict(c=(p+q)/2,th=tm,h=h,w=np.tan(w),A=AP[i]*1.0,age=age[i],bul=bul[i]*1e-3+.004*max(0,S.get('sq',0.)),her=her[i]*1e-3))
        n,t=fr(TH[i]);c=q+n*HB[i]/2;V.append(dict(c=c,th=TH[i],H=HB[i],A=AP[i],w=WB[i],i=i));p=c+n*HB[i]/2;th=TH[i]
    return V,Q
def loc(f,y,z):
    n,t=fr(f['th']);dy,dz=y-f['c'][0],z-f['c'][1];return dy*t[0]+dz*t[1],dy*n[0]+dz*n[1]     # a (front +), b (up +)
# ---- real outlines at the midline
def _sec(f,rx):
    o=[]
    for n,m in load(f'hra/{f}.glb'):
        if re.search(rx,n):o.append(trimesh.intersections.mesh_plane(m,[1,0,0],[X0,0,0]))
    return np.concatenate(o)
G=.0004;GY0,GZ0,GN=-.06,-.17,(1400,900)                                              # raster for real outlines
def _mask():
    f=D+'a/outl.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    def fill(sg):
        im=np.zeros(GN,np.uint8);q=np.round((sg[...,[1,2]]-[GY0,GZ0])/G).astype(int)
        for a,b in q:cv2.line(im,(int(a[1]),int(a[0])),(int(b[1]),int(b[0])),1,1)
        im=cv2.morphologyEx(im,cv2.MORPH_CLOSE,np.ones((5,5)));ff=im.copy();cv2.floodFill(ff,None,(0,0),2);return ff!=2
    sac=fill(_sec('pelvis','sacrum'));coc=fill(_sec('pelvis','coccyx'));skin=fill(_sec('skinm','.'))
    s=sac|coc;sd=lambda m:((edt(m)-edt(~m))*G).astype(np.float32);o=dict(sac=sd(s),skin=sd(skin));pickle.dump(o,open(f,'wb'));return o
OUTL=_mask()
def look(k,y,z):
    i=np.clip(((y-GY0)/G),0,GN[0]-1).astype(np.float32);j=np.clip(((z-GZ0)/G),0,GN[1]-1).astype(np.float32);sh=i.shape;r=cv2.remap(OUTL[k],j.reshape(1,-1) if j.size<30000 else j.reshape(sh[0],-1),i.reshape(1,-1) if i.size<30000 else i.reshape(sh[0],-1),1);return r.reshape(sh)
# ---- canal centre line : runs behind the bodies, into the sacral canal (real)
def canal(V):
    P=[]
    for f in V[::-1]:
        n,t=fr(f['th'])
        for b in(.5,-.5):P.append(f['c']-t*(f['A']+.0098)+n*b*f['H'])
    P+=[np.array([.150,-.0365]),np.array([.136,-.0475]),np.array([.118,-.0655]),np.array([.098,-.0860])];P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];from scipy.interpolate import CubicSpline
    k=np.r_[True,np.diff(d)>.004];c=CubicSpline(d[k],P[k]);u=np.linspace(0,d[-1],220);C=np.stack([gaussian_filter(c(u)[:,i],4,mode='nearest') for i in(0,1)],1);return C
def dcan(C,y,z):
    """signed offset (front +) and path position of points against the canal line"""
    T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);from scipy.spatial import cKDTree
    q=np.stack([y.ravel(),z.ravel()],1);_,i=cKDTree(C).query(q);d=q-C[i];nx=np.stack([-T[i][:,1],T[i][:,0]],1);o=(d*nx).sum(1);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];s=l[i]+(d*T[i]).sum(1);return -o.reshape(y.shape),s.reshape(y.shape),l[-1]
# labels
BG,FAT,MUS,LIG,FLA,CSF,DUR,ROOT,CORD,ANN,NUC,CORT,CANC,SKN,EPF,CLEFT,BELLY,VES,RB,RG,RV=range(21)
def section(S,y,z,px=.0002,wide=True):
    """labels and shade 0..1 for every point; px = metres per pixel (thin lines never vanish)"""
    V,Q=build(S);sh=y.shape;L=np.full(sh,BG,np.int8);v=np.full(sh,.5);P3=np.stack([y,z,0*y],-1);n1=vn(P3,260,3);n2=vn(P3,900,5);n3=vn(P3,90,8)
    def put(k,lab,val):
        k=np.broadcast_to(k,sh);L[k]=lab;v[k]=np.broadcast_to(val,sh)[k]
    if wide:
        sk=look('skin',y,z);ins=sk>0;put(ins,FAT,.55+.10*n1+.08*n3)
    C=canal(V);o,s,Ltot=dcan(C,y,z)
    onp=(s>0)&(s<Ltot)
    if wide:
        bl=np.sin(z*210+2.2*n3+y*40)+np.sin(y*190+2.0*vn(P3,60,2));put(ins&(o>.022)&(y>.02),BELLY,.46+.20*np.tanh(bl*1.6)-.22*(np.abs(bl)<.16)+.05*n1);put(ins&(o>.0445)&(o<.062)&(s<Ltot*.68)&(y>.17),VES,.5+.2*np.cos((o-.053)/.0088*1.6))
    # stuff between the spinous processes, and the ligament behind the tips
    post=(o<-.006)&(o>-.046)&onp&(s<Ltot-.045);put(post,MUS,.45+.16*np.sin((o*1.2+s)*2600+2*n1)+.07*n2)
    put((np.abs(o+.0475)<.0018+px)&onp&(s<Ltot-.05),LIG,.6+.1*n2)
    put((o<-.0070)&(o>-.0130)&onp&(s<Ltot-.04),EPF,.6+.10*n1)
    put((np.abs(o+.0135)<.0016+px*.5)&onp&(s<Ltot-.045),FLA,.55+.12*np.sin(s*5200))
    # canal
    cw=.0072;her=np.zeros(sh)
    for f in Q:
        a,b=loc(f,y,z)
    k=(np.abs(o)<cw+.0011)&(s<Ltot-.012)&(s>-.001);put(k,EPF,.5+.1*n1);w=np.where(s>Ltot-.045,cw*np.clip((Ltot-.012-s)/.033,0,1)**.6,cw);put((np.abs(o)<w)&(s>-.001),CSF,.45+.10*np.sin(s*420+o*300)+.06*n1);put((np.abs(np.abs(o)-w)<max(.00035,px*.6))&(s>-.001)&(s<Ltot-.012),DUR,.6-.15*np.sign(o))
    # cord ends at L1/L2, roots hang below it. squeezed towards the back by a bulge or herniation
    yc=V[4]['c'][0]-.012;sc=float(s.ravel()[np.argmin((np.abs(y-yc)+np.abs(o)).ravel())]) if (np.abs(y-yc).min()<.004) else None
    sq=np.zeros(sh);wn=np.ones(sh)
    for f in Q:
        c=f['c']-fr(f['th'])[1]*(f['A']+.0098);i=np.argmin(np.linalg.norm(C-c,axis=1));l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))][i];g=np.exp(-((s-l)/.0085)**2);amt=max(0,f['bul']*.9+f['her']-.0018);wn=np.minimum(wn,1-g*np.clip(amt/(2*cw),0,.93));sq=np.maximum(sq,g*amt)
    lo,hi=-cw+.0008,cw-.0008-sq;mid,hw=(lo+hi)/2,np.maximum((hi-lo)/2,.0004);u=(o-mid)/hw
    d0=-1. if sc is None else sc
    nr=9
    for j in range(nr):
        uj=-.86+1.72*j/(nr-1)+.05*np.sin(s*(150+17*j)+j);r=max(.00042,px*.55);k=(np.abs(u-uj)*hw<r)&(s>d0-.010 if sc is not None else s>-1)&(s<Ltot-.030-.004*(j%3));k&=(np.abs(o)<w);put(k,(RV,RG,RG,RB,RB,RB,RB,RB,RB)[j],.62+.22*np.sin(s*900+j*2)-.1*(u>uj))
    if sc is not None:tp=np.clip((sc-s)/.030,0,1)**.5;k=(np.abs(o+.0005)<.0044*tp)&(s<sc)&(s>-.001);put(k,CORD,.62-.05*np.sign(o)+.05*n2-.3*(np.abs(np.abs(o+.0005)-.0044*tp)<max(.0003,px*.5)))
    put((o>cw+.0011)&(o<.0128)&(s<Ltot-.050)&(s>-.001),EPF,.30+.12*n1)
    # long ligaments in front and behind the bodies
    put((np.abs(o-(cw+.0014))<.0007+px*.4)&(s<Ltot-.045)&(s>-.001),LIG,.5+.1*np.sin(s*4000))
    # sacrum, real outline
    sd=look('sac',y,z);k=sd>0
    # its disc remnants S1/2, S2/3
    put(k,CANC,.52+.16*n2+.12*n1);put(k&(sd<max(.0011,px*1.1)),CORT,.75-.15*(o<0));k2=k&(o>0)&(sd>.0010)
    for q0,q1 in(((.0995,-.0300+.004),(.1290,-.0455)),((.0905,-.0610),(.1085,-.0650))):
        q0,q1=np.array(q0),np.array(q1);ab=q1-q0;h=np.clip(((y-q0[0])*ab[0]+(z-q0[1])*ab[1])/(ab@ab),0,1);d=np.hypot(y-q0[0]-h*ab[0],z-q0[1]-h*ab[1]);put(k2&(d<.0013),CORT,.5);put(k2&(d<.0006),ANN,.4)
    # discs
    for f in Q:
        a,b=loc(f,y,z);A=f['A'];u=a/A;age=f['age'];hh=f['h']/2;H=hh+a*f['w']+.0020*(1-u*u)*(1-.4*age);H=np.maximum(H,.0012);e=b/H
        bp=.0006+f['bul'];ba=.0009+.55*f['bul']+.0012*age;ed=np.clip(1-np.abs(e)**2.4,0,1)
        # spreading edge: lip rides past the bone corners
        uf=1+ba/A*ed**.36;ub=-1-bp/A*ed**.36
        gap=(np.abs(b)<=H+.0018)&(np.abs(u)<.985);put(gap,ANN,.42)
        k=(np.abs(e)<=1)&(u<uf)&(u>ub)
        hn=f['her'];bl_=f['bul']
        if bl_>.0008:k|=(np.hypot((a+A+bl_*.25)/(bl_*.80),b/(hh+.0010+bl_*.22))<1)|(np.hypot((a-A-bl_*.10)/(bl_*.62+.0006),b/(hh+.0016+bl_*.12))<1)
        if hn>0:                                                  # material pushed out behind, towards the canal, drooping a little
            q=np.hypot((a+A+hn*.42)/(hn*.72),(b+.0016)/(.0038+hn*.28));k|=(q<1)
        rr=np.abs(np.where(u>0,u/uf,u/np.abs(ub)));lam=np.sin((np.maximum(rr,np.abs(e)*.86)*13+0*u)*np.pi+ (1.2*age*n1));put(k,ANN,.55+.20*lam*(1-.35*age)+.07*n2+.10*(b>0)-.10*age)
        un=(u+.06)/(.60-.06*age);en=e/.80;qn=(np.abs(un)**2.5+np.abs(en)**2.5);kn=k&(qn<1+.10*n1*age)&(hn==0);put(kn,NUC,.62+.22*np.clip(1-qn,0,1)+.05*n1-.10*en)
        if hn>0:
            q=np.hypot((a+A+hn*.42)/(hn*.72),(b+.0016)/(.0038+hn*.28));ch=(np.abs(b+.0010*np.sin(u*3))<.0020)&(u<.1)&(u>-1.02);put(kn|(ch&k)|((q<.72)),NUC,.60+.18*np.clip(1-q,0,1)+.08*n1);put(k&(qn<1)&(np.abs(un)<1),NUC,.6+.1*n1)
        if age>.35:                                               # dry cracks
            for j,(b0,am,x0,x1) in enumerate(((.05,.22,-.75,.55),(-.30,.15,-.2,.70),(.36,.12,-.62,.05))):
                g=np.abs(e-b0-am*np.sin(u*5+j*2)-.16*n1-.10*n2)*H<max(.00022,px*.5)*(1+.5*(age-.35)/.65);put(k&g&(u>x0)&(u<x1)&(age>.35+.16*j),CLEFT,.2)
        ed_=k&~((np.abs(e)<1-.0009/H)&(u<uf-.0005/A)&(u>ub+.0005/A))
        f['k']=k|gap
    # vertebrae
    for f in V:
        a,b=loc(f,y,z);A=f['A'];u=a/A;hb=f['H']/2*(1+f['w']*u)-.0011*np.clip(1-u*u,0,1);i=f['i'];age=max(Q[i]['age'],Q[i+1]['age'] if i+1<NV else 0)
        wst=1-.10*np.clip(1-(b/(f['H']/2))**2,0,1);
        sp=.0030*age*np.exp(-((np.abs(b)-f['H']/2+.0015)/.0022)**2)       # bony lip at the corners
        au=A*wst+np.where(u>0,sp,sp*.35);d=np.minimum(hb-np.abs(b),au-np.abs(a));cr=.0022;ca,cb=np.abs(a)-(au-cr),np.abs(b)-(hb-cr);k0=(ca>0)&(cb>0);d=np.where(k0,cr-np.hypot(np.maximum(ca,0),np.maximum(cb,0)),d);k=d>0
        put(k,CANC,.54+.20*n2+.12*n1);put(k&(d<max(.0010,px*1.05)),CORT,.80-.18*(b<-hb+.002)-.10*(u<-.9));kv=k&(np.abs(b)<.0022*np.clip((-u-.45)/.5,0,1))&(u<-.45)&(d>px);put(kv,CANC,.14)
        # spinous process
        z0=-(A+.0185);ln=.030 if i>0 else .022
        q=np.clip((z0-a)/ln,-.1,1.1);cb=-.0030-.0060*q-(.004*q if i>4 else 0);hs=(.0068+.0030*q-.0035*np.exp(-((q-.35)/.3)**2))*(1 if i>0 else .8)
        d2=np.minimum(hs-np.abs(b-cb),np.minimum(z0-a,a-(z0-ln)));cr=.0032;ca,cc=np.abs(a-(z0-ln/2))-(ln/2-cr),np.abs(b-cb)-(hs-cr);k0=(ca>0)&(cc>0);d2=np.where(k0,cr-np.hypot(np.maximum(ca,0),np.maximum(cc,0)),d2);k=d2>0
        put(k,CANC,.50+.18*n2+.10*n1);put(k&(d2<max(.0011,px*1.05)),CORT,.78-.20*(b<cb))
    if wide:
        put(ins&(sk<max(.0022,px*1.4)),SKN,.6)
    return L,np.clip(v,0,.999),dict(V=V,Q=Q,C=C,s=s,o=o)
# ---- palettes
hx_=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
COL={BG:'000000',FAT:'6a3c10 94601c c08c34 deb052 f0cc78 fae2a4',MUS:'3c0a16 5c1422 802434 a43c48 c05c60 d88480',LIG:'6a6070 948a98 bcb2ba dcd6d8 f4f0ee',FLA:'6a4a08 98700e c49a24 e2be48 f4dc84',CSF:'0a0618 120a28 1c1038 28184c 382468',DUR:'7a5a9a a486c0 cdb4e0 eadcf6',ROOT:'7a5008 b47e14 e0ac2c f8d25c fff0a8',RB:'0c4a8c 1a7ad0 3aa8f4 80d4ff d8f6ff',RG:'8a5600 c88a10 f4b820 ffdc60 fff6b8',RV:'5a1c98 8638d4 b060f8 d49cff f4e0ff',CORD:'8a6a1c bc9430 e2be56 f6de90 fff4cc',
 ANN:'20485c 34687a 508c98 78aeb2 a4ced0 d0eae8',NUC:'2aa0c4 50c4dc 84e0ec b8f4f4 e6ffff ffffff',CORT:'7a6448 a48e68 ccb88e e8dab4 faf4dc',CANC:'5c1c20 883430 b05a48 cc8264 e2a986 f2ccac',SKN:'7a3a2a a85c40 d08860 eab088',EPF:'8a5a14 b8862a dcae4c f2d07c fae8ac',CLEFT:'1c0e08 341a0c',BELLY:'2a0c20 40162e 582440 703654',VES:'3c0a14 6c1420 a02430 cc4848 ec7c6c'}
OLDN=hx_('4a2e0e 74501a a07428 c4983e dcb85e ecd48c');OLDA=hx_('3a2414 5c3e22 7e5c36 a07c4e c09e6c dabe90')
COL={k:hx_(q) for k,q in COL.items()}
def B(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def ramp_(p,v,b,d=.8):return p[np.clip(np.floor(v*len(p)+(b-.5+.0)*d),0,len(p)-1).astype(int)]
def paint(L,v,I,S,y,z,dith=.8):
    h,w=L.shape;b=B(h,w)+0.;im=np.zeros((h,w,3))
    for k,p in COL.items():
        q=L==k
        if q.any():im[q]=ramp_(p,v,b,dith)[q]
    for f in I['Q']:
        if f['age']<=.02:continue
        q=np.isin(L,(ANN,NUC))&f['k'];a=min(1,f['age']*1.15);t=np.where(L==NUC,1,.8)*a+(b-.5)*.35
        old=np.where((L==NUC)[...,None],ramp_(OLDN,v*.92,b,dith),ramp_(OLDA,v,b,dith));m=q&(t>.62);n=q&(t<=.62)&(t>.25);im[m]=old[m];im[n]=(im*.5+old*.5)[n]
    e=np.zeros((h,w),bool);grp=np.select([np.isin(L,(CORT,CANC)),np.isin(L,(ANN,NUC,CLEFT)),L==BG],[1,2,3],0)
    for s_ in((0,1),(1,0)):r=np.roll(grp,s_,(0,1));e|=(r!=grp)&((grp==1)|(grp==2)|(r==1)|(r==2)|(r==3)|(grp==3))
    e[0]=e[:,0]=False;im[e&(L!=BG)]=(34,10,20);return im.astype(np.uint8)
MRV={BG:0.,FAT:.74,MUS:.30,LIG:.07,FLA:.16,CSF:.95,DUR:.10,ROOT:.55,RB:.55,RG:.55,RV:.55,CORD:.50,ANN:.10,NUC:.80,CORT:.07,CANC:.46,SKN:.62,EPF:.80,CLEFT:.03,BELLY:.34,VES:.04}
GRY=hx_('04060c 0c1018 161c28 222a38 303a4a 404c5e 546274 6c7a8c 8694a4 a2b0be bfcbd6 dae4ec f2f8fc')
def mri(L,v,I,S,y,z,noise_=.03,seed=1):
    h,w=L.shape;g=np.zeros((h,w))
    for k,q in MRV.items():g[L==k]=q
    g+=(v-.5)*np.where(np.isin(L,(CANC,)),.16,np.where(L==BELLY,.7,np.where(L==FAT,.35,.10)))*(L!=BG)
    for f in I['Q']:
        q=(L==NUC)&f['k'];g[q]=(.80*(1-f['age'])**1.4+.12)+(v[q]-.6)*.2
    r=np.random.default_rng(seed);g=gaussian_filter(g,.45)+noise_*gaussian_filter(r.standard_normal((h,w)),.6)*(.4+g);return GRY[np.clip(np.floor(np.clip(g,0,.999)*13+(B(h,w)-.5)*.8),0,12).astype(int)].astype(np.uint8)
def grid(cy,cz,ext,w,h):
    """pixel grid; front of the body on the LEFT"""
    px=ext/h;j,i=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);return cy-(i-h/2)*px,cz-(j-w/2)*px,px
if __name__=='__main__':
    import time;t=time.time();A=st(age=(.05,.1,.2,.75,.3),bul=(0,0,0,4.2,.5));o=[]
    y,z,px=grid(.235,-.03,.42,300,520);L,v,I=section(A,y,z,px);o+=[paint(L,v,I,A,y,z),mri(L,v,I,A,y,z)];print(time.time()-t)
    for S in(YOUNG,st(age=(0,0,0,1,0),bul=(0,0,0,3.4,0)),st(age=(0,0,0,.4,0),her=(0,0,0,11,0))):y,z,px=grid(.183,-.028,.105,300,520);L,v,I=section(S,y,z,px);o.append(paint(L,v,I,S,y,z))
    cv2.imwrite(D+'t/sp.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0));print(time.time()-t)
