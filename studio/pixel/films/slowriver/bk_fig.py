"""her full figure in a loose cobalt dress (small bump), well / hand on her right side"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slowriver')
from pset import *
import pset
from bk_her import SK,HJC,DR
import sys as _s
for _m in list(_s.modules.values()):
    if hasattr(_m,'SMILE'):_m.SMILE=-.0045
WHO['H']=dict(sk=SK,hj=HJC,dr=DR,sc=.95,sx=.78)
def bump(v,A=.052):
    v=np.asarray(v,float).copy();k=v[:,2]>-.03;up=np.where(v[:,1]>.15,.13,.19);w=np.exp(-((v[:,0]/.135)**2+((v[:,1]-.13)/up)**2))*k;v[:,2]+=A*w;return v
_robe=pset.robe
def robe(P,ph=None,amp=0.):
    m,v,p,st,n=_robe(dict(P,root=(0,0,0),rroot=(0,0,0),sc=1.),ph,amp);w=np.asarray(m.vertices,float);w[:,0]*=.80;w=bump(w);lo=np.clip((.02-w[:,1])/.5,0,1)*(w[:,2]>0);w[:,2]+=.028*lo
    return trimesh.Trimesh(P.get('sc',1.)*(w@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,p,st,n
pset.robe=robe
TOP=RAW['b_tee'].copy()
def _sm():
    m=RAW['b_tee'];q=trimesh.Trimesh(m.vertices,m.faces,process=False);v0=np.asarray(m.vertices).copy();trimesh.smoothing.filter_laplacian(q,lamb=.6,iterations=60);v=np.asarray(q.vertices);k=np.clip((.20-np.abs(v0[:,0]))/.05,0,1)*np.clip((v0[:,1]-.02)/.06,0,1)*np.clip((.60-v0[:,1])/.06,0,1)*(v0[:,2]>-.04);w=v0*(1-k[:,None])+v*k[:,None];w[:,2]=np.where((k>0)&(v0[:,1]>.2),w[:,2]*(1-.4*k)+.4*k*(np.sqrt(np.clip(1-(v0[:,0]/.20)**2,0,1))*.145),w[:,2]);return trimesh.Trimesh(w,m.faces,process=False)
TOP=_sm()
def her(P):
    R,Q_=woman('H',P,extra=False);o=[]
    for r in R:
        if r[4]=='top':m=TOP;v=np.asarray(m.vertices,float);r=(trimesh.Trimesh(poser(Q_)(bump(v),'b_tee'),m.faces,process=False),v)+r[2:]
        o.append(r)
    return o
B0=dict(root=(0,0,0),rroot=(0,22,0),waist=(0,0,0),neck=(8,-12,0),shL=(4,0,-12),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
q='q' in sys.argv;an=5 if q else 14;g=rot(*B0['rroot'])
P=hold2(B0,g@np.array([-.150,.215,.045]),'R',g@np.array([.55,-.25,-.75]),g@np.array([.9,0,.2]))
hb=poser(P)(bump(np.array([[.035,.105,.13]])),'b_tee')[0];P=hold2(P,hb+g@np.array([0,0,.045]),'L',g@np.array([-1.,-.12,.12]),g@np.array([0,0,-1.]))
C1=camera(0,3,430,(.0,.47,0));fl=g@np.array([-.075,.255,.05]);F=lambda **k:[('fskin',dict(dict(o=1.,brow=.2,gy=0.),**k))]
o=dict(ill=[people([her(dict(P,waist=(2+w_,0,w2),neck=(nk,-10,0)))],C1,faces=F(o=ey,brow=1.,mouth=.10),aon=an,mood='day',pts=[fl]) for w_,w2,nk,ey in((0,-3,12,1.),(1.2,-4,16,1.),(1.2,-4,16,.08))])
if not q:pickle.dump(o,open(A_+'fig.pkl','wb'))
showim(o['ill'],'t/fig.png',k=1.4,bg=(220,190,120));print(time.time()-t0,o['ill'][0]['pt'])
