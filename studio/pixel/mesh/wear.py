"""makes hra/hair.glb, hra/hijab.glb, hra/brow*.glb shells from the skin meshes"""
from organ import *
def shell(src,sel,off,out,smooth=0,name='shell'):
    m=[x for _,x in load(f'hra/{src}.glb')][0];m=trimesh.Trimesh(m.vertices,m.faces,process=True);k=sel(m.triangles_center);q=trimesh.Trimesh(m.vertices+m.vertex_normals*off,m.faces[k],process=False);q.remove_unreferenced_vertices()
    if smooth:
        qq=q.copy();trimesh.smoothing.filter_laplacian(qq,lamb=.5,iterations=smooth);d=qq.vertices-q.vertices;q=qq
    s=trimesh.Scene();s.add_geometry(q,node_name=name,geom_name=name);s.export(f'hra/{out}.glb');print(out,len(q.faces),q.bounds.round(3).tolist())
def ang(c,zc=0.):return np.degrees(np.arctan2(np.abs(c[:,0]),c[:,2]-zc))
def hairm(c):
    a=ang(c,.0);y=c[:,1];ear=(np.abs(c[:,0])>.0815)&(y<.838);hl=np.interp(a,[0,30,55,75,95,120,180],[.866,.863,.850,.806,.822,.786,.770])
    return (y>hl)&~ear
def browm(c):
    a=np.abs(c[:,0]);y=c[:,1];return (c[:,2]>.05)&(np.abs(y-(.833+.05*(a-.03)-3.*np.clip(a-.04,0,1)**1.5))<.0032)&(a>.014)&(a<.050)
def hij(c):
    # keep everything except the face oval (front) ; includes neck and shoulders
    a=c[:,0]/.056;b=(c[:,1]-.757)/.080;return ~((a*a+b*b<1)&(c[:,2]>-.055))&(c[:,1]>.60)&(np.abs(c[:,0])<.17)
H=[x for _,x in load('hra/skinf.glb')][0].vertices;h=H[H[:,1]>.68];print('f head',h.min(0),h.max(0))
H=[x for _,x in load('hra/skinm.glb')][0].vertices;h=H[H[:,1]>.72];print('m head',h.min(0),h.max(0))
if __name__=='__main__':
    shell('skinm',hairm,.0075,'hair',3,'hair');shell('skinm',browm,.0012,'brow',0,'brow')
    shell('skinf',hij,.016,'hijab',60,'hijab');shell('skinf',lambda c:(c[:,2]>.0)&(np.abs(c[:,1]-(.803+.05*(np.abs(c[:,0])-.03)-3*np.clip(np.abs(c[:,0])-.038,0,1)**1.5))<.0028)&(np.abs(c[:,0])>.012)&(np.abs(c[:,0])<.045),.0012,'browf',0,'browf')
