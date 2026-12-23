"""her left side, seen from the front: ribs, spleen, dome of the diaphragm, heart, neck, brain, and the nerve that joins them. one body frame."""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from geochest import *
import organ
import geope
from geope import hijab as HJB,tuck,drape
A_='/home/claude/px/vid/borrowedache/a/';T_='/home/claude/px/vid/borrowedache/t/';BV='/home/claude/px/mesh/bv.glb'
IVO=hx('3a2c34 5a4650 7c646a 9c8484 b8a29c d0beb2 e2d3c6 eee3d8 f7f0e8 fdfaf5 ffffff');TEA=hx('031a1e 06292e 0b3d42 12555a 1b7074 2a8c8e 46a8a4 6fc2b8 9cd8cc cdece2 f2fbf8')
SKA=hx('3c1a14 5e2e22 844a36 a86850 c68a6c dca688 ecc0a2 f6d4ba fce6d2 fff4e8 ffffff')
SPL=hx('16040e 300a1c 4e1230 6c1e44 88305a a2486e ba6684 d08a9e e4b0ba f4d6d6 ffffff')
GOLD=hx('4a2604 784408 a8660a d0880c eca818 fac22c ffd64a ffe678 fff2aa fffad8 ffffff')
def pz(d,P=False):
    o=dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),view=d['view'])
    if P:o['P']=d['P'].astype(np.float16);o['pid']=d['pid'];o['names']=d['names']
    return o
VY=lambda i:.625-.0215*i                      # centre height of cervical vertebra: i=-1 is C7, -5 is C3
def spl_(P,n=90,s=2.5):
    P=np.array(P,float);u=np.linspace(0,len(P)-1,n);C=np.stack([np.interp(u,range(len(P)),P[:,i]) for i in range(3)],1);return gaussian_filter(C,(n/len(P)/s,0),mode='nearest')
# upper neck: C2 and C1 complete the column
_c=dict((n,m) for n,m in organ._C['cage'] if n=='vert-5');_v=np.asarray(_c['vert-5'].vertices);_cen=_v.mean(0);ex=[]
for k,(sx,nm) in enumerate(((1.,'vert-6'),(1.15,'vert-7'))):ex.append((nm,trimesh.Trimesh((_v-_cen)*[sx,1,1]+_cen+[0,.0215*(k+1),.001*(k+1)],_c['vert-5'].faces,process=False)))
for nm,m in list(organ._C['cage']):
    if nm in('verttp-5','disc-5'):
        for k in(1,2):ex.append((nm[:-1]+str(5+k),trimesh.Trimesh(np.asarray(m.vertices)+[0,.0215*k,.001*k],m.faces,process=False)))
reg('cage',organ._C['cage']+ex);ZN=float(_cen[2])
HUB=np.array([.034,.676,ZN+.030])
ROOT=[np.array([.017,VY(i),ZN+.004]) for i in(-5,-4,-3)]
PHR=spl_([HUB,(.036,.645,.012),(.033,.612,.026),(.040,.575,.040),(.058,.535,.052),(.074,.500,.058),(.080,.470,.054),(.078,.446,.040)],160)
SHO=spl_([HUB,(.052,.660,.022),(.085,.640,.026),(.125,.628,.016),(.158,.618,.006)],90)
END=[spl_([(.078,.446,.040),(.078+dx*.5,.446+dy*.4,.040+dz*.5),(.078+dx,.446+dy,.040+dz)],24) for dx,dy,dz in((.030,-.008,.010),(-.030,-.004,.018),(.016,-.012,.034),(.042,-.018,-.010))]
def nerves(r=.0026):
    a=[('phr',tube(PHR,r,r,10))]+[('end%d'%i,tube(e,np.linspace(r*.8,r*.35,len(e)),np.linspace(r*.8,r*.35,len(e)),8)) for i,e in enumerate(END)]
    a+=[('root%d'%i,tube(spl_([q,q+[.008,-.003,.006],(q+HUB)/2+[.004,0,.004],HUB],40),r*.95,r*.95,10)) for i,q in enumerate(ROOT)];return a
