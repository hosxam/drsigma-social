"""night ward: bed with a raised head end, side rails, him under a blanket; ray traced"""
from w_geo import *
from scipy.optimize import minimize
from organ import _C
OUT=HERE+'a/'
reg=lambda n,m:O._C.__setitem__(n,[(n,m)])
BK=48;R_=rot(BK,0,0);h_=np.array([0,MT-.02,HZ]);TT=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-h_)@R_.T+h_,m.faces,process=False)
P=trolley(BK)
for k in('matt','sheet','pill','frame','wheel'):reg('b_'+k,P['t_'+k])
RX=BW+.055;RY=MT+.235
def railm(x):
    z0,z1=-.40,.36;return cat(*[cyl((x,MT-.10,z),(x,RY,z),.0095) for z in np.linspace(z0+.05,z1-.05,6)],cyl((x,RY,z0),(x,RY,z1),.0165,20),cyl((x,MT-.10,z0),(x,MT-.10,z1),.013),cyl((x,MT-.10,z0),(x,RY,z0),.0165),cyl((x,MT-.10,z1),(x,RY,z1),.0165))
reg('b_railn',railm(RX));reg('b_railf',railm(-RX))
def blanket(seed=0,amp=0.):
    r=np.random.default_rng(seed);ph=r.uniform(0,6.28,4)
    def f(u,v):
        z=lp_(-.06,.955,v);x=lp_(-1,1,u);X=x*(BW+.022);a=abs(x);leg=.135*np.exp(-((X-.105)/.075)**2)+.135*np.exp(-((X+.105)/.075)**2);kn=1+.25*np.exp(-((z-.40)/.14)**2);ft=1+.35*np.exp(-((z-.86)/.05)**2)
        y=MT+.03+leg*kn*ft*np.clip((.965-z)/.04,0,1)+.05*np.exp(-((z+.06)/.12)**2)+.010*np.sin(z*31+X*13+2*np.sin(X*9+z*5))+.006*np.sin(z*61-X*22)+amp*(.035+.03*np.sin(z*17+ph[0]+X*8)+.022*np.sin(z*29+ph[1]-X*15))
        if a>.90:k=(a-.90)/.10;X=np.sign(x)*(BW+.012+.02*k);y=MT+.03-.22*k**1.2+.008*np.sin(z*40)
        return (X,y,z)
    return grid(f,90,120)
