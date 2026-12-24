"""lower spine seen from BEHIND with the bony arches taken off: cord ends at L1/L2, below it 18 roots hang as a loose tail"""
from sp3 import *
import time
A_=D+'a/'
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,flush=True)
def vopen():
    n=np.array([170,100,110]);lo=np.array([-.052,-.030,-.040]);hi=np.array([.052,.026,.024]);g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)];x,y,z=np.meshgrid(*g,indexing='ij');x=np.abs(x)
    def cap(a,b,r1,r2):
        a=np.array(a);b=np.array(b);ab=b-a;q=np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((x-a[0]-q*ab[0])**2+(y-a[1]-q*ab[1])**2+(z-a[2]-q*ab[2])**2)-(r1+(r2-r1)*q)
    A,Bx,Hh=.0174,.0245,.0137;k=1-.10*np.clip(1-(y/Hh)**2,0,1);r=((x/(Bx*k))**2.3+(np.abs(z)/(A*k))**2.3)**(1/2.3);d=np.maximum((r-1)*A,np.abs(y)-Hh+.0011*np.clip(1-r*r,0,1));d=np.maximum(d,-(np.hypot(x,(z+.0280))-.0112))
    d=smin(d,cap((.0170,.005,-.010),(.0185,.004,-.034),.0052,.0056));d=smin(d,cap((.0190,.003,-.022),(.046,.007,-.027),.0052,.0040));d=smin(d,cap((.0195,.004,-.030),(.0205,-.012,-.033),.0054,.0046));d=smin(d,cap((.0195,.004,-.028),(.0215,.017,-.030),.0052,.0040))
    d=np.maximum(d,-z-.0335)                                   # sawn flat, arch taken off
    V,F,_,_=marching_cubes(np.pad(d,1,constant_values=.01),0.,spacing=tuple((hi-lo)/(n-1)));V=V+lo-(hi-lo)/(n-1);m=trimesh.Trimesh(V,F[:,::-1],process=False)
    if m.volume<0:m.invert()
    return m
f2=D+'a/vopen.pkl'
if not os.path.exists(f2):pickle.dump(vopen(),open(f2,'wb'))
VO=pickle.load(open(f2,'rb'))
def wfull(f,x,a,b):n,t=fr(f['th']);return np.stack([X0+x,f['c'][0]+a*t[0]+b*n[0],f['c'][1]+a*t[1]+b*n[1]],-1)
def tb(P,r,m=60):
    from scipy.interpolate import CubicSpline as CS
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CS(d,P)(np.linspace(0,d[-1],m));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.linspace(0,2*np.pi,8,endpoint=False);u=np.cross(T,[0,0,1.]);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;w=np.cross(T,u);r=np.broadcast_to(r,(m,)) if np.size(r)==1 else np.interp(np.linspace(0,1,m),np.linspace(0,1,len(r)),r)
    V=(C[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None])).reshape(-1,3);F=[]
    for i in range(m-1):
        for j in range(8):p,q=i*8+j,i*8+(j+1)%8;F+=[[p,q,p+8],[q,q+8,p+8]]
    x=trimesh.Trimesh(V,np.array(F),process=False);x.fix_normals();return x