def shon(r=.0024):return [('sho',tube(SHO,r,r,10))]+[('sf%d'%i,tube(spl_([SHO[-1],SHO[-1]+[.012,-.004+.008*k,.004],SHO[-1]+[.024,-.016+.014*k,.006]],20),np.linspace(r*.8,r*.3,20),np.linspace(r*.8,r*.3,20),8)) for i,k in enumerate((-1,0,1))]
reg('phren',nerves());reg('shon',shon())
def dome(b=0.,cut=.012,irr=0.):
    """the diaphragm with its front cut away; b = breath in (flattens)"""
    n,m=diaph(0.,b)[0];v=np.asarray(m.vertices).copy();v[:,1]-=.020*b*np.clip((v[:,1]-.37)/.07,0,1);c=v[np.asarray(m.faces)].mean(1);k=c[:,2]<cut;q=trimesh.Trimesh(v,np.asarray(m.faces)[k],process=False);q.remove_unreferenced_vertices();return q
_spv=np.concatenate([np.asarray(m.vertices) for _,m in organ._load('spleen')])
def _lift():
    """how far the left dome must rise so that it covers the top of the spleen"""
    n,m=diaph(0.,0.)[0];v=np.asarray(m.vertices).reshape(17,73,3);up=np.zeros((17,73))
    for i in range(17):
        for j in range(73):
            d=np.hypot(_spv[:,0]-v[i,j,0],_spv[:,2]-v[i,j,2]);k=d<.016
            if k.any():up[i,j]=max(0,_spv[k,1].max()+.012-v[i,j,1])
    from scipy.ndimage import maximum_filter;return gaussian_filter(maximum_filter(up,(3,5)),(1.4,2.2))
LIFT=_lift().reshape(-1)
def domev(b=0.):
    n,m=diaph(0.,b)[0];v=np.asarray(m.vertices).copy();v[:,1]+=LIFT-.020*b*np.clip((v[:,1]-.37)/.07,0,1);return v,np.asarray(m.faces)
def dome(b=0.,cut=.012):
    v,F=domev(b);k=v[F].mean(1)[:,2]<cut;q=trimesh.Trimesh(v,F[k],process=False);q.remove_unreferenced_vertices();return q
def edgeline(b=0.,cut=.012):
    """where the front of the dome was cut: polyline in body coordinates, her right to her left"""
    v,F=domev(b);v=v.reshape(17,73,3);P=[]
    for j in range(73):
        z=v[:,j,2]-cut
        for i in range(16):
            if z[i]*z[i+1]<0:k=z[i]/(z[i]-z[i+1]);P.append(v[i,j]*(1-k)+v[i+1,j]*k)
    P=sorted(P,key=lambda q:q[0]);l=P[-1];d=-.018*b;P=np.array(P+[l*.5+np.array([.124,.420+d,cut])*.5,(.131,.404+d,cut),(.137,.376+d,cut)]);u=np.linspace(P[0,0],P[-1,0],120);C=np.stack([np.interp(u,P[:,0],P[:,i]) for i in range(3)],1);C[:,1]=gaussian_filter(C[:,1],2.2,mode='nearest');return C
DOM=hx('2a0a10 4a141a 6c2026 8c3032 aa4540 c25e52 d67c68 e69c84 f2bca4 fadcc8 fff2e6')
def spv(b=0.,sq=0.,ph=0.):
    """spleen moves down with the breath; sq = soft wobble"""
    c=np.array([.082,.368,-.03])
    def f(v,n=''):
        v=v.copy();d=v-c;a=d@np.array([.70,-.71,0]);v[:,1]-=.016*b
        if sq:v[:,0]+=sq*(.0042*np.sin(ph+a*30)-.05*d[:,0]*np.sin(ph));v[:,1]+=sq*(.0040*np.cos(ph+a*34)+.05*d[:,1]*np.sin(ph))
        return v
    return f

_sk=[x for _,x in organ._load('skinf')][0];_cc=_sk.triangles_center;_q=trimesh.Trimesh(_sk.vertices,_sk.faces[(_cc[:,1]>.625)&(np.abs(_cc[:,0])<.12)],process=False);_q.remove_unreferenced_vertices();organ._C['skh']=[('VH_F_skin',_q)]
