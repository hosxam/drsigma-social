"""organs: head with the amygdala, the see-through torso, the neck with the thyroid, his face"""
from room import *
from scipy.interpolate import CubicSpline
t0=time.time()
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
KEEP=lambda d:{k:d[k] for k in('im','m','view')}
spl=lambda p,n=60:(lambda p:(lambda u:CubicSpline(u,p)(np.linspace(0,u[-1],n)))(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]))(np.array(p,float))
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def reg(n,m):O._C[n]=[(n,m)]
AMY='amygdal';HIP='hippocampus_L|hippocampus_R'
B={}
def bounds(f,rx):return np.concatenate([np.asarray(m.vertices) for n,m in O._load(f) if re.search(rx,n)])
def head():
    a=bounds('brain','amygdaloid_complex_L');c=a.mean(0);print('amyg L',c.round(4),(a.max(0)-a.min(0)).round(4))
    sc=1040.;x0,y0=151,213;cam=dict(ext=520/sc,cen=(0,c[1]-(260-y0)/sc,c[2]+(x0-150)/sc),w=300,h=520,yaw=90,pitch=0,aol=.03,aon=18);o={}
    O._C['h_sk0']=[('h_sk0',shell(lambda q:q[:,1]>.2,0.))]
    d=render(him(dict(shL=(0,0,6),shR=(0,0,-6))),camera(90,0,sc,cam['cen']),aon=14,aol=.2,edge=.02);nm=np.array(d['names']+['']);p=nm[d['pid']];o['v']=d['v'].astype(np.float32);o['m']=d['m'];o['e']=d['e'];o['tee']=p=='tee'
    am=bounds('brain',AMY+'.*_L$');h=trimesh.convex.convex_hull(am)
    for _ in range(4):h=h.subdivide()
    h=trimesh.Trimesh(h.vertices,h.faces,process=True);trimesh.smoothing.filter_laplacian(h,lamb=.5,iterations=14);O._C['am_h']=[('am_h',h)];o['brain']=KEEP(sprite([('brain','.','brain','brain')],**dict(cam,aol=.012)));o['cord']=KEEP(sprite([('cord','.','nerve','smooth')],**cam))
    d=sprite([('am_h','.','inflamed','wet')],**dict(cam,aol=.01));o['amy']=KEEP(d);o['pt']=tuple(float(q) for q in d['pix'](c));print('at',o['pt']);o['hip']=KEEP(sprite([('brain',HIP,'nerve','smooth')],**cam))
    # close: temporal lobe
    cl=dict(cam,ext=520/3300.,cen=(0,c[1]+.004,c[2]-.006));o['cb']=KEEP(sprite([('brain','.','brain','brain')],**dict(cl,aol=.010,edge=.002)));o['ca']=KEEP(sprite([('am_h','.','inflamed','wet')],**dict(cl,aol=.01,edge=.003)));d=sprite([('brain','hippocampus_L','nerve','smooth')],**dict(cl,aol=.01,edge=.003));o['ch']=KEEP(d);o['cpt']=tuple(float(q) for q in d['pix'](c));dump('head',o)
    cv2.imwrite('/tmp/sm/head.png',np.concatenate([np.where(o[k]['m'][...,None],o[k]['im'],20) for k in('brain','amy','hip','cb','ca','ch')],1).astype(np.uint8)[...,::-1])
