"""inside pictures: opened stomach on the real duodenum, pancreas and spleen; one acid cell with its blood vessel; gut tube; kidney tubule with gates; both kidneys"""
import time;t0=time.time()
from body import *
from geo import cat,cyl,loft
from skimage.measure import marching_cubes
from scipy.interpolate import CubicSpline
import pickle,math
A_=HERE+'a/'
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
class Gd:
    def __init__(s,x,y,z,S):
        s.S=S;s.ax=[np.arange(a,b,S,np.float32) for a,b in(x,y,z)];s.G=np.stack(np.meshgrid(*s.ax,indexing='ij'),-1)
    def tube(s,P,R,m0=.45):
        P=np.array(P,np.float32);R=np.broadcast_to(np.array(R,np.float32),(len(P),));best=np.full(s.G.shape[:3],m0,np.float32)
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];m=max(R[i],R[i+1])+m0;lo,hi=np.minimum(a,b)-m,np.maximum(a,b)+m;ix=tuple(slice(*np.searchsorted(q,[l,h])) for q,l,h in zip(s.ax,lo,hi));g=s.G[ix]
            if g.size==0:continue
            v=b-a;q=np.clip(((g-a)@v)/(v@v+1e-9),0,1);d=np.linalg.norm(g-a-q[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*q);np.minimum(best[ix],d,out=best[ix])
        return best
    def mesh(s,f):
        v,F,n,_=marching_cubes(f,0.);return trimesh.Trimesh(v*s.S+np.array([a[0] for a in s.ax]),F[:,::-1],process=False)
smin=lambda a,b,k:(lambda h:b+(a-b)*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
hxs=dict(wall='2a0610 52101c 7c202a a4383a c4544c dc7862 ec9c80 f6bea0 fcdcc4 fff0e2 ffffff',lin='2a0820 4e1236 762050 a03468 c45080 dc7298 ee98b2 f8bccc fedce2 fff0f2 ffffff',vio='140a2c 261648 3c2668 563a8a 7254a8 8e72c0 a992d4 c4b2e4 dcd0f0 f0eafa ffffff',cel='34102a 581c40 7e2e56 a2466a c0627c d68290 e6a2a8 f2c0c0 fadcd8 fff0ec ffffff',cel2='2c0c34 48184e 662a68 86407e a45c94 be7aaa d49abe e6bad2 f4d8e6 fceef4 ffffff',
 par='341006 5a200a 843612 ac521e cc7234 e29452 f0b478 f8d0a0 fde6c8 fff5e6 ffffff',nuc='0a0a30 16164e 26266e 3c3c90 5656ae 7474c8 9494dc b4b4ec d2d2f6 ececfc ffffff',mit='3a0a1c 661430 942444 bc3c56 d85c6c ea8086 f6a6a2 fccac0 ffe6dc fff6f0 ffffff',ves='20040c 44081a 6c1026 961e32 bc3440 d85452 ec786c f8a08c fdc6b0 ffe6d8 ffffff',
 tubw='3a1c06 62340c 8c5016 b27024 d09038 e4b058 f2cc80 fae2aa fef2d2 fffaee ffffff',gate='06281e 0a4632 126848 1e8a60 34aa7a 58c698 84dab6 b0ead0 d6f6e8 f0fcf8 ffffff',gateK='1e0634 380e5a 561c82 7630a8 944cc8 ae6ede c694ee dcb8f8 eedafe f9f0ff ffffff',kid='2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff',ure='3a2608 644414 8e6824 b48e3c d2b05c e6cc80 f4e2a8 fcf0cc fffaea ffffff ffffff',blad='2c0a14 501424 782438 9c3a4c ba5662 d0767a e29894 f0bab0 fadad0 fff0ea ffffff')
PP={k:hx(v) for k,v in hxs.items()}
def spr(parts,sc=40.,**kk):
    L=[]
    for i,(m,p,s) in enumerate(parts):n='az%d'%i;O._C[n]=[(n,trimesh.Trimesh(np.asarray(m.vertices)/sc,m.faces,process=False))];L.append((n,'.',PP[p] if isinstance(p,str) else p,s))
    V=dict(dict(w=300,h=520,ext=6.,cen=(0,0,0),yaw=0,pitch=0,aon=AON,aol=1.2,edge=.10),**kk);return sprite(L,**dict(V,ext=V['ext']/sc,cen=tuple(np.array(V['cen'])/sc),aol=V['aol']/sc,edge=V['edge']/sc*(.2367/(V['ext']/sc))))
def pk(d,sc=1.):return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int16),names=d['names'],P=(d['P']*sc).astype(np.float32),view=d['view'])
def out(n,o,ds):
    if AON>6:pickle.dump(o,open(A_+n+'.pkl','wb'))
    show(ds,HERE+'t/'+n+'.png',(24,14,40),2);print(n,round(time.time()-t0,1),flush=True)
