import sys;sys.path.insert(0,'/home/claude/px/vid/farend')
from bk_hand import *
from wrist import carp,INF,GAP,PP,PD,AX,WA,radius,ulna,smax,longb,FT
import wrist as WR
DIM=hx('0a1620 12242e 1c3640 2a4c56 3c666e 54828a 72a0a4 94bcbc b8d6d2 dcece6 f8fffa')
M=bones()
def nb(h,w,s,seed):r=np.random.default_rng(seed);q=gaussian_filter(r.standard_normal((h,w)),s,mode='wrap');return q/q.std()
def allp(sc=SCA,ot=BON):return [(k,m,sc if k=='scaphoid' else ot) for k,m in M.items()]
def glassy(o,**k):    # skin as a rim of light
    m=o['m'];d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);return dict(m=m,d=d.astype(np.float32),e=o['e'])
def thick(m,R,c,ppm,w=300,h=520):
    I=trimesh.ray.ray_pyembree.RayMeshIntersector(trimesh.Trimesh((np.asarray(m.vertices)-c)@R.T,m.faces,process=False));X,Y=np.meshgrid((np.arange(w)+.5-w/2)/ppm,-(np.arange(h)+.5-h/2)/ppm);O=np.stack([X.ravel(),Y.ravel(),np.full(X.size,40.)],1);D=np.tile([0,0,-1.],(len(O),1));T=np.zeros(len(O));cur=O.copy();sgn=-1.;act=np.arange(len(O));t0=np.zeros(len(O))
    for it in range(8):
        if not len(act):break
        tr=I.intersects_first(cur[act],D[act]);k=tr>=0;act=act[k];tr=tr[k]
        if not len(act):break
        a,b,c_=[I.mesh.vertices[I.mesh.faces[tr][:,i]] for i in range(3)];nn=np.cross(b-a,c_-a);nz=np.where(np.abs(nn[:,2])<1e-9,1e-9,nn[:,2]);z=a[:,2]-((cur[act,0]-a[:,0])*nn[:,0]+(cur[act,1]-a[:,1])*nn[:,1])/nz
        if it%2==0:t0[act]=z
        else:T[act]+=np.clip(t0[act]-z,0,9)
        cur[act,2]=z-2e-3
    return T.reshape(h,w)
def shrink(m,a):return trimesh.Trimesh(np.asarray(m.vertices)-np.asarray(m.vertex_normals)*a,m.faces,process=False)
def fixn(m):
    m=trimesh.Trimesh(m.vertices,m.faces,process=False)
    if m.volume<0:m.invert()
    return m
def xray(c,ppm,skinm,seed=3):
    R=np.eye(3);c=np.array(c,float);B=np.zeros((520,300))
    for k,m in M.items():
        m=fixn(m);T=thick(m,R,c,ppm);t2=thick(shrink(m,.10 if k in CARP else .13),R,c,ppm);B+=T*.20+(T-t2)*.62
    s=thick(skinm,R,c,ppm);X,Y=np.meshgrid((np.arange(300)+.5-150)/ppm+c[0],-(np.arange(520)+.5-260)/ppm+c[1]);r=np.random.default_rng(seed);tb=vn(np.stack([X*1.0,Y*.55,0*X],-1),11,4)*.6+vn(np.stack([X,Y*.6,0*X],-1),23,8)*.4
    v=.04+.20*(1-np.exp(-s*.55))+.80*(1-np.exp(-B*.92))+.035*tb*(B>.15)+.012*r.standard_normal(B.shape);return np.clip(gaussian_filter(v,.45),0,.99).astype(np.float32)
def cutsdf(P,k='scaphoid'):
    C={a:b-INF[a] for a,b in carp(P).items()};d=C[k];o=np.min(np.stack([v for a,v in C.items() if a!=k]+[radius(P)]),0);return smax(d,(d-o)/2+GAP/2,.10)
def allsdf(P):
    C={a:b-INF[a] for a,b in carp(P).items()};C['radius']=radius(P);C['ulna']=ulna(P)
    for f in range(1,6):C[f'mc{f}']=longb(P,FT[f][0],FT[f][1],.36 if f>1 else .44,(.62,.62,.58,.52,.50)[f-1],.55)
    K=list(C);S_=np.stack([C[a] for a in K]);so=np.sort(S_,0);i=S_.argmin(0);d=smax(so[0],(so[0]-so[1])/2+GAP/2,.10);return K,i,d
