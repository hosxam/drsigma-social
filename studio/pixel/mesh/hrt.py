from skin import *
S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def loadheart():
    parts=[];MAT={'left_ventricle':1,'interventricular_septum':1,'right_ventricle':1,'right_cardiac_atrium':2,'left_cardiac_atrium':2}
    for n,m in load('h2.glb'):
        for k,v in MAT.items():
            if n.endswith(k):parts.append((v,m))
    A=['ascending_aorta','aortic_arch','descending_aorta_a','descending_aorta_b'];BLU=['superior_vena_cava','inferior_vena_cava_a','inferior_vena_cava_b','brachiocephalic_vein_R','brachiocephalic_vein_L'];PA=['pulmonary_trunk','pulmonary_artery_R','pulmonary_artery_L'];PV=['pulmonary_vein_L_sup','pulmonary_vein_L_inf','pulmonary_vein_R_sup','pulmonary_vein_R_inf']
    CA=['left_marginal_branch','diagonal_branch_of_left_anterior_descending_artery','right_coronary_artery','left_coronary_artery','diagonal_branch_of_anterior_descending_branch_of_left_coronary_artery','right_posterior_descending_artery','right_marginal_artery','left_anterior_descending_artery'];CV=['small_cardiac_vein','posterior_vein_of_left_ventricle','coronary_sinus','anterior_cardiac_vein','middle_cardiac_vein','great_cardiac_vein']
    names=[]
    for n,m in load('bv.glb'):
        n=n.replace('VH_M_','');names.append(n);v=3 if n in A else 4 if n in BLU else 5 if n in PA else 6 if n in PV else 7 if n in CA else 8 if n in CV else 3 if any(x in n for x in('brachiocephalic_trunk','brachiocephalic_artery','common_carotid','subclavian_artery')) else 0
        if v:parts.append((v,m))
    print([n for n in names if any(x in n for x in('carotid','subclav','brachioceph'))])
    V=[];F=[];M=[];o=0
    for v,m in parts:
        vv=np.asarray(m.vertices);f=np.asarray(m.faces);
        if v in(7,8):  # thicken coronaries slightly, along own normals
            vv=vv+np.asarray(m.vertex_normals)*(.00055 if v==7 else .0004)
        k=(vv[f][:,:,1].min(1)<.615)&(vv[f][:,:,1].max(1)>.30);V.append(vv);F.append(f[k]+o);M.append(np.full(k.sum(),v));o+=len(vv)
    return np.concatenate(V),np.concatenate(F),np.concatenate(M)
V0,F0,M0=loadheart();CORO=cKDTree(V0[np.unique(F0[(M0==7)|(M0==8)])])
BASE=np.array([.018,.497,.028]);APEX=np.array([.060,.429,.082]);AX=APEX-BASE;AL=np.linalg.norm(AX);AX/=AL
def deform(ph,fib=0.):
    """ph 0..1: atrial kick, twisting ventricular systole, elastic recoil. fib: quiver amount"""
    x=V0-BASE;a=x@AX/AL;rad=x-(x@AX)[:,None]*AX
    sy=float(S_(ph,.16,.40)*(1-S_(ph,.46,.74)));rec=float(.16*np.sin(np.clip((ph-.70)/.2,0,1)*np.pi));sy-=rec;at=float(S_(ph,.0,.09)*(1-S_(ph,.12,.24)))
    w=S_(a,-.18,.35);sy*=(1-fib)
    V=V0-rad*(w*.25*sy)[:,None];V=V+AX*(AL*.17*sy*(1-S_(a,-.1,1.05))*S_(a,-1.3,-.1))[:,None]
    an=np.radians(17)*sy*(S_(a,.0,1.)-.35)*S_(a,-.4,.1);r2=V-BASE;r2=r2-(r2@AX)[:,None]*AX;V=V-r2+r2*np.cos(an)[:,None]+np.cross(AX,r2)*np.sin(an)[:,None]
    ca=np.array([-.018,.482,.036]);cl_=np.array([.02,.495,.0])
    for c,rr in((ca,.030),(cl_,.030)):
        d=V-c;g=np.exp(-((d**2).sum(1)/rr**2))*(1-w);V=V-d*(g*.16*at*(1-fib))[:,None]+d*(g*.05*sy)[:,None]
    up=V0[:,1];art=np.exp(-((V0-np.array([.01,.54,.02]))**2).sum(1)/.028**2);d=V-np.array([.005,.535,.015]);V=V+d*(art*.045*max(0,sy))[:,None]
    if fib:
        t=ph*2*np.pi;p=V0*260;q=(np.sin(p[:,0]+2*np.sin(p[:,1]*.7+t)+t)+np.sin(p[:,1]*1.2-2*t+p[:,2])+np.sin(p[:,2]*1.1+p[:,0]*.6+3*t))/3;rn=rad/(np.linalg.norm(rad,axis=1,keepdims=True)+1e-6);V=V+rn*(q*.0022*fib*S_(a,-.5,.1))[:,None]
    return V
