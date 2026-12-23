"""a mountain gorge at night (the kidney's story as a dam), the stone, the drip bag"""
import time;t0=time.time()
from bake_r import *
which=sys.argv[1:]
from skin import vn as VN
def stone(seed=9):
    """a jagged pale-brown crystal lump: facets, not spikes"""
    m=trimesh.creation.icosphere(subdivisions=5);v=np.asarray(m.vertices).copy();r=np.random.default_rng(seed);R=np.full(len(v),9.)
    for i in range(46):d=r.standard_normal(3);d/=np.linalg.norm(d);h=r.uniform(.70,.92);c=v@d;R=np.where(c>.05,np.minimum(R,h/np.maximum(c,.05)),R)
    R=np.minimum(R,1.12);pt=r.standard_normal((26,3));pt/=np.linalg.norm(pt,axis=1,keepdims=True)
    for q in pt:a=np.arccos(np.clip(v@q,-1,1));R=np.maximum(R,.72+r.uniform(.24,.40)*np.clip(1-a/r.uniform(.22,.38),0,1))
    R=R+.018*VN(v,9,3)+.010*VN(v,24,4);return trimesh.Trimesh(v*R[:,None]*[1.0,.94,.95],m.faces,process=False)
STM=stone();STC=hx('100a12 281a22 463036 6a4c46 8e6c54 b08e68 cdae82 e2caa0 f2e2c2 fdf6e2 ffffff')
O._C['st']=[('st',STM)]
s_=lambda d:(d['im'],d['m'])
if 'stone' in which:
    o={}
    for nm,px,n in(('big',250,4),('mid',74,12),('sml',36,12)):o[nm]=[s_(sprite([('st','.',STC,'bone')],px,px,ext=2.35,cen=(0,0,0),yaw=360/n*i if n>4 else 6*i-9,pitch=14+(6*np.sin(i) if n>4 else 2*i),roll=360/n*i if n>4 else 5*i,aon=24,aol=.5,edge=.05)) for i in range(n)]
    dump('stone',o);show([(a[0],a[1]) for a in(o['big'][0],o['mid'][0],o['mid'][4],o['sml'][2])],HERE+'t/s.png')
# ------------------------------------------------ the gorge: x across, y up, z towards us; the river comes from far (-z) to near
def hgt(x,z):
    c=.22*np.sin(z*1.1+.3)*np.clip((-z)/2,0,1)-.16*np.sin(z*1.0)*np.clip(z-.5,0,1);d=np.abs(x-c);w=np.interp(z,[-3.6,-2.9,-1.6,-.5,.25,.9,2.2,4.5],[.02,.62,1.02,.86,.30,.40,.62,.70]);w=w+.07*VN(np.stack([0*x+np.sign(x-c)*3,0*x,z],-1),2.2,3);s=np.clip(d-w,0,9);far=np.clip((-z-3.0)/.9,0,1)
    P=np.stack([x,0*x,z],-1);h=.78*(1-np.exp(-s*3.0))+.55*np.minimum(s,.8+.5*np.clip(z,0,1))+.10*far*(.7+.35*np.sin(x*2.3+.6)+.2*np.sin(x*5.1));g=np.clip(s*3,0,1)
    h=h+(.16*VN(P,1.9,5)+.075*VN(P,5.,6)+.040*VN(P,12.,7)+.018*VN(P,30.,9))*g+(.016*VN(P,9,8)+.022*np.clip(VN(P,13,10)-1.,0,2))-.06*np.exp(-(d/(.55*w+.05))**2)
    t=.13;q=np.floor(h/t)*t;u=(h-q)/t;h=np.where(s>.02,.35*h+.65*(q+t*np.clip((u-.5)/.42,0,1)),h);return h-.26*np.clip(z-.25,0,9)*(1-.0*z)
XX=np.linspace(-2.3,2.3,330);ZZ=np.concatenate([np.linspace(-5.0,-2.2,110),np.linspace(-2.18,5.2,380)])
def terrain():
    X,Z_=np.meshgrid(XX,ZZ);Y=hgt(X,Z_);n,m=X.shape;V=np.stack([X,Y,Z_],-1).reshape(-1,3);i=np.arange(n*m).reshape(n,m);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();return trimesh.Trimesh(V,np.concatenate([np.stack([a,c,b],1),np.stack([b,c,d],1)]),process=False)
ROCK=hx('0c0a1e 181632 28244a 3a3462 50487c 685e96 8478ae a294c4 beb2d6 dad0e8 f4f0fa');BED=hx('120c1c 22182c 382a40 503c50 6c5462 8a7078 a89090 c2aea8 d8c8c0 ece2da fbf6f0')
WAT=hx('04121e 082236 0e3650 164e6e 22698c 3488a8 50a8c2 7ac6d6 a8e0e6 d4f4f2 ffffff');TREE=hx('020c0e 061a1a 0a2a28 103c36 185046 246658 367e6c 509884 74b29c 9eccb8 d0e8da')
def trees():
    r=np.random.default_rng(7);T=[]
    while len(T)<170:
        x,z=r.uniform(-1.9,1.9),r.uniform(-4.4,2.4);y=float(hgt(np.array([x]),np.array([z]))[0]);y2=float(hgt(np.array([x+.06]),np.array([z]))[0])
        if y<.66-.26*max(0,z) or abs(y2-y)>.10:continue
        s=r.uniform(.13,.23)
        for j in range(3):T.append(lathe([(.001,1.0*s*(1-j*.0)),(.30*s*(1+.35*j),(.55-.25*j)*s),(.001,(.56-.25*j)*s)],9,None,(x,y+.05*s+.0,z)))
    return cat(*T)