B['head']=head
def torso():
    g=pickle.load(open(A_+'ghost.pkl','rb'));s=g['skin']['view']['s'];cam=dict(ext=520/s,cen=(0,.545,0),w=300,h=520,yaw=0,pitch=0,aol=.03,aon=18);o=dict(brain=g['brain'],cord=g['cord'],lung=g['lung'],heart=g['heart'])
    d=render(him({}),camera(0,0,s,(0,.545,0)),aon=14,aol=.3,edge=.02);nm=np.array(d['names']+['']);p=nm[d['pid']];o['v']=d['v'].astype(np.float32);o['m']=d['m'];o['e']=d['e'];o['tee']=p=='tee'
    caps=lambda f:[m for n,m in O._load(f) if 'capsule' in n][0];kl,kr_=caps('k1.glb'),caps('kr.glb');TL=kl.vertices[kl.vertices[:,1].argmax()];TR=kr_.vertices[kr_.vertices[:,1].argmax()]
    from skin import vn as VN
    def adrenal(T,s):
        x,y,z=T
        if s<0:P=[(x-.018,y-.008,z+.004),(x+.022,y-.013,z+.006),(x+.004,y+.026,z-.002),(x-.012,y-.006,z-.012),(x+.018,y-.010,z-.012),(x+.002,y+.022,z+.004)]
        else:P=[(x-.024,y-.018,z+.008),(x+.020,y-.006,z+.004),(x-.004,y+.020,z-.002),(x-.010,y+.020,z+.004),(x+.016,y-.003,z-.012),(x-.022,y-.016,z-.012)]
        m=trimesh.convex.convex_hull(np.array(P,float))
        for _ in range(4):m=m.subdivide()
        m=trimesh.Trimesh(m.vertices,m.faces,process=True);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=8);return trimesh.Trimesh(np.asarray(m.vertices)+m.vertex_normals*(.0009*VN(np.asarray(m.vertices),190,4))[:,None]+np.array([0,.002,.012]),m.faces,process=False)
    reg('adL',adrenal(TL,1));reg('adR',adrenal(TR,-1));KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');ADR=hx('3a1a04 663408 94560e bc7a18 dc9e2a f0bc48 f8d274 fce4a2 fff2cc fffae8 ffffff')
    o['kid']=KEEP(sprite([('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe')],**cam));d=sprite([('adL','.',ADR,'lobe'),('adR','.',ADR,'lobe')],**cam);o['adr']=KEEP(d);px=lambda q:tuple(float(a) for a in d['pix'](np.array(q)));o['pt']=dict(aL=px(TL+[0,.004,0]),aR=px(TR+[0,.004,0]))
    reg('vc',O.trimesh.util.concatenate([tube(spl([(-.014,.40,-.02),(-.014,.30,-.02),(-.014,.215,-.02),(-.014,.10,-.02)],30),.0095),tube(spl([(-.014,.312,-.012),(.02,.313,-.008),(TL[0]-.02,TL[1]-.045,TL[2]+.012)],14),.005),tube(spl([(-.014,.29,-.012),(-.03,.288,-.004),(TR[0]+.02,TR[1]-.04,TR[2]+.012)],14),.005),tube(spl([(.030,.314,-.004),(.034,.334,.002),(TL[0]-.016,TL[1]+.010,TL[2]+.012)],14),.0036),tube(spl([(-.014,.335,-.010),(-.025,.338,-.004),(TR[0]+.014,TR[1]+.006,TR[2]+.012)],12),.0036)]))
    reg('ao_',tube(spl([(.012,.40,-.03),(.011,.30,-.03),(.010,.215,-.03),(.010,.10,-.03)],30),.0085));o['ves']=KEEP(sprite([('vc','.','vein','smooth'),('ao_','.','artery','smooth')],**cam));dump('torso',o);print(o['pt'])
    im=np.full((520,300,3),16,np.uint8);im[o['m']]=(o['v'][o['m']][:,None]*np.array([[70,120,210]])).astype(np.uint8)
    for k in('lung','cord','ves','kid','adr','brain'):im[o[k]['m']]=o[k]['im'][o[k]['m']]
    h=o['heart'][0];im[h[1]]=h[0][h[1]];cv2.imwrite('/tmp/sm/torso.png',im[...,::-1])