A=sys.argv[1:];AON=4 if 'q' in A else 20
def ell(c,r,sub=4,n=0.,seed=0):
    m=trimesh.creation.icosphere(sub);v=np.asarray(m.vertices);w=1+n*vn(v,3.,seed)[:,None] if n else 1.;return trimesh.Trimesh(v*w*np.array(r)+np.array(c),m.faces,process=False)
if 'sto' in A:
    D=[m for n,m in O._load('sbowel') if n=='VH_M_duodenum_superior'][0];v=np.asarray(D.vertices);print('duo sup',v.min(0),v.max(0));st=v[v[:,0]>v[:,0].max()-.004].mean(0);print('start',st)
    g=Gd((-.05,.16),(.26,.50),(-.03,.125),.0011);Z=.062
    B=spl([st+[-.004,0,.0],st+[.010,-.004,.008],(.030,.318,.050),(.060,.322,Z),(.080,.352,Z),(.082,.392,Z),(.078,.420,Z-.004)],70);R=np.interp(np.linspace(0,1,70),[0,.08,.16,.32,.5,.72,1],[.0095,.0075,.0145,.024,.032,.037,.029])
    E=spl([(.012,.52,.020),(.014,.470,.030),(.026,.430,.045),(.052,.405,Z)],30)
    inn=smin(g.tube(B,R,.03),g.tube(E,.0085,.03),.012);rg=.0016*np.sin(g.G[...,0]*330+4*np.sin(g.G[...,1]*70)+g.G[...,1]*160)*np.clip(.5-inn/.004,0,1);inn2=inn+rg.astype(np.float32);cut=g.G[...,2]-(Z-.002)
    lin=np.maximum(np.maximum(inn-.0024,-inn2),cut);wal=np.maximum(np.maximum(inn-.0060,-(inn-.0024)),cut+.0006);wal=np.maximum(wal,-(np.linalg.norm(g.G-(st+[-.012,0,0]).astype(np.float32),axis=-1)-.011))
    ms=[('m_wal',g.mesh(wal)),('m_lin',g.mesh(lin))]
    for n,m in ms:O._C[n]=[(n,m)]
    V=dict(w=300,h=520,ext=.30,cen=(.040,.345,.0),yaw=0,pitch=0,aon=AON,aol=.03)
    d=sprite([('liver','.','liver','wet',lambda v:v+np.array([-.012,.012,-.05])),('spleen','.','spleen','wet'),('pancreas','.','pancreas','lobe'),('sbowel','duodenum_(sup|desc)|ampulla','gut','tube'),('sbowel','duodenum_hori','gut','tube',lambda v:v+np.clip((v[:,:1]+.034)/.03,0,1)*np.array([[0,0,-.11]])),('sbowel','duodenum_asc|jejunum|ileum','gut','tube',lambda v:v+np.array([0,0,-.11])),('m_wal','.',PP['wall'],'tube'),('m_lin','.',PP['lin'],'wet')],**V);o=pk(d);o['B']=np.stack(d['pix'](B),1);o['E']=np.stack(d['pix'](E),1);out('sto',o,[d])
