from t3 import *
import time;t0=time.time()
BB=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
ix=lambda v,p,b=.8:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+BB(*v.shape)*b),0,len(p)-1).astype(int)]
G3=lambda k,s:gaussian_filter(k.astype(float),s)
sm=lambda k,s=2.2:G3(k,s)>.5
def cls(n):
    if 'ventricle' in n or 'aqueduct' in n or 'horn_of_lat' in n:return 5
    if 'nigra' in n:return 6
    if 'red_nuc' in n:return 7
    if 'white' in n or 'callosum' in n or 'peduncle' in n or 'radiation' in n or 'tract' in n or 'commis' in n or 'fornix' in n:return 2
    if 'tegment' in n or 'collic' in n or 'pretect' in n or 'pons' in n or 'medulla' in n:return 4
    if re.search('caudate|putamen|pallidus|thalam|claustrum|accumb|amygd|nuclear|nucleus|HTH|hypoth|zona|septal|horn|pineal|habenul',n):return 3
    return 1
CL=[cls(n) for n,_ in B];ORD=sorted(range(len(B)),key=lambda i:{2:0,1:1,4:2,3:3,5:4,7:5,6:6}[CL[i]])
CPAL={1:hx('4a1c2a 7a3a46 a45a60 c47c7a d89a92 e8b8aa f4d4c4'),2:hx('6a4038 9a6c5c c49a82 dcbca0 ecd6bc f8ecd6 fffaf0'),3:hx('3a1a3a 5e2e56 844a72 a4688a be8aa2 d6b0be ecd6d8'),4:hx('5a3230 8a5648 b47e66 d0a084 e4c0a2 f2dcc2 fcf2e2'),5:hx('060a1a 0a1226 101c36 182a4a 22395e 304c74 42628c'),6:hx('0a0406 140a0a 22120e 321c14 44281c 583626 6e4832'),7:hx('5a1a1c 8a2e2a b04a3e cc6a56 e08c74 f0b098 fad4c0')}
def lab(Yp,ppm,w,h,cx,cz):
    L=np.zeros((h,w),int)
    for i in ORD:
        m=B[i][1];b=m.bounds
        if b[0][1]<Yp<b[1][1]:k=ras(m,Yp,ppm,w,h,cx,cz);L[k]=CL[i]
    n_,cc,st,_=cv2.connectedComponentsWithStats((L==0).astype(np.uint8),connectivity=4);small=np.isin(cc,np.flatnonzero(st[:,4]<110))&(L==0)
    if small.any():
        from scipy.ndimage import distance_transform_edt as edt
        i_=edt(L==0,return_distances=False,return_indices=True);L[small]=L[i_[0],i_[1]][small]
    return L
