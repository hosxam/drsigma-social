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
    Z0,Z1=-.17,.40
    def f(u,v):
        z=lp_(Z0,Z1,v);x=lp_(-1,1,u);z=z+.030*np.sin(x*5+.6)*v;X=x*(BW+.022);a=abs(x);q_=1-.16*v;leg=.262*q_*np.exp(-(np.abs(X-.10)/.115)**3)+.262*q_*np.exp(-(np.abs(X+.10)/.115)**3)-.06*np.exp(-(X/.05)**2)*v;leg=np.minimum(leg,.25)
        y=MT+.045+leg+.075*np.exp(-((z+.16)/.11)**2)+.012*np.sin(z*31+X*13+2*np.sin(X*9+z*5))+.007*np.sin(z*61-X*22)+.012*np.exp(-((v-.93)/.05)**2)-.02*np.clip((v-.97)/.03,0,1)
        if a>.90:k=(a-.90)/.10;X=np.sign(x)*(BW+.012+.02*k);y=MT+.045-.20*k**1.2+.010*np.sin(z*40)
        return (X,y,z)
    return grid(f,90,80)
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
PX,PZ=-.62,-.62
reg('m_pole',cat(cyl((PX,FL,PZ),(PX,1.42,PZ),.013),cyl((PX-.13,1.40,PZ),(PX+.13,1.40,PZ),.010),*[cyl((PX,FL+.03,PZ),(PX+.26*np.cos(a),FL+.03,PZ+.26*np.sin(a)),.014) for a in np.arange(5)*1.2566]))
reg('m_dbag',rbox(PX-.09,PX+.09,1.02,1.33,PZ-.01,PZ+.05,.028,4));reg('m_dlab',rbox(PX-.055,PX+.055,1.10,1.24,PZ+.045,PZ+.056,.004,2));reg('m_dch',cat(cyl((PX,.88,PZ+.02),(PX,.99,PZ+.02),.018,16),cyl((PX,.98,PZ+.02),(PX,1.03,PZ+.02),.008)))
def tube(p,r,n=8):
    p=np.array(p,float);return cat(*[cyl(p[i],p[i+1],r,n) for i in range(len(p)-1)],*[MV_(trimesh.creation.icosphere(subdivisions=1,radius=r),q) for q in p])
