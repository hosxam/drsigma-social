"""strip, patch, ring, coil, cup, blocks: small meshes, same ray tracer"""
import sys;sys.path.insert(0,'/home/claude/px/vid/zigzags')
from bake_ph import *
tm=trimesh
P=dict(foil=hx('2a2c40 464a62 666c86 888fa6 a8b0c2 c4cad8 dadfe8 ecf0f5 f8fafc ffffff ffffff'),pink=hx('4a0c30 7a1a48 a82e60 d04a7c ea6e98 f694b2 fcb8cc ffd8e2 fff0f4 ffffff ffffff'),
 white=hx('50485a 7c7486 a49caa c4bec8 dcd8de ecebee f8f8f8 ffffff ffffff ffffff ffffff'),mint=hx('06281e 0c4632 146a4a 1e9066 34b484 5ed0a2 92e4c0 c2f4dc e8fdf2 ffffff ffffff'),card=hx('141a3c 222c5c 34427e 4a5ca0 667cbe 88a0d6 aec2e8 d0ddf4 eaf1fb ffffff ffffff'),
 cardg=hx('04261e 0a4234 12604c 1c8066 30a082 56be9e 88d8bc bcecd8 e2f9ee ffffff ffffff'),skin2=hx('4a2414 74402a 9e6244 c08460 d8a47e e8c09c f4d6b8 fce8d2 fff6ea ffffff ffffff'),cu=hx('2c0c04 581e0a 883814 b45824 d87c3c f0a25e fcc48a ffe2ba fff4e2 ffffff ffffff'),
 clear=hx('28405c 446484 688cac 8eb2cc b2d0e0 cfe4ee e4f1f7 f4fafc ffffff ffffff ffffff'),aura=hx('140a34 261458 3c2280 5636a6 7450c8 9474e0 b49cf0 d2c4f8 eae2fd ffffff ffffff'),pill=hx('3c0620 640e34 901c4c b83066 d64e82 ea789e f6a4bc fccad8 ffe8ee ffffff ffffff'),
 stone=hx('0a1020 141c32 202a46 303c5c 444f72 5c688a 7a86a4 9ca6be c0c8d8 e2e7ef ffffff'),tea=hx('2a0e04 4e200a 783814 a05420 c07430 d89448 ecb46a f8d296 fdeac6 fffaf0 ffffff'))
def T(m,x=0,y=0,z=0,s=(1,1,1),r=None):
    v=np.asarray(m.vertices)*np.array(s)
    if r is not None:v=v@rotz(r).T
    return tm.Trimesh(v+np.array([x,y,z]),m.faces,process=False)
def shot(parts,**k):
    L=[]
    for i,(m,p,st) in enumerate(parts):n=f'q{i}';O._C[n]=[(n,m)];L.append((n,'.',P[p],st))
    return sprite(L,**dict(dict(yaw=0,pitch=0,aon=16,aol=.25,edge=.005),**k))
def tube(pts,r,n=12):
    pts=np.array(pts,float);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];a=np.cross(t,[0.13,.21,1]);a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(t,a);R=np.broadcast_to(np.asarray(r,float),(len(pts),));V=[];F=[]
    for i in range(len(pts)):
        for q in np.linspace(0,2*np.pi,n,endpoint=False):V.append(pts[i]+R[i]*(a[i]*np.cos(q)+b[i]*np.sin(q)))
    N=len(pts)
    for i in range(N-1):
        for j in range(n):c,d=i*n+j,i*n+(j+1)%n;F+=[(c,d,c+n),(d,d+n,c+n)]
    V+=[pts[0],pts[-1]];
    for j in range(n):F+=[(N*n,(j+1)%n,j),(N*n+1,(N-1)*n+j,(N-1)*n+(j+1)%n)]
    m=tm.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
join=lambda q:tm.util.concatenate(q)
sph=tm.creation.icosphere(subdivisions=3)
def strip(cardp,pal,last,holes=()):
    q=[(box(2.5,1.62,.07,r=.12),cardp,'x'),(T(box(2.28,1.40,.05,r=.08),z=.05),'foil','cartilage')];A=[];B=[];rim=[];dent=[]
    for r in range(4):
        for c in range(7):
            x,y=-.93+c*.31,.51-r*.34
            rim.append(T(sph,x,y,.07,(.138,.138,.045)))
            if (r,c) in holes:continue
            (B if r==3 and last else A).append(T(sph,x,y,.11,(.098,.098,.075)))
    q+=[(join(rim),'clear','cartilage'),(join(A),pal,'cartilage')]
    if B:q.append((join(B),'white','cartilage'))
    return q