if 'cell' in A:
    P=[];r=np.random.default_rng(4);g=Gd((-1.9,1.9),(-3.1,1.3),(-1.3,.6),.026)
    X,Y,Z=[g.G[...,i] for i in range(3)]
    rb=lambda cx,cy,hx_,hy,hz,rr:np.linalg.norm(np.stack([np.maximum(np.abs(X-cx)-hx_+rr,0),np.maximum(np.abs(Y-cy)-hy+rr,0),np.maximum(np.abs(Z+.35)-hz+rr,0)],-1),axis=-1)-rr
    # neighbours: tall cells left and right, two rows deep
    for j,(cx,w,top) in enumerate(((-1.72,.36,.82),(-1.06,.33,.92),(1.06,.33,.90),(1.72,.36,.80))):P.append((g.mesh(np.maximum(rb(cx,(top-.95)/2,w,(top+.95)/2,.62,.26),g.G[...,2]-.24)),('cel','cel2')[j%2],'wet'));P.append((ell((cx,-.45,.20),(.20,.24,.16)),'nuc','wet'))
    for cx in(-1.4,-.7,0,.7,1.4):P.append((ell((cx,.1,-1.15),(.42,.95,.35)),'cel2','wet'))
    # the acid cell: wide, pear shaped, opened, a forked channel to the stomach
    bod=smin(rb(0,-.20,.62,.72,.66,.40),rb(0,.45,.42,.50,.5,.30),.25);can=smin(g.tube(spl([(0,1.3,.05),(0,.70,.0),(-.05,.35,-.05)],16),np.linspace(.22,.17,16)),smin(g.tube(spl([(-.05,.40,-.05),(-.25,.20,-.05),(-.40,-.05,-.05)],12),.13),g.tube(spl([(-.05,.40,-.05),(.18,.22,-.05),(.38,.0,-.05)],12),.13),.05),.06)
    shl=np.maximum(np.maximum(np.maximum(bod,-(bod+.10)),Z-.10),-can);cyt=np.maximum(np.maximum(bod+.08,Z+.10),-can);P.append((g.mesh(shl),'par','wet'));P.append((g.mesh(cyt),'par','wet'));P.append((ell((.02,-.52,-.02),(.27,.24,.24)),'nuc','wet'))
    mt=[]
    for i in range(200):
        p=np.array([r.uniform(-.55,.55),r.uniform(-.82,.6),.0-.09]);
        if len(mt)>26:break
        ii=tuple(int(np.searchsorted(a,q)) for a,q in zip(g.ax,p));
        if bod[ii]>-.20 or can[ii]<.11 or np.hypot((p[0]-.02)/.36,(p[1]+.52)/.33)<1 or any(np.linalg.norm(p-q)<.17 for q in mt):continue
        mt.append(p);a=r.uniform(0,3.14);m=ell((0,0,0),(.095,.048,.05),2);v=np.asarray(m.vertices);v=np.stack([v[:,0]*math.cos(a)-v[:,1]*math.sin(a),v[:,0]*math.sin(a)+v[:,1]*math.cos(a),v[:,2]],1)+p;P.append((trimesh.Trimesh(v,m.faces,process=False),'mit','wet'))
    # the blood vessel below
    L=spl([(-2.2,-1.95,-.25),(-1,-1.90,-.25),(0,-1.86,-.25),(1,-1.90,-.25),(2.2,-1.98,-.25)],50);ti,to=g.tube(L,.62),g.tube(L,.76);P.append((g.mesh(np.maximum(np.maximum(to,-ti),Z+.02)),'ves','tube'))
    d=spr(P,ext=5.2,cen=(0,-.55,0));o=pk(d,40.);o['vi']=len(P)-1;out('cell',o,[d])
