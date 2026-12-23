"""real liver, duodenum and pancreas (HRA meshes); bile tree, gallbladder and the growth modelled on the mesh landmarks. bile tree = gold, body = night-blue glass"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowlunch')
src=open('/home/claude/px/vid/yellowlunch/geo_q.py').read().split("HIL=np")[0];exec(src)
from trimesh.ray.ray_pyembree import RayMeshIntersector
Q='/home/claude/px/vid/yellowlunch/'
GOLD_=hx('3a1404 6a2c06 9c4c08 cc7410 ee9c1c fcbe38 ffd860 ffec94 fff8c8 ffffff ffffff')
LV=hx('200810 40101a 641c22 8a2e2c ac4638 c86048 de8060 eea684 f8caae fde6d4 ffffff')
GLA=hx('060a26 0a1238 101c50 182a6c 223c8a 3052a8 4670c4 6a94dc 98bcee c8e0fa f0f8ff')
GPN=hx('140c2e 241646 382460 50367c 6a4c98 8866b0 a684c6 c2a6da dac8ea eee4f6 ffffff')
PAN=hx('3a1408 602810 8a421c b0622c ce8444 e4a464 f2c48c fadcb4 fff0d8 fffaf0 ffffff')
MASS=hx('100e16 201c28 342e3c 4a4452 625c6a 7c7684 98929e b4b0b8 d0ccd2 eae8ec ffffff')
DUO=P_['gut']
# paths
CBP=[(-.0330,.3720,.0300),(-.0335,.3600,.0380),(-.0350,.3480,.0415),(-.0330,.3360,.0440),(-.0290,.3240,.0480),(-.0285,.3130,.0480),(-.0370,.3035,.0400)]
AX=[(-.0790,.2700,.0560),(-.0775,.2840,.0545),(-.0740,.3000,.0520),(-.0690,.3160,.0490),(-.0625,.3310,.0450),(-.0560,.3420,.0410)]
CY=[(-.0560,.3420,.0410),(-.0515,.3490,.0400),(-.0465,.3525,.0400),(-.0415,.3500,.0410),(-.0375,.3440,.0425),(-.0335,.3370,.0438)]
def rprof(n=90):
    t=np.linspace(0,1,n);r=np.interp(t,np.linspace(0,1,6),[.0165,.0172,.0172,.0150,.0108,.0056]);e=np.clip(t/.21,0,1);return np.convolve(np.pad(r,4,'edge'),np.ones(9)/9,'valid')*np.sqrt(np.clip(1-(1-e)**2,.0004,1))
lm=[m for n,m in O._load('liver') if re.search('capsule|round|falci|caudate|porta|bare|quadrate|lobe',n)]
LM=trimesh.util.concatenate(lm);RI=RayMeshIntersector(LM)
def inside(p):
    p=np.array(p,float)[None];return all(RI.intersects_any(p,np.array([d],float))[0] for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)))
rg=np.random.default_rng(11);TREE=[]
def grow(p,d,L,r,lv):
    p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);P=[p];q=p
    for i in range(4):
        d=d+rg.normal(0,.13,3);d/=np.linalg.norm(d);n=q+d*L/4
        if lv>0 and not inside(n+d*.006):break
        q=n;P.append(q)
    if len(P)<3:return
    TREE.append((np.array(P),r,r*.66));
    if lv>=4:return
    a=np.cross(d,[0,0,1.]);a/=np.linalg.norm(a)+1e-9
    for s in(-1,1):
        an=rg.uniform(.35,.75);grow(q,d*np.cos(an)+a*s*np.sin(an)+np.array([0,0,rg.normal(0,.22)]),L*rg.uniform(.68,.88),r*.66,lv+1)
    if lv<3:grow(P[2],d*.75+a*rg.choice([-1,1])*.75+np.array([0,0,rg.normal(0,.3)]),L*.62,r*.5,lv+2)
grow((-.034,.369,.031),(-1.,.42,-.1),.040,.0034,0);grow((-.033,.370,.031),(1.,.48,.25),.036,.0030,0);grow((-.034,.370,.031),(-.25,1.,.0),.040,.0026,1)
print('branches',len(TREE))
MC=np.array([-.0130,.3165,.0480])
def ducts(k):
    """k 0..1 back-up"""
    f=1+1.05*k;ms=[tube(P,np.linspace(a,b,len(P))*f*(1 if a>.0015 else 1+.3*k),n=12,cap=False)[0] for P,a,b in TREE]
    pin=1-.72*k;r=np.array([.0036*f,.0037*f,.0038*f,.0039*f,.0038*lp_(f,1,.45),.0034*pin,.0030*(1-.35*k)])
    P=np.array(CBP).copy();P[4]+=[-.0012*k,0,0];P[5]+=[-.0035*k,0,.0];P[6]+=[-.001*k,0,0];ms.append(tube(P,r,cap=False)[0]);ms.append(tube(CY,np.array([.0040,.0026,.0030,.0025,.0028,.0026])*(1+.55*k))[0]);O._C['tree']=[('d',trimesh.util.concatenate(ms))]
    ax=np.array(AX).copy();ax[0]+=[-.001*k,-.010*k,.004*k];O._C['gbx']=[('g',tube(ax,rprof()*(1+.26*k),n=40,cap=False)[0])]
def lp_(a,b,k):return a+(b-a)*k
def mass(k):
    m=trimesh.creation.icosphere(subdivisions=4,radius=1.);v=m.vertices;n=vn(v[None]*1.,2.3,5)[0]*.5+vn(v[None]*1.,5.,6)[0]*.22;m.vertices=v*(1+.42*n)[:,None]*np.array([.0128,.0140,.0110])*(.16+.84*k)+MC+np.array([.004,0,0])*(1-k);O._C['mass']=[('m',m)]
LIV_=lambda p:('liver','capsule|round|falci|caudate|porta|bare|quadrate|lobe',p,'lobe')
FAR=dict(w=300,h=520,ext=.30,cen=(-.034,.345,.03),yaw=0,pitch=-12,aon=16);NEAR=dict(FAR,ext=.150,cen=(-.034,.322,.03),aol=.016)
BODY=dict(w=300,h=520,ext=.75,cen=(0,.545,0),yaw=0,pitch=-8,aon=12)
f=lambda L,K:(lambda d:dict(im=d['im'],m=d['m'],view=d['view']))(sprite(L,**K))
if __name__=='__main__':
    o={};KS=[0,.25,.5,.75,1.]
    ducts(0);mass(1);T=[('sbowel','duoden',DUO,'tube'),('pancreas','.',PAN,'lobe')]
    if len(sys.argv)>1:
        show([f([LIV_(LV)]+T+[('tree','.',GOLD_,'wet'),('gbx','.',GOLD_,'wet')],FAR),f(T+[('tree','.',GOLD_,'wet'),('gbx','.',GOLD_,'wet')],FAR),f(T+[('mass','.',MASS,'lobe'),('tree','.',GOLD_,'wet')],NEAR)],Q+'t/org.png',k=1);sys.exit()
    for n,K in(('far',FAR),('near',NEAR),('body',BODY)):
        q=dict(liv=f([LIV_(LV)],K),livg=f([LIV_(GLA)],K),org=f(T,K),orgg=f([('sbowel','duoden',GLA,'tube'),('pancreas','.',GPN,'lobe')],K))
        q['duct']=[];q['gb']=[];q['mass']=[]
        for k in(KS if n!='body' else [0.]):
            ducts(k);q['duct'].append(f([('tree','.',GOLD_,'wet')],K));q['gb'].append(f([('gbx','.',GOLD_,'wet')],K))
        for k in(np.linspace(0,1,5) if n!='body' else [1.]):mass(k);q['mass'].append(f([('mass','.',MASS,'lobe')],K))
        pix=sprite([('mass','.',MASS,'x')],**dict(K,aon=1))['pix'];px=lambda L:[tuple(float(x) for x in pix(np.array(p,float))) for p in L]
        q['p']=dict(cb=px(CBP),cy=px(CY),ax=px(AX),mc=px([MC])[0],tree=[(px(P),float(a)) for P,a,b in TREE]);o[n]=q;print(n,np.round(q['p']['cb']).tolist(),q['p']['mc'],flush=True)
    pickle.dump(o,open(Q+'a/org.pkl','wb'))
    show([o['far']['liv'],o['far']['livg'],o['far']['orgg'],o['far']['duct'][0],o['far']['duct'][4],o['far']['gb'][4],o['near']['mass'][4]],Q+'t/org2.png',k=1)