BSC=.54;BPOS=np.array([.02,.33,.40]);GC=dict(R=nview(0,17),c=np.array([.0,.46,.0]),ppm=124)
def water(l):
    X=np.linspace(-3.4,3.4,60);Z_=np.linspace(-7,.30,120);return grid(lambda u,v:(lp(-2.2,2.2,u),l,lp(-3.7,.30,v)),60,120)
def trickle(l=.045):return grid(lambda u,v:(lp(-.9,.9,u),l-.26*max(0,lp(-4,5,v)-.25),lp(-4,5,v)),30,160)
GL=[((-3.2,4.2,1.2),4.6,.06),((2.,3.,4.),4.5,.35)]
def glay(d):
    e=d['e'];A=d['PL'][0]*1.7;F_=d['PL'][1]*1.2;nm=np.array(d['names']+['']);p=nm[d['pid']];zf=np.clip((-d['X'][...,2]-.3)/4.6,0,1)
    a=pal_(d,.04+.74*d['v']+.24*np.minimum(A,1))*(np.array((.26,.30,.52))+q8(np.minimum(A,1.15))*np.array((.62,.72,.86))+q8(np.minimum(F_,1.1))*np.array((.26,.18,.30)));a=a*(1-.55*zf[...,None])+np.array([44,52,112])*.55*zf[...,None];X=d['X'];bed=(p=='ter')&(X[...,1]<.07-.26*np.clip(X[...,2]-.25,0,9));a[bed]*=np.array([1.12,.90,.72]);a[e]=a[e]*.25+np.array([5,5,16])
    return dict(im=np.clip(a,0,255).astype(np.uint8),wat=(p=='wat'),sky=~d['m'],rock=p=='bou',X=d['X'].astype(np.float32),e=e)
def gshot(l=None,b=None,aon=12):
    P=[(TER,None,ROCK,'x','ter'),(TRE,None,TREE,'x','tree')]
    if l is None:P.append((trickle(.02),None,WAT,'gloss','wat'))
    else:P+=[(water(l),None,WAT,'gloss','wat')]
    if b is not None:P.append((trimesh.Trimesh(np.asarray(STM.vertices)*BSC*np.array([1.06,1.12,1])@rot(0,30,b[1]).T+BPOS+[0,b[0],0],STM.faces,process=False),None,STC,'x','bou'))
    if b is not None and b[0]<.4:
        for x,y,z,q,w in((-.50,.36,.30,.24,70),(.54,.38,.28,.25,200),(-.44,.10,.36,.20,10),(.46,.12,.38,.20,120)):P.append((trimesh.Trimesh(np.asarray(STM.vertices)*q@rot(w,w*2,30).T+[x,y,z],STM.faces,process=False),None,ROCK,'x','bou2'))
    d=render(P,GC,aon=aon,aol=.6,edge=.07,pls=GL);return glay(d)
if 'gorge' in which or 'gtest' in which:
    TER=terrain();TRE=trees()
    if 'gtest' in which:o=[gshot(None,None,5),gshot(.54,(0,0),5)];print(time.time()-t0)
    else:
        o=dict(run=gshot(),fall=[gshot(None,(h,a)) for h,a in((1.7,60),(.95,35),(.35,12))],dam=[gshot(l,(0,0)) for l in np.linspace(.04,.56,9)]);dump('gorge',o);o=[o['run'],o['fall'][1],o['dam'][8]]
    cv2.imwrite(HERE+'t/g.png',cv2.resize(np.concatenate([q['im'] for q in o],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
if 'bag' in which:
    BAG=hx('0a2430 123a4a 1c5466 2c7084 448ea0 64acba 8ac8d0 b0dee2 d2f0f0 ecfafa ffffff');cam=dict(R=nview(-14,4),c=np.array([0,0,0.]),ppm=230)
    q=rbox(-.34,.34,-.18,.72,-.10,.10,.10,5);v=np.asarray(q.vertices);v[:,2]*=1+.5*np.clip((.3-v[:,1]),-.4,.5);v[:,0]*=1-.10*np.clip((v[:,1]-.45)/.27,0,1)
    P=[(q,None,BAG,'gloss','bag'),(BX(-.235,.235,.06,.46,.135,.145),None,PEARL,'x','lab'),(cat(rbox(-.10,.10,.70,.80,-.03,.03,.03,3),cyl((0,.78,0),(0,1.4,0),.010)),None,GOLDP,'gloss','hook'),(cat(cyl((0,-.30,0),(0,-.16,0),.045,20),cyl((.17,-.26,0),(.17,-.16,0),.035,16)),None,ROSE,'gloss','port'),(lathe([(.001,-.68),(.05,-.66),(.075,-.60),(.080,-.36),(.05,-.31),(.001,-.30)],30),None,BAG,'gloss','cham'),(cat(cyl((0,-.70,0),(.02,-1.3,.0),.018,10)),None,PEARL,'gloss','tube')]
    d=render(P,cam,aon=20,aol=.3,edge=.03,pls=[((-1.4,1.6,1.8),2.2,.25)]);a=pal_(d,.12+.62*d['v']+.24*np.minimum(d['PL'][0]*1.3,1));a[d['e']]=(8,16,30);nm=np.array(d['names']+['']);p=nm[d['pid']];o=dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],lab=proj(cam,np.array([[0,.26,.145]]))[0,:2].tolist(),cham=proj(cam,np.array([[0,-.45,.0]]))[0,:2].tolist(),bag=p=='bag',Y=d['X'][...,1].astype(np.float32));dump('bag',o);show([(o['im'],o['m'])],HERE+'t/bag.png')
