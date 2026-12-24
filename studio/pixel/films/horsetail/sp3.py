"""half spine in 3D: everything right of the midline cut, the cut face painted from sp.section"""
from sp import *
from skimage.measure import marching_cubes
P_['bonec']=hx('3a2620 5c4030 806048 a48462 c0a27c d6bc96 e6d2ae f0e2c6 f8f0dc ffffff ffffff')
P_['annu']=hx('102c3c 1c4456 2e6274 447f8e 609aa6 80b4bc a0ccd0 c0e0e0 dcf0ee f4fcfa ffffff')
P_['anno']=hx('241608 3e2810 5c401c 7a582c 96723e b08c54 c6a56e d8bd8c e8d4ac f4e8cc ffffff')
P_['cap']=hx('ffffff ffffff')
def smin(a,b,k=.004):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def vert():
    n=np.array([90,110,150]);lo=np.array([-.052,-.034,-.078]);hi=np.array([.0005,.026,.024]);g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)];x,y,z=np.meshgrid(*g,indexing='ij')
    def cap(a,b,r1,r2):
        a=np.array(a);b=np.array(b);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    A,Bx,Hh=.0174,.0245,.0137;k=1-.10*np.clip(1-(y/Hh)**2,0,1);r=((np.abs(x)/(Bx*k))**2.3+(np.abs(z)/(A*k))**2.3)**(1/2.3);d=np.maximum((r-1)*A,np.abs(y)-Hh+.0011*np.clip(1-r*r,0,1))
    d=np.maximum(d,-(np.hypot(x,(z+.0255))-.0088));s=-1
    d=smin(d,cap((s*.0135,.005,-.012),(s*.0150,.004,-.026),.0052,.0050));d=smin(d,cap((s*.0150,.002,-.028),(s*.002,-.004,-.0385),.0062,.0050));d=smin(d,cap((s*.016,.004,-.024),(s*.044,.006,-.030),.0046,.0040))
    d=smin(d,cap((s*.0165,.004,-.028),(s*.0175,.020,-.0305),.0052,.0040));d=smin(d,cap((s*.012,-.006,-.033),(s*.0135,-.0215,-.0335),.0054,.0044))
    q=np.clip((-.0365-z)/.030,0,1);cb=-.003-.006*q;hs=.0068+.003*q-.0035*np.exp(-((q-.35)/.3)**2);sp=np.maximum(np.maximum(np.abs(y-cb)-hs,np.abs(x)-.0034-.0016*q),np.maximum(z+.0355,-.0655-z));d=smin(d,sp,.003)
    V,F,_,_=marching_cubes(np.pad(d,1,constant_values=.01),0.,spacing=tuple((hi-lo)/(n-1)));V=V+lo-(hi-lo)/(n-1);m=trimesh.Trimesh(V,F[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
f_=D+'a/vert.pkl'
if not os.path.exists(f_):pickle.dump(vert(),open(f_,'wb'))
VM=pickle.load(open(f_,'rb'))
def world(f,x,a,b):n,t=fr(f['th']);return np.stack([X0-.0004+np.minimum(x,0),f['c'][0]+a*t[0]+b*n[0],f['c'][1]+a*t[1]+b*n[1]],-1)
def reg(n,m):O._C[n]=[(n,m)]
def half(m):r=trimesh.intersections.slice_faces_plane(np.asarray(m.vertices),np.asarray(m.faces),np.array([-1.,0,0]),np.array([X0-.0002,0,0]));return trimesh.Trimesh(r[0],r[1],process=False)
def build3(S,wide=False,pel=False):
    V,Q=build(S);L=[];Vs=[]
    for f in V:
        k=f['H']/.0272;v=np.asarray(VM.vertices);Vs.append(trimesh.Trimesh(world(f,v[:,0]*f['A']/.0172,v[:,2]*f['A']/.0172,v[:,1]*k*(1+f['w']*np.clip(v[:,2]/f['A'],-1,1))),VM.faces,process=False))
    reg('v_b',trimesh.util.concatenate(Vs));L.append(('v_b','.','bonec','bone'))
    for j,f in enumerate(Q):
        th=np.linspace(-np.pi/2,np.pi/2,46);bs=np.linspace(-1,1,15);R=[]     # half ring, front to back on the right side
        for e in bs:
            ed=(1-abs(e)**2.4)**.36 if abs(e)<1 else 0;A=f['A'];c_,s_=np.cos(th),np.sin(th);rad=1+.0004/A+ed*(np.where(s_>0,.0009+.55*f['bul']+.0012*f['age'],.0006+f['bul']+f['her']*0))/A
            r=1/((np.abs(c_)**2.3+np.abs(s_)**2.3)**(1/2.3));x=-.0245/.0174*A*c_*r*rad;a=A*s_*r*rad;H=np.maximum(f['h']/2+a*f['w'],.0012);R.append(world(f,x,a,e*H*1.0+.0*a))
        n=len(th);v=np.concatenate(R);F=[]
        for i in range(len(bs)-1):
            for q in range(n-1):a=i*n+q;F+=[[a,a+1,a+n],[a+1,a+n+1,a+n]]
        reg(f'd_{j}',trimesh.Trimesh(v,np.array(F),process=False));a_=min(1,f['age']*1.1);L.append((f'd_{j}','.',(P_['annu']*(1-a_)+P_['anno']*a_).astype(np.uint8),'tube'))
    if pel:
        q=trimesh.util.concatenate([half(m) for n,m in load('hra/pelvis.glb') if re.search('compact.*_R',n)]);reg('p_p',q);L.append(('p_p','.','bonec','bone'))
    q=half([m for n,m in load('hra/pelvis.glb') if 'sacrum' in n][0]);reg('p_s',q);L.append(('p_s','.','bonec','bone'))
    return L
def capmesh(y0,y1,z0,z1,g,S):
    ny,nz=int((y1-y0)/g),int((z1-z0)/g);yy,zz=np.meshgrid(y0+g*np.arange(ny),z0+g*np.arange(nz),indexing='ij');Lb,v,I=section(S,yy,zz,g,wide=False);k=Lb!=BG;V=np.stack([np.full(yy.size,X0),yy.ravel(),zz.ravel()],1);id=np.arange(ny*nz).reshape(ny,nz);q=(k[:-1,:-1]&k[1:,1:]);a,b,c,d=id[:-1,:-1][q],id[1:,:-1][q],id[:-1,1:][q],id[1:,1:][q];F=np.concatenate([np.stack([a,b,c],1),np.stack([b,d,c],1)]);m=trimesh.Trimesh(V,F,process=False);m.remove_unreferenced_vertices()
    if m.face_normals[0,0]<0:m.invert()
    return m
def shot(S,yaw=-64,pitch=6,ext=.10,cen=(-.004,.183,-.028),w=300,h=520,aon=12,extra=(),pel=False,rng=(-.02,.40,-.13,.05)):
    L=build3(S,pel=pel);reg('cap',capmesh(*rng,.0006,S));L.append(('cap','.','cap','x'));L+=list(extra)
    d=sprite(L,w=w,h=h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,aol=.02);nm=np.array(d['names']+['']);k=nm[d['pid']]=='cap';P=d['P'].astype(float);y=np.where(k,P[...,1],0.18);z=np.where(k,P[...,2],-.02);Lb,v,I=section(S,y,z,ext/h*1.1,wide=False);im=paint(Lb,v,I,S,y,z);q=k&(Lb!=BG)
    e=np.zeros_like(k)
    for s_ in((0,1),(1,0),(0,-1),(-1,0)):e|=k&~np.roll(k,s_,(0,1))
    d['im'][q]=im[q];d['im'][e]=(34,10,20);d['lab']=np.where(q,Lb,-1).astype(np.int8);d['s']=np.where(q,I['s'],-1).astype(np.float32);C_=I['C'];sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C_,axis=0),axis=1))];d['sq']=[float(sl[np.argmin(np.linalg.norm(C_-(f['c']-fr(f['th'])[1]*(f['A']+.0098)),axis=1))]) for f in I['Q']];p=d.pop('pix');d['Q']=[p(np.array([X0,*f['c']])) for f in I['Q']];d.pop('P');d['pid']=d['pid'].astype(np.int8);return d
if __name__=='__main__':
    import time;t=time.time();H=dict(cen=(-.004,.176,-.014),ext=.098,yaw=-66)
    o=[shot(st(age=(0,0,0,a,0),bul=(0,0,0,3.4*a,0)),**H) for a in(0,.5,1.)];o.append(shot(st(age=(0,0,0,.35,0),her=(0,0,0,11,0)),ext=.17,cen=(-.01,.165,-.03),yaw=-70,pel=True));print(time.time()-t);show(o,D+'t/sp3.png',k=1.6)
