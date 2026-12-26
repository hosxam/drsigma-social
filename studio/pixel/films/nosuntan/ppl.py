"""the January office: him behind the desk in shirt and tie, a colleague who lifts a pair of sunglasses"""
from room import *
O2=dict(P2,wall=hx('101a2c 18263c 22344e 2e4460 3c5674 4e6a8a 64829e 80a0b6 a2bccc c6d8e0 e8f0f4'),shirt=hx('2c3a5a 42547a 5a7098 7690b4 92accc aec6de c8daec dce8f4 ecf4fa fafcff ffffff'),
 tie=hx('20040e 380818 560e24 761632 961f3e b42c4a cc4660 e06a7c f096a0 f8c0c4 ffe6e6'),desk=hx('2a1420 42202a 5e3034 7c443e 9a5a4a b4735a ca8e70 dcaa8c eac6ac f4deca fcf2e6'),trou=hx('0a1018 141e2a 1e2e40 2c4156 3c566e 506e86 68869c 86a0b2 a6bac8 c8d6de eaf0f4'),
 jump=hx('041a16 082a24 0e3e36 16564a 207060 308a76 4aa48e 6ebca8 98d2c2 c4e6dc ecf8f4'),chair=hx('0a0a1c 12122c 1c1c40 282856 36366e 484888 6060a2 8080ba a4a4d0 cacae4 f0f0fa'),cup=hx('5a5a70 7a7a90 9a9aac b8b8c6 d0d0da e4e4ea f2f2f4 fcfcfa ffffff ffffff ffffff'))
SKP_=hx('4a2028 6e3438 92524e b27468 cc9484 deb0a0 ecc8b8 f6dccf fcebe2 fff6f0 ffffff')
SALT=hx('0c0a0e 171419 25212a 37323c 4c4750 655f68 807a82 9c969c b8b2b6 d2ced0 eae8e8')
AX=np.array([-.11,-.24,0]);AX/=np.linalg.norm(AX);EJ=np.array([-.295,.31,-.03]);PN=np.array([0,0,1.])
armu=lambda c:(np.stack([-np.abs(c[:,0]),c[:,1],c[:,2]],1)-EJ)@AX
RAW['j_top']=shell(lambda c:(isarm(c)&(armu(c)<.212)&(c[:,1]>.02))|(tors(c)&(c[:,1]>-.05)&(c[:,1]<.636-.03*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.06))),lambda v:.0145+.020*np.clip((.36-v[:,1])/.3,0,1)*(np.abs(v[:,0])<.2),6)
RAW['j_col']=shell(lambda c:tors(c)&(c[:,1]>.61)&(c[:,1]<.664),.013,3);RAW['j_cuf']=shell(lambda c:isarm(c)&(armu(c)<.222)&(armu(c)>.17),.0085,2)
_t=RAW['h_trou'];_v=_t.vertices.copy();_k=ss_(_v[:,1],-.03,.05);_v[:,0]*=1-.14*_k;_v[:,2]=(_v[:,2]+.02)*(1-.25*_k)-.02;_t.vertices=_v
# a tie that hangs on the front of the shirt: a strip laid on the real chest surface
def tie_():
    m=RAW['j_top'];I=RayMeshIntersector(m);R=[]
    for y,w in((.628,.017),(.612,.021),(.596,.013),(.585,.014),(.52,.021),(.44,.026),(.36,.031),(.28,.035),(.235,.035),(.200,.002)):
        X=np.linspace(-w,w,7);o=np.stack([X,np.full(7,min(y,.605)),np.full(7,.5)],1);p,ir,_=I.intersects_location(o,np.tile([0,0,-1.],(7,1)),multiple_hits=False);z=np.full(7,p[:,2].max() if len(p) else .1);z[ir]=p[:,2];z=z.max()*.6+z*.4;R.append(np.stack([X,np.full(7,y),z+.007+.007*(1-(X/w)**2)+(.006 if y>.59 else 0)],1))
    g=np.concatenate(R);n=7;F=[]
    for i in range(len(R)-1):
        for j in range(n-1):a=i*n+j;F+=[[a,a+n,a+1],[a+1,a+n,a+n+1]]
    return trimesh.Trimesh(g,F,process=False)
