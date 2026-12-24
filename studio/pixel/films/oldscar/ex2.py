import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra,connected_components
D='/home/claude/px/vid/oldscar/'
Q=[];o=[]
for nm in('VH_M_ileum_terminal','VH_M_ileum','VH_M_jejunum'):
    m=dict(O._load('sbowel'))[nm];m=trimesh.Trimesh(m.vertices,m.faces,process=True)
    for c in m.split(only_watertight=False):
        if len(c.faces)<200:continue
        e=c.edges_unique;L=c.edges_unique_length;n=len(c.vertices);G=coo_matrix((np.r_[L,L],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr()
        # open boundaries
        E=np.sort(c.edges,1);u,ct=np.unique(E,axis=0,return_counts=True);b=u[ct==1];bv=np.unique(b)
        g=dijkstra(G,indices=0);a=int(np.argmax(np.where(np.isfinite(g),g,-1)));g=dijkstra(G,indices=a);
        print(nm,n,'euler',c.euler_number,'boundary',len(bv),'len',g[np.isfinite(g)].max().round(3), 'comp',connected_components(G)[0])
        # ring count along geodesic
        cnt=[]
        for s in np.arange(.02,g.max()-.01,.02):
            k=(g>s-.004)&(g<s+.004);sub=G[k][:,k];cnt.append(connected_components(sub)[0])
        print(cnt)
        if len(bv):
            B=coo_matrix((np.ones(len(b)),(b[:,0],b[:,1])),(n,n));cc=connected_components(B,directed=False)[1]
            for l in np.unique(cc[bv]):q=bv[cc[bv]==l];print('  hole',len(q),c.vertices[q].mean(0).round(3),'g',g[q].mean().round(3))
d=[sprite([('sbowel','jejunum','gut','tube'),('sbowel','ileum','colon','tube')],300,520,ext=.33,cen=(.03,.23,.06),yaw=y,pitch=4,aon=16) for y in(0,180)]
show(d,D+'t_gut.png',k=2)