V=[];F=[];o_=0
for n,m in B:V.append(np.asarray(m.vertices));F.append(np.asarray(m.faces)+o_);o_+=len(m.vertices)
V=np.concatenate(V);F=np.concatenate(F)
def cutview(Yp,R,c,ppm,w,h,aon=10):
    """the brain with everything above Yp taken off"""
    Q=(V-c)@R.T;I=RayMeshIntersector(trimesh.Trimesh(Q,F,process=False));X,Y=np.meshgrid((np.arange(w)+.5-w/2)/ppm,-(np.arange(h)+.5-h/2)/ppm)
    nrmw=R@np.array([0,1.,0]);d0=(np.array([0,Yp,0])-c)@np.array([0,1.,0]);zp=(d0-X*nrmw[0]-Y*nrmw[1])/nrmw[2];z0=np.minimum(zp,1.) if Yp<.9 else np.full_like(X,1.)
    lp_=4000.;LW,LH=640,760;L=lab(Yp,lp_,LW,LH,0.,0.) if Yp<.902 else np.zeros((LH,LW),int);Pw=np.stack([X,Y,zp],-1)@R+c;iu=np.clip(((Pw[...,0])*lp_+LW/2).astype(int),0,LW-1);iv=np.clip(((Pw[...,2])*lp_+LH/2).astype(int),0,LH-1);cap=L[iv,iu]
    O=np.stack([X.ravel(),Y.ravel(),z0.ravel()-1e-5],1);D=np.tile([0,0,-1.],(len(O),1));t=I.intersects_first(O,D);hit=t>=0;k=np.flatnonzero(hit);f=F[t[k]];a,b,cc=Q[f[:,0]],Q[f[:,1]],Q[f[:,2]];n=np.cross(b-a,cc-a);dd=np.einsum('ij,ij->i',a-O[k],n)/(-n[:,2]-1e-15);p=O[k]+D[k]*dd[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12;n[n[:,2]<0]*=-1
    r=np.random.default_rng(1);ac=np.zeros(len(k))
    for _ in range(aon):
        q=r.standard_normal((len(k),3));q/=np.linalg.norm(q,axis=1,keepdims=True);q=q+n;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;tt=I.intersects_first(p+n*.0006,q);g=tt>=0;pa=Q[F[tt[g]][:,0]];far=np.ones(len(k));far[g]=np.clip(np.linalg.norm(pa-p[g],axis=1)/.02,0,1);ac+=far
    Lk=nrm3([-.48,.60,.64]);v=np.zeros(h*w);v[k]=.06+.62*np.clip(n@Lk,0,1)*(.3+.7*ac/aon)+.22*ac/aon;v=v.reshape(h,w);H_=hit.reshape(h,w);z=np.full(h*w,-9.);z[k]=p[:,2];z=z.reshape(h,w)
    im=ix(v,P_['brain']);e=np.zeros((h,w),bool)
    for s in((0,1),(1,0),(0,-1),(-1,0)):e|=H_&(np.roll(z,s,(0,1))-z>.0035)
    im[e]=(40,10,26);m=H_|(cap>0)
    if (cap>0).any():
        ed=np.zeros((h,w),bool)
        for s in((0,1),(1,0)):ed|=(np.roll(cap,s,(0,1))!=cap)
        nz=vn(Pw,260,3);sh=.70+.05*nz+.10*(X/.14)*-1+.08*(Y/.14)
        for i,pl in CPAL.items():q=cap==i;im[q]=ix(sh+(.0 if i!=5 else -.2),pl)[q]
        im[ed&(cap>0)]=im[ed&(cap>0)]*.72;ou=(cap>0)&(cv2.erode((cap>0).astype(np.uint8),np.ones((3,3)))==0);im[ou]=(60,14,30)
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=m,cap=cap.astype(np.int8))
nrm3=lambda a:np.array(a,float)/np.linalg.norm(a)
def slicebig():
    """the midbrain slice, painted from the real outlines"""
    w,h=300,520;S_=3;Yp=.8170;ppm=6350.;K={}
    for n,m in B:
        b=m.bounds
        if b[0][1]<Yp<b[1][1]:
            k=ras(m,Yp,ppm*S_,w*S_,h*S_,0.0004,.0005)
            if k.sum()>60:K[n]=k
    dn=lambda k,s=7:cv2.resize(G3(k,s).astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)>.5
    any_=lambda rx,s=7:dn(np.logical_or.reduce([k for n,k in K.items() if re.search(rx,n)]+[np.zeros((h*S_,w*S_),bool)]),s)
    SN={s:any_('substantia_nigra_'+s,5) for s in 'LR'};RN=any_('red_nuc',6);CR=any_('crus');AQ=any_('aqueduct',5);TG=any_('midbrain_tegm|red_nuc|nigra|aqueduct|crus|collic|pretectal',9);CO=any_('collic|pretectal',7);MID=TG|CR|SN['L']|SN['R']|AQ|CO
    # close the thin midline gap of the model
    MID=cv2.morphologyEx(MID.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0
    X,Y=np.meshgrid(np.arange(w),np.arange(h));xx=(X-150)/ppm;yy=(Y-260)/ppm;P=np.stack([xx,yy,0*xx],-1);n1=vn(P,300,3);n2=vn(P,900,4);n3=vn(P,2200,5);im=np.zeros((h,w,3))
    # surroundings: temporal lobes, hippocampus, far and darker
    v=.30+.10*n1+.05*n2;im[:]=ix(.22+.12*n1+.05*n3,hx('04060e 080c1c 0c142a 121e3a 1a2a4c 24385e'))
    for n,k in K.items():
        if re.search('tegm|red_nuc|nigra|aqued|crus|collic|pretect',n):continue
        q=dn(k,6)&~MID;c=cls(n);D=np.clip(cv2.distanceTransform(q.astype(np.uint8),cv2.DIST_L2,5)/9,0,1);a=ix(.30+.30*D+.07*n2+.10*n1-.10*yy/.04,CPAL[c]);im[q]=(a*np.array([.50,.46,.66]))[q];e=q&(cv2.erode(q.astype(np.uint8),np.ones((3,3)))==0);im[e]=(20,8,28)
    sh=cv2.dilate(MID.astype(np.uint8),np.ones((13,13)))>0;im[sh&~MID]=im[sh&~MID]*.45
    D=cv2.distanceTransform(MID.astype(np.uint8),cv2.DIST_L2,5);bev=np.clip(D/11,0,1);gy,gx=np.gradient(G3(bev,2.));lit=np.clip((-gx*.6-gy*.8)*9,-.35,.35)*-1;lit=np.clip((gx*.6+gy*.8)*5,-.25,.22)
    sw=np.sin((np.hypot(xx,yy+.004)*2600)+3*n1);v=.64+.06*n1+.05*n2+.03*sw+lit;a=ix(v,CPAL[4]);im[MID]=a[MID]
    def reg(k,pal,v,edge=.70):
        k=k&MID;a=ix(v+lit,pal);im[k]=a[k];e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);im[e]=im[e]*edge
    an=np.arctan2(yy-.002,np.abs(xx));reg(CO,CPAL[1],.60+.08*n1+.06*n2+.04*np.sin(yy*5200+3*n1),.8)
    reg(CR,CPAL[2],.72+.06*np.sin(an*70+4*n1)+.05*n2,.62)
    cy,cx=np.nonzero(AQ);ax,ay=cx.mean(),cy.mean();ra=np.hypot(X-ax,(Y-ay)*.9);k=MID&(ra<22+7*n2+5*n1+6*BB(h,w))&~AQ;im[k]=ix(.55+.07*n2+.10*(ra/26)+lit,hx('4a2434 7a4858 a06e7a be929a d4b2b4 e6d0cc f6e8e0'))[k]
    reg(RN,CPAL[7],.58+.09*n2+.05*n1,.72);k=AQ;im[k]=(12,14,30);e=cv2.dilate(AQ.astype(np.uint8),np.ones((3,3)))>0;im[e&~AQ]=(110,60,66)
    # midline seam
    k=MID&(np.abs(X-150-1.2*n1)<.8)&(Y>ay+14);im[k]=im[k]*.82
    # the stripe: 0 bare tissue .. 1 full of pigment
    out={}
    for s in 'LR':
        k=SN[s]&MID;D=np.clip(cv2.distanceTransform(cv2.resize(k.astype(np.uint8),(w,h)),cv2.DIST_L2,5)/6,0,1);bare=ix(.60+.10*n2+.07*n3+lit,hx('6a4238 946a58 b48c74 ccaa8e dcc2a6 ead8be f6ead6'));rr=np.random.default_rng(5 if s=='L' else 9);sp=G3(rr.standard_normal((h,w)),1.1);sp/=sp.std();th=np.clip(.5+.23*sp,0.02,.98)
        dark=ix(.34+.16*n2+.12*n3+lit*.8,CPAL[6]);out[s]=dict(k=k,bare=bare.astype(np.uint8),dark=dark.astype(np.uint8),th=th.astype(np.float32),e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0),cen=(float(np.nonzero(k)[1].mean()),float(np.nonzero(k)[0].mean())))
    e=MID&(cv2.erode(MID.astype(np.uint8),np.ones((3,3)))==0);im[e]=(40,12,26);return dict(im=np.clip(im,0,255).astype(np.uint8),mid=MID,sn=out,aq=(float(ax),float(ay)))
