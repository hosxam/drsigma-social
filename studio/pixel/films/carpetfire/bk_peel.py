"""the layers of his own leg rolled back like carpets: skin, fat, the thin sheet, muscle"""
from bk_leg import *
from trimesh.ray.ray_pyembree import RayMeshIntersector
Minv=lambda w:np.stack([w[...,2],w[...,0],w[...,1]],-1)      # world -> rest
Rw=CAM['R'];VD=Minv(Rw[2][None])[0];UP=np.array([0,1.,0])     # view direction (towards the eye) in rest space
TD=-(UP-VD*(UP@VD));TD/=np.linalg.norm(TD);SD=np.cross(VD,TD)  # towards the ankle ; across
I_=RayMeshIntersector(SK)
def hitp(P,D=VD):
    o=P+D*.5;t=I_.intersects_first(o,np.tile(-D,(len(o),1)));V=RSK[SK.faces[np.clip(t,0,None)]];n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);d=((V[:,0]-o)*n).sum(1)/((-D*n).sum(1)+1e-12);p=o-D*d[:,None];p[t<0]=np.nan;return p
PC=hitp(np.array([[.20,-.575,-.05]]))[0]                      # centre of the red patch
LL,WW=.185,.076
def base(nu=150,nv=44):
    u=np.linspace(0,1,nu);v=np.linspace(-1,1,nv);U,V=np.meshgrid(u,v,indexing='ij');P=PC+TD*((U-.5)*LL)[...,None]+SD*(V*WW/2)[...,None]
    h=hitp(P.reshape(-1,3))@VD;h=h.reshape(U.shape);h=np.where(np.isnan(h),np.nanmin(h),h);h=gaussian_filter(h,1.5,mode='nearest');P=P+VD*(h-P@VD)[...,None];a=np.gradient(P,axis=0);b=np.gradient(P,axis=1);n=np.cross(a,b);n/=np.linalg.norm(n,axis=-1,keepdims=True);n*=np.sign((n@VD).mean());return P,n
P0,N0=base()
def layer(d0,d1,r,R0):
    """sheet between depths d0 (top) and d1 (underside), rolled back to fraction r of its length"""
    nu,nv=P0.shape[:2];u=np.linspace(0,1,nu);q=np.clip(r-u,0,1)*LL;th=d1-d0;i0=min(nu-1,int(r*(nu-1)));T=np.gradient(P0,axis=0)[i0];T/=np.linalg.norm(T,axis=1,keepdims=True);n=N0[i0];out=[]
    for d in(d0,d1):
        S=P0-N0*d;c=th/(2*np.pi)*1.15;phi=np.zeros(nu);L_=0;ph=0.
        g=np.linspace(0,60,6000);rad=np.maximum(R0-c*g,R0*.30);arc=np.r_[0,np.cumsum((rad[1:]+rad[:-1])/2*np.diff(g))];phi=np.interp(q,arc,g);Rr=np.interp(phi,g,rad)-(d1-d)*1.   # underside is the outer face of the roll
        C=P0[i0]-n*d1+n*R0;k=q>1e-6;roll=C[None]+Rr[:,None,None]*(-np.sin(phi)[:,None,None]*T[None]-np.cos(phi)[:,None,None]*n[None]);S=np.where(k[:,None,None],roll,S);out.append(S)
    return out
gridm=lambda P:LG.grid(P)
edge_=lambda P:np.concatenate([P[:,0],P[-1,1:],P[-2::-1,-1],P[0,-2::-1]])
f0=W3
def mk(P,rest,pal,st,nm):m=gridm(P);return (trimesh.Trimesh(f0(m.vertices),m.faces,process=False),rest.reshape(-1,3),pal,st,nm)
REST=P0
def lay(d0,d1,r,R0,pal,st,nm,und=None):
    a,b=layer(d0,d1,r,R0);e=np.array([edge_(a),edge_(b)]);re=np.array([edge_(REST),edge_(REST-N0*(d1-d0))]);up=und or (pal,st);return [mk(a,REST,pal,st,nm),mk(b,REST+[0,0,.3],up[0],up[1],nm+'u'),mk(e,re,up[0],up[1],nm+'e')]