sl=lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'],view=d['view'])
if __name__=='__main__':
    o={};K=dict(yaw=-6,pitch=16)
    o['coc']=shot(strip('card','pink',True),w=250,h=170,ext=1.85,cen=(0,0,0),**K);o['coc1']=shot(strip('card','pink',True,((1,3),)),w=250,h=170,ext=1.85,cen=(0,0,0),**K)
    o['big']=shot(strip('card','pink',True),w=420,h=520,ext=2.30,cen=(0,0,0),yaw=-10,pitch=24);o['big1']=shot(strip('card','pink',True,((1,3),)),w=420,h=520,ext=2.30,cen=(0,0,0),yaw=-10,pitch=24);o['bigc']=tuple(float(x) for x in o['big']['pix'](np.array([0,.17,.12])))
    o['pop']=shot(strip('cardg','mint',False),w=250,h=170,ext=1.85,cen=(0,0,0),**K)
    pt=box(1.0,1.0,.05,r=.16);v=pt.vertices.copy();pt2=tm.remesh.subdivide(v,pt.faces);pt=tm.Trimesh(*pt2,process=False);v=pt.vertices.copy();v[:,2]+=.16*np.clip((v[:,0]+v[:,1])-.35,0,1)**1.3;pt=tm.Trimesh(v,pt.faces,process=False)
    o['patch']=shot([(pt,'skin2','bone'),(T(box(.70,.70,.02,r=.10),-.06,-.06,.035),'skin2','x')],w=130,h=130,ext=1.35,yaw=-12,pitch=20,cen=(0,0,0),roll=8)
    a=np.linspace(0,2*np.pi,73);o['ring']=shot([(tube(np.stack([.5*np.cos(a),.5*np.sin(a),0*a],1),.062,16),'clear','cartilage')],w=130,h=130,ext=1.35,yaw=-14,pitch=30,cen=(0,0,0))
    x=np.linspace(-1,1,41);arm=np.stack([.48*x,.62-.10*np.abs(x)**2.2,0*x],1);st=[(tube(arm,.045+.012*(np.abs(x)>.93)),'white','cartilage'),(tube([(0,.62,0),(0,.3,0),(0,0,0),(0,-.5,0),(0,-.58,0)],[.05,.05,.05,.05,.062]),'white','cartilage')]
    h=np.linspace(0,1,400);th=h*2*np.pi*19;st.append((tube(np.stack([.062*np.cos(th),.40-.78*h,.062*np.sin(th)],1),.017,7),'cu','cartilage'))
    z=np.linspace(0,1,40);st+= [(tube(np.stack([s*(.02+.10*z+.03*np.sin(z*5+s)),-.58-.62*z,.02*np.sin(z*6)],1),.012,7),'card','x') for s in(-1,1)]
    o['coil']=shot(st,w=170,h=250,ext=2.15,yaw=-16,pitch=12,cen=(0,-.25,0),roll=-6)
    # cup and saucer from above
    sau=lathe([(0,0),(.5,0),(.62,.03),(1.0,.12),(1.02,.15),(.98,.16),(.62,.07),(0,.05)],64,'y');cup=lathe([(.30,.05),(.42,.12),(.56,.40),(.62,.66),(.60,.68),(.57,.66),(.50,.40),(0,.38)],64,'y');tea=lathe([(0,.585),(.575,.585)],64,'y');hn=tube(np.stack([.58+.24*np.sin(np.linspace(0,np.pi,20)),.22+.34*np.linspace(0,1,20),0*np.zeros(20)],1),.05)
    o['cup']=shot([(sau,'card','cartilage'),(cup,'white','cartilage'),(tea,'tea','x'),(hn,'white','cartilage')],w=170,h=170,ext=2.3,yaw=35,pitch=62,cen=(0,.2,0))
    for n,p,hh in(('aura','aura',.92),('pill','pill',.92),('base','stone',.62)):
        ww=2.0 if n!='base' else 2.5;m=box(ww,hh,1.0 if n!='base' else 1.3,r=.09,n=6);d=shot([(m,p,'bone')],w=250,h=170,ext=2.05 if 0 else 1.75,yaw=-20,pitch=16,cen=(0,0,0));z_=.5 if n!='base' else .65;c=[d['pix'](np.array(q)) for q in((-ww/2+.10,hh/2-.10,z_),(ww/2-.10,hh/2-.10,z_),(-ww/2+.10,-hh/2+.10,z_))];d['cor']=[(float(a_),float(b_)) for a_,b_ in c];o[n]=dict(sl(d),cor=d['cor']);d['h']=0;print(n,d['cor'],d['view']['s']*hh*np.cos(np.radians(16)))
    pickle.dump({k:(sl(v) if isinstance(v,dict) and 'cor' not in v else v) for k,v in o.items()},open(HERE+'a/props.pkl','wb'))
    show([o[k] for k in('coc','coc1','pop','patch','ring','coil','cup','aura','pill','base')],HERE+'t/p1.png',bg=(60,90,90),k=1);show([o['big1']],HERE+'t/p2.png',bg=(60,90,90),k=1)
