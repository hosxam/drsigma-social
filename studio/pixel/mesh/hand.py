from rt import *
import json
from scipy.spatial import cKDTree
def build():
    V=[];F=[];g=''
    for l in open('mh.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ':g=l.split()[1]
        elif l[:2]=='f ' and g=='body':
            q=[int(x.split('/')[0])-1 for x in l.split()[1:]];F+=[[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else [])
    V=np.array(V);F=np.array(F);S=json.load(open('default.mhskel'));WT=json.load(open('default_weights.mhw'))['weights']
    J=lambda n:V[S['joints'][n]].mean(0);B={n:(J(b['head']),J(b['tail'])) for n,b in S['bones'].items()}
    kn=[B[f'finger{i}-1.L'][0] for i in range(1,6)];wr=B['wrist.L'][0];u=kn[2]-wr;u/=np.linalg.norm(u);a=kn[1]-kn[4];n=np.cross(u,a);n/=np.linalg.norm(n);lat=np.cross(n,u)
    P=V.copy();T={}
    def rot(ax,an):
        ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*K+(1-np.cos(an))*K@K
    # curl (deg) per joint, relaxed resting hand; spread
    curl={2:(3,13,7),3:(7,16,8),4:(10,20,10),5:(14,20,10),1:(-4,4,8)};spr={2:5,3:1,4:-3,5:-7,1:0}
    M={}
    for f in range(1,6):
        G=np.eye(4)
        for j in range(1,4):
            nme=f'finger{f}-{j}.L';h,t=B[nme];d=t-h;d/=np.linalg.norm(d);ax=np.cross(n,d) if f>1 else np.cross(n*.55+lat*.83,d);R=rot(ax,np.radians(curl[f][j-1])*SG)
            if j==1:R=rot(n,np.radians(spr[f]))@R
            A=np.eye(4);A[:3,:3]=R;A[:3,3]=h-R@h;G=G@A;M[nme]=G.copy()
    acc=np.zeros((len(V),3));ws=np.zeros(len(V))
    for b,w in WT.items():
        if not b.endswith('.L'):continue
        w=np.array(w);ix=w[:,0].astype(int);ww=w[:,1:2];m=M.get(b);q=V[ix] if m is None else (V[ix]@m[:3,:3].T+m[:3,3]);acc[ix]+=q*ww;ws[ix]+=ww[:,0]
    k=ws>1e-6;P[k]=acc[k]/ws[k,None]
    el=B['lowerarm01.L'][0];ad=wr-el;al=np.linalg.norm(ad);ad/=al
    lw=np.zeros(len(V))
    for b,w in WT.items():
        if b.endswith('.L') and any(x in b for x in('lowerarm','wrist','metac','finger')):
            w=np.array(w);lw[w[:,0].astype(int)]+=w[:,1]
    keep=lw>.45;m=trimesh.Trimesh(P,F[keep[F].all(1)],process=False);r=trimesh.Trimesh(V,F[keep[F].all(1)],process=False)
    m.remove_unreferenced_vertices();r.remove_unreferenced_vertices()
    c=max(m.split(only_watertight=False),key=lambda x:len(x.faces)) if False else m
    for _ in range(2):
        a_,b_=trimesh.remesh.subdivide_loop(m.vertices,m.faces,1);c_,d_=trimesh.remesh.subdivide_loop(r.vertices,r.faces,1);m=trimesh.Trimesh(a_,b_,process=False);r=trimesh.Trimesh(c_,d_,process=False)
    tr=lambda nme,p:(M[nme][:3,:3]@p+M[nme][:3,3])
    jp={f:[tr(f'finger{f}-{j}.L',B[f'finger{f}-{j}.L'][0]) for j in(1,2,3)]+[tr(f'finger{f}-3.L',B[f'finger{f}-3.L'][1])] for f in range(1,6)}
    nd={f:M[f'finger{f}-3.L'][:3,:3]@n for f in range(1,6)}
    return m,r,dict(wr=wr,el=el,u=u,n=n,lat=lat,jp=jp,nd=nd,kn=kn)
SG=-1
if __name__=='__main__':
    import sys
    o=[]
    for SG in(-1,):
        m,r,I=build();u,n,l=I['u'],I['n'],I['lat']
        for s in(1,-1):
            nn=n*s;R=np.stack([u,np.cross(nn,u),nn]);c=I['kn'][2]-u*.5
            Q,t,N,p=cast(m,R,c,3.2,560,420);v=N@np.array([-.5,.6,.62]);o.append(np.where(t>=0,np.clip(v*.5+.5,0,1)*(.4+.6*ao(Q,t,N,p,1,10)),0))
    cv2.imwrite('p.png',(np.concatenate([np.concatenate(o[:2],1)])*255).astype(np.uint8));print(len(m.faces),I['jp'][2])