reg('b_blk',blanket())
# room, window at night, curtain, locker
W0=-1.55;F2=-2.2
reg('m_wall',BX(W0-.05,W0,.02,3.,F2,3.));reg('m_dado',BX(W0-.05,W0,FL,.02,F2,3.));reg('m_strip',BX(W0,W0+.035,.0,.06,F2,3.))
reg('m_back',BX(W0,3,FL,3.,F2-.05,F2));reg('m_floor',BX(-3,3,FL-.05,FL,-3,3))
wz0,wz1,wy0,wy1=-.50,.62,.45,1.55
reg('m_win',BX(W0,W0+.012,wy0,wy1,wz0,wz1))
reg('m_wfr',cat(BX(W0,W0+.05,wy0-.05,wy0,wz0-.05,wz1+.05),BX(W0,W0+.05,wy1,wy1+.05,wz0-.05,wz1+.05),BX(W0,W0+.05,wy0,wy1,wz0-.05,wz0),BX(W0,W0+.05,wy0,wy1,wz1,wz1+.05),BX(W0,W0+.04,wy0,wy1,.045,.075),BX(W0,W0+.10,wy0-.08,wy0-.05,wz0-.09,wz1+.09)))
def cur(z0,z1,n=9):return grid(lambda u,v:(W0+.14+.045*np.sin(u*n*6.28+.7*np.sin(v*3)),lp_(FL+.10,2.05,v),lp_(z0,z1,u)),150,30)
reg('m_cur',cat(cur(.72,1.35),cur(-1.35,-.66,10)))
LX,LZ=-.92,-.98
reg('m_lock',cat(rbox(LX-.22,LX+.22,FL+.05,-.13,LZ-.2,LZ+.2,.015,2),rbox(LX-.24,LX+.24,-.13,-.10,LZ-.22,LZ+.22,.01,2)));reg('m_lockd',cat(BX(LX-.18,LX+.18,-.40,-.17,LZ+.2,LZ+.212),BX(LX-.18,LX+.18,FL+.09,-.43,LZ+.2,LZ+.212)))
sys.path.insert(0,HERE)
def lathe(pr,n=40,c=(0,0,0)):
    V=[];F=[]
    for r,y in pr:V+=[(c[0]+r*np.cos(a),c[1]+y,c[2]+r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(pr)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
reg('m_lampb',lathe([(0,0),(.075,0),(.075,.015),(.012,.03),(.012,.24),(0,.24)],24,(LX,-.10,LZ)));reg('m_lamps',lathe([(.10,.20),(.065,.34),(0,.34)],30,(LX,-.10,LZ)))
MINT=hx('0c2422 183a36 285450 3a706a 508c84 6ca69c 8cc0b4 aad6ca c8e8de e2f6f0 f8fffc');BLK=hx('140a22 22123a 341c56 482a72 5e3c90 7650ac 9068c4 aa86d6 c4a8e6 dccaf2 f2eafc')
GRY=hx('16161c 24242c 34343e 484852 5e5e68 767680 90909a aaaab4 c4c4cc dcdce2 f2f2f6')
PLUM=hx('140a1e 20122e 2e1c40 3e2852 4e3666 60467a 745a8e 8a70a2 a28ab8 bca8ce d8caе4'.replace('е','e'));PDK=hx('0e0818 180e26 241636 322046 402c58 503a6a 624a7e 785e92 9076a8 aa92be c8b4d8')
LSK2=P_['skin'];CURT=hx('2a0c0c 441614 62241c 823426 a24832 be6040 d47e56 e49e74 f0bc98 f8d8c0 fff0e4')
def him(mouth_=0):return [('h_skinc','.',LSK2,'skin'),('h_hair','.',GRY,'skin'),('h_brow','.',GRY,'x'),('h_skcov','.',MINT[:8],'x'),('h_shirt','.',MINT,'bone')]
BED=[('b_matt','.',P_l['black'],'x'),('b_sheet','.',P_l['sheet'],'bone'),('b_pill','.',P_l['pill'],'bone'),('b_frame','.',P_l['steel'],'cartilage'),('b_wheel','.',P_l['black'],'cartilage'),('b_railf','.',P_l['steel'],'cartilage'),('b_railn','.',P_l['steel'],'cartilage')]
BLN=[('b_blk','.',BLK,'bone')]
ROOM_=[('m_wall','.',PLUM,'x'),('m_dado','.',PDK,'x'),('m_strip','.',P_l['door'],'x'),('m_back','.',PLUM,'x'),('m_floor','.',PDK,'x'),('m_win','.',P_l['blu'],'x'),('m_wfr','.',P_l['plast'],'x'),('m_cur','.',CURT,'bone'),('m_lock','.',P_l['door'],'x'),('m_lockd','.',P_l['door'],'x'),('m_lampb','.',P_l['steel'],'cartilage'),('m_lamps','.',P_l['yel'],'x')]
# palm on the rail
v_=np.asarray(O._C['h_skinc'][0][1].vertices,float);_e=np.array([.295,.31,-.03]);_a=np.array([.11,-.24,0]);_a/=np.linalg.norm(_a);_k=(v_[:,0]>.2)&(v_[:,1]<.35);_w=v_[_k];_u=(_w-_e)@_a;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0);tipp=_w[_u>um-.03].mean(0)
O._C['h_shirt']=[('h_shirt',shirt(-.02,.018,.33))];_cv=lambda c:(isarm(c)&(c[:,1]>.375))|(tors(c)&(c[:,1]>.40)&((c[:,1]<.57)|((np.abs(c[:,0])>.115)&(c[:,1]<.625))));reg('h_skcov',shell(_cv,0.));reg('h_skinc',shell(lambda c:((c[:,1]>.50)|isarm(c))&~_cv(c),0.))
def solve(base,s,tgt,fd,x0=(-25,0,-10,-25),only=False):
    sd='L' if s>0 else 'R';mir=np.array([s,1,1])
    def pose(q):return dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],0,0)})
    def L(q):a=poser(pose(q))(np.array([palm,tipp])*mir,'h_skinc');d=a[1]-a[0];d/=np.linalg.norm(d);return ((a[0]-np.array(tgt))**2).sum()*80+.02*(1-d@np.array(fd))+3e-7*(q**2).sum()+1e-3*max(0,q[2])**2
    b=min((minimize(L,x,method='Nelder-Mead',options=dict(maxiter=4000)) for x in((np.array(x0,float),) if only else (np.array(x0,float),np.array([-50.,-20,-50,0]),np.array([10.,-30,-60,20])))),key=lambda r:r.fun);print(s,b.fun,b.x.round(1).tolist());return pose(b.x)