if 'gut' in A:
    g=Gd((-1.9,1.9),(-3.0,3.0),(-1.4,.6),.028);C=spl([(1.5,3.2,-.2),(.95,2.2,-.2),(-.05,1.35,-.2),(-.42,.2,-.2),(-.10,-1.0,-.2),(.45,-2.0,-.2),(.6,-3.2,-.2)],70);DU=spl([(2.1,.75,-.2),(1.3,.55,-.2),(.75,.25,-.2),(.2,-.05,-.2)],30)
    f=g.tube(C,.80);dk=g.tube(DU,.21);vil=.055*np.sin(g.G[...,1]*21+2.*np.sin(g.G[...,0]*5))*np.sin(g.G[...,0]*13+g.G[...,2]*19);i1=smin(f,dk,.12);cu=g.G[...,2]-.0
    lin=np.maximum(np.maximum(i1-.10,-(i1+.07+vil.astype(np.float32))),cu);wal=np.maximum(np.maximum(np.minimum(f-.26,dk-.17),-(i1-.10)),cu-.03);r=np.random.default_rng(2);pan=[ell((1.0+.23*(i%6)+r.uniform(-.06,.06),1.35-.30*(i//6)+r.uniform(-.06,.06),-.55),(.20,.20,.2),2) for i in range(48)]
    pan=[m for m in pan if g.tube(C,.8)[tuple(np.clip([int((c-a[0])/g.S) for c,a in zip(np.asarray(m.vertices).mean(0),g.ax)],0,[len(a)-1 for a in g.ax]))]>.2]
    d=spr([(g.mesh(wal),'wall','tube'),(g.mesh(lin),'lin','wet'),(cat(*pan),'tubw','lobe')],ext=5.2);o=pk(d,40.);o['C']=np.stack(d['pix'](C/40),1);o['D']=np.stack(d['pix'](DU/40),1);out('gut',o,[d])
GY=(1.25,.25,-1.0)                              # salt gate, water gate, potassium gate
if 'tub' in A:
    g=Gd((-1.9,1.9),(-3.0,3.0),(-1.4,.6),.028);T=[(-.72+.05*math.sin(y*1.3),y,-.2) for y in np.linspace(-3.2,3.2,40)];VV=[(1.22+.05*math.sin(y*1.1+1),y,-.2) for y in np.linspace(-3.2,3.2,40)]
    ti,to=g.tube(T,.62),g.tube(T,.62+.52);vi,vo=g.tube(VV,.50),g.tube(VV,.62);Y=g.G[...,1];cel=.035*np.abs(np.sin(Y*3.1))**.3
    ch=g.tube([(-.4,GY[0],-.03),(1.1,GY[0],-.03)],.13)
    for y in GY[1:]:ch=np.minimum(ch,g.tube([(-.4,y,-.03),(1.1,y,-.03)],.13))
    cu=g.G[...,2]+.0;tw=np.maximum(np.maximum(np.maximum(to-cel.astype(np.float32),-ti),-ch),cu);tw=np.maximum(tw,-(vo));vw=np.maximum(np.maximum(np.maximum(vo,-vi),-ch),cu-.02);P=[(g.mesh(tw),'tubw','wet'),(g.mesh(vw),'ves','tube')]
    for y in np.arange(-2.6,2.9,1.02):
        for x in(-1.60,.13):
            if x>0 and min(abs(y-q) for q in GY)<.30:y=y+.42
            P.append((ell((x,y,-.02),(.15,.21,.12)),'nuc','wet'))
    for k,y in enumerate(GY):
        for x in(-.16,.62):P.append((trimesh.Trimesh(np.asarray((m:=trimesh.creation.torus(.20,.075,48,20)).vertices)[:,[2,1,0]]*np.array([1.5,1,1])+np.array([x,y,-.10]),m.faces[:,::-1],process=False),'gateK' if k==2 else 'gate','wet'))
    d=spr(P,ext=5.2);o=pk(d,40.);o['gy']=[float(d['pix'](np.array([0,y,0])/40)[1]) for y in GY];o['xs']=[float(d['pix'](np.array([x,0,0])/40)[0]) for x in(-.72,.24,1.22)];out('tub',o,[d])
if 'kid' in A:
    k=lambda f:np.concatenate([np.asarray(m.vertices) for n,m in O._load(f) if 'hilum' in n]).mean(0)
    kl,kr=k('k1.glb'),k('kr.glb');bl=[m for n,m in O._load('bladder')];bv=np.concatenate([np.asarray(m.vertices) for m in bl]);bc=(bv.min(0)+bv.max(0))/2;print(kl,kr,bc);UL=spl([kl,kl+[-.012,-.020,.004],(.026,.19,-.01),(.034,.11,-.02),bc+[.022,.012,-.012],bc+[.010,.0,-.004]],60);UR=spl([kr,kr+[.010,-.020,.004],(-.030,.18,-.01),(-.040,.11,-.02),bc+[-.022,.012,-.012],bc+[-.010,.0,-.004]],60)
    def tb(p,r):
        T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);R=[]
        for c,q in zip(p,T):n=np.cross(q,[0,0,1.]);n/=np.linalg.norm(n);b=np.cross(q,n);th=np.linspace(0,2*np.pi,16,endpoint=False);R.append(c+r*(np.outer(np.cos(th),n)+np.outer(np.sin(th),b)))
        m=loft(R);m.fix_normals();return m
    O._C['m_ur']=[('m_ur',tb(UL,.0028)),('m_ur2',tb(UR,.0028))]
    o={}
    d=sprite([('m_ur','.',PP['ure'],'smooth'),('k1.glb','capsule',PP['kid'],'lobe'),('kr.glb','capsule',PP['kid'],'lobe'),('bladder','fundus|neck',PP['blad'],'wet'),('bv.glb','renal_artery|abdominal_aorta','artery','smooth'),('bv.glb','renal_vein|inferior_vena','vein','smooth')],w=300,h=520,ext=.40,cen=(.004,.185,0),yaw=0,pitch=0,aon=AON,aol=.03);o=pk(d);o['UL']=np.stack(d['pix'](UL),1);o['UR']=np.stack(d['pix'](UR),1);o['bc']=np.stack(d['pix'](bc[None]),1)[0];out('kid',o,[d])

if 'ves' in A:
    g=Gd((-1.95,1.95),(-3.0,3.0),(-1.9,.4),.03);T=[(.10*math.sin(y*.9),y,-.25) for y in np.linspace(-3.3,3.3,40)];G=g.G;an=np.arctan2(G[...,2]+.25,G[...,0]);n_=.014*np.sin(G[...,1]*9+1.5*np.sin(an*3))+.02*np.sin(an*9+G[...,1]*2);ti=g.tube(T,1.0);f=ti-.0
    a=np.maximum(np.maximum(f-.12,-(f+n_.astype(np.float32))),G[...,2]);b=np.maximum(np.maximum(f-.34,-(f-.13)),G[...,2]-.0);c=np.maximum(np.maximum(f-.62,-(f-.36)),G[...,2]-.03)
    d=spr([(g.mesh(a),'ves','wet'),(g.mesh(b),'wall','tube'),(g.mesh(c),'tubw','lobe')],ext=5.2);out('ves',pk(d,40.),[d])
