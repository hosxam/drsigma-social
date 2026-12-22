from room import *
import room
GOWN=hx('0c2a30 144048 1e5860 2c727a 3e8c92 56a6a8 74bebc 98d4ce bce6de dcf4ec f8fffc')
GREY=hx('16161c 22222a 30303a 40404c 545460 6a6a76 84848e 9e9ea6 b8b8be d2d2d6 ecece e'.replace(' e','ee') if 0 else '16161c 22222a 30303a 40404c 545460 6a6a76 84848e 9e9ea6 b8b8be d2d2d6 ececee')
P_l['wall'][:]=hx('141226 1e1a36 2a2448 38305c 483f70 5a5084 6e6498 867cac a298c2 c0b8d8 e0daf0');P_l['dado'][:]=hx('0a1020 101a30 182642 223456 2e446a 3c567e 4e6a92 6680a6 8298ba a4b4ce ccd6e4')
P_l['curt'][:]=hx('0a1c1e 10302e 18463f 225e50 307864 44927a 60aa90 82c0a8 a6d4c0 cae6da eaf8f2');P_l['chair'][:]=hx('0c1428 14203e 1c3058 284474 385c92 4c76ae 6892c4 88aed6 acc8e4 d0e0f0 f4f8fc')
# hospital gown: loose, short wide sleeves, round neck
def gown():
    nk=lambda v:.612-.050*np.clip(v[:,2]/.07,0,1)*np.clip(1-(np.abs(v[:,0])/.085)**2,0,1)
    q=shell(lambda c:(isarm(c)&(c[:,1]>.335))|(tors(c)&(c[:,1]>.0)&(c[:,1]<nk(c)+.012)),0.,0)
    v=q.vertices.copy();arm=isarm(v);v[~arm,1]=np.minimum(v[~arm,1],nk(v)[~arm]);v[arm,1]=np.maximum(v[arm,1],.345);q.vertices=v
    w=np.asarray(q.vertex_normals).copy();q=trimesh.Trimesh(v+w*.0185,q.faces,process=False);inn=q.vertices.copy();trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=5);v=q.vertices.copy();a2=inn[:,1]>.5
    return q
O._C['h_shirt']=[('h_shirt',gown())]
MAN=[('h_skinc','.',TAN,'skin'),('h_hair','.',GREY,'skin'),('h_brow','.',GREY,'x'),('h_trou','.',P_l['dado'],'bone'),('h_boot','.',P_l['sock'],'bone'),('h_shirt','.',GOWN,'bone')]
def dots(d):
    """small printed pattern on the gown"""
    nm=np.array(d['names']+['']);k=nm[d['pid']]=='h_shirt';X=d['P'];return d
CL=dict(rroot=(-58,0,0),hipL=(-44,0,-5),hipR=(-40,0,5),knL=(24,0,0),knR=(16,0,0),waist=(62,0,0),neck=(10,0,0),shL=(14,0,-11),elL=(-20,0,0))
def cam2(L,P,cm,**k):d=cam(L,P,cm,**k);return d
CC=dict(yaw=27,pitch=14,ext=520/455.,cen=(.06,.29,-.40),w=300,h=520)