B0=dict(rroot=(-90,0,0),root=(0,.0,0),waist=(BK-2,0,0),neck=(4,0,0))
def POSES():
    f=np.array([.35,-.5,.75]);f/=np.linalg.norm(f);X1=(52.9,-.7,-71.8,-63.8);o={}
    for n,b,z in(('L1',dict(B0),-.02),('L2',dict(B0,waist=(BK+6,0,-3),neck=(-8,8,-4)),.0),('L3',dict(B0,waist=(BK+2,0,2),neck=(0,-10,4)),-.04)):
        p=solve(b,1,(RX-.01,RY+.030,z),f,X1,True);p=solve(p,-1,(-RX+.01,RY+.030,z),f*[-1,1,1],X1,True);o[n]=p
    p=dict(B0,waist=(BK-5,0,0),neck=(-8,0,5));p=solve(p,1,(RX-.03,RY+.026,.02),f,X1,True);p=solve(p,-1,(-RX+.05,RY-.02,.05),f*[-1,1,1],X1,True);o['Q']=p
    return o
CWA=dict(yaw=-62,pitch=20,ext=520/236.,cen=(-.05,.22,-.26),w=300,h=520)
CWM=dict(yaw=-52,pitch=16,ext=520/440.,cen=(.0,.36,-.36),w=300,h=520)
def lit(d,warm=1.):
    """cold night from the window, warm lamp"""
    X=d['P'].astype(float);im=decor(d,d['im'].astype(float));D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    g=np.array([.74,.74,.92])+D((LX,.22,LZ),.70)*np.array([1.1,.70,.22])*warm+D((-.9,.75,.15),.7)*np.array([.05,.16,.34])+D((.35,.75,-.2),.55)*np.array([.36,.30,.26])
    return np.clip(im*g,0,255).astype(np.uint8)
CWF=dict(yaw=-62,pitch=24,ext=520/330.,cen=(.05,-.02,.38),w=300,h=520)
def decor(d,im):
    """night city in the window, tiles on the wall"""
    nm=list(d['names'])+['']
    if 'm_win' not in nm:return im
    X=d['P'].astype(float);y,z=X[...,1],X[...,2];k=d['pid']==nm.index('m_win');h,w=k.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    sk=hx('0a1030 121c48 1c2e66 2c4688 4466a8 6c8cc0');v=np.clip(.85-(y-.45)/1.3,0,.99);im[k]=sk[np.clip((v*6+bb*.8).astype(int),0,5)][k];r=np.random.default_rng(8)
    for z0 in np.arange(-.5,.62,.115):
        t=.45+r.uniform(.22,.62);q=k&(z>z0)&(z<z0+.10)&(y<t);im[q]=(14,18,40);a=np.floor((z-z0)/.021);b=np.floor((y-.45)/.034);lt=q&(((a*7+b*13+int(z0*50))%5)<2)&(((z-z0)/.021%1)>.35)&(((y-.45)/.034%1)>.4)&(a<4.5);im[lt]=(255,204,112)
    im[k&(np.hypot(y-1.36,(z+.30))<.055)]=(246,240,210);im[k&(np.abs(y-.9+(z)*.9)<.02)]=np.clip(im[k&(np.abs(y-.9+(z)*.9)<.02)]*1.0+22,0,255)
    wl=d['pid']==nm.index('m_wall');g=wl&((np.abs(((y-.02)/.16)%1-.5)>.47)|(np.abs(((z+.04*0+.10*(np.floor((y-.02)/.16)%2))/.20)%1-.5)>.475));im[g]*=.74;wl&=~g;t=(np.floor((y-.02)/.16)*3+np.floor(z/.2)*5)%4;im[wl]*=(.95+.045*t[wl])[:,None];return im
def rend(L,p,cm,**f):
    d=sprite(L,deform=(lambda v,n:poser(p)(v,n) if n[:2]=='h_' else v) if p else None,aol=.12,aon=16,**cm)
    if p and f.pop('face',1):paint(d,p,(0,0,0),**f)
    v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99
    return dict(im=lit(d),m=d['m'],z=z,pid=d['pid'].astype(np.int8),names=d['names'],pix=d['pix'],P=d['P'])
def dump(n,o):pickle.dump(o,open(OUT+n+'.pkl','wb'));print(n,flush=True)
