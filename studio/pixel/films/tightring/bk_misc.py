"""finger with a ring; map of the groin wall; deep bowel backdrop"""
from hands import *
import hands as HD,time
from body import TAN
from rend import raw,col,tube
from organ import hx,P_
t0=time.time()
def dump(n,o):pickle.dump(o,open(OUT+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
GOLD=hx('3a2006 5e380a 8a5a12 b48222 d8a838 f0c85c fce48e fff6c8 ffffff')
def finger():
    pose=dict(curl={2:(10,14,8),3:(8,12,8),4:(4,8,6),5:(18,22,12),1:(4,10,10)},spr={2:9,3:3,4:-3,5:-13,1:10},op=(10,-4),flex=0);I=[]
    f=4;R=Rv(u+lat*.25,D_+lat*.25-u*.15)
    for k in np.linspace(0,1,8):
        m,r,Q=build(sub=2,**pose);rv=np.asarray(r.vertices);q0,q1,q2=FJ[f][0],FJ[f][1],FJ[f][2];tipp=FJ[f][3];d=nrm(q1-q0);L=np.linalg.norm(q1-q0);V=np.asarray(m.vertices).copy();N_=np.asarray(m.vertex_normals)
        best=np.full(len(rv),9.);own=np.zeros(len(rv),int);al=np.zeros(len(rv));acc=0
        for g in range(2,6):
            acc=0
            for j in range(3):
                e=FJ[g][j+1]-FJ[g][j];l=np.linalg.norm(e);e=e/l;x=rv-FJ[g][j];a=x@e;dd=np.linalg.norm(x-np.clip(a,0,l*1.3)[:,None]*e,axis=1);z=dd<best;best[z]=dd[z];own[z]=g;al[z]=acc+np.clip(a,-.5,l*1.3)[z];acc+=l
        x0=L*.60;s=al-x0;on=(own==f)&(best<.16);sw=k*(.060*np.clip(s/.10,0,1)*np.clip((acc*1.0-al)/.18+.35,0,1)*(s>0)+.034*np.clip(-s/.10,0,1)*np.exp(-(s/.30)**2)*(s<0))-.020*k*np.exp(-(s/.038)**2);V+=N_*(sw*on)[:,None]
        jq=Q['jp'][f];dv=nrm(jq[1]-jq[0]);c=jq[0]+dv*L*.60;sl=np.abs((V-c)@dv)<.02;sl&=on;cc=V[sl].mean(0) if sl.any() else c;w=nrm(np.cross(dv,R[2]));z=np.cross(w,dv);rad=np.linalg.norm(V[sl]-cc,axis=1).mean()+.012;th=np.linspace(0,2*np.pi,70);ring=np.stack([cc+rad*(np.cos(t)*w+np.sin(t)*z) for t in th]);T=tube(ring,.030,14,cap=False)
        # flat band: stretch along the finger
        tv=T.vertices-cc;h_=(tv@dv)[:,None]*dv;T.vertices=cc+(tv-h_)*1+h_*1.9
        dd=raw([('hand',trimesh.Trimesh(V,m.faces,process=False),'skin',rv),('ring',T,'wet')],w=300,h=520,ext=2.5,cen=jq[1]*.55+jq[0]*.45-R[1]*.05,R=R,aon=10,aol=.5,k3=.1,edge=.004)
        X=dd['X0'].astype(float);best=np.full(dd['m'].shape,9.);al=np.zeros(best.shape);ow=np.zeros(best.shape,int)
        for g in range(2,6):
            acc=0
            for j in range(3):
                e=FJ[g][j+1]-FJ[g][j];l=np.linalg.norm(e);e=e/l;x=X-FJ[g][j];a=x@e;q=np.linalg.norm(x-np.clip(a,0,l*1.3)[...,None]*e,axis=-1);z_=(q<best)&(dd['pid']==0);best[z_]=q[z_];al[z_]=acc+a[z_];ow[z_]=g
                if j>0:     # knuckle folds
                    y=x@np.cross(e,D_)
                    for i,o_ in enumerate((-.045,-.022,0,.022,.045) if j==1 else(-.018,0,.018)):dd['v']-=((q<.15)&(dd['pid']==0)&(x@D_>0))*.10*np.exp(-((a-o_-(1 if o_>0 else -1)*y*y*1.4)/.0055)**2)*np.exp(-(y/.075)**4)
                acc+=l
        sws=np.clip((al-x0)/.05,0,1)*((ow==f)&(best<.3)&(dd['pid']==0))
        # nails
        nail=np.zeros(best.shape,bool);ne=nail.copy()
        for g in range(2,6):
            q=Q['jp'][g];e=q[3]-q[2];l=np.linalg.norm(e);e=e/l;DD=-Q['nd'][g];DD=nrm(DD-e*(DD@e));S2=np.cross(e,DD);x=dd['X']-q[2];a=x@e;ee=x@S2;up=x@DD;Wd=.056 if g<5 else .045;a0,a1=l*.36,l*.95;kk=(np.abs((a-(a0+a1)/2)/((a1-a0)/2))**3.2+np.abs(ee/Wd)**2.6)**(1/2.9);rg=(dd['pid']==0)&(up>.004)&(np.linalg.norm(x,axis=-1)<l*1.6);nail|=rg&(kk<1);ne|=rg&(kk>=1)&(kk<1.18)
        im=col(dd,[TAN,GOLD]).astype(float);RDD=np.array([1.02,.60,.62])*(1-.0*k);im=np.where(sws[...,None]>0,im*(1-.62*k*sws[...,None])+(im@np.array([.4,.4,.2]))[...,None]*np.array([1.05,.52,.66])*(.62*k*sws[...,None]),im);im[nail]=im[nail]*.72+np.array([250,220,206])*.28;im[ne]*=.72;im[dd['e']]=(28,8,14);p=dd['pix'](cc);I.append(dict(im=np.clip(im,0,255).astype(np.uint8),m=dd['m'],c=(float(p[0]),float(p[1]))))
    dump('finger',I);cv2.imwrite(OUT+'t/finger.png',np.concatenate([np.where(d['m'][...,None],d['im'],np.uint8([40,60,58])) for d in(I[0],I[4],I[7])],1)[...,::-1])
def gmap():
    """front view inside: pelvis, small bowel, and the muscle sheet with a gap just above the ligament"""
    from organ import _load,load,trimesh,gaussian_filter
    sk=[x for _,x in load('hra/skinm.glb')][0];v=np.asarray(sk.vertices);k=(np.abs(v[:,0])<.20)&(v[:,1]>-.10)&(v[:,1]<.42)&(v[:,2]>-.02);v=v[k]
    from scipy.interpolate import griddata
    xs=np.linspace(-.165,.165,150);ys=np.linspace(-.03,.36,170);X,Y=np.meshgrid(xs,ys);f=v[np.abs(v[:,0])<.185]
    gx=np.round((f[:,0]+.2)/.012).astype(int);gy=np.round((f[:,1]+.12)/.012).astype(int);key=gx*1000+gy;o=np.argsort(-f[:,2]);_,ix=np.unique(key[o],return_index=True);f=f[o][ix];Z=griddata(f[:,:2],f[:,2],(X,Y),method='linear');Z=np.where(np.isnan(Z),griddata(f[:,:2],f[:,2],(X,Y),method='nearest'),Z);Z=gaussian_filter(Z,6)-.022
    asis=(.128,.085);tub=(.024,-.018);lig=lambda x:np.interp(np.abs(x),[0,tub[0],.07,asis[0],.17],[-.014,tub[1],.022,asis[1],.12]);keep=(Y>lig(X))&(X<.006+.0025*np.sin(Y*140));HC=np.array([-.064,.047]);HR=.0165;ho=np.hypot((X-HC[0])/1.25,Y-HC[1])<HR
    Vv=np.stack([X,Y,Z],-1).reshape(-1,3);n,mn=X.shape;i,j=np.meshgrid(np.arange(n-1),np.arange(mn-1),indexing='ij');q=(i*mn+j).ravel();ok=keep.ravel()&~ho.ravel();F=np.concatenate([np.stack([q,q+1,q+mn],1),np.stack([q+1,q+mn+1,q+mn],1)]);F=F[ok[F].all(1)];mus=trimesh.Trimesh(Vv,F,process=False)
    zf=lambda x,y:float(Z[int(np.clip((y-ys[0])/(ys[1]-ys[0]),0,169)),int(np.clip((x-xs[0])/(xs[1]-xs[0]),0,149))]);th=np.linspace(0,2*np.pi,50);rim=np.array([(HC[0]+HR*1.27*np.cos(a),HC[1]+HR*1.04*np.sin(a),zf(HC[0]+HR*1.27*np.cos(a),HC[1]+HR*1.04*np.sin(a))+.001) for a in th]);pt=[('mus',mus,'x'),('rim',tube(rim,.0038,10,cap=False),'smooth')]
    for s in(-1,1):
        L=[(s*x,lig(x)-.002,zf(s*x,lig(x)+.004)+.001) for x in np.linspace(tub[0],asis[0],26)];pt.append(('lig',tube(np.array(L),.0042,10),'smooth'))
    for nm,m in _load('pelvis'):pt.append(('bone',m,'smooth'))
    for nm,m in _load('sbowel'):pt.append(('gut',m,'gut'))
    d=raw(pt,w=300,h=520,ext=.54,cen=(-.012,.085,0),yaw=0,pitch=0,aon=12,aol=.05);X_=d['X0'];x,y=X_[...,0],X_[...,1]
    fib=np.sin((y*np.where(np.abs(x)<.045,.05,.72)+np.abs(x)*np.where(np.abs(x)<.045,1.,-.70))*900+np.sin(y*60)*1.0);nm=np.array(d['names']+['']);pid=nm[d['pid']];mu=pid=='mus';d['v']=np.where(mu,d['v']*(1+.16*fib),d['v'])
    MUS=hx('2a0610 4c0c18 701420 942028 b83630 d2523e e87c5c f6ac8a fcd4ba');TEN=hx('5a4a42 8c7a6c b8a898 dccfbe f0e8da fffcf2');BO=hx('1c1a2c 34324a 524e68 747088 9894a6 bcb8c2 dcd8dc f4f2f2');GU=hx('2a0a1c 4e1628 783038 a44e50 c8706a e49a8c f6c4b0 ffe8da')
    lut=dict(mus=MUS,rim=TEN,lig=TEN,bone=BO,gut=GU);im=col(d,[lut[n] for n in d['names']]);p=d['pix'](np.array([HC[0],HC[1],zf(*HC)]));dump('gmap',dict(im=im,m=d['m'],hole=(float(p[0]),float(p[1])),gut=(pid=='gut')));cv2.imwrite(OUT+'t/gmap.png',np.where(d['m'][...,None],im,np.uint8([24,20,46]))[...,::-1])
def deep():
    from organ import _load
    al=np.concatenate([np.asarray(m.vertices) for _,m in _load('sbowel')]);C_=(al.max(0)+al.min(0))/2;print(al.min(0),al.max(0));C_[1]-=.0
    d=raw([('g',m,'gut') for _,m in _load('sbowel')],w=300,h=520,ext=.235,cen=C_,yaw=8,pitch=0,aon=10,aol=.04);dump('deep',dict(v=(np.clip(d['v'],0,.999)*255).astype(np.uint8),m=d['m'],e=d['e']));cv2.imwrite(OUT+'t/deep.png',(d['v']*255).astype(np.uint8))
if __name__=='__main__':
    for a in sys.argv[1:]:globals()[a]()