IVO=hx('4a2e14 7a5224 aa7c3c d0a45c e8c684 f4deac fcf0d2 fffaf0 ffffff');COR=hx('5a3a14 8a6020 b88c38 dab25a eed088 f8e6b4 fff6dc ffffff ffffff');DURA=hx('241036 38204e 503068 6a4684 866199 a481b4 c2a4cc dcc8e2 f2e8f4')
S=st(age=(0,.05,.1,.35,.15));V,QD=build(S);C=canal(V);CY=C[:,0][::-1];CZ=C[:,1][::-1]
def cz(y):return np.interp(y,CY,CZ)
yL=lambda i:V[i]['c'][0]                                     # body centre height, 0=L5..4=L1
YT=yL(4)-.016                                                # tip of the cord: L1/L2
def strands(ph):
    """name -> mesh ; b = legs, g = bladder, o = bowel, v = saddle skin"""
    o={'b':[],'g':[],'o':[],'v':[]};r=np.random.default_rng(5)
    def wav(y,k,am):return am*(np.sin(y*95+k*1.7+ph)+.5*np.sin(y*190+k*2.9-ph*1))
    def one(kind,s,x0,x1,z0,exit_,k):
        ys=np.linspace(YT+.013-.003*(k%4),exit_[1] if exit_ else .088,16);u=np.linspace(0,1,16);P=[]
        for y,q in zip(ys,u):
            env=np.sin(np.pi*min(1,q*1.02))**.7;x=s*(x0+(x1-x0)*q**.8)+wav(y,k,.0017)*env;zz=cz(y)-z0-.0012*np.sin(k*2.1+q*5)*env;P.append((X0+x,y,zz))
        if exit_:
            ex,ey=exit_;P=P[:-1]+[(X0+s*(x1+.006),ey-.004,cz(ey)+.002),(X0+s*.030,ey-.013,cz(ey)+.010),(X0+s*.045,ey-.030,cz(ey)+.016)]
        o[kind].append(tb(P,np.array([.0002,.0008]+[1.]*0+[.00125 if exit_ else .00105]*14),80))
    k=0
    for s in(1,-1):
        for i,(v_,x0) in enumerate(((3,.0056),(2,.0050),(1,.0044),(0,.0038))):      # L2 L3 L4 L5
            for m in(0,1):one('b',s,x0-.0008*m,.0118-.0010*m,.0014*(m)-.001*i*.5,(0,yL(v_)+.001),k);k+=1
        for m in(0,1):one('b',s,.0032+.0007*m,.0100-.001*m,.0022,None,k);k+=1        # S1
    for kind,xs in(('g',(-.0016,.0022)),('o',(-.0032,.0004)),('v',(-.0006,.0034,-.0046))):
        for x in xs:one(kind,1,x*.7,x*1.35,.0048+.0007*(k%3),None,k);k+=1
    return {a:trimesh.util.concatenate(b) for a,b in o.items()}
