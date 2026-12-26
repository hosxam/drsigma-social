from poses import *
import time;t0=time.time()
X1=[-34.0,55.9,61.5,48.3,-45.6];X2=[8.3,0,0,30.0,-21.6,-18.6,-6.1]
FC={**FIST,1:tuple(X1[:3])}
def pz(k,kind):
    m=lambda a,b,z:a*(1-z)+b*z;o0={f:tuple(x+(y if kind=='oa' else 7) for x,y in zip(OPEN[f],(3,6,6))) for f in OPEN};th=max(0,k*1.25-.25) ;K={f:(k if f>1 else th) for f in range(1,6)}
    c={f:tuple(m(a,b,K[f]) for a,b in zip(o0[f],FC[f])) for f in OPEN};s={f:m(SO[f],SF[f],K[f]) for f in SO};return dict(curl=c,spr=s,op=(X1[3]*K[1],X1[4]*K[1]),flex=m(-8,-20,k))
PN=lambda q:dict(curl={**{f:tuple(a*(1-.25*q) for a in PB[f]) for f in PB},2:(48+X2[5]-10*q,46+X2[6]-14*q,14),1:(X2[0]-6*q,X2[1]-8*q,X2[2])},spr=SF,op=(X2[3],X2[4]),flex=-10)
SLV={'oa':hx('1e0a10 3c121a 5e1e26 822e32 a24440 be5f50 d68068 e8a488 f4c8ac fce6d2'),'ra':hx('0c1028 161e44 243262 364a82 4e66a0 6c86bc 90a8d2 b4c8e6 d6e4f4 f4faff')}
def sleeve(kind,R,c,ext,w,h,lx=1,cut=-.40,**kw):
    m,r,I=build(sub=1,**kw);cc=(r.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.085,m.faces[cc<cut],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.028*np.sin(al*17+((v-wr)@lat)*5)+.016*np.sin(al*33+1)+.045*np.exp(-((al-cut+.05)/.055)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3);a,b=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a,b,process=False)
    IR,t,N,P=cast(q,R,np.asarray(c,float),ext,w,h);M=t>=0;A=ao(IR,t,N,P,.5,14,1);L=nrm(np.array([-.48*lx,.60,.64]));X=P@R+c;al=(X-wr)@u;v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A+(.05*np.sin(((X-wr)@lat)*60) if kind=='oa' else .035*np.sin(al*95))*M;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=SLV[kind][np.clip(np.floor(v*10+bb*.75),0,9).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
    for dy,dx in((0,1),(1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>.08)
    im[e]=(20,10,22);return im.astype(np.uint8),M
def one(kind,R,c,ext,w,h,aon,lx=1,sl=None,flip=False,**kw):
    o=shotd(kind,R,c,ext,w,h,aon,lx=lx,**kw);im=paint(o,kind);m=o['m'].copy();hm=m.copy();jp=o['jp'];wr_=o['wr']
    if sl is not None:im[sl[1]]=sl[0][sl[1]];m|=sl[1]
    if flip:im=im[:,::-1].copy();m=m[:,::-1].copy();hm=hm[:,::-1].copy();jp={f:[np.array([w-p[0],p[1]]) for p in q] for f,q in jp.items()};wr_=np.array([w-wr_[0],wr_[1]])
    return dict(im=im,m=m,hm=hm,jp=jp,wr=wr_)
if __name__=='__main__':
    T='test' in sys.argv;a=5 if T else 16;o={}
    w,h=160,262;R=CAMA(.30,.35);c=wr+u*.36+lat*.12;ext=h/86
    for kind,ks in(('oa',np.linspace(0,1,13)),('ra',np.linspace(0,.62,9))):
        for sd,lx in(('L',1),('R',-1)):
            sl=sleeve(kind,R,c,ext,w,h,lx,**pz(.0,kind));o[kind+sd]=[one(kind,R,c,ext,w,h,a,lx,sl,sd=='R',**pz(k,kind)) for k in (ks if not T else [ks[0],ks[-1]])]
        print(kind,time.time()-t0,flush=True)
    for kind,k in(('oa',.06),('ra',.10)):
        R=CAMA(.30,.35);c=wr+u*.52+lat*.10;sl=sleeve(kind,R,c,2.75,300,520,1,**pz(k,kind));o[kind+'B']=one(kind,R,c,2.75,300,520,a,1,sl,**pz(k,kind))
    R=Rv(-u+lat*.28,D_+lat*.25-u*.25);c=wr+u*.30;kw=dict(curl=FC,spr=SF,op=tuple(X1[3:]),flex=-6);sl=sleeve('oa',R,c,2.6,260,300,1,cut=-.45,**kw);o['grip']=one('oa',R,c,2.6,260,300,a,1,sl,**kw)
    R=Rv(lat+u*.42,D_*.9+lat*.5);c=wr+u*.25
    for sd,lx in(('L',1),('R',-1)):
        sl=sleeve('ra',R,c,2.5,290,260,lx,cut=-.45,**PN(0));o['pin'+sd]=[one('ra',R,c,2.5,290,260,a,lx,sl,sd=='R',**PN(q)) for q in(0,.5,1.)]
    print(time.time()-t0);pickle.dump(o,open(OUT+'a/hand%s.pkl'%('_t' if T else ''),'wb'))
    def cc(q,h=520):i=np.full((h,q['m'].shape[1],3),(60,80,96),np.uint8);y=h-q['m'].shape[0];i[y:][q['m']]=q['im'][q['m']];return i
    r1=np.concatenate([cc(o[k][j],262) for k in('oaL','oaR','raL','raR') for j in(0,-1)],1);r2=np.concatenate([cc(o['oaB']),cc(o['raB']),cc(o['grip']),cc(o['pinL'][0]),cc(o['pinR'][-1])],1);W_=max(r1.shape[1],r2.shape[1]);pd=lambda r:np.pad(r,((0,0),(0,W_-r.shape[1]),(0,0)));cv2.imwrite(OUT+'t/bk.png',np.concatenate([pd(r1),pd(r2)],0)[...,::-1])
