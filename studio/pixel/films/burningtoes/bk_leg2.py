exec(open('/home/claude/px/vid/burningtoes/bk_leg.py').read().split("if 'info'")[0])
HF=pickle.load(open(D+'toej.pkl','rb'))
from scipy.interpolate import CubicSpline
import gfoot as G
fv=np.asarray(G.FT.vertices)
sec=lambda v,y:(lambda q:((q[:,0].min()+q[:,0].max())/2,(q[:,2].min()+q[:,2].max())/2,np.ptp(q[:,0]),np.ptp(q[:,2])))(v[np.abs(v[:,1]-y)<.006])
CUT=-.735;a=sec(sv[sv[:,0]>.05],CUT);b=sec(fv[fv[:,0]>.05],CUT+.03);print('ankle hra',np.round(a,3),'mh',np.round(b,3))
s_=(a[2]/b[2]+a[3]/b[3])/2;OFF=np.array([a[0],CUT,a[1]]);O0=np.array([b[0],CUT+.03,b[1]]);print('scale',s_);s_=float(np.clip(s_,.95,1.12))
mf=lambda v:(np.asarray(v,float)-O0)*s_+OFF
def cutm(m,v,k):
    q=trimesh.Trimesh(v,np.asarray(m.faces)[k(v[np.asarray(m.faces)].mean(1))],process=False);q.remove_unreferenced_vertices();return q
foot=cutm(G.FT,mf(fv),lambda c:c[:,1]<CUT+.012)
arm=lambda c:(np.abs(c[:,0])>np.interp(c[:,1],[-.1,0,.1,.3,.45,.5],[.36,.32,.28,.205,.178,.17]))&(c[:,1]>-.25)
body=cutm(SK,sv,lambda c:(c[:,0]>-9)&~arm(c)&~((c[:,1]<CUT)))
MI=np.array([-1.,1,1]);mirm=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*MI,np.asarray(m.faces)[:,::-1],process=False)
def spl(p,n=90):
    p=np.array(p,float);uu=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.5)];q=CubicSpline(uu,p)(np.linspace(0,uu[-1],n*4));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];x=np.linspace(0,d[-1],n);return np.stack([np.interp(x,d,q[:,i]) for i in range(3)],1)
def longb(p,q,r,ra,rb,n=26):
    x=np.linspace(0,1,n);P=p+(q-p)*x[:,None];rr=r*(1-.12*np.sin(np.pi*x))+(ra-r)*np.exp(-(x/.11)**2)+(rb-r)*np.exp(-((1-x)/.13)**2);rr[0]*=.55;rr[-1]*=.55;return tube(P,rr,rr,14)
def ell(c,r):m=trimesh.creation.icosphere(subdivisions=3);return trimesh.Trimesh(np.asarray(m.vertices)*np.array(r)*s_+np.array(c),m.faces,process=False)
J=lambda f,i,e=0:mf(HF[f'toe{f}-{i}.L'][e])
up=np.array([0,.006,0]);B=[]
base={1:(.206,-.845,.088),2:(.222,-.838,.080),3:(.236,-.838,.078),4:(.250,-.842,.074),5:(.264,-.850,.066)}
for f in range(1,6):
    h=J(f,1)+up*(1. if f>1 else .8);B.append(longb(mf(base[f]),h,.0050 if f>1 else .0075,.0088 if f>1 else .0120,.0080 if f>1 else .0115))
    n=2 if f==1 else 3
    for i in range(1,n+1):
        p,q=J(f,i)+up,J(f,i,1)+up*.7;q=p+(q-p)*(.93 if i<n else .74);p=p+(q-p)*.07;r=(.0072,.0062)[i-1] if f==1 else (.0044,.0038,.0033)[i-1];B.append(longb(p,q,r,r*1.45,r*1.35,18))
