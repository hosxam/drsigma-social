"""brain cells as real solids (body, branching arms, axon), lit and quiet; and the heart with quivering upper rooms"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/secondcoffee']
from organ import *
import organ as O,time
from skimage.measure import marching_cubes
OUT='/home/claude/px/vid/secondcoffee/a/';T0=time.time()
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cell(seed):
    r=np.random.default_rng(seed);S=[];tips=[]
    def arm(p,d,rad,L,dep):
        p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);n=5;path=[p.copy()]
        for i in range(n):
            q=p+d*L/n;r2=rad*(1-.55*(i+1)/n);S.append((p.copy(),q.copy(),rad*(1-.55*i/n),r2));p=q;path.append(p.copy());d=d+r.normal(0,.22,3)*np.array([1,1,.5]);d/=np.linalg.norm(d)
        if dep>0:
            for s in(-1,1):a=s*r.uniform(.35,.65);c,z=np.cos(a),np.sin(a);path2=arm(p,(d[0]*c-d[1]*z,d[0]*z+d[1]*c,d[2]+r.normal(0,.25)),rad*.45,L*r.uniform(.55,.8),dep-1);tips.append(np.array(path+path2))
        return path
    a0=r.uniform(0,.5)
    for a in(np.pi/2+a0*.3,np.pi*.95,np.pi*1.32,np.pi*1.72,.12):arm((.34*np.cos(a),.40*np.sin(a),0),(np.cos(a),np.sin(a),r.normal(0,.3)),.17 if a>1.4 and a<2 else .13,1.05 if a>1.4 and a<2 else .72,2)
    lo=np.array([-2.3,-2.3,-.9]);st=.045;ax=[np.arange(l,h,st) for l,h in zip(lo,(2.3,2.6,.9))];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32);D=(np.sqrt((X[...,0]/.42)**2+((X[...,1]-.02)/.52)**2+(X[...,2]/.40)**2)-1)*.42
    for p,q,a,b in S:
        m=(np.minimum(p,q)-a-.25,np.maximum(p,q)+a+.25);ix=tuple(slice(max(0,int((m[0][i]-lo[i])/st)),int((m[1][i]-lo[i])/st)+2) for i in range(3));Z=X[ix];d=q-p;u=np.clip(((Z-p)@d)/(d@d),0,1);D[ix]=smin(D[ix],np.linalg.norm(Z-p-u[...,None]*d,axis=-1)-(a+u*(b-a)),.10)
    v,f,_,_=marching_cubes(D,0,spacing=(st,)*3);m=trimesh.Trimesh(v+lo,f[:,::-1],process=False);trimesh.smoothing.filter_laplacian(m,lamb=.4,iterations=3);return m,tips
LIT=hx('3a0f14 6a1e1c 9c3a22 cc6028 ee8a34 ffb24a ffd274 ffeaa6 fff8d8 ffffff ffffff');DIM=hx('0a0c20 121834 1c2648 28365e 364a76 466090 5c78a6 7a94bc 9cb2d0 c2d0e4 e6eef8')
if __name__=='__main__':
    o=[]
    for s in(3,8,15,22):
        m,t=cell(s);O._C['nc']=[('nc',m)];K=dict(w=230,h=240,ext=4.9,cen=(0,.12,0),aon=16,aol=.5,edge=.03);a=sprite([('nc','.',LIT,'wet')],**K);b=sprite([('nc','.',DIM,'wet')],**K);o.append(dict(lit=a['im'],dim=b['im'],m=a['m'],tips=[np.stack([np.ravel(z) for z in a['pix'](p)],1) for p in t]));print(s,round(time.time()-T0,1),flush=True)
    import sec
    from kit import noise
    F=[];r=np.random.default_rng(4);A0,A1,R0,R1=[np.array(x,float) for x in(sec.LA0,sec.LA1,sec.RA0,sec.RA1)]
    for v in(.35,.6,.85):
        for j in range(4):
            sec.LA1=A1+r.normal(0,3.2,A1.shape)*(np.arange(len(A1))[:,None]<6);sec.LA0=sec.LA1;sec.RA1=R1+r.normal(0,3.2,R1.shape)*((np.arange(len(R1))[:,None]<4)|(np.arange(len(R1))[:,None]>7));sec.RA0=sec.RA1;f=sec.bake(v,.9,1. if j%2 else .5,0. if v>.5 else 1.);F.append(f[0])
    print('heart',round(time.time()-T0,1));pickle.dump(dict(cells=o,heart=F),open(OUT+'cell.pkl','wb'),4)
    I=[x['lit']*x['m'][...,None]+(~x['m'][...,None])*np.uint8(30) for x in o]+[o[0]['dim']*o[0]['m'][...,None]];cv2.imwrite('/home/claude/px/vid/secondcoffee/t/cell.png',np.concatenate([np.pad(i,((0,280),(0,0),(0,0))) for i in I]+[F[0],F[9]],1)[...,::-1].astype(np.uint8))