B['torso']=torso
def neck():
    lx=bounds('larynx','thyroid_cartilage');tr=bounds('trachea','.');cr=bounds('larynx','cricoid');print('cart',lx.min(0),lx.max(0),'cric',cr.min(0),cr.max(0),'tr',tr.min(0),tr.max(0))
    c0=cr.mean(0);y0=cr[:,1].min();k=(tr[:,1]>y0-.03)&(tr[:,1]<y0);tc=tr[k].mean(0);zf=tr[k][:,2].max();rx=(tr[k][:,0].max()-tr[k][:,0].min())/2;print('trachea at',tc,zf,rx)
    from skin import vn as VN
    def lobe(s):
        m=trimesh.creation.icosphere(subdivisions=5);v=np.asarray(m.vertices).copy();t=v[:,1];r=1+.05*VN(v,2.2,6);w=np.interp(t,[-1,-.5,.2,1],[.9,1.05,.86,.55]);q=np.stack([v[:,0]*.0125*w,v[:,1]*.027,v[:,2]*.0115*w],1)*r[:,None];q=q@rot(0,0,-13*s).T;return trimesh.Trimesh(q+np.array([tc[0]+s*(rx+.0085),y0-.002,zf-.006]),m.faces,process=False)
    A=np.linspace(-1,1,30);iso=tube(np.stack([tc[0]+A*(rx+.006),y0-.018-.004*A**2,zf+.006-.010*A**2],1),.0062*(1+.25*np.abs(A))*1.)
    reg('thy',trimesh.util.concatenate([lobe(1),lobe(-1),iso]))
    ca=lambda s:tube(spl([(tc[0]+s*.030,y0-.085,zf-.022),(tc[0]+s*.036,y0-.02,zf-.018),(tc[0]+s*.040,y0+.06,zf-.020)],30),.0052);jv=lambda s:tube(spl([(tc[0]+s*.046,y0-.085,zf-.022),(tc[0]+s*.050,y0-.01,zf-.016),(tc[0]+s*.053,y0+.07,zf-.022)],30),.0072)
    reg('car',trimesh.util.concatenate([ca(1),ca(-1)]));reg('jug',trimesh.util.concatenate([jv(1),jv(-1)]))
    sc=1500.;cy=y0+.012;cam=dict(ext=520/sc,cen=(0,cy,zf-.02),w=300,h=520,yaw=-10,pitch=0,aol=.02,aon=20,edge=.004);o={}
    d=render(him({}),camera(-10,0,sc,(0,cy,zf-.02)),aon=12,aol=.2,edge=.02);nm=np.array(d['names']+['']);p=nm[d['pid']];o['v']=d['v'].astype(np.float32);o['m']=d['m'];o['e']=d['e'];o['tee']=p=='tee'
    THY=hx('2c0612 541020 7e1c2c a63038 c84c48 e07060 f0967e f8bca4 fddccc fff0e8 ffffff');d=sprite([('jug','.','vein','smooth'),('car','.','artery','smooth'),('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage'),('thy','.',THY,'lobe')],**cam);o['org']=KEEP(d);o['thy']=np.array(d['names']+[''])[d['pid']]=='thy';dump('neck',o)
    im=np.full((520,300,3),16,np.uint8);im[o['m']]=(o['v'][o['m']][:,None]*np.array([[70,120,210]])).astype(np.uint8);im[d['m']]=d['im'][d['m']];cv2.imwrite('/tmp/sm/neck.png',im[...,::-1])
B['neck']=neck
def face():
    O_={}
    for nm_,s,cy in(('face',1080,.742),('bust',620,.60)):
        cam=camera(0,0,s,(0,cy,0));d=render(him({}),cam,aon=22,aol=.10,edge=.012,pls=[((-.62,1.05,.75),1.3,.25),((.22,1.35,.55),1.1,.10),((.70,.70,.55),1.0,.25)]);nm=np.array(d['names']+['']);p=nm[d['pid']];im=pal_(d,d['v']);im[d['e']]=(20,3,10)
        g=lambda a:a.astype(np.float16);M=d['PL'][0]*1.6;R=d['PL'][1]*2.0;L=d['PL'][2]*1.5
        O_[nm_]=dict(im=im.astype(np.uint8),m=d['m'],skin=p=='skin',hr=p=='hair',tee=p=='tee',gn=g(np.array([.46,.54,.78])+q8(M)*np.array([.46,.56,.62])),gr=g(q8(np.minimum(R,1.3))*np.array([1.75,.38,.32])),gl=g(np.array([.10,.08,.05])+q8(np.minimum(L,1.2))*np.array([.95,.74,.44])),view=dict(s=s,c=np.array([0,cy,0]),w=300,h=520))
    dump('face',O_);cv2.imwrite('/tmp/sm/face.png',np.concatenate([np.clip(a['im']*x,0,255) for a in O_.values() for x in(a['gn'],a['gn']*.4+a['gr'])],1).astype(np.uint8)[...,::-1])
B['face']=face
if __name__=='__main__':
    for k in(sys.argv[1:] or B):B[k]()