for c,r in(((.205,-.838,.066),(.011,.012,.014)),((.221,-.832,.064),(.009,.011,.012)),((.235,-.833,.062),(.010,.011,.012)),((.255,-.846,.046),(.014,.012,.020)),((.218,-.828,.044),(.021,.013,.009)),((.226,-.815,.012),(.020,.018,.028)),((.232,-.848,-.030),(.018,.019,.036)),((.240,-.842,.012),(.015,.015,.022))):B.append(ell(mf(c),r))
fb=trimesh.util.concatenate(B)
kn=[(n,m) for n,m in organ._load('knee') if len(m.faces)>800 or 'patella_L' in n]
# ---------------------------- the long nerve
fibh=np.array([.191,-.434,-.05]);g=lambda f,k,u=.013:mf(np.array(base[f])*(1-k)+HF[f'toe{f}-1.L'][0]*k)+np.array([0,u,0])
NL=[(-.001,.335,-.060),(.0,.27,-.060),(.004,.215,-.058),(.016,.165,-.052),(.034,.125,-.046),(.052,.085,-.060),(.072,.040,-.078),(.092,-.02,-.070),(.108,-.12,-.052),(.120,-.22,-.050),(.134,-.32,-.056),(.150,-.385,-.066),(.176,-.425,-.078),(.197,-.468,-.062),(.196,-.515,-.036),(.192,-.57,-.026),(.192,-.66,-.034),(.194,-.735,-.040)]
END=[tuple(mf((.214,-.79,.052))),tuple(mf((.213,-.822,.080))),tuple(g(1,.55,.018)+np.array([.002,0,0])),tuple(J(1,1)+np.array([.0,.016,0])),tuple(J(1,2)+np.array([0,.013,.0])),tuple(J(1,2,1)+np.array([0,.007,-.012]))]
P1=spl(NL+END,420)
# front-of-thigh nerve: a short one, stays lit
P2=spl([(.006,.225,-.055),(.030,.19,-.030),(.052,.140,-.004),(.070,.085,.020),(.088,.03,.044),(.112,-.04,.052),(.132,-.12,.050),(.142,-.20,.050)],160)
P3=spl([(.082,.03,.044),(.112,-.01,.050),(.138,-.07,.050),(.150,-.13,.046)],80)
TB=[spl([tuple(P1[i0]),tuple(mf((.226,-.815,.076))),tuple(g(f,.4,.015)),tuple((J(f,1)+J(min(5,f+1),1))/2+np.array([0,.013,0])),tuple(J(f,2)+np.array([0,.010,0]))],70) for i0,f in((338,2),(338,4))]
RN=lambda P,a,b:tube(P,np.linspace(a,b,len(P)),np.linspace(a,b,len(P)),12)
import body as BD
def smoothm(m,it):q=trimesh.Trimesh(m.vertices,m.faces,process=True);trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=it);return q
_tt=BD.trousers(-.775,.012,.004);_ys=np.linspace(.62,-.33,70);_th=np.linspace(0,2*np.pi,80,endpoint=False)
def _ring(y):
    rx=np.interp(y,[-.33,-.12,0,.08,.2,.35,.5,.56,.62],[.262,.236,.212,.196,.176,.182,.190,.165,.09]);rz=np.interp(y,[-.33,0,.2,.5,.62],[.17,.14,.12,.12,.07]);f=(.007*np.sin(_th*7+y*4)+.004*np.sin(_th*13-y*6))*np.clip((.05-y)*4,0,1);return np.stack([(rx+f)*np.sin(_th),np.full(80,y),(rz+f)*np.cos(_th)-.015],1)
_tp=BD.loft([_ring(y) for y in _ys])
organ._C['body']=[('body',trimesh.util.concatenate([cutm(_tt,np.asarray(_tt.vertices),lambda c:c[:,1]<-.315),_tp]))];organ._C['foot']=[('foot',foot)];organ._C['fb']=[('fb',fb)];organ._C['kn']=kn
organ._C['n1']=[('n1',RN(P1,.0068,.0030))];organ._C['n2']=[('n2',RN(P2,.0048,.0026))];organ._C['nt']=[('nt',RN(p,.0026,.0018)) for p in TB]
for k in('foot','fb','kn','n1','n2','nt'):organ._C[k+'m']=[(n+'m',mirm(m)) for n,m in organ._C[k]]
def ptm(v,n=''):return pt(np.asarray(v)*MI)*MI if n.endswith('m') else (pt(v) if n!='body' else np.asarray(v,float))
BONE=hx('241a2c 43324a 6a5268 8e7484 b0969a cdb8b0 e2d2c4 f0e6d8 faf4ec ffffff ffffff')
NRV=hx('3a1e08 6a3a0c 98600f c48a1c e6b338 fad062 ffe594 fff4c6 fffdf0 ffffff ffffff')
def pk(d):
    zz=np.where(d['m'],((d['P']-d['view']['c'])@d['view']['R'].T)[...,2],-9);return dict(im=d['im'],m=d['m'],z=zz.astype(np.float32),view=d['view'])