RAW['j_tie']=tie_()
import room as _rm
def guy(P,skin=SKP_,hair=SALT,top=O2['shirt'],tie=True,n='',col=O2['cup']):
    o=[pose('h_skinc',P,skin,'skin',n+'skin'),pose('h_hair',P,hair,'hair',n+'hair'),pose('h_brow',P,hair,'x',n+'brow'),pose('j_top',P,top,'cloth',n+'tee'),pose('j_col',P,col,'x',n+'col'),pose('j_cuf',P,col,'x',n+'cuf'),pose('h_trou',P,O2['trou'],'cloth',n+'trou')]
    return o+([pose('j_tie',P,O2['tie'],'x',n+'tie')] if tie else [])
Z0=-1.25;DT=FL+.74
def office():
    P=[(BX(-3,3,FL-.05,FL,Z0-.05,3.6),None,O2['trou'],'floor','floor')];x0,x1,y0,y1=-.86,.14,.02,1.30
    P.append((cat(BX(-3,x0,FL,2.6,Z0-.05,Z0),BX(x1,3,FL,2.6,Z0-.05,Z0),BX(x0,x1,FL,y0,Z0-.05,Z0),BX(x0,x1,y1,2.6,Z0-.05,Z0)),None,O2['wall'],'wall','wall'));P.append((BX(x0-.3,x1+.3,y0-.3,y1+.3,Z0-.3,Z0-.28),None,P2['dark'],'x','sky'))
    P.append((cat(BX(x0-.05,x0,y0-.05,y1+.05,Z0-.06,Z0+.03),BX(x1,x1+.05,y0-.05,y1+.05,Z0-.06,Z0+.03),BX(x0-.05,x1+.05,y1,y1+.05,Z0-.06,Z0+.03),BX(x0-.08,x1+.08,y0-.05,y0,Z0-.06,Z0+.09),BX(-.30,-.26,y0,y1,Z0-.05,Z0),BX(x0,x1,.80,.83,Z0-.05,Z0)),None,O2['cup'],'x','win'))
    P.append((BX(.255,.545,.34,.70,Z0,Z0+.02),None,O2['cup'],'flatc','cal'));P.append((BX(.255,.545,.62,.73,Z0,Z0+.026),None,O2['tie'],'x','calh'))
    P.append((cat(rbox(-1.5,1.5,DT-.04,DT,.20,.86,.012,3)),None,O2['desk'],'wood3','desk'));P.append((BX(-1.46,1.46,FL,DT-.04,.74,.78),None,O2['desk'],'wood3','dfr'))
    P.append((cat(rbox(-.24,.24,FL+.60,FL+1.12,-.32,-.24,.05,4),cyl((0,FL+.1,-.2),(0,FL+.6,-.25),.03)),None,O2['chair'],'cloth','seat'))
    P.append((cat(rbox(-.66,-.26,DT+.10,DT+.40,.44,.47,.012,3),cyl((-.46,DT,.42),(-.46,DT+.2,.42),.016),rbox(-.56,-.36,DT,DT+.012,.36,.52,.005,2)),None,P2['dark'],'gloss','mon'))
    P.append((rbox(-.17,.17,DT,DT+.018,.44,.57,.006,2),None,O2['cup'],'x','keyb'));P.append((cat(BX(.36,.60,DT,DT+.02,.46,.70),BX(.37,.60,DT+.02,DT+.045,.47,.70)),None,O2['jump'],'x','book'))
    pr=[(.0,.0),(.034,.0),(.038,.01),(.040,.09),(.036,.092),(.034,.08),(0,.08)];th=np.linspace(0,2*np.pi,30,endpoint=False);P.append((loft([np.stack([r*np.cos(th)+.27,np.full(30,y+DT),r*np.sin(th)+.62],1) for r,y in pr]),None,O2['tie'],'gloss','mug'))
    return P
