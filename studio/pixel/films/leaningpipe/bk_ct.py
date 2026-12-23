"""axial CT at the head of the pancreas, cut through the real meshes (seen from the feet: his liver is on the left of the picture)"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px']
from lib import load
import numpy as np,cv2,trimesh,pickle,re
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
Q='/home/claude/px/vid/leaningpipe/';Y0=.3175;S=2400;CW,CH=900,740;cx0,cz0=.004,.006
hx_=lambda x,z:((x-cx0)*S+CW/2,CH/2-(z-cz0)*S)
def polys(f,rx='.'):
    o=[]
    for n,m in load('/home/claude/px/mesh/hra/%s.glb'%f):
        if not re.search(rx,n):continue
        m=trimesh.Trimesh(m.vertices,m.faces,process=True);s=m.section(plane_origin=[0,Y0,0],plane_normal=[0,1,0])
        if s is None:continue
        for d in s.discrete:o.append((n,np.stack(hx_(d[:,0],d[:,2]),1)))
    return o
def fill(P):
    m=np.zeros((CH,CW),np.uint8)
    for _,p in P:cv2.fillPoly(m,[np.round(p).astype(np.int32)],1)
    return m>0
nz=lambda s,k:(lambda g:g/g.std())(gf(np.random.default_rng(k).standard_normal((CH,CW)),s))
yy,xx=np.mgrid[0:CH,0:CW].astype(float);n3,n8,n20=nz(2,2),nz(7,1),nz(20,3)
def ell(x,z,a,b,r=0.,w=.05,sd=0):
    px,py=hx_(x,z);c,s=np.cos(r),np.sin(r);u=(xx-px)*c+(yy-py)*s;v=-(xx-px)*s+(yy-py)*c;return np.hypot(u/a,v/b)-1-w*n20
sk=[p for p in polys('skinm') if np.ptp(p[1][:,0])>420];body=fill(sk);d=edt(body);print('skin',len(sk),body.mean())
g=np.full((CH,CW),.02);g[body]=(.20+.012*n8+.01*n3)[body];g[body&(d<5)]=.5
w0=12+4*n20*.4;w1=w0+20;mus=body&(d>w0)&(d<w1);g[mus]=(.50+.02*n3+.02*n8)[mus];fas=body&(np.abs(d-(w0+w1)/2)<1.4);g[fas]=.30
rib=body&(np.abs(d-(w0+w1)/2)<6)
an=np.arctan2(yy-CH/2,(xx-CW/2)*.75)
for a0 in(-2.75,-2.2,2.75,2.2,.38,.95,-.38,-.95,1.35,1.8):k=rib&(np.abs(np.arctan2(np.sin(an-a0),np.cos(an-a0)))<.13);g[k]=.92;g[k&(np.abs(d-(w0+w1)/2)<3)]=.68
cav=body&(d>=w1);g[cav]=(.19+.014*n8+.012*n3)[cav]
# spine and muscles
vb=ell(.0,-.066,46,36,0,.03);cn=ell(.0,-.090,20,15);
for s in(-1,1):
    k=ell(s*.040,-.098,50,32,-.25*s)<0;g[k&body&(d>10)]=(.52+.025*n3+.02*n8)[k&body&(d>10)];k=ell(s*.029,-.066,18,30,.1*s)<0;g[k]=(.53+.02*n3)[k]
    k=ell(s*.022,-.086,30,8,-.35*s)<0;g[k]=.9
k=vb<0;g[k]=(.74+.05*n3+.03*n8)[k];g[k&(vb>-.12)]=.97;sp=ell(0,-.112,8,24)<0;g[sp]=.93;g[ell(0,-.090,27,21)<0]=.92;g[cn<0]=.42
# kidneys with bright rim, liver, bowel, pancreas from the meshes
for s in(-1,1):
    e=ell(s*.062,-.050,50,36,-.75*s,.03);k=e<0;g[k]=(.80+.02*n3)[k];q=ell(s*.055,-.045,26,15,-.75*s,.06);g[(q<0)]=(.55+.03*n3)[q<0];q=ell(s*.047,-.040,16,8,-.75*s);g[q<0]=.24
lv=(fill(polys('liver','capsule|segment'))|(ell(-.098,.030,62,96,.28,.03)<0))&cav&(d>w1+5);g[lv]=(.60+.018*n3+.014*n8)[lv];r=np.random.default_rng(4);ys,xs=np.nonzero(edt(lv)>12)
for _ in range(22):j=r.integers(len(ys));q=np.hypot((xx-xs[j])/r.uniform(3,8),(yy-ys[j])/r.uniform(3,6))<1;g[q&lv]=.74
sb=polys('sbowel','jejunum|ileum|ascending');co=polys('colon');st=[]
done_=np.zeros((CH,CW),bool)
for n,p in sorted([q for q in co if q[1][:,0].mean()>CW/2]+sb,key=lambda q:-fill([q]).sum()):
    m=fill([(n,p)])&cav
    if (m&done_).sum()>.4*max(1,m.sum()):continue
    done_|=m
    if m.sum()<150:continue
    q=edt(m);g[m]=np.where(q<6,.62,.36+.05*n3+.05*n8)[m];c=p.mean(0);t=m&(q>9)&(yy<c[1]-6);g[t]=.03
for x,z,a,b,ro,sd in((.045,.062,62,34,.2,1),(.010,.074,44,26,-.1,2),(.075,.030,34,42,.3,3)):       # stomach / loops at the front left
    e=ell(x,z,a,b,ro,.05);k=(e<0)&cav;g[k]=np.where(e>-.16,.62,.40+.04*n3+.03*n8)[k];t=(e<-.2)&cav&(yy<hx_(x,z)[1]-b*.25);g[t]=.03
info={};b_=lambda:gf(g,1.0)
# aorta, cava, artery and vein in front : bright in the pancreas phase
def disc(x,z,r_,v,ed=.0):
    px,py=hx_(x,z);q=np.hypot(xx-px,yy-py)-r_*(1+.03*n20);g[(q<3.5)&(q>=0)]=.24;g[q<0]=(v+.02*n3)[q<0];return px,py
disc(.010,-.036,19,.97);disc(-.018,-.034,21,.66)
P1=[(-.030,.022),(-.022,.034),(-.006,.036),(.004,.030),(.010,.018)]
for x,z,a,b,ro in((-.018,.026,54,38,.2),(-.004,.034,36,24,.1),(-.014,.008,38,22,.5),(.018,.032,48,17,-.35),(.040,.020,46,15,-.75)):   # gland : head, hook, neck, body
    k=(ell(x,z,a,b,ro,.07)<0)&cav;g[k]=(.70+.05*n3+.035*n8)[k]
info['duo']=hx_(-.050,.016);e=ell(-.050,.016,26,42,.1,.05);k=e<0;g[k]=np.where(e>-.22,.66,.40+.03*n3)[k];k=(e<-.3)&(yy<hx_(0,.026)[1]);g[k]=.04
info['smv']=disc(.004,.010,14,.82);info['sma']=disc(.021,.006,9.5,.97)
well=b_()
e=ell(-.024,.022,34,30,.3,.10);k=e<0;g[k]=(.505+.02*n3+.02*n8)[k];info['mass']=hx_(-.024,.022);info['mr']=(34,30)
info['gb']=hx_(-.063,.056);e=ell(-.063,.056,40,27,.7,.03);k=(e<0)&cav;g[k]=np.where(e>-.10,.62,.33+.008*n3)[k]
info['cbd']=hx_(-.036,.006);e=ell(-.036,.006,11,11);g[e<0]=np.where(e>-.28,.66,.30)[e<0]
sick=b_()
# with a metal stent in the pipe : streaks burst out of it
px,py=info['cbd'];A=np.arctan2(yy-py,xx-px);R=np.hypot(xx-px,yy-py);rs=np.random.default_rng(9);ang=np.zeros_like(A)
for _ in range(26):
    a0=rs.uniform(-np.pi,np.pi);am=rs.choice([-1,1])*rs.uniform(.25,.75);ang+=am*np.exp(-(np.arctan2(np.sin(A-a0),np.cos(A-a0))/rs.uniform(.03,.09))**2)
f=np.exp(-R/150.);stn=sick+ang*f*body*.95;stn=np.where(R<11,1.25,stn);stn=np.where((R>=11)&(R<17),stn-.35,stn);stn+=.05*nz(1.2,8)*np.exp(-R/160.)
if __name__=='__main__':
    pickle.dump(dict(well=well.astype(np.float32),sick=sick.astype(np.float32),stent=np.clip(stn,0,1.2).astype(np.float32),info=info),open(Q+'a/ct.pkl','wb'));print(info);cv2.imwrite(Q+'t/ct.png',(np.clip(np.concatenate([sick,stn],1),0,1)*255).astype(np.uint8))
