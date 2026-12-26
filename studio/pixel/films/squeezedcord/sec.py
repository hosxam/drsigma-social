"""the spine cut down the middle. canal line = centre line of the REAL cord mesh, joined to the real sacral canal.
s = distance along the canal from the sacrum (up +), o = distance in front of the canal line (front +), metres. front of the body on screen LEFT"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
D='/home/claude/px/vid/squeezedcord/';X0=0.
ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def _curve():
    v=np.concatenate([np.asarray(m.vertices) for n,m in load('hra/cord.glb')]);P=[(.098,-.0860),(.118,-.0655),(.136,-.0475),(.150,-.0372),(.185,-.0300),(.220,-.0315),(.255,-.0395)]
    for y in np.arange(.290,.740,.030):k=np.abs(v[:,1]-y)<.010;P.append((y,(v[k,2].min()+v[k,2].max())/2+.0*y))
    P=np.array(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CubicSpline(d,P)(np.linspace(0,d[-1],2600));C=np.stack([gaussian_filter(C[:,i],70,mode='nearest') for i in(0,1)],1);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    xs=[v[np.abs(v[:,1]-y)<.012,0].mean() for y in C[:,0].clip(.29,.74)];return C,l-np.interp(.150,C[:,0],l),gaussian_filter(np.array(xs),200)
CV,SL,CX=_curve();TG=np.gradient(CV,axis=0);TG/=np.linalg.norm(TG,axis=1,keepdims=True);TR_=cKDTree(CV)   # tangent up; front normal = (-tz, ty)
FN=np.stack([-TG[:,1],TG[:,0]],1)
def so(y,z):
    q=np.stack([np.ravel(y),np.ravel(z)],1);_,i=TR_.query(q);d=q-CV[i];return (SL[i]+(d*TG[i]).sum(1)).reshape(np.shape(y)),((d*FN[i]).sum(1)).reshape(np.shape(y))
def yz(s,o):
    f=lambda a:np.interp(s,SL,a);return f(CV[:,0])+o*f(FN[:,0]),f(CV[:,1])+o*f(FN[:,1])
NAMES=['L5','L4','L3','L2','L1','T12','T11','T10','T9','T8','T7','T6','T5','T4','T3','T2','T1']
_H=np.array([27,27.5,27.5,27,26,25,23.5,22.5,21.5,21,20.5,20,19.5,19,18.5,18,17.5]);_D=np.array([10.8,12,11,10.4,9.4,8,6.6,5.8,5.2,5,4.8,4.6,4.5,4.5,4.5,4.5,4.5]);_k=(np.interp(.645,CV[:,0],SL))/(_H.sum()+_D.sum())
HH,DD=_H*_k,_D*_k;AP=np.array([17.2,17.5,17.4,17,16.6,16,15.4,15,14.6,14.2,13.8,13.2,12.6,12,11.5,11,10.5])*1e-3
S0=np.cumsum(HH+DD)-HH;SC=S0+HH/2                                       # bottom and centre of each body along s
CW=.0076;FR=CW+.0012                                                    # half canal, back wall of the bodies
LV=NAMES.index('T8');SM=SC[LV]
TIP=float(np.interp(.284,CV[:,0],SL))                                   # where the real cord ends
BG,TIS,MUS,LIG,FLA,CSF,DUR,ROOT,CORD,TRA,ANN,NUC,CORT,CANC,VEIN,FAT,MET,WHI,CUTP=range(19)
def grid(cy,cz,ext,w,h):px=ext/h;j,i=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);return cy-(i-h/2)*px,cz-(j-w/2)*px,px
class View:
    def __init__(V,cy,cz,ext,w=300,h=520):
        V.y,V.z,V.px=grid(cy,cz,ext,w,h);V.s,V.o=so(V.y,V.z);P=np.stack([V.y,V.z,0*V.y],-1);V.P=P;V.n=[vn(P,f,i+3) for i,f in enumerate((90,260,900,1700))];V.cy,V.cz=cy,cz;V.w,V.h=w,h
    def pix(V,s,o):y,z=yz(s,o);return (V.cz-z)/V.px+V.w/2,(V.cy-y)/V.px+V.h/2
def cordedge(s,b=0.,e=0.,free=0.):
    """front and back edge of the cord. b bulge mm, e swelling 0..1, free 0..1 arch taken off (room behind)"""
    g=bulge(s,b);sw=np.exp(-((s-SM)/.030)**2);tp=np.clip((s-TIP)/.030,0,1)**.55;en=1+.12*np.exp(-((s-TIP-.045)/.022)**2)
    f=(.0035*en+.0019*e*sw)*tp;k=(-.0035*en-.0019*e*sw)*tp
    lim=CW-.0006-g;f2=np.minimum(f,lim);over=np.maximum(0,f-f2);k2=np.maximum(k-over*.75,-CW+.0010-.0045*free*sw);w=np.maximum(f2-k2,.0014*tp);return k2+w,k2
def bulge(s,b):u=(s-SM)/.0165;return b*1e-3*np.where(np.abs(u)<1,np.clip(1-np.abs(u)**2.2,0,1)**.95*(1+.05*np.sin(u*8+1)),0.)
G=.0005;GY0,GZ0,GN=-.06,-.19,(1900,800)
def _outl():
    f=D+'a/outl.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    from scipy.ndimage import distance_transform_edt as edt
    def fill(fl,rx):
        im=np.zeros(GN,np.uint8)
        for n,m in load(f'hra/{fl}.glb'):
            if not re.search(rx,n):continue
            for a,b in np.round((trimesh.intersections.mesh_plane(m,[1,0,0],[.003,0,0])[...,[1,2]]-[GY0,GZ0])/G).astype(int):cv2.line(im,(int(a[1]),int(a[0])),(int(b[1]),int(b[0])),1,1)
        im=cv2.morphologyEx(im,cv2.MORPH_CLOSE,np.ones((5,5)));ff=im.copy();cv2.floodFill(ff,None,(0,0),2);m=ff!=2;return ((edt(m)-edt(~m))*G).astype(np.float32)
    o=dict(sac=fill('pelvis','sacrum|coccyx'),skin=fill('skinm','.'));pickle.dump(o,open(f,'wb'));return o
OUTL=_outl()
def look(k,y,z):return cv2.remap(OUTL[k],((z-GZ0)/G).astype(np.float32),((y-GY0)/G).astype(np.float32),1,borderMode=cv2.BORDER_REPLICATE)
def section(V,scl=0.,b=0.,e=0.,lam=0.,seed=0,veins=True):
    """scl 0..1 how much of the body has gone white, lam 0..1 how far the back arch is lifted off"""
    s,o,px=V.s,V.o,V.px;n0,n1,n2,n3=V.n;sh=s.shape;L=np.full(sh,BG,np.int8);v=np.full(sh,.5)
    def put(k,lab,val):L[k]=lab;v[k]=np.broadcast_to(val,sh)[k]
    put(o>.0,TIS,.30+.16*n0+.10*n1+.14*np.sin(o*900+2.6*n0+s*60));put((o<=0),MUS,.40+.09*np.sin((o*.75+s*.66)*1500+2.6*n1+1.5*n0)+.10*n1+.05*n2)
    put((np.abs(o+.052)<.0016),LIG,.55+.1*n2)
    put((o<-.004)&(o>-.0125),FAT,.55+.12*n1);put(np.abs(o+CW+.0022)<.0014,FLA,.55+.14*np.sin(s*4200))
    put(np.abs(o)<CW+.0014,FAT,.45+.1*n1)
    put((np.abs(o)<CW-.0009),CSF,.42+.10*np.sin(s*300+o*420)+.06*n1);put(np.abs(np.abs(o)-CW+.0009)<max(.0003,px*.6),DUR,.6)
    # roots below the cord
    for j in range(8):u=(-.80+1.6*j/7)*(CW-.0016);k=(np.abs(o-u-.0004*np.sin(s*150+j*2))<max(.00045,px*.6))&(s<TIP+.012);put(k,ROOT,.62+.2*np.sin(s*900+j*2))
    f,q=cordedge(s,b,e,lam);k=(o<f)&(o>q)&(s>TIP);u=(o-q)/np.maximum(f-q,1e-5);pr=np.clip(1-(f-q)/.0052,0,1)*(s>TIP+.03);put(k,CORD,.50+.26*np.sin(np.clip(u,0,1)*np.pi)+.10*(u>.55)+.05*n2)
    for j in range(5):put(k&(np.abs(u-.14-.18*j)*np.maximum(f-q,1e-5)<max(.00020,px*.45)),TRA,.55+.2*np.sin(s*700+j))
    put((np.abs(o-f)<max(.00022,px*.5))&(s>TIP)&(np.abs(o)<CW),DUR,.3);put((np.abs(o-q)<max(.00022,px*.5))&(s>TIP),DUR,.3)
    # discs
    A=np.interp(s,SC,AP);oc=o-FR-A                                       # centred on the body
    k=(o>FR-.0010)&(oc<A*.7)&(s<SC[-1]+.02)&(s>-.004);put(k,ANN,.5)
    for i in range(17):
        c=S0[i]-DD[i]/2;h=DD[i]/2;a=AP[i];r=np.maximum(np.abs(oc)/a,np.abs(s-c)/h*.86);k=(np.abs(s-c)<h+.0012)&(np.abs(oc)<a+.0010);put(k,ANN,.52+.20*np.sin(r*12*np.pi)+.06*n2);un=np.abs((oc+.001)/(a*.58))**2.4+np.abs((s-c)/(h*.8))**2.4;put(k&(un<1),NUC,.55+.3*np.clip(1-un,0,1)+.05*n1)
    # bodies
    W=np.zeros(sh)
    for i in range(17):
        a=AP[i];h=HH[i]/2;sc=s-SC[i];wst=1-.10*np.clip(1-(sc/h)**2,0,1);hb=h-.0009*np.clip(1-(oc/a)**2,0,1);front=a*(2*wst-1);d=np.minimum(hb-np.abs(sc),np.minimum(front-oc,oc+a));cr=.0020;ca=np.maximum(np.maximum(oc-front,-a-oc)+cr,0);cb=np.maximum(np.abs(sc)-hb+cr,0);k0=(ca>0)&(cb>0);d=np.where(k0,cr-np.hypot(ca,cb),d);k=d>0
        tb=np.abs(np.sin(sc*1900+1.2*n1))*.12+np.abs(np.sin(oc*1700+1.4*n0))*.10;put(k,CANC,.48+.20*n2+.14*n3+tb-.1);cx=k&(d<max(.0010,px*1.1));put(cx,CORT,.80-.14*(sc<0)-.10*(oc>0))
        bv=k&(np.abs(sc-.0004)<.0011*np.clip((.15-oc/a)/1.15,0,1)**.5)&(oc<.12*a)
        if veins:put(bv,VEIN,.5+.2*np.sin(oc*3000))
        if i==LV and scl>0:
            r=np.hypot((oc+.18*a)/a,(sc+.0010)/h*.80)+.16*n1+.10*n0;w=np.clip((scl*1.45-r)*5,0,1);W=np.where(k,w,0);k2=k&~cx&(w>.5-.25*n2);put(k2,WHI,.62+.16*n2+.14*n3+.10*(sc>0));
        # spinous process, slanting down in the chest
        th=ss_(i,4,6)*(1-ss_(i,13,16)*.6);z0=-(CW+.0044);ln=.030-.004*th;sl=.62*th+.12;near=np.exp(-((SC[i]-SM)/.030)**2);sh_=lam*.040*(near>.2);q=(z0-(o+sh_))/ln;cn=-.0010-.0025*th;hs=(.0060*(1-.35*th))+.0015*np.clip(q,0,1)-.0016*np.exp(-((q-.35)/.3)**2);bb=sc-cn+sl*np.clip(q,-.1,1.2)*ln
        d2=np.minimum(hs-np.abs(bb),np.minimum(q,1-q)*ln);cr=.0026;ca=np.maximum(np.abs(q-.5)*ln-(ln/2-cr),0);cb=np.maximum(np.abs(bb)-(hs-cr),0);k0=(ca>0)&(cb>0);d2=np.where(k0,cr-np.hypot(ca,cb),d2);k=d2>0;put(k,CANC,.48+.18*n2+.12*n3);put(k&(d2<max(.0010,px*1.1)),CORT,.80-.18*(bb<0))
    # long ligaments, then the veins that run with the canal
    put((np.abs(o-FR+.0002)<max(.0005,px*.7)),LIG,.55+.1*np.sin(s*4000));k=np.abs(oc-A*.93-.0012-.0012*np.sin(s*190))<.0002;put((np.abs(oc-A-.0006)<max(.0005,px*.7))&(s<SC[-1]),LIG,.45)
    if veins:
        w=.0009+.0003*np.sin(s*330);k=(np.abs(o-(CW+.0002)-.0003*np.sin(s*260))<np.maximum(w,px*1.1));k&=(bulge(s,b)<.002);put(k,VEIN,.62-.3*np.clip((CW+.0002-o)/.0009,-1,1)+.08*n1)
        w=.0017+.0004*np.sin(s*210+1);c=A+.0036+.0010*np.sin(s*120);k=np.abs(oc-c)<w;put(k,VEIN,.60+.28*(oc-c)/w+.06*n1)
    # the deposit breaking out backwards
    if b>0:
        g=bulge(s,b);k=(o<FR+.0008)&(o>CW-g-.0002)&(g>.0004);put(k,MET,.52+.30*n1+.10*n2)
        w=np.maximum(px*1.2,.0005);k=(np.abs(o-(CW-g))<w)&(g>.0004);put(k,MET,.86)
    if scl>0:                                                             # nests of dull purple cells inside the white bone
        k=(L==WHI)&(vn(V.P,330,9)+.4*n2>.46);put(k,MET,.60+.25*n2)
    if V.y.max()-V.y.min()>.25:                                           # far view: real sacrum and real skin outline
        k=(s<-.002)&(o>-CW-.001);put(k,TIS,.34+.16*n0+.1*n1);put((np.abs(o)<CW)&(s<.004),CSF,.3);d=look('sac',V.y,V.z);k=(d>0)&~((np.abs(o)<CW*np.clip((s+.085)/.05,0,1))&(s<.004)&(s>-.085))&(s<.004);put(k,CANC,.48+.2*n2+.1*n1);put(k&(d<.0014),CORT,.8);d=look('skin',V.y,V.z);put((d<.012)&(d>0),FAT,.45+.12*n1);put((d<.003)&(d>0),LIG,.55);put(d<=0,BG,0)
    return L,np.clip(v,0,.999),W
hx_=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
COL={k:hx_(q) for k,q in {BG:'000000',TIS:'14060e 220a16 341020 4a182c 64243a',MUS:'2c0812 460e1c 641826 822636 a03a46 bc585a',LIG:'5a6470 8492a0 acbac4 d2dce0 eef4f4',FLA:'6a4a08 98700e c49a24 e2be48 f4dc84',CSF:'040c1c 08162e 0e2444 16345c 204878',DUR:'5a6a92 8296ba aec0dc dce8f6',ROOT:'6a4808 a87814 dca428 f8d258 fff0a8',CORD:'7a5a1a a8802c d0a848 ecce74 faeaa8 fffbe0',TRA:'9a6a10 c89420 e8b838 fcdc6c',
 ANN:'0e3a40 18565a 28767a 46989a 76bcba b0dedA',NUC:'2a90a0 50b4c0 84d4da bcf0f0 ecffff',CORT:'6e5a3e 9c825c c6ae84 e6d6ae faf2d8',CANC:'4e1a1e 7a2e2c a84c40 c87258 e09a7c f2c6a8',VEIN:'101a48 1c3076 2e50a8 4a78d0 7aa6ec b4d4fc',FAT:'7a5214 a87e28 d0a848 ecce78 faeab4',MET:'20122e 382048 543468 705088 9070a4 b498c0',WHI:'8c98a8 b0bcc8 d0dae2 e8f0f4 fafeff ffffff',CUTP:'000000'}.items()}
def B(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def paint(L,v,dith=.85):
    h,w=L.shape;b=B(h,w)+0.;im=np.zeros((h,w,3))
    for k,p in COL.items():
        q=L==k
        if q.any():im[q]=p[np.clip(np.floor(v*len(p)+(b-.5)*dith),0,len(p)-1).astype(int)][q]
    g=np.select([np.isin(L,(CORT,CANC,WHI)),np.isin(L,(ANN,NUC)),L==MET],[1,2,3],0);e=np.zeros((h,w),bool)
    for a in((0,1),(1,0)):r=np.roll(g,a,(0,1));e|=(r!=g)
    in_=(L==MET)|(L==WHI);e&=~(in_&np.roll(in_,1,1)&np.roll(in_,1,0));e[0]=e[:,0]=False;im[e]=(26,8,18);return im.astype(np.uint8)
MRV={BG:0.,TIS:.16,MUS:.28,LIG:.05,FLA:.10,CSF:.92,DUR:.30,ROOT:.55,CORD:.46,TRA:.48,ANN:.14,NUC:.62,CORT:.06,CANC:.58,VEIN:.34,FAT:.72,MET:.30,WHI:.09,CUTP:0}
GRY=hx_('03060a 0a1218 141e28 202c38 303e4a 42525e 566874 6e808a 8a9aa2 a8b6ba c6d0d2 e0e8e8 f6fafa')
def mri(L,v,seed=1):
    h,w=L.shape;g=np.zeros((h,w))
    for k,q in MRV.items():g[L==k]=q
    g+=(v-.5)*np.where(L==CANC,.14,np.where(L==MUS,.25,.08));r=np.random.default_rng(seed);g=gaussian_filter(g,.5)+.03*gaussian_filter(r.standard_normal((h,w)),.6)*(.5+g);return GRY[np.clip(np.floor(np.clip(g,0,.999)*13+(B(h,w)-.5)*.8),0,12).astype(int)].astype(np.uint8)
VC=None
def close():y,z=yz(SM,.0115);return View(y,z,.118)
if __name__=='__main__':
    import time;t=time.time();print({n:(round(float(yz(s,0)[0]),3)) for n,s in zip(NAMES,SC)},'k',_k,'tip',TIP);V=close();o=[]
    for a in(dict(),dict(scl=1),dict(scl=1,b=11.5,e=1),dict(scl=1,b=3,e=.2,lam=.6)):L,v,_=section(V,**a);o.append(paint(L,v))
    print(time.time()-t);W=View(.36,-.045,.52);L,v,_=section(W,scl=1,b=11.5,e=1);o+=[paint(L,v),mri(L,v)]
    cv2.imwrite(D+'t/sec.png',np.concatenate(o,1)[...,::-1])