def shades(c,R,k=1.):
    """sunglasses, seen face on"""
    th=np.linspace(0,2*np.pi,28,endpoint=False);L=[];Fm=[]
    for s in(-1,1):
        e=lambda q,z:np.stack([s*.034+.028*q*np.sign(np.cos(th))*np.abs(np.cos(th))**.75,-.002+.023*q*np.sign(np.sin(th))*np.abs(np.sin(th))**.8,np.full(28,z)],1)
        L.append(loft([e(.01,.004),e(.9,.004),e(.92,-.002)]));Fm.append(loft([e(.88,.003),e(.90,.008),e(1.14,.008),e(1.16,-.002),e(.88,-.002)]));Fm.append(cyl((s*.062,.012,0),(s*.068,.010,-.115),.0045))
    Fm.append(cyl((-.010,.008,.003),(.010,.008,.003),.0045));f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*k@R.T+c,m.faces,process=False)
    return [(f(cat(*L)),None,hx('08040e 120a1c 20122e 341c46 4e2c62 6c4080 9060a2 b88cc4 dcbce0 f6e6f6 ffffff'),'gloss','slens'),(f(cat(*Fm)),None,hx('3a1604 5a2606 803c0a a85812 cc781e e89a34 f8ba58 fed684 ffecb4 fffadc ffffff'),'gloss','sframe')]
PLS=[((-.3,1.0,-1.05),1.5,.15),((-1.1,1.7,1.6),1.9,.25),((1.2,1.3,1.4),1.2,.2)]
ME=dict(root=(0,FL+.475,.0),hipL=(-86,0,-6),hipR=(-86,0,6),knL=(84,0,0),knR=(84,0,0),waist=(6,0,0),neck=(4,0,0),shL=(-26,0,-1),shR=(-26,0,1),elL=(-60,0,-30),elR=(-60,0,30),twL=-50.,twR=-50.,fiL=10.,fiR=10.,f2L=10.,f2R=10.)
def col_(q):
    e=q*q*(3-2*q);return dict(root=(.60,.06,.06),rroot=(0,-34,0),neck=(8,-14,0),shL=(2,0,-12),elL=(-10,0,0),shR=(lp(-6,-46,e),0,lp(10,-6,e)),elR=(lp(-50,-92,e),lp(0,20,e),0),twR=-40.,fiR=34.,f2R=50.)
CO=camera(3,5,330,(.10,.18,.0))
def fin(d):
    e=d['e'];M=[np.minimum(a*g,1.3) for a,g in zip(d['PL'],(1.5,1.8,1.0))];b=pal_(d,d['v'])*np.array([.60,.66,.80])+pal_(d,.24+.6*d['v']+.2*np.minimum(M[0],1))*q8(M[0])*np.array([.34,.42,.54])+pal_(d,.22+.65*d['v'])*q8(M[1])*np.array([.50,.47,.42])+pal_(d,d['v'])*q8(M[2])*np.array([.34,.26,.18]);im=np.clip(b,0,255);nm=np.array(d['names']+[''])[d['pid']]
    im[nm=='cal']=(246,242,232);im[e]=(14,8,22);return np.clip(im,0,255).astype(np.uint8),nm
def shot(q,co=False,neck=(4,0,0),aon=10,w=300,h=520,op=1.):
    P=dict(ME,neck=neck);C=col_(q);g=poser(C);v=g(np.stack([EJ+AX*.315,EJ+AX*.315+PN*.05,EJ+AX*.40]),'h_skinc');n=v[1]-v[0];n/=np.linalg.norm(n);c=v[0]+n*.03+np.array([-.03,.045,.05]);d=render((guy(C,skin=P_['skindark'],hair=P2['hair'],top=O2['jump'],tie=False,n='c_')+shades(c,rot(6,-10,8),1.12)) if co else office()+guy(P),CO,w=w,h=h,aon=aon,aol=.35,edge=.018,pls=PLS)
    paint(d,o=op,who='c_skin' if co else 'skin',bd=False,brow=.4)
    im,nm=fin(d);X=d['X'];G=poser(P);pj=lambda q:tuple(float(a) for a in proj(CO,np.array([q],float))[0,:2])
    return dict(im=im,ov=d['ovm'],skin=nm=='skin',sky=nm=='sky',hr=np.isin(nm,['hair','c_hair']),m=d['m'] if co else np.isin(nm,['skin','hair','brow','tee','col','cuf','tie']),pt=dict(head=pj(G(np.array([[0,.80,.05]]),'h_skinc')[0]),cal=pj((.40,.48,Z0+.02)),calh=pj((.40,.675,Z0+.02)),sg=pj(c)))
def hairy(o,seed=0):
    r=np.random.default_rng(seed);n=gaussian_filter(r.standard_normal(o['skin'].shape),(1.6,.55));n/=n.std();k=o['hr'];o['im'][k]=np.clip(o['im'][k]*(1+.22*np.clip(np.round(n[k]*1.4),-2,2))[:,None],0,255).astype(np.uint8);return o
