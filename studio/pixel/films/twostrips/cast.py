"""two bays, same bed, same camera: a warm man and a grey man"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twostrips')
from room import *
import organ as O, time, pickle
from scipy.optimize import minimize
A_='/home/claude/px/vid/twostrips/a/'
GREY=hx('16161c 22222a 30303a 40404c 545460 6a6a76 84848e 9e9ea6 b8b8be d2d2d6 ececee')
# ---- raised back rest, pillow on it, monitor above the bed
BA=50
def tilt(m,a,piv=(0,MT+.0,-.17)):
    m=m.copy();R=rot(a,0,0);p=np.array(piv);m.vertices=(np.asarray(m.vertices)-p)@R.T+p;return m
def bed(a):
    """a = back rest angle"""
    base=rbox(-W,W,MT-.12,MT,-.20,1.02,.03,4);top=tilt(rbox(-W,W,MT-.12,MT,-.98,-.16,.03,4),a)
    sh=grid(lambda u,v:(lambda x,z:(x,MT+.012+.004*np.sin(x*31+z*17+2*np.sin(z*9))+.003*np.sin(z*46+x*9)-(.11*max(0,(abs(x)-W+.02)/.03) if abs(x)>W-.02 else 0),z))(lp_(-W-.01,W+.01,u),lp_(-.18,1.0,v)),60,100)
    st=tilt(grid(lambda u,v:(lambda x,z:(x,MT+.012+.004*np.sin(x*31+z*17+2*np.sin(z*9))-(.11*max(0,(abs(x)-W+.02)/.03) if abs(x)>W-.02 else 0),z))(lp_(-W-.01,W+.01,u),lp_(-.985,-.15,v)),60,80),a)
    pl=tilt(grid(lambda u,v:(lambda x,z,e:(x,MT+.012+.10*max(0,e)**.6+.004*np.sin(x*50+z*30)-.03*np.exp(-((x/.12)**2+((z+.80)/.12)**2)),z))(lp_(-.29,.29,u),lp_(-.97,-.62,v),(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4)),60,40),a)
    return dict(b_matt=cat(base,top),b_sheet=cat(sh,st),b_pill=pl,b_board=rbox(-W-.01,W+.01,MT-.18,MT+.05,1.03,1.065,.02,3))
def setbed(a):
    for k,m in bed(a).items():O._C[k]=[(k,m)]
setbed(BA)
MO=(-.36,.36,.86,1.22)
O._C['r_mon']=[('r_mon',cat(rbox(MO[0]-.035,MO[1]+.035,MO[2]-.05,MO[3]+.035,WZ+.04,WZ+.155,.02),BX(-.04,.04,.86,1.2,WZ,WZ+.06)))]
O._C['r_screen']=[('r_screen',BX(MO[0],MO[1],MO[2],MO[3],WZ+.15,WZ+.162))]
O._C['r_floor']=[('r_floor',BX(-7,4,FL-.05,FL,-2.2,4))]
# side wall for the side camera
O._C['s_wall']=[('s_wall',BX(1.25,1.30,.02,3.2,-1.42,3.))];O._C['s_dado']=[('s_dado',BX(1.25,1.30,FL,-.02,-1.42,3.))];O._C['s_rail']=[('s_rail',cat(BX(1.22,1.30,-.02,.035,-1.42,3.),BX(1.235,1.30,FL,FL+.09,-1.42,3.)))]
O._C['s_mon']=[('s_mon',cat(rbox(1.08,1.20,.93,1.38,-.62,.10,.02),BX(1.2,1.25,1.1,1.2,-.3,-.2)))];O._C['s_screen']=[('s_screen',BX(1.07,1.082,.975,1.335,-.58,.06))]
# clothes
def gown():
    nk=lambda v:.612-.050*np.clip(v[:,2]/.07,0,1)*np.clip(1-(np.abs(v[:,0])/.085)**2,0,1)
    q=shell(lambda c:(isarm(c)&(c[:,1]>.335))|(tors(c)&(c[:,1]>.0)&(c[:,1]<nk(c)+.012)),0.,0)
    v=q.vertices.copy();arm=isarm(v);v[~arm,1]=np.minimum(v[~arm,1],nk(v)[~arm]);v[arm,1]=np.maximum(v[arm,1],.345);q.vertices=v
    w=np.asarray(q.vertex_normals).copy();q=trimesh.Trimesh(v+w*.0185,q.faces,process=False);trimesh.smoothing.filter_laplacian(q,lamb=.5,iterations=5);return q
O._C['h_shirt']=[('h_shirt',gown())]
# 10 ml syringe at the lips (head coordinates): nozzle in the mouth, plunger outwards
def syr(pl):
    a=np.array([0,.7355,.080]);d=np.array([-.05,-.22,1.]);d/=np.linalg.norm(d);p=lambda s:a+d*s
    O._C['h_syb']=[('h_syb',cat(cyl(p(.0),p(.022),.0030),cyl(p(.020),p(.112),.0118),trimesh.creation.cylinder(radius=.020,segment=[p(.110),p(.1135)],sections=18)))]
    O._C['h_syp']=[('h_syp',cat(cyl(p(.112),p(.118+pl),.0070),trimesh.creation.cylinder(radius=.0150,segment=[p(.118+pl),p(.122+pl)],sections=18)))]
    O._C['h_sym']=[('h_sym',cat(*[cyl(p(s),p(s+.0016),.0122) for s in np.linspace(.03,.10,7)]))]
    return p
SP=syr(.01)
WARM=dict(P_l,wall=hx('2a0e10 44181a 642822 84402c a45c3a c07a4a d49a62 e4b880 f0d2a2 f8e8c8 fff8e8'),dado=hx('1a0a10 2c121a 441e24 5e2e2e 7a4238 965a46 b07458 c69272 dab292 ecd2ba faeee0'),curt=hx('082022 0e3434 164c48 20685e 2e8674 44a28a 64baa0 88ceb6 aedfcc d2efe2 f2fcf6'))
COLD=dict(P_l,wall=hx('080c1c 0e1630 162448 203662 2e4c7e 40669a 5a82b2 7a9ec8 9ebadc c4d6ee eaf2fc'),dado=hx('060a16 0a1226 121e3a 1a2c50 263e68 365482 4a6c9a 6488b0 86a4c6 aec2dc dce6f2'),curt=hx('0c0a20 161236 241e50 342e6c 464288 5c5aa4 7876bc 9696d0 b6b6e2 d6d6f0 f4f4fc'),sheet=hx('1a2440 2a3858 3e5074 566a90 728aac 90a6c4 aec0d8 cad8e8 e0eaf4 f2f8fc ffffff'))
def room(p,side=False):
    s=lambda k,q,st:(k,'.',p[q],st)
    R=[s('r_floor','floor','x'),s('b_matt','jog','x'),s('b_sheet','sheet','bone'),s('b_frame','steel','cartilage'),s('b_wheel','jog','cartilage'),s('b_board','plast','cartilage'),s('b_rail','steel','cartilage'),s('b_pill','pill','bone'),s('i_pole','steel','cartilage'),s('i_bag','sheet','cartilage')]
    if side:R=[s('r_wall','wall','x'),s('r_dado','dado','x'),s('r_rail','plast','x'),s('s_wall','wall','x'),s('s_dado','dado','x'),s('s_rail','plast','x'),s('s_mon','jog','cartilage'),s('s_screen','jog','x')]+R
    else:R=[s('r_wall','wall','x'),s('r_dado','dado','x'),s('r_rail','plast','x'),s('r_frame','steel','x'),s('r_light','plast','x'),s('r_mon','jog','cartilage'),s('r_screen','jog','x'),s('r_curt','curt','bone'),s('r_crail','steel','x')]+R
    return R
OCH=hx('3a1404 5e260a 863e0e ae5a14 d07a20 e89a34 f6b854 fcd07c fee4a8 fff4d4 ffffff');GWN=hx('142a3c 1e4056 2c5a72 3e768e 5692a8 74acbe 94c4d2 b4d8e2 d0e8ee e8f6f8 ffffff')
SK1=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8);_g=(P_['skin']@np.array([.3,.59,.11]))[:,None]
SK2=np.clip(P_['skin']*.36+_g*np.array([.98,1.0,1.0])*.80+10,0,255).astype(np.uint8)
MAN1=[('h_skinc','.',SK1,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',P_l['jog'],'bone'),('h_boot','.',P_l['sock'],'bone'),('h_shirt','.',OCH,'bone')]
MAN2=[('h_skinc','.',SK2,'skin'),('h_hair','.',GREY,'skin'),('h_brow','.',GREY,'x'),('h_trou','.',P_l['dado'],'bone'),('h_boot','.',P_l['sock'],'bone'),('h_shirt','.',GWN,'bone')]
SYR=[('h_syb','.',hx('28404c 486470 6c8894 90acb8 b0c8d2 cadee6 e0eef4 f0f8fc ffffff ffffff ffffff'),'cartilage'),('h_syp','.',hx('5a5e68 7e828c a0a4ae bec2ca d6dae0 e8ecf0 f6f8fa ffffff ffffff ffffff ffffff'),'x'),('h_sym','.',hx('10202c 18303e 203c4c 28485a 305466 386072 406c7e 48788a 508496 5890a2 609cae'),'x')]
SITP=dict(rroot=(-90,0,0),waist=(52,0,0),neck=(16,0,0),hipL=(-4,0,-4),hipR=(-4,0,4),knL=(6,0,0),knR=(6,0,0),shL=(10,0,-13),shR=(10,0,13),elL=(-26,0,0),elR=(-26,0,0))
def hand_target(P,side,tgt,tn=None,seeds=((-70,-10,0,-130,0,-35),(-60,-20,0,-120,-30,-20)),reg=1.2e-5):
    """solve shoulder and elbow so the palm of `side` lands on tgt (world)"""
    s=1 if side=='L' else -1;v=SKN.vertices;k=(v[:,0]*s>.33)&(v[:,1]<.075)&(v[:,1]>-.02);q=v[k][::7]
    best=None
    def mk(a):Q=dict(P);Q['sh'+side]=tuple(a[:3]);Q['el'+side]=tuple(a[3:]);return Q
    def f(a,sd):p=poser(mk(a))(q,'h_skinc').mean(0);return ((p-tgt)**2).sum()*1e2+reg*((a-sd)**2).sum()
    for sd in seeds:
        sd=np.array(sd,float)*np.array([1,s,s,1,s,s]);r=minimize(f,sd,args=(sd,),method='Powell',options=dict(maxiter=12,xtol=.3,ftol=1e-5))
        if best is None or r.fun<best.fun:best=r
    print(side,np.round(best.x,1),best.fun);return mk(best.x)
FC=dict(yaw=16,pitch=13,ext=1.86,cen=(.02,.42,-.55),w=300,h=520);SC=dict(yaw=78,pitch=9,ext=3.62,cen=(0,.26,.0),w=300,h=520)
def lit(d,mode):
    X=d['P'].astype(float);im=d['im'].astype(float);D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    if mode=='warm':g=np.array([.74,.66,.70])+D((-.1,.75,-1.1),.75)*np.array([.62,.48,.22])+D((0,.3,-.4),.5)*np.array([.22,.18,.10])
    else:g=np.array([.50,.60,.80])+D((-.1,.85,-1.1),.65)*np.array([.30,.46,.56])+D((0,.3,-.4),.5)*np.array([.16,.20,.22])
    return np.clip(im*g,0,255).astype(np.uint8)
def shot(who,P,k=0.,cm=FC,extra=[],aon=12,**f):
    side=cm['yaw']>40;pl=WARM if who==1 else COLD;L=room(pl,side)+(MAN1 if who==1 else MAN2)+extra
    d=sprite(L,deform=chest(P,k),aol=.10,aon=aon,**cm);paint(d,P,beard=False,**f);return dict(im=lit(d,'warm' if who==1 else 'cold'),m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'],P=d['P'].astype(np.float16) if 0 else None)

CB=dict(yaw=58,pitch=6,ext=.86,cen=(-.02,.47,-.34),w=300,h=520);CL1=dict(yaw=12,pitch=8,ext=.92,cen=(.0,.42,-.45),w=300,h=520)
NURS=[('h_skinc','.',TAN,'skin'),('h_trou','.',P_l['scrub'],'bone'),('h_boot','.',P_l['plast'],'bone'),('h_scrub','.',P_l['scrub'],'bone'),('h_haircap','.',P_l['scrub'],'bone'),('h_brow','.',HAIR,'x')]
for a,b,c,d_ in NURS:O._C['n'+a[1:]]=[('n'+a[1:],O._C[a][0][1])]
def duo(P,N,k=0.,cm=SC,aon=12,who=1,**f):
    """patient and helper together"""
    pl=WARM if who==1 else COLD;L=room(pl,True)+(MAN1 if who==1 else MAN2)+[('n'+a[1:],b,c,d) for a,b,c,d in NURS];fp=chest(P,k);fn=poser(N)
    d=sprite(L,deform=lambda v,n:fn(v,'h'+n[1:]) if n[:2]=='n_' and n[2:] in('skinc','trou','boot','scrub','haircap','brow') else fp(v,n),aol=.10,aon=aon,**cm);paint(d,P,beard=False,**f);return dict(im=lit(d,'warm' if who==1 else 'cold'),m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