MYO=hx('14020a 2a0410 460814 640a18 840e1a a4161c c02222 d83a2c ec6044 fc9c78 ffe2cc');ATR=hx('12030e 260818 3e0e22 581428 741c2e 902834 aa3a3c c25248 d87860 eeaa88 ffe4d0');AOR=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6 ffffff');VEN=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff');PUL=hx('160a28 2a1546 402468 5a388a 7650a6 926ebe ae90d2 c8b2e2 dfd0f0 f2eafa ffffff');FAT=hx('4a200c 74380f a05a18 c98428 e2ac44 f0cc6c f9e29a fff2c8 fffbe8 ffffff ffffff');CAR=hx('3a0408 6a080e a01016 d01c20 ee3a34 fc6a54 ff9c80 ffcab0 ffe8d8 ffffff ffffff')
def paint(V,w=270,h=330,ext=.186,cen=(.008,.513,.03),yaw=-8,pitch=4,pal_shift=0.,seed=0,aon=14):
    y,p=np.radians(yaw),np.radians(pitch);Ry=np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]]);Rx=np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]]);R=Rx@Ry;c=np.array(cen)
    m=trimesh.Trimesh(V,F0,process=False);I,t,N,P=cast(m,R,c,ext,w,h);H=t>=0;mt=np.where(H,M0[t],0)
    Q=P@R+c;f=F0[t];A,B,C=V[f[...,0]],V[f[...,1]],V[f[...,2]];bc=trimesh.triangles.points_to_barycentric(np.stack([A,B,C],2).reshape(-1,3,3),Q.reshape(-1,3)).reshape(h,w,3);bc=np.clip(np.nan_to_num(bc,nan=.33),0,1);X=(V0[f]*bc[...,None]).sum(2) # rest position: textures stick to the muscle
    ac=ao(I,t,N,P,.03,aon,seed);s=h/ext
    x=X-BASE;a=(x@AX)/AL;e1=np.cross(AX,[0,1,0]);e1/=np.linalg.norm(e1);e2=np.cross(AX,e1);th=np.arctan2(x@e2,x@e1);d,_=CORO.query(X.reshape(-1,3));d=d.reshape(h,w)
    # helical muscle bundles
    fw=vn(X,70,3)*.9;u=th*13+a*17+fw*1.6;st=np.sin(u*2.0)*.5+.35*np.sin(u*4.7+vn(X,160,5)*2);st*=(.6+.6*vn(X,110,8))
    fat=(d<.0052+.0030*vn(X,150,11)+.0014*vn(X,420,12))&(mt==1)|((np.abs(a+.02)<.10+.07*vn(X,130,13))&(mt<=2)&(mt>0)&(vn(X,240,15)>-.25)&(d<.011));lump=vn(X,520,17)
    rug=np.sin((X[...,0]*.6+X[...,1]+X[...,2]*.4)*1500+vn(X,130,19)*5);nz=vn(X,300,21)
    ht=np.zeros((h,w));k=(mt==1)&~fat;ht[k]=(.00026*st+.0001*nz)[k];k=(mt==2)&~fat;ht[k]=(.00020*rug+.00025*nz)[k];ht[fat]=(.0007+.00055*lump)[fat];k=(mt>=3)&(mt<=6);ht[k]=(.00007*nz+.00005*np.sin(X[...,1]*2600))[k]
    gy,gx=np.gradient(gaussian_filter(ht,.45));N2=N.copy();N2[...,0]-=gx*s*1.0;N2[...,1]+=gy*s*1.0;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    L=np.array([-.48,.60,.64]);L/=np.linalg.norm(L);Hh=L+np.array([0,0,1]);Hh/=np.linalg.norm(Hh);df=np.clip(N2@L,0,1);sp=np.clip(N2@Hh,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N2@np.array([.85,-.1,-.2])+.25,0,1)
    v=.07+.56*df*(.30+.70*ac)+.12*ac+.22*rim;gl=np.where(mt==1,.34*sp**70+.05*sp**14,np.where(mt==2,.28*sp**60+.05*sp**12,.36*sp**50+.10*sp**12))
    v1=v+gl;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    def put(k,pal,vv,dz=.75):
        n=len(pal);im[k]=pal[np.clip(np.floor(np.clip(vv,0,.999)*n+bb*dz),0,n-1).astype(int)][k]
    put(mt==1,MYO,v1+.05*st*(1-.0)-.02+.03*vn(X,55,23));put(mt==2,ATR,v1+.04*nz-.02);put(mt==3,AOR,v1+.03*nz);put(mt==4,VEN,v1+.02*nz);put(mt==5,PUL,v1+.02*nz);put(mt==6,AOR,v1-.03)
    k=fat;put(k,FAT,v*.95+.5*gl+.10*lump+.02)
    put(mt==7,CAR,v1*1.02+.12);put(mt==8,VEN,v1+.06)
    # thin surface capillary branches
    cp=np.abs(vn(X,95,31))+.35*np.abs(vn(X,260,32));k=(mt==1)&~fat&(cp<.032)&(d<.022);im[k]=im[k]*.5+np.array([120,8,20])*.5
    if pal_shift:g=im.mean(-1,keepdims=True);k=(mt==1)|(mt==2);im[k]=(im*(1-pal_shift)+(g*np.array([.72,.50,.80]))*pal_shift)[k]
    z=np.where(H,P[...,2],-9);e=np.zeros((h,w),bool);ec=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
        z2=np.roll(z,(dy,dx),(0,1));m2=np.roll(mt,(dy,dx),(0,1));e|=H&(z2-z>.0045);ec|=((m2==7)|(m2==8))&(mt!=m2)&H&(z2>=z-.0002)&(mt<=2)
    im[ec]=im[ec]*.38;im[e]=(20,3,10);return np.clip(im,0,255).astype(np.uint8),H
if __name__=='__main__':
    import time;o=[]
    for ph,fb,ps in((0.,0,0),(.43,0,0),(.3,1.,.25)):
        t0=time.time();im,H=paint(deform(ph,fb),pal_shift=ps);print(time.time()-t0);im[~H]=(13,17,25);o.append(im)
    cv2.imwrite('p.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2.4,fy=2.4,interpolation=0))