def hole():
    v,f=RSK,np.asarray(SK.faces)
    for _ in range(3):
        c=v[f].mean(1);q=c-PC;k=(np.abs(q@TD)<LL*.56)&(np.abs(q@SD)<WW*.62)&(q@VD>-.05);v,f=trimesh.remesh.subdivide(v,f,np.flatnonzero(k));m=trimesh.Trimesh(v,f,process=True);v,f=np.asarray(m.vertices),np.asarray(m.faces)
    c=v[f].mean(1);q=c-PC;nz=trimesh.Trimesh(v,f,process=False).face_normals@VD;k=(np.abs(q@TD)<LL/2-.0005)&(np.abs(q@SD)<WW/2-.0005)&(nz>.05);return v,f[~k]
HV,HF=hole()
D_=dict(skin=(0,.0030),fat=(.0032,.0125),fas=(.0128,.0136),mus=.0156)
def walls():
    P=[]
    for d0,d1,p,s,n in((0,.0030,'der','x','w1'),(.0030,.0128,'fat','fat','w2'),(.0128,.0156,'fas','x','w3')):
        A_=edge_(P0-N0*d0);B_=edge_(P0-N0*d1);g=np.array([A_,B_]);P.append((lambda m:(trimesh.Trimesh(f0(m.vertices),m.faces,process=False),g.reshape(-1,3),C_[p],s,n))(gridm(g)))
    return P
def scene(rs,rf,rm):
    P=[(trimesh.Trimesh(f0(HV),HF,process=False),HV,C_['skA'],'leg','leg'),(trimesh.Trimesh(f0(TR.vertices),TR.faces,process=False),np.asarray(TR.vertices),C_['trou'],'cloth','trou'),(sheetm(),None,C_['sheet'],'sheet','sheet'),(rail(),None,C_['rail'],'gloss','rail')]+back()+walls()
    P+=lay(*D_['skin'],rs,.0125,C_['skA'],'leg','leg',(C_['der'],'x'));P+=lay(*D_['fat'],rf,.0185,C_['fat'],'fat','fat');P+=lay(*D_['fas'],rm,.0080,C_['fas'],'fascia','fas');Q_=P0-N0*(D_['mus']-.0012*np.exp(-(((np.linspace(-1,1,P0.shape[1])[None]+.25)%.75-.375)/.30)**2))[...,None];P.append(mk(Q_,REST,C_['mus'],'muscle','mus'));return P
CC=dict(R=CAM['R'],c=f0(PC[None])[0]+CAM['R'][0]*.004-CAM['R'][1]*.004,ppm=1680)
STEPS=[(0,0,0),(.16,0,0),(.34,0,0),(.52,0,0),(.68,0,0),(.80,0,0),(.80,.14,0),(.80,.32,0),(.80,.50,0),(.80,.52,.12),(.80,.52,.25)]
if __name__=='__main__':
    A=sys.argv[1:];ao=5 if 'q' in A else 14;o=[];print('PC',PC)
    for s in(STEPS[2:11:4] if 'q' in A else STEPS):
        d=render(scene(*s),CC,aon=ao,aol=.035,edge=.0035,pls=PLL);r=two(d);p=np.array(d['names']+[''])[d['pid']];r['p']=np.select([p=='leg',np.char.startswith(p,'fat'),np.char.startswith(p,'fas'),p=='mus'],[1,2,3,4],0).astype(np.int8);r['A']=d['A'].astype(np.float32);r['X']=d['X'].astype(np.float32);r['v']=d['v'].astype(np.float32);o.append(r);print(s,round(time.time()-t0,1),flush=True)
    pj=lambda q:tuple(float(x) for x in proj(CC,f0(q[None]))[0,:2]);pt={k:pj(P0[int(a*149),22]-N0[int(a*149),22]*d) for k,a,d in(('skin',.93,0),('fat',.68,.003),('fas',.42,.013),('mus',.12,.0142))}
    if 'q' not in A:pickle.dump(dict(f=o,pt=pt,PC=PC,CC=CC,CAM=CAM),open(AA+'peel.pkl','wb'))
    print(pt);show([(r['n'],None) for r in (o if 'q' in A else o[::2])],TT+'peel.png',1.5 if 'q' in A else 1)