MV_=lambda m,o:trimesh.Trimesh(np.asarray(m.vertices)+np.array(o),m.faces,process=False)
def bz(a,b,c,d,n=18):u=np.linspace(0,1,n)[:,None];return (1-u)**3*np.array(a,float)+3*u*(1-u)**2*np.array(b,float)+3*u*u*(1-u)*np.array(c,float)+u**3*np.array(d,float)
BGZ=.42;BGX=BW+.055
reg('u_bag',rbox(BGX-.022,BGX+.022,-.60,-.27,BGZ-.125,BGZ+.125,.02,4));reg('u_ur',rbox(BGX-.024,BGX+.0245,-.585,-.50,BGZ-.115,BGZ+.115,.015,3));reg('u_hk',cat(*[cyl((BGX,-.28,BGZ+s),(BGX-.03,MT-.10,BGZ+s),.006) for s in(-.07,.07)],cyl((BGX,-.27,BGZ),(BGX,-.23,BGZ),.014)))
reg('u_tub',tube(bz((BGX,-.24,BGZ),(BGX+.02,-.08,BGZ),(BGX+.05,-.05,.20),(BGX-.02,MT-.02,.10)),.0065))
reg('m_mon',cat(rbox(W0+.05,W0+.14,.55,1.02,-.50,.16,.02,3),BX(W0,W0+.06,.70,.86,-.24,-.10)));reg('m_scr',BX(W0+.14,W0+.143,.59,.98,-.46,.12))
def lathe(pr,n=40,c=(0,0,0)):
    V=[];F=[]
    for r,y in pr:V+=[(c[0]+r*np.cos(a),c[1]+y,c[2]+r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(pr)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
reg('m_lampb',lathe([(0,0),(.075,0),(.075,.015),(.012,.03),(.012,.24),(0,.24)],24,(LX,-.10,LZ)));reg('m_lamps',lathe([(.10,.20),(.065,.34),(0,.34)],30,(LX,-.10,LZ)))
MINT=hx('0c2422 183a36 285450 3a706a 508c84 6ca69c 8cc0b4 aad6ca c8e8de e2f6f0 f8fffc');BLK=hx('0a1230 121e4a 1c2e68 2a4288 3c5aa4 5274bc 6c90d0 8aaae0 aac4ec cce0f6 eef6fe');DRS=hx('4a4038 6a5e52 8a7e70 a89c8c c0b6a6 d4ccbe e4decf f0ebe0 f8f5ee fffdf8 ffffff')
GRY=hx('0a0608 140c0c 201412 2e1e1a 3e2a24 503830 644a3e 7c6050 987a66 b89c86 d8c4b0')
PLUM=hx('06181a 0a2426 103236 184246 225458 2e686a 3e7e7e 549694 72aeaa 98c8c2 c4e2dc');PDK=hx('04100f 081a1a 0c2626 143434 1c4444 265654 326a66 447f7a 5e9892 82b4ac b0d2ca')
CLRB=hx('1a3040 28465a 3a6076 527c92 6e98ac 8cb2c4 aacad8 c6dee8 deeef4 f0f8fc ffffff');URN=hx('4a2604 6e3e06 98600c c08618 dca82a f0c440 fadc66 fff09a fff8c8 ffffff ffffff');LSK2=P_['skin'];CURT=hx('2a1a08 442c0e 644416 865e22 a67a32 c09448 d4ac62 e4c484 f0daaa f8ecd0 fffaf0')
def him(mouth_=0):return [('h_skinc','.',LSK2,'skin'),('h_hair','.',GRY,'skin'),('h_brow','.',GRY,'x'),('h_skcov','.',DRS[:8],'x'),('h_shirt','.',DRS,'bone'),('h_trou','.',DRS,'bone'),('h_boot','.',DRS,'bone')]
BED=[('b_matt','.',P_l['black'],'x'),('b_sheet','.',P_l['sheet'],'bone'),('b_pill','.',P_l['pill'],'bone'),('b_frame','.',P_l['steel'],'cartilage'),('b_wheel','.',P_l['black'],'cartilage'),('b_railf','.',P_l['steel'],'cartilage')]
BLN=[('b_blk','.',BLK,'bone')]
reg('m_dtub',tube([(PX,.88,PZ+.02),(PX,.4,PZ)],.006))
ROOM_=[('m_wall','.',PLUM,'x'),('m_dado','.',PDK,'x'),('m_strip','.',P_l['door'],'x'),('m_back','.',PLUM,'x'),('m_floor','.',PDK,'x'),('m_win','.',P_l['blu'],'x'),('m_wfr','.',P_l['plast'],'x'),('m_cur','.',CURT,'bone'),('m_pole','.',P_l['steel'],'cartilage'),('m_dbag','.',CLRB,'cartilage'),('m_dlab','.',P_l['plast'],'x'),('m_dch','.',CLRB,'cartilage'),('m_dtub','.',CLRB,'x'),('m_mon','.',P_l['plast'],'x'),('m_scr','.',P_l['black'],'x'),('u_bag','.',CLRB,'cartilage'),('u_ur','.',URN,'cartilage'),('u_hk','.',P_l['steel'],'cartilage'),('u_tub','.',URN,'cartilage')]
# palm on the rail
v_=np.asarray(O._C['h_skinc'][0][1].vertices,float);_e=np.array([.295,.31,-.03]);_a=np.array([.11,-.24,0]);_a/=np.linalg.norm(_a);_k=(v_[:,0]>.2)&(v_[:,1]<.35);_w=v_[_k];_u=(_w-_e)@_a;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0);tipp=_w[_u>um-.03].mean(0)
O._C['h_shirt']=[('h_shirt',shirt(-.02,.018,.43))];_cv=lambda c:(isarm(c)&(c[:,1]>.46))|(tors(c)&(c[:,1]>.40)&((c[:,1]<.57)|((np.abs(c[:,0])>.115)&(c[:,1]<.625))));reg('h_skcov',shell(_cv,0.));reg('h_skinc',shell(lambda c:((c[:,1]>.50)|isarm(c))&~_cv(c),0.))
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
def wraps(d,im):
    nm=list(d['names'])+[''];X=d['P'].astype(float);
    for n in('h_trou','h_shirt','h_boot','h_skcov'):
        if n not in nm:continue
        k=d['pid']==nm.index(n)
        if n in('h_trou','h_boot'):q=X[...,2]*13+X[...,0]*3.2*np.sign(X[...,0])
        else:
            w=np.radians(BK-5);y=(X[...,1]-MT)*np.cos(w)+0*w;q=(X[...,1]*np.sin(w)-X[...,2]*np.cos(w))*11+np.abs(X[...,0])*2.2
        s=q%1;im[k]*=(.92+.09*s)[k][:,None];im[k&(s<.08)]*=.80;im[k&(s>.90)]*=1.10
    return im
def lit(d,warm=1.):
    """cold night from the window, warm lamp"""
    X=d['P'].astype(float);im=wraps(d,decor(d,d['im'].astype(float)));D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    g=np.array([.66,.72,.78])+D((.1,.75,-.1),.75)*np.array([.50,.40,.24])*warm+D((-1.4,.8,-.2),.5)*np.array([.05,.24,.22])+D((.35,-.40,.45),.45)*np.array([.44,.38,.24])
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