if __name__=='__main__':
    q=sys.argv[1:] or['far','near','xray','mri','cut','nut'];S=[];t=time.time()
    for n,cam in(('far',FAR),('near',NEAR)):
        if n not in q:continue
        d=ren(allp(),nview(YV,0),*cam);c={k:px(d,M[k].centroid) for k in CARP};P=dict(PP=px(d,PP),PD=px(d,PD),WA=px(d,WA));save('b'+n,dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],c=c,P=P));S.append(d);print(n,time.time()-t,P,flush=True)

    if 'xray' in q:
        kw=dict(curl={2:(2,3,2),3:(2,3,2),4:(2,3,2),5:(3,3,2),1:(6,8,6)},spr=SPR);m,r,I=build(tense=0.,**kw);sk=fixn(trimesh.Trimesh(tocm(m.vertices),m.faces,process=False))
        X=dict(far=xray((1.0,4.2,-1),23,sk),near=xray((1.0,1.5,-1),64,sk),cf=((1.0,4.2),23),cn=((1.0,1.5),64));f=lambda p,c,k:(150+(p[0]-c[0])*k,260-(p[1]-c[1])*k)
        sc_=fixn(M['scaphoid']);X['scn']=thick(sc_,np.eye(3),np.array([1.,1.5,-1]),64)>0;X['scf']=thick(sc_,np.eye(3),np.array([1.,4.2,-1]),23)>0;X['P']={n:{a:f(p,*X[g]) for a,p in(('PP',PP),('PD',PD),('WA',WA))} for n,g in(('far','cf'),('near','cn'))};pickle.dump(X,open(A_+'xray.pkl','wb'));S+=[np.repeat((X[a]*255).astype(np.uint8)[...,None],3,2) for a in('far','near')];print('xray',time.time()-t,flush=True)
    if 'mri' in q:
        ppm=52;c=(.75,1.6);Xx,Yy=np.meshgrid((np.arange(300)+.5-150)/ppm+c[0],-(np.arange(520)+.5-260)/ppm+c[1]);al=np.clip(((np.stack([Xx,Yy],-1)-PP[:2])@(PD-PP)[:2])/((PD-PP)[:2]@(PD-PP)[:2]),-.2,1.1)*SM(Xx,.3,1.);P=np.stack([Xx,Yy,PP[2]+(PD-PP)[2]*al],-1).astype(np.float32)
        K,i,d=allsdf(P);n1,n2,n3=nb(520,300,1.,1),nb(520,300,3.,2),nb(520,300,12,3);v=.42+.05*n2+.05*n3+.03*n1;fib=np.sin(Xx*15+n3*1.4+.8*np.sin(Yy*1.3));v+=.06*fib;v=np.where(d<.13,.62+.04*n1,v);v=np.where(d<.02,.06,v);v=np.where(d<-.07,.23+.03*n2+.03*n1,v)
        w=.5*(5.4+.35*np.abs(Yy)*(Yy>1));edge=np.abs(Xx-.55-.18*(Yy>3)*(Yy-3))-(2.75+.20*np.clip(Yy-1.5,0,9)-.02*np.clip(-Yy,0,9));v=np.where(edge>-.35,.70+.06*n2,v);v=np.where(edge>-.08,.5,v);v=np.where(edge>0,.015,v)
        a=(P-WA)@AX;sc=(i==K.index('scaphoid'))&(d<-.07);cr=a+.05*np.sin(Xx*9+Yy*5)+.03*n2;ed=np.exp(-(a/.42)**2);o=dict(v=np.clip(v,0,.99).astype(np.float32),line=(sc&(np.abs(cr)<.055)),oed=(ed*sc*(.8+.12*n2)).astype(np.float32),sc=sc,WA=(150+(WA[0]-c[0])*ppm,260-(WA[1]-c[1])*ppm));pickle.dump(o,open(A_+'mri.pkl','wb'));g=np.clip(v+.62*o['oed'],0,.95);g[o['line']]=1;S.append(np.repeat((g*255).clip(0,255).astype(np.uint8)[...,None],3,2));print('mri',time.time()-t,flush=True)
    if 'cut' in q:
        ppm=100;R=nview(YV,0);c=np.array([1.62,1.22,-.65]);cam=(tuple(c),ppm);d=ren(allp(BON,DIM),R,c,ppm,aon=26);a,b=px(d,PP),px(d,PD);e=(b-a)/np.linalg.norm(b-a);pe=np.array([-e[1],e[0]])
        yy,xx=np.mgrid[0:520,0:300]+.5;q3=np.stack([(xx-150)/ppm,-(yy-260)/ppm],-1);za,zb=(PP-c)@R.T,(PD-c)@R.T;L=np.linalg.norm(b-a);s=((xx-a[0])*e[0]+(yy-a[1])*e[1])/L;z=za[2]+(zb[2]-za[2])*s+.02;P=np.concatenate([q3,z[...,None]],-1)@R+c;D=cutsdf(P.astype(np.float32));w_=px(d,WA);sl_=((xx-w_[0])*e[0]+(yy-w_[1])*e[1])/ppm;tl=((xx-w_[0])*pe[0]+(yy-w_[1])*pe[1])/ppm
        from scipy.spatial import cKDTree
        rr=np.random.default_rng(6);sp=.105;ga,gb=np.meshgrid(np.arange(-3,3,sp*1.35),np.arange(-3,3,sp));pt=np.stack([ga.ravel()+rr.uniform(-.48,.48,ga.size)*sp*1.35,gb.ravel()+rr.uniform(-.48,.48,ga.size)*sp],1);sc=np.array([1/1.35,1]);dd,ii=cKDTree(pt*sc).query(np.stack([sl_.ravel(),tl.ravel()],1)*sc,k=2);ee=(dd[:,1]-dd[:,0]).reshape(520,300);uu=((np.minimum(ii[:,0],ii[:,1])*7919+np.maximum(ii[:,0],ii[:,1])*104729)%1013/1013.).reshape(520,300)
        k=D<0;sh=D>-.085;th=.021*(1+.5*(uu-.5))*(1+1.1*np.exp(D/.12));th=np.where(uu<.10,-1,th);bn=k&(sh|(ee<th));q0=np.clip(1-(ee/np.maximum(th,1e-3))**2,0,1);ht=np.where(sh,.08,.08*np.sqrt(q0))*k;gy,gx=np.gradient(gaussian_filter(ht,.5));N=np.stack([-gx*ppm,gy*ppm,np.ones_like(ht)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
        vb=.16+.68*np.clip(N@Lk,0,1)+.05*nb(520,300,1.,9)+.05*np.sin(D*110+.7*nb(520,300,6,2))*sh;mr=.46+.13*nb(520,300,2.2,3)+.06*nb(520,300,9,4)-.28*np.exp(-np.abs(ee-th)/.016);fat=k&~bn&(nb(520,300,1.5,12)>1.5);ck=sl_+.075*np.sin(tl*7+.6)+.035*np.sin(tl*19)+.02*nb(520,300,2,7)
        ART=np.array([(1.75,-5.5,-1.5),(2.05,-3.,-1.45),(2.32,-1.2,-1.25),(2.62,.2,-.95),(2.70,1.2,-.55),(2.62,2.2,-.12),(2.25,3.0,.12),(1.95,3.7,.0)]);BR=np.array([(2.68,1.45,-.45),(2.62,1.72,-.30),(2.42,1.82,-.25),(2.18,1.75,-.30)])
        o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],D=D.astype(np.float32),s=sl_.astype(np.float32),t=tl.astype(np.float32),bn=bn,vb=vb.astype(np.float32),mr=mr.astype(np.float32),fat=fat,ck=ck.astype(np.float32),w=w_,e=e,pe=pe,ppm=ppm,PP=a,PD=b,art=px(d,ART),br=px(d,BR),sm=ren([('s',M['scaphoid'],BON)],R,c,ppm,aon=2)['m'])
        for n_,cm in(('near',NEAR),('far',FAR)):dd_=dict(R=R,c=np.array(cm[0]),ppm=cm[1],w=300,h=520);o['art_'+n_]=px(dd_,ART);o['br_'+n_]=px(dd_,BR);o['ax_'+n_]=(px(dd_,PP),px(dd_,PD),px(dd_,WA))
        pickle.dump(o,open(A_+'cut.pkl','wb'));im=d['im'].copy();im[~d['m']]=(16,30,40);R1=hx('3a1416 662a22 94502f bc7e48 dcaa6a f0cd92 fae6bc fff6de');R2=hx('1c040c 380a14 5a121e 80202a a83238 cc4a48 e46a5e');f=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+PT.bb(520,300)*.8),0,len(p)-1).astype(int)];im=np.where((k&~bn)[...,None],f(mr,R2),im);im=np.where(bn[...,None],f(vb,R1),im);im[fat]=(240,190,110);im[k&(np.abs(ck)<.016)]=(10,4,8)
        im=im.astype(np.uint8).copy()
        for p,wd in((o['art'],9),(o['br'],5)):cv2.polylines(im,[p.astype(np.int32)],False,(220,40,50),wd)
        S.append(im);print('cut',time.time()-t,o['w'],a,b,flush=True)
    if 'nut' in q:
        h=.04;b=((-1.6,1.6),(-1.,1.),(-.8,.8));ax=[np.arange(a,c+h,h) for a,c in b];Pn=np.stack(np.meshgrid(*ax,indexing='ij'),-1);th=np.linspace(-1.25,1.25,16);dn=np.full(Pn.shape[:3],9.)
        for a in th:r=.40+.07*np.cos(a*1.1)-.05*a;dn=WR.smin(dn,np.linalg.norm((Pn-np.array([.86*np.sin(a),.86*np.cos(a)-.62,0]))/np.array([1,1,.85]),axis=-1)-r,.08)
        nut=WR.mesh(dn,b,h);NT=hx('3a1c0a 6a3814 965820 b87a36 d29a54 e4b678 f0cd9c f8e0be fdf0da fffaf0 ffffff');d=ren([('n',nut,NT)],nview(14,-24,46),(0,0,0),56,w=200,h=200,bump=.8);save('nut',dict(im=d['im'],m=d['m']));S.append(d)
    png(S,'bone.png',1)
