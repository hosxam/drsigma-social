from pose import *
import time;t0=time.time()
SKN=hx('2e0f12 501e1c 78321f 9c4c38 bc6a4c d48862 e6a87e f2c49c fadcba fff0da');REDN=hx('360c14 60181e 8c2e30 b04840 cc6452 de8269 eca086 f6bca2 fcd6c0 ffecdc');GLV=hx('081830 10305a 184a86 2468ae 3a86cc 5aa4e0 82c0ee aad8f6 d2ecfc f4fcff')
PJ=hx('0c1430 142248 1e3462 2c4a80 3e629c 567eb6 749aca 96b4da b8cee8 dae6f4 f6faff')
def paintv(o,pal=SKN,rd=REDN,nail=True):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=pal[ix]
    if rd is not None:im=np.where((o['red']+bb*.7>.46)[...,None],rd[ix],im)
    if nail:k=o['nail']>0;im[k]=np.clip(im[k]*.75+np.array([255,226,220])*.27,0,255);im[o['ne']]=im[o['ne']]*.72
    im[o['e']]=(34,10,20);return np.clip(im,0,255).astype(np.uint8)
HR=CAM(.72,lat*.8+n*.5);HC,HE=wr+u*.20+n*.42+HR[0]*.20,3.95
def one(aon,**kw):
    o=shot(HR,HC,HE,300,520,aon,sub=2,**kw);return dict(im=paintv(o),m=o['m'],part=o['part'],nail=(o['nail']>0),a=o['a'].astype(np.float16),b=o['b'].astype(np.float16),jp=o['jp'],wr=o['wr'],el=o['el'])
def sleeve():
    m,r,I=build(sub=1,**pose(0));c=(m.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.075,m.faces[c<-.62],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.030*np.sin(al*17+((v-wr)@lat)*5)+.018*np.sin(al*33+1)+.035*np.exp(-((al+.66)/.05)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3)
    a_,b_=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a_,b_,process=False);IR,t,N,P=cast(q,HR,HC,HE,300,520);M=t>=0;A=ao(IR,t,N,P,.5,16,1);L=np.array([-.48,.60,.64]);L/=np.linalg.norm(L);v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A;bb=np.tile(B8,(66,38))[:520,:300];im=PJ[np.clip(np.floor(v*11+bb*.75),0,10).astype(int)];z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0)
    for dy,dx in((0,1),(1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>.08)
    im[e]=(14,14,34);return dict(im=im.astype(np.uint8),m=M)
def glove():
    c={2:(4,6,4),3:(70,88,50),4:(74,90,50),5:(78,88,50),1:(6,34,40)};o=shot(Rv(lat*.0+u*1.0,-n*.85+lat*.5),wr+u*.55,3.0,300,520,16,curl=c,spr={2:0,3:0,4:-2,5:-4,1:0},op=(30,0),flex=-6);return dict(im=paintv(o,GLV,None,False),m=o['m'],tip=o['jp'][2][3])
if __name__=='__main__':
    T='test' in sys.argv;a=5 if T else 18;o={}
    qs=[0,.5,1] if T else list(np.linspace(0,1,13));o['curl']=[one(a,**pose(q)) for q in qs];print(time.time()-t0,flush=True)
    st=[1.] if T else [.8,.6,.4,.2,0.];rel=[];F={f:1. for f in range(1,6)}
    for f in(2,3,4,5,1):
        for k in st if not T else [0.]:F[f]=k;rel.append(one(a,**pose(1,dict(F),flex=1-.0*(k)-{2:0,3:.0,4:.0,5:.0,1:1-k}[f])))
    o['rel']=rel;o['sl']=sleeve();o['gl']=glove();print(time.time()-t0)
    if not T:pickle.dump(o,open(OUT+'a/hand.pkl','wb'))
    def c(q,sl=True):
        i=np.full((520,300,3),(150,175,190),np.uint8);i[q['m']]=q['im'][q['m']]
        if sl:s=o['sl'];i[s['m']]=s['im'][s['m']]
        return i
    I=[c(q) for q in (o['curl'] if T else o['curl'][::4])]+[c(q) for q in (rel if T else rel[4::5])]+[c(o['gl'],False)];I=I[:9];cv2.imwrite(OUT+'t/hand.png',cv2.resize(np.concatenate(I,1),None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA)[...,::-1])