def bake(w,h,ppm,cen,both,ao_):
    L=dict(w=w,h=h,ext=h/ppm,cen=cen,yaw=0,pitch=0,deform=ptm);o={};S=['','m'] if both else ['']
    sk=pk(sprite([('body','.','skin','x'),('foot','.','skin','x')]+([('footm','.','skin','x')]),aon=1,edge=.03,**L))
    z=sk['z'].astype(float);gy,gx=np.gradient(gf(np.where(sk['m'],z,z[sk['m']].min()),1.2)*ppm);sl=np.hypot(gx,gy);o['rim']=np.clip(sl/2.6,0,1).astype(np.float32)*sk['m'];o['sm']=sk['m'];o['sz']=sk['z']
    o['bone']=pk(sprite([('pelvis','(?i)compact|sacrum|coccyx',BONE,'bone'),('cage','vert',BONE,'bone'),('cage','disc','cart','cartilage')]+[(k+s,'.',BONE,'bone') for s in S for k in('kn','fb')],aon=ao_,aol=.04,**L));print('bone',time.time()-t0,flush=True)
    o['n1']=pk(sprite([(k+s,'.',NRV,'tube') for s in S for k in('n1','nt')],aon=ao_,edge=.02,**L));o['n2']=pk(sprite([('n2'+s,'.',NRV,'tube') for s in S],aon=ao_,edge=.02,**L))
    px=lambda P:np.stack([(P[:,0]-cen[0])*ppm+w/2,h/2-(P[:,1]-cen[1])*ppm],1);o['p1']=px(pt(P1));o['p2']=px(P2);o['p3']=px(P3);o['pt']=[px(pt(p)) for p in TB];o['toe']=px(pt(np.array([J(1,2,1)])))[0];return o
def comp(o,n=1.):
    h,w=o['sm'].shape;im=np.zeros((h,w,3))+np.array([24,12,30]);im[o['sm']]=im[o['sm']]*.6+np.array([60,24,58])*.5;k=o['bone']['m'];im[k]=o['bone']['im'][k]*.75;r=o['rim'][...,None];im=im*(1-.75*r)+np.array([250,150,150])*.75*r
    for q in('n2','n1'):k=o[q]['m'];im[k]=o[q]['im'][k]
    return im.clip(0,255).astype(np.uint8)
if __name__=='__main__' and 'mesh' in sys.argv:
    foot.export(D+'footh.glb');print(foot.bounds)
elif __name__=='__main__':
    tipy=pt(np.array([J(1,2,1)]))[0,1];print('toe tip y',tipy)
    q='q' in sys.argv;Hh=.345-tipy+.05;ppm=1250 if not q else 420;h=int(Hh*ppm);w=int(.40*ppm)
    o=bake(w,h,ppm,(.125,.345-Hh/2,0),False,10);pickle.dump(o,open(D+'strip.pkl','wb')) if not q else 0;print('strip',o['sm'].shape,time.time()-t0)
    a=comp(o);cv2.imwrite(D+'../t/strip.png',a[...,::-1] if q else np.concatenate([a[:h//2],a[-(h//2):]],1)[...,::-1])
    o=bake(300,520,330,(.0,-.36,0),True,8);pickle.dump(o,open(D+'wide.pkl','wb')) if not q else 0;cv2.imwrite(D+'../t/wide.png',cv2.resize(comp(o),None,fx=2,fy=2,interpolation=0)[...,::-1])