def back(ph,H,nosac=False,ribs=True):
    L=[];reg('b_v',trimesh.util.concatenate([trimesh.Trimesh(wfull(f,np.asarray(VO.vertices)[:,0]*f['A']/.0172,np.asarray(VO.vertices)[:,2]*f['A']/.0172,np.asarray(VO.vertices)[:,1]*f['H']/.0272),VO.faces,process=False) for f in V]));L.append(('b_v','.','bonec','bone'))
    R=[]
    for f in QD:
        th=np.linspace(0,2*np.pi,60,endpoint=False);bs=np.linspace(-1,1,11);rs=[]
        for e in bs:
            ed=(1-abs(e)**2.4)**.36 if abs(e)<1 else 0;c_,s_=np.cos(th),np.sin(th);r=1/((np.abs(c_)**2.3+np.abs(s_)**2.3)**(1/2.3));rad=1+.0011*ed/f['A'];a=f['A']*s_*r*rad;rs.append(wfull(f,.0245/.0174*f['A']*c_*r*rad,a,e*np.maximum(f['h']/2+a*f['w'],.0012)))
        VV=np.concatenate(rs);F=[]
        for i in range(10):
            for q in range(60):p,p2=i*60+q,i*60+(q+1)%60;F+=[[p,p2,p+60],[p2,p2+60,p+60]]
        m=trimesh.Trimesh(VV,np.array(F),process=False);m.fix_normals();R.append(m)
    reg('b_d',trimesh.util.concatenate(R));L.append(('b_d','.','annu','tube'))
    sc=[m for n,m in load('hra/pelvis.glb') if 'sacrum' in n][0].copy()
    for _ in range(3):
        q=sc.vertices[sc.faces].mean(1);w=np.flatnonzero((np.abs(np.abs(q[:,0]-X0)-.0125)<.005)&(q[:,1]>.10)&(q[:,1]<.17)|(np.abs(q[:,1]-.119)<.005)&(np.abs(q[:,0]-X0)<.018));sc=sc.subdivide(face_index=w)
    v=np.asarray(sc.vertices);F=np.asarray(sc.faces);ce=v[F].mean(1);k=~((np.abs(ce[:,0]-X0)<.0125)&(ce[:,1]>.119)&(ce[:,2]<cz(ce[:,1])+.004));reg('b_s',trimesh.Trimesh(v,F[k],process=False));L.append(('b_s','.','bonec','bone'))
    ys=np.linspace(yL(9)+.02,.100,120);rb=[]                       # floor of the open sac
    for y in ys:
        w=np.interp(y,[.100,.13,.16,.5],[.006,.0095,.0118,.0112]);u=np.linspace(-1,1,17);rb.append(np.stack([X0+w*u,np.full(17,y),cz(y)+.0058-.0125*np.abs(u)**3.2],1))
    VV=np.concatenate(rb);F=[]
    for i in range(119):
        for q in range(16):p=i*17+q;F+=[[p,p+1,p+17],[p+1,p+18,p+17]]
    reg('b_u',trimesh.Trimesh(VV,np.array(F),process=False));L.append(('b_u','.',DURA,'wet'))
    yc=np.linspace(yL(9),YT-.004,60);rr=.0052*np.clip((yc-YT+.004)/.034,.0,1)**.55*(1+.10*np.exp(-((yc-YT-.045)/.02)**2));reg('n_c',tb([(X0,y,cz(y)-.0010) for y in yc],np.maximum(rr,.0003),90));L.append(('n_c','.',COR,'wet'))
    st_=strands(ph)
    for a in st_:reg('n_'+a,st_[a]);L.append(('n_'+a,'.',IVO,'wet'))
    d=sprite(L,aol=.02,**H);nm=np.array(d['names']+['']);k=np.zeros(d['m'].shape,np.int8)
    for i,a in enumerate(('n_b','n_g','n_o','n_v','n_c'),1):k[nm[d['pid']]==a]=i
    cut=(nm[d['pid']]=='b_v');n,t=0,0;P=d['P'];c2=np.zeros(k.shape,bool)
    for f in V:a,b=loc(f,P[...,1],P[...,2]);c2|=cut&(np.abs(b)<.02)&(a/f['A']*.0172<-.0330)
    q=vn(P,900,5);im=d['im'];im[c2]=np.where((q[c2]>.15)[:,None],np.array([150,70,60]),np.where((q[c2]>-.35)[:,None],np.array([196,112,92]),np.array([232,176,140])))
    v=d['view'];g=lambda p:tuple(float(np.ravel(a)[0]) for a in d['pix'](np.array(p)));return dict(im=im,m=d['m'],k=k,Y=P[...,1].astype(np.float32),X=(P[...,0]-X0).astype(np.float32),pt=dict(tip=g((X0,YT,cz(YT))),l5=g((X0,yL(0),cz(yL(0)))),s1=g((X0,.125,cz(.125))),top=g((X0,yL(8),cz(yL(8)))),d45=g((X0,QD[1]['c'][0],cz(QD[1]['c'][0])))))
HL=dict(w=300,h=1000,ext=.36,cen=(X0,.262,-.03),yaw=166,pitch=2)
if __name__=='__main__':
    t=time.time()
    if 'test' in sys.argv:
        d=back(0,dict(HL,aon=5));print(time.time()-t,d['pt']);cv2.imwrite(D+'t/back.png',np.where(d['m'][...,None],d['im'],np.uint8([40,16,40]))[...,::-1])
    if 'back' in sys.argv:dump('back',[back(2*np.pi*i/6,dict(HL,aon=9)) for i in range(6)]);print(time.time()-t)
    if 'side' in sys.argv:
        H=dict(cen=(-.004,.166,-.028),ext=.118,yaw=-78);o=[]
        for h in np.linspace(0,12.8,10):q=shot(st(age=(0,.05,.1,.35,.15),her=(0,0,0,h,0)),**H);o.append({a:q[a] for a in('im','m','Q','lab','s','sq')})
        dump('side',o);print(time.time()-t);cv2.imwrite(D+'t/side.png',np.concatenate([np.where(x['m'][...,None],x['im'],np.uint8([40,16,40])) for x in o[::3]],1)[...,::-1])