def stripes(d,l,r):
    im=d['im'].copy()
    for s,q in d['sn'].items():
        a=r if d['sn'][s]['cen'][0]>150 else l;k=q['k'];im[k]=q['bare'][k];g=k&(q['th']<a);im[g]=q['dark'][g];e=q['e'];im[e]=(im[e]*.7).astype(np.uint8)
    return im
if __name__=='__main__':
    A=sys.argv[1:];T='t' in A
    if 'slice' in A:
        d=slicebig();pickle.dump(d,open(OUT+'a/slice.pkl','wb'),4);print({s:q['cen'] for s,q in d['sn'].items()},d['aq']);cv2.imwrite(OUT+'t/slice.png',cv2.resize(np.concatenate([stripes(d,1,1),stripes(d,.30,.10)],1),None,fx=2,fy=2,interpolation=0)[...,::-1])
    if 'cut' in A:
        R=nview(0,50);c=np.array([0,.835,.0]);ys=[.91,.893,.884,.875,.866,.858,.850,.843,.836,.830,.824,.8170];o=[]
        for y in(ys if not T else [.91,.866,.836,.8170]):o.append(cutview(y,R,c,1900,300,360,5 if T else 14));print(y,round(time.time()-t0,1),flush=True)
        if not T:
            sk=[m for _,m in load('hra/skinm.glb')][0];IR,t,N,P=cast(sk,R,c,520/1900*1.0,300,520);pickle.dump(dict(cut=o,ys=ys,head=dict(m=t>=0,n=N[...,2].astype(np.float16)),view=dict(R=R,c=c,s=1900)),open(OUT+'a/cut.pkl','wb'),4)
        I=[]
        for q in(o if T else o[::3]+[o[-1]]):i=np.full((360,300,3),(14,20,44),np.uint8);i[q['m']]=q['im'][q['m']];I.append(i)
        cv2.imwrite(OUT+'t/cut.png',cv2.resize(np.concatenate(I,1),None,fx=1.4,fy=1.4,interpolation=0)[...,::-1])
