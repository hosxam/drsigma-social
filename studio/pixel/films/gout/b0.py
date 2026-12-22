import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
from organ import _load,_C
import trimesh
ds=[]
for f in ('skinf','MH'):
    if f=='MH':
        L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')]
        V=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v']);grp={};g=''
        for l in L:
            if not l:continue
            if l[0]=='g':g=l[1]
            if l[0]=='f':
                i=[int(q.split('/')[0])-1 for q in l[1:]];grp.setdefault(g,[]).extend([[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)])
        print({k:len(v) for k,v in grp.items() if len(v)>40})
        F=np.array(grp.get('body') or max(grp.values(),key=len));m=trimesh.Trimesh(V,F,process=False);m.remove_unreferenced_vertices();h=np.ptp(m.vertices[:,1]);m.apply_scale(1.8/h);_C['MH']=[('body',m)]
    v=np.concatenate([np.asarray(m.vertices) for n,m in _load(f)]);y0=v[:,1].min();L=v[(v[:,1]<y0+.1)&(v[:,0]>0)];c=(L.min(0)+L.max(0))/2;print(f,v.min(0),v.max(0),L.min(0),L.max(0),L.shape)
    ds+=[sprite([(f,'.','skin','skin')],220,220,ext=.32,cen=(c[0],y0+.05,c[2]),yaw=a,pitch=b,aon=12) for a,b in((-60,25),(0,60),(30,35))]
show(ds,'/home/claude/px/vid/gout/p.png',k=1)