def b_office():return dict(me=[hairy(shot(0,neck=n,op=q)) for n,q in(((4,0,0),1.),((5,2,1),1.),((5,2,1),.1),((3,-16,2),1.),((16,3,2),.35))],co=[hairy(shot(q,True)) for q in np.linspace(0,1,9)])
def b_face():
    o={}
    for nm_,s,cy,kw in(('face',1080,.742,{}),('bust',620,.640,{}),('bro',620,.640,dict(hair=P2['hair'],top=hx('0a1c10 12301c 1c482a 2a643a 3c804c 549c62 74b67e 9acca0 c0e0c2 e0f2e0 ffffff'),tie=False))):
        cam=camera(0,0,s,(0,cy,0));d=render([q for q in guy(dict(shL=(0,0,-14),shR=(0,0,14)),**kw) if q[4]!='brow'],cam,aon=20,aol=.10,edge=.012,pls=[((-.62,1.05,.75),1.3,.25),((.55,1.35,.85),1.2,.15)]);nm=np.array(d['names']+[''])[d['pid']];im=pal_(d,d['v']);im[d['e']]=(20,3,10);M=[np.minimum(a*1.5,1.2) for a in d['PL']]
        o[nm_]=dict(im=im.astype(np.uint8),m=d['m'],skin=nm=='skin',hr=nm=='hair',L=(np.array([.62,.64,.72])+q8(M[0])*np.array([.36,.36,.34])+q8(M[1])*np.array([.34,.32,.30])).astype(np.float16),view=dict(s=s,c=np.array([0,cy,0]),w=300,h=520))
    return o
def b_ghost():
    """him standing, clothed, as an outline; his real organs share the same body frame"""
    P=dict(shR=(1,0,8),shL=(1,0,-8),elR=(-8,0,0),elL=(-8,0,0),twR=-60.,twL=60.,fiR=12.,f2R=12.,fiL=12.,f2L=12.);W,H,S=460,900,560;cen=(0,.03,0);cam=camera(0,0,S,cen);d=render(guy(P)+[pose('h_boot',P,P2['dark'],'gloss','boot')],cam,w=W,h=H,aon=8,aol=.2,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o=dict(body=dict(m=d['m'],N=d['N'].astype(np.float16),e=d['e'],v=d['v'].astype(np.float16),nm=np.isin(nm,['skin','hair','brow']),tie=nm=='tie'),S=S,cen=cen)
    KW=dict(w=W,h=H,ext=H/S,cen=cen,yaw=0,pitch=0,aon=12,aol=.03,edge=.004)
    for k,L in dict(gut=[('sbowel','.','gut','smooth'),('colon','.','colon','haustra')],liver=[('liver','.','liver','lobe')],panc=[('pancreas','.','pancreas','lobe')]).items():s=sprite(L,**KW);o[k]=(s['im'],s['m'])
    return o
def b_sis():
    Q['terra'],Q['ivory']=Q['violet'],Q['mint'];cam=camera(0,0,620,(0,.640,0));Pz=dict(shL=(0,0,-14),shR=(0,0,14));d=render(mother(Pz),cam,aon=20,aol=.10,edge=.012,pls=[((-.62,1.05,.75),1.3,.25),((.55,1.35,.85),1.2,.15)]);paint(d,who='fskin',bd=False,brow=.2);im=pal_(d,d['v']);im[d['e']]=(20,3,10);M=[np.minimum(a*1.5,1.2) for a in d['PL']];L=np.array([.62,.64,.72])+q8(M[0])*np.array([.36,.36,.34])+q8(M[1])*np.array([.34,.32,.30]);print(d['names']);return dict(im=np.clip(im*L,0,255).astype(np.uint8),m=d['m'])
B=dict(sis=b_sis,office=b_office,face=b_face,ghost=b_ghost)
if __name__=='__main__':
    if sys.argv[1]=='t':
        a=hairy(shot(0.,aon=4));b=hairy(shot(1.,True,aon=4));cv2.imwrite(HERE+'t/off.png',cv2.resize(np.concatenate([a['im'],b['im']],1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(a['pt'])
    else:
        for k in sys.argv[1:]:
            o=B[k]();pickle.dump(o,open(A_+k+'.pkl','wb'),4);print(k,flush=True)
