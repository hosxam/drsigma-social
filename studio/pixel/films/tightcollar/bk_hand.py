"""her own left hand seen from the back (it clutches the throat), her forearm for the bruise, blue gloves for the bedside"""
from handrig import *
import time;t0=time.time();T='test' in sys.argv;aon=5 if T else 18
SKN=hx('260c12 461a1c 6c2c22 924636 b2644a cc845e dea47c ecc09a f6d8b8 fdecd6');REDN=hx('300c14 541a20 7c2c2a a04438 be604c d2805e e49e7c f0ba98 f8d2b4 fce8d2');GLV=hx('081830 10305a 184a86 2468ae 3a86cc 5aa4e0 82c0ee aad8f6 d2ecfc f4fcff')
GWN=hx('06201e 0c3430 144c44 20685a 308470 4ca088 70baa0 98d0b8 bee4d0 dcf2e6 f4fcf8')
def paintv(o,pal=SKN,rd=REDN,nail=True):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int);im=pal[ix]
    if rd is not None:im=np.where((o['red']+bb*.7>.46)[...,None],rd[ix],im)
    if nail:k=o['nail']>0;im[k]=np.clip(im[k]*.75+np.array([255,226,220])*.27,0,255);im[o['ne']]=im[o['ne']]*.72
    im[o['e']]=(34,10,20);return np.clip(im,0,255).astype(np.uint8)
def one(R,c,e,pal=SKN,rd=REDN,nail=True,w=300,h=520,**kw):o=shot(R,c,e,w,h,aon,sub=2,**kw);return dict(im=paintv(o,pal,rd,nail),m=o['m'],a=o['a'].astype(np.float16),b=o['b'].astype(np.float16),jp=o['jp'],wr=o['wr'],el=o['el'])
def sleeve(R,c,e,cut=-.62,pal=GWN,w=300,h=520,**kw):
    m,r,I=build(sub=1,**kw);cc=(m.triangles_center-wr)@u;q=trimesh.Trimesh(m.vertices+m.vertex_normals*.085,m.faces[cc<cut],process=False);q.remove_unreferenced_vertices();v=q.vertices.copy();al=(v-wr)@u;v+=q.vertex_normals*(.030*np.sin(al*17+((v-wr)@lat)*5)+.018*np.sin(al*33+1)+.035*np.exp(-((al-cut)/.05)**2))[:,None];q.vertices=v;trimesh.smoothing.filter_laplacian(q,lamb=.4,iterations=3)
    a_,b_=trimesh.remesh.subdivide_loop(q.vertices,q.faces,2);q=trimesh.Trimesh(a_,b_,process=False);IR,t,N,P=cast(q,R,np.asarray(c,float),e,w,h);M=t>=0;A=ao(IR,t,N,P,.5,min(aon,14),1);L=np.array([-.48,.60,.64]);L/=np.linalg.norm(L);v=.08+.62*np.clip(N@L,0,1)*(.3+.7*A)+.14*A;bb=np.tile(B8,(66,38))[:h,:w];im=pal[np.clip(np.floor(v*11+bb*.75),0,10).astype(int)];z=np.where(M,P[...,2],-9);ed=M&~(cv2.erode(M.astype(np.uint8),np.ones((3,3)))>0)
    for dy,dx in((0,1),(1,0)):ed|=M&(np.roll(z,(dy,dx),(0,1))-z>.08)
    im[ed]=(6,22,24);return dict(im=im.astype(np.uint8),m=M)
def ang(deg,z,s=1):
    """screen: finger direction u points deg anticlockwise from up, camera on side z"""
    z=z/np.linalg.norm(z);r=np.cross(u,z);d=np.radians(deg);return Rv(u*np.cos(d)+r*np.sin(d),z)
if __name__=='__main__':
    o={};mx=lambda a,b,k:a*(1-k)+b*k
    # clutch: open hand -> fingers wrapped round the front of the neck
    O_={2:(0,4,2),3:(-2,5,3),4:(0,6,3),5:(2,8,4),1:(-6,2,4)};C_={2:(20,20,10),3:(22,22,12),4:(25,24,14),5:(28,26,16),1:(6,12,14)};So={2:9,3:2,4:-5,5:-13,1:0};Sc={2:0,3:0,4:-1,5:-3,1:0}
    R=ang(62,-n+lat*.25);c=wr+u*.05;e=4.7
    kw=lambda k:dict(curl={f:tuple(mx(a,b,k) for a,b in zip(O_[f],C_[f])) for f in O_},spr={f:mx(So[f],Sc[f],k) for f in So},op=(18*k,-26+10*k),flex=mx(-8,12,k))
    o['cl']=[one(R,c,e,**kw(k)) for k in((0,1) if T else np.linspace(0,1,6))];o['cs']=sleeve(R,c,e);print(time.time()-t0,flush=True)
    # forearm, inner side up, for the bruise
    R=ang(28,n*.75+lat*.75);c=wr-u*.55;e=3.9;o['arm']=one(R,c,e,curl={2:(16,24,12),3:(20,28,14),4:(24,30,16),5:(28,32,16),1:(4,10,12)});o['as']=sleeve(R,c,e,cut=-1.50)
    # gloved hands: pinch holding an instrument, and a flat steadying one
    P_={2:(44,38,16),3:(52,44,20),4:(60,52,24),5:(64,54,26),1:(22,16,26)}
    R=ang(48,lat*.9-n*.5);o['gp']=one(R,wr+u*.35,3.4,GLV,None,False,curl=P_,op=(42,8),flex=-14)
    R=ang(58,-n*.9+lat*.5);o['gf']=one(R,wr+u*.35,3.4,GLV,None,False,curl={2:(20,16,8),3:(24,18,10),4:(28,20,10),5:(32,24,12),1:(4,10,12)},op=(10,-14),flex=8)
    print(time.time()-t0)
    pickle.dump(o,open(OUT+'a/hand'+('_t' if T else '')+'.pkl','wb'))
    def cc_(q,s=None):
        i=np.full((520,300,3),(60,70,110),np.uint8);i[q['m']]=q['im'][q['m']]
        if s:i[s['m']]=s['im'][s['m']]
        return i
    I=[cc_(q,o['cs']) for q in(o['cl'][0],o['cl'][-1])]+[cc_(o['arm'],o['as']),cc_(o['gp']),cc_(o['gf'])];cv2.imwrite(OUT+'t/hand.png',np.concatenate(I,1)[...,::-1])
