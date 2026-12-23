"""mother leaning in: head nods over a still body. canonical head coordinates kept so the face can be painted live"""
from geo import *
import geo,time
HJb=hx('240a0c 441214 6a1e1a 8e3222 b04c30 c96a44 dc8a5e eaaa80 f4c8a4 fce4cc ffffff')
TUb=hx('06141c 0c222e 143444 1e4a5c 2a6274 3c7c8c 5698a4 7ab4bc a2ced2 cce6e6 f4fcfa')
geo.TUc=hx('1a0608 340e10 521816 722820 90402e ac5a42 c47a5c d89a7c e8bca0 f4dac4 fff4e8')
PV=np.array([0,.615,-.055])
def nodm(a):c,s=np.cos(np.radians(a)),np.sin(np.radians(a));return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def bend(v,a):
    w=np.clip((v[:,1]-.565)/.10,0,1);w=w*w*(3-2*w);w=np.where(v[:,2]>.02,np.clip((v[:,1]-.60)/.05,0,1),w)
    o=v.copy()
    for i,k in enumerate(np.linspace(0,1,9)):
        pass
    an=np.radians(a)*w;c,s=np.cos(an),np.sin(an);y,z=v[:,1]-PV[1],v[:,2]-PV[2];o[:,1]=PV[1]+y*c-z*s;o[:,2]=PV[2]+y*s+z*c;return o
def prep():
    m=skf();c=m.triangles_center;q=trimesh.Trimesh(m.vertices,m.faces[c[:,1]>.64],process=False);q.remove_unreferenced_vertices();write('hskin',q)
    t=[x for _,x in load(D+'tunic.glb')][0];t=trimesh.Trimesh(t.vertices,t.faces,process=True);v=drape(np.asarray(t.vertices));x,y,z=v.T
    t=trimesh.Trimesh(v,t.faces,process=False);trimesh.smoothing.filter_laplacian(t,lamb=.6,iterations=60);v=t.vertices.copy();x,y,z=v.T;fo=(.0045*np.sin(z*95+y*16+1.5*np.sin(y*13))+.003*np.sin(z*170+y*40+x*30))*np.clip((.60-y)*4,0,1);v=v+t.vertex_normals*(fo-.011*np.clip((y-.44)/.12,0,1))[:,None];t.vertices=v;write('robe',t)
    h=[x for _,x in load('hra/hijab.glb')][0];h=trimesh.Trimesh(h.vertices,h.faces,process=True);v0=np.asarray(h.vertices).copy();q=h.copy();trimesh.smoothing.filter_laplacian(q,lamb=.6,iterations=150);x,y,z=v0.T;k=np.exp(-(((y-.755)/.05)**2+((z+.075)/.06)**2))*(np.abs(x)>.05);v=v0*(1-k[:,None])+np.asarray(q.vertices)*k[:,None];v[:,0]+=np.sign(x)*.010*k;h.vertices=v;write('hijab_s',h)
def hij(v):
    v=hijab(v,'hijab');x,y,z=v.T;lim=np.interp(y,[.59,.655,.685,.72],[.030,.022,.045,.2]);k=z>lim;v[k,2]=lim[k]+(z[k]-lim[k])*.12;return v
def DEF(a):
    c=[0]
    def f(v,n):
        i=c[0];c[0]+=1;return bend([tuck,hij,lambda q:q][i](v),a)
    return f
def mom(a=34,yaw=-76,lean=12,pitch=4,w=400,h=520,ext=.60,cen=(0,.60,-.03),aon=10):
    d=sprite([(D+'hskin.glb','.','skin','skin'),(D+'hijab_s.glb','.',HJb,'skin'),(D+'robe.glb','.',TUb,'skin')],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,roll=lean,aon=aon,gain=1.06,deform=DEF(a))
    P=d['P'].astype(float);R=nodm(a);Q=(P-PV)@R+PV;hd=(Q[...,1]>.655)|((Q[...,1]>.60)&(Q[...,2]>.0));d['P']=np.where(hd[...,None],Q,P);fix(d,d['names'][0]);d['face']&=hd;return d


if __name__=='__main__':
    import pickle
    o={}
    for n,kw in dict(small=dict(a=20,yaw=-66,lean=3,ext=.62,cen=(0,.60,-.03),w=178,h=222),big=dict(a=30,yaw=-70)).items():
        d=mom(**kw,aon=18);d={k:v for k,v in d.items() if k not in('pix','view')};d['P']=d['P'].astype('f4');o[n]=d;print(n,flush=True)
    pickle.dump(o,open(D+'mom.pkl','wb'))
