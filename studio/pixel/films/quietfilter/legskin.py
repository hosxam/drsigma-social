from bones import *
def mhleg(slim=True):
    V=[];F=[];g=''
    for l in open('/home/claude/px/mesh/mh.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ' and g=='body':i=[int(q.split('/')[0])-1 for q in l.split()[1:]];F+=[[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
    V=np.array(V);F=np.array(F);V=V*.10805035;c=V[F].mean(1);k=(c[:,0]>.03)&(c[:,1]<-.33);m=trimesh.Trimesh(V,F[k],process=False);m.remove_unreferenced_vertices();v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,2)
    if slim:
        y=v[:,1];cx=np.interp(y,[-.80,-.40],[.243,.188]);cz=np.interp(y,[-.80,-.40],[.004,.030]);q=1-.15*np.clip((y+.78)/.12,0,1);v[:,0]=cx+(v[:,0]-cx)*q;v[:,2]=cz+(v[:,2]-cz)*q
    return trimesh.Trimesh(v,f,process=False)
