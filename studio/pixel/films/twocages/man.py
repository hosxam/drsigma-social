"""our man: skin, short hair, T-shirt; arms are separate parts with simple IK"""
from hbody import *
import hbody as B_
HAIR2=hx('0c0a10 161218 221a20 32262a 443438 5a484a 74605e 8e7a76 a89690 c0b0a8 d8ccc4')
SH=hx('14060c 260a16 3c1020 54182a 6e2234 883040 a0444e b86060 cc8280 e2aaa4 f4d6ce')
c_=lambda f:shell(f,0.)
tors=lambda c:~isarm(c)
sl=lambda c:isarm(c)&(c[:,1]>.385)
neckl=lambda c:c[:,1]<.640-.055*np.clip(c[:,2]/.08,0,1)*np.exp(-(c[:,0]/.07)**4)
P={}
P['m_body']=c_(lambda c:tors(c)&(c[:,1]>-.25))
P['m_armL']=c_(lambda c:isarm(c)&(c[:,0]>0));P['m_armR']=c_(lambda c:isarm(c)&(c[:,0]<0))
full=shell(lambda c:(sl(c)|(tors(c)&(c[:,1]>.02)))&neckl(c),.011,4)
tc=full.triangles_center
for n,k in(('m_shirt',~(np.abs(tc[:,0])>armb(tc[:,1])+.004)),('m_slvL',(tc[:,0]>armb(tc[:,1])+.004)),('m_slvR',(tc[:,0]<-armb(tc[:,1])-.004))):
    q=trimesh.Trimesh(full.vertices,full.faces[k],process=False);q.remove_unreferenced_vertices();P[n]=q
for k,m in P.items():O._C[k]=[(k,m)]
LAY=[('m_body','.','skin','skin'),('m_armL','.','skin','skin'),('m_armR','.','skin','skin'),('hair','.',HAIR2,'smooth'),('m_shirt','.',SH,'bone'),('m_slvL','.',SH,'bone'),('m_slvR','.',SH,'bone')]
n_=lambda v:v/np.linalg.norm(v)
S0=np.array(J['sh']);E0=np.array(J['el']);v=SKN.vertices;hk=v[(np.abs(v[:,0])>.3)&(v[:,0]>0)&(v[:,1]<.14)&(v[:,1]>-.12)]
W0=v[(v[:,0]>.28)&(np.abs(v[:,1]-.105)<.012)].mean(0)
L1=np.linalg.norm(E0-S0);L2=np.linalg.norm(W0-E0)
def frame_(d,r):d=n_(d);r=n_(r-d*(r@d));return np.stack([d,r,np.cross(d,r)],1)
def arm(side,wr,pole,pal=None):
    """wr: wrist target (body metres), pole: where the elbow points, pal: direction the thumb-side... of the hand faces. returns {sh,el} matrices"""
    s=1 if side=='L' else -1;m=np.array([s,1,1.]);S_,E_,W_=S0*m,E0*m,W0*m;wr=np.array(wr,float);d=wr-S_;D=min(np.linalg.norm(d),L1+L2-.002);u=n_(d);a=(L1**2-L2**2+D*D)/(2*D);h=math.sqrt(max(0,L1**2-a*a));p=np.array(pole,float);p=n_(p-u*(p@u));el=S_+u*a+p*h;w=S_+u*D
    fr=np.array([0,0,1.]);ax=np.cross(E_-S_,fr)
    MU=frame_(el-S_,np.cross(el-S_,w-el) if h>1e-3 else fr)@frame_(E_-S_,np.cross(E_-S_,[0,0,1.])).T
    MF=frame_(w-el,np.array(pal,float) if pal is not None else np.cross(el-S_,w-el))@frame_(W_-E_,[0,0,1.]).T
    return {'sh'+side:MU,'el'+side:MU.T@MF}
_r=B_.rot
def rot2(ax,ay=0,az=0):return _r(ax,ay,az)
def poser2(P):
    """poser() but angles may be 3x3 matrices"""
    import types
    mats={};Q=dict(P);i=0
    for k in list(Q):
        if np.shape(Q[k])==(3,3):i+=1;mats[1000.+i]=np.array(Q[k]);Q[k]=(1000.+i,0,0)
    f0=poser(Q)
    def g(v,n):
        B_.rot=lambda ax,ay=0,az=0:mats[float(ax)] if float(ax) in mats else _r(ax,ay,az)
        try:
            nm='h_hair' if n in('hair',) or n.startswith('VH_hair') else n;return f0(v,nm)
        finally:B_.rot=_r
    return g
def man(P,**k):
    k=dict(dict(w=300,h=520,ext=520/620,cen=(0,.5874,0),yaw=0,pitch=0,aon=20,aol=.05),**k);d=sprite(LAY,deform=poser2(P),**k);return d
import math
if __name__=='__main__':
    print('W0',W0,L1,L2,[n for n,_ in O._load('hair')])
    T=time.time() if 0 else 0
    Z=(0,0,1)
    A=[dict(),
       {**arm('L',(-.0,.40,.26),(1,-.6,-.2),(0,1,0)),**arm('R',(-.12,.38,.24),(-1,-.6,-.2),(0,1,0))},
       {**arm('L',(.22,.40,.28),(1,-.6,-.2),(0,1,0)),**arm('R',(-.12,.38,.24),(-1,-.6,-.2),(0,0,1))},
       {**arm('L',(.13,.50,.24),(1,-1,-.2),(0,0,1)),**arm('R',(-.13,.50,.24),(-1,-1,-.2),(0,0,1))},
       {**arm('L',(.13,.50,.24),(1,-1,-.2),(1,0,0)),**arm('R',(-.13,.50,.24),(-1,-1,-.2),(1,0,0))}]
    show([man(p,aon=8) for p in A],'/tmp/al_m.png',k=1)
