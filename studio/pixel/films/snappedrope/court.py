"""the sports hall, the player and her team; every pose of the plant, the turn and the fall"""
import sys;sys.path[:0]=['/home/claude/px/vid/snappedrope']
import ccol
from bk_her import *
import bk_ppl as BP
from ccol import K
A_='/home/claude/px/vid/snappedrope/a/';T_='/home/claude/px/vid/snappedrope/t/'
def dmp(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print('saved',n,round(time.time()-t0),flush=True)
def prv(n,L,k=1.):
    o=[]
    for a in L:b=a['im'].copy();b[~a['m']]=(70,60,90);o.append(b)
    cv2.imwrite(T_+n+'.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def _sole():
    b=np.asarray(RAW['h_boot'].vertices);b=b[(b[:,0]<0)&(b[:,1]<-.86)];zs=np.linspace(b[:,2].min()-.006,b[:,2].max()+.008,40);M=[]
    X=np.array([[b[np.abs(b[:,2]-z)<.014,0].min(),b[np.abs(b[:,2]-z)<.014,0].max()] for z in np.clip(zs,b[:,2].min()+.01,b[:,2].max()-.01)]);X=gaussian_filter(X,(2,0),mode='nearest');c=X.mean(1);w=(X[:,1]-X[:,0])/2+.004;e=np.clip(1-np.abs(np.linspace(-1,1,40))**9,.0,1)**.5;w=np.maximum(w*e,.002)
    R=[]
    for z,cx,q in zip(zs,c,w):
        yb=-.940+.012*ss_(z,.05,.11);R.append(np.array([[cx-q,-.905,z],[cx-q-.002,-.922,z],[cx-q+.002*(q>.01),yb,z],[cx+q-.002*(q>.01),yb,z],[cx+q+.002,-.922,z],[cx+q,-.905,z]]))
    m=loft(R);return cat(m,mirm(m))
RAW['sole']=_sole()
_bt=RAW['h_boot']
def _lace():
    b=_bt;c=b.triangles_center;n=b.face_normals;k=np.zeros(len(c),bool)
    for z in(-.022,-.004,.014,.032):k|=(np.abs(c[:,2]-z)<.0050)&(n[:,1]>.35)&(np.abs(np.abs(c[:,0])-.176)<.019)
    q=trimesh.Trimesh(np.asarray(b.vertices)+np.asarray(b.vertex_normals)*.0035,b.faces[k],process=False);q.remove_unreferenced_vertices();return q
RAW['lace']=_lace()
def dress(P,nm='',tun=None,hij=None,tr=None,skin=None,shoe=None):
    P=dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P);sw=dict(TUN=tun,HIJ=hij,NAV=tr,SKW=skin,SOCK=shoe);old={k:getattr(K,k) for k in sw}
    for k,v in sw.items():
        if v is not None:setattr(K,k,v)
    R=lady1(P)+[pose('sole',P,K.SOLE,'x','sole'),pose('lace',P,K.SOLE,'x','lace')]
    for k,v in old.items():setattr(K,k,v)
    return [q[:4]+(q[4]+nm,) for q in R]
F0=FLR
SOL=np.array([[-.166,-.927,-.150],[-.190,-.927,.075],[-.150,-.927,.080]])   # sole points of the right shoe at rest
def footpts(pos,yaw,side='R'):
    s=np.array([1,1,1]) if side=='R' else np.array([-1,1,1]);q=(SOL*s-np.array([-.168*s[0],-.927,-.03]))*np.array([.80,1,1])*.95;return q@rot(0,yaw,0).T+np.array([pos[0],F0+.004,pos[1]])
def plant(P,feet,free=True,w=1.):
    """solve hips, ankles and body position so that the named soles sit on the floor: feet {side:(x,z,yaw[,lift])}"""
    P=dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P);sd=list(feet);x0=[*P['root']]
    for s in sd:x0+=[*P.get('hip'+s,(0,0,0)),*P.get('an'+s,(0,0,0)),P.get('kn'+s,(0,0,0))[1]]
    x0=np.array(x0,float);tg={s:footpts(feet[s][:2],feet[s][2],s)+np.array([0,feet[s][3] if len(feet[s])>3 else 0,0]) for s in sd};sc=np.array([.02,.02,.02]+[6.]*7*len(sd))
    def mk(x):
        Q=dict(P,root=tuple(x[:3]))
        for i,s in enumerate(sd):y=x[3+7*i:10+7*i];Q['hip'+s]=tuple(y[:3]);Q['an'+s]=tuple(y[3:6]);k=P.get('kn'+s,(0,0,0));Q['kn'+s]=(k[0],y[6],k[2])
        return Q
    def f(u):
        x=x0+u*sc;Q=mk(x);e=0
        fn=poser(Q)
        for s in sd:e+=((fn(SOL*(np.array([1,1,1]) if s=='R' else np.array([-1,1,1])),'h_boot')-tg[s])**2).sum()*4000*w
        return e+.02*(u[:3]**2).sum()+.012*(u[3:]**2).sum()
    r=minimize(f,np.zeros(len(x0)),method='BFGS',options=dict(maxiter=120));Q=mk(x0+r.x*sc);print('plant',round(float(r.fun),3),np.round(x0+r.x*sc,2).tolist()[:10],flush=True);return Q
RT=F0+.925*.95
def hall(goal=True):
    P=[V(K.BLUE,BX(-6,6,F0-.05,F0,-3.2,4),'floor2','flr')]
    cx,cz=2.9,-1.6;r=2.05;th=np.linspace(0,2*np.pi,120);D=[(cx,F0+.0015,cz)]+[(cx+r*np.cos(a),F0+.0015,cz+r*np.sin(a)) for a in th];P.append(V(K.ORNG,trimesh.Trimesh(np.array(D),[[0,i+1,i] for i in range(1,120)],process=False),'floor2','area'))
    def ln(r0,r1,y=.003):return grid(lambda u,v:(cx+lp(r0,r1,v)*math.cos(2*math.pi*u),F0+y,cz+lp(r0,r1,v)*math.sin(2*math.pi*u)),160,2)
    dash=cat(*[grid(lambda u,v,i=i:(cx+lp(3.0,3.055,v)*math.cos(2*math.pi*(i+u*.55)/52),F0+.003,cz+lp(3.0,3.055,v)*math.sin(2*math.pi*(i+u*.55)/52)),6,2) for i in range(52)])
    P.append(V(K.COAT,cat(ln(r-.03,r+.03),dash),'x','ln'));Z=-1.75
    P.append(V(K.PADC,cat(*[rbox(-6+i*.62+.006,-6+(i+1)*.62-.006,F0,F0+.92,Z-.06,Z,.02,2) for i in range(20)]),'cloth','pads'))
    P.append(V(K.SLAT[:4],BX(-6,6,F0+.9,3.2,Z-.16,Z-.10),'x','dark'));P.append(V(K.SLAT,cat(*[BX(-6,6,F0+.95+i*.115,F0+.95+i*.115+.085,Z-.10,Z-.05) for i in range(18)]),'wood3','slat'))
    P.append(V(K.COAT,cat(BX(-6,6,F0+.915,F0+.955,Z-.05,Z+.012)),'x','rail'))
    P.append(V(hx('a8d4ec c4e6f4 dcf2fa f2fcfe ffffff'),cat(*[BX(-2.6+i*1.05,-2.6+i*1.05+.82,1.32,1.78,Z-.05,Z-.03) for i in range(6)]),'flatc','win'));P.append(V(K.PADC[:5],cat(*[BX(-2.6+i*1.05+a,-2.6+i*1.05+a+.03,1.30,1.80,Z-.04,Z-.015) for i in range(6) for a in(-.02,.25,.53,.80)],BX(-6,6,1.28,1.32,Z-.04,Z-.0),BX(-6,6,1.78,1.82,Z-.04,Z-.0)),'x','wfr'))
    if goal:
        gx0,gx1,gz,gy=.60,2.5,-1.30,F0+1.30;b=.045
        for k,pl in((0,K.COAT),(1,K.TUN)):P.append(V(pl,cat(*[BX(gx0-b,gx0,F0+i*.13,F0+(i+1)*.13,gz-b,gz) for i in range(10) if i%2==k],*[BX(gx0+i*.16,gx0+(i+1)*.16,gy,gy+b,gz-b,gz) for i in range(12) if i%2==k]),'x','post%d'%k))
        nt=[cyl((gx0+.03+i*.09,F0,gz-.36),(gx0+.03+i*.09,gy,gz-.12),.0035,5) for i in range(22)]+[cyl((gx0,lp(F0,gy,j/15),lp(gz-.36,gz-.12,j/15)),(gx1,lp(F0,gy,j/15),lp(gz-.36,gz-.12,j/15)),.0035,5) for j in range(16)];P.append(V(K.COAT[2:],cat(*nt),'x','net'))
    return P
_vn=vn
def team(look=None,shock=0.):
    """three team mates; look = x of the thing they turn to"""
    R=[];S=[(-.62,-1.15,50,K.PADC,K.NAV),(-.26,-1.50,22,K.NAV,K.PADC),(.46,-1.40,-30,K.HIJ,K.TUN)]
    for i,(x,z,yw,h,tr) in enumerate(S):
        k=0 if look is None else 1;y1=math.degrees(math.atan2(0.05-x,.2-z));P=dict(root=(x,RT,z),rroot=(0,lp(yw,y1*.6,k),0),neck=(4,lp(0,y1*.35,k),0),waist=(4,0,0),hipL=(-8-6*i,0,-3),hipR=(6+4*i,0,3),knL=(10,0,0),knR=(8+6*i,0,0),shL=(-14-10*shock,0,-14),shR=(-14-14*shock,0,14),elL=(-36-60*shock*(i!=1),0,0),elR=(-40-60*shock*(i==1),0,0),sc=.78)
        P['root']=(x,F0+.925*.78,z)
        R+=dress(P,'T%d'%i,tun=K.YEL,hij=h,tr=K.NAV,skin=(K.SKD,K.SKW,K.SKD)[i],shoe=(K.YEL,K.SOLE,K.ORNG)[i])
    return R
PLH=[((-1.9,2.7,2.4),3.0,.32),((.6,2.3,-.7),1.7,.2),((2.4,1.5,1.6),1.8,.2)]
# the shiny floor and its boards
import geo as GE
def shotc(parts,cam,faces,aon=8,w=300,h=520):
    parts=[(q[:3]+('gloss',)+q[4:] if q[3]=='floor2' else q) for q in parts];return shotx(parts,cam,faces,aon=aon,w=w,h=h,pls=PLH)
FT=(.06,.18)          # where the right shoe is planted
def run(ph):
    """side-on running stride, ph 0..1 ; airborne at the end"""
    w=2*np.pi*ph;sL,sR=math.sin(w),math.sin(w+math.pi);kn=lambda a:14+62*max(0,math.sin(a+2.3))**1.5
    return dict(rroot=(9,90,0),waist=(6,8*sL,0),neck=(-8,-6*sL,0),hipL=(-10-40*sL,0,-2),hipR=(-10-40*sR,0,2),knL=(kn(w),0,0),knR=(kn(w+math.pi),0,0),anL=(6+10*sL,0,0),anR=(6+10*sR,0,0),shL=(6+44*sL,0,-14),shR=(6+44*sR,0,14),elL=(-74,0,0),elR=(-74,0,0))
PLNT=dict(rroot=(-4,90,0),waist=(8,0,0),neck=(2,0,0),hipR=(-34,0,2),knR=(12,0,0),anR=(18,0,0),hipL=(26,0,-3),knL=(48,0,0),anL=(24,0,0),shL=(-46,0,-24),shR=(26,0,24),elL=(-60,0,0),elR=(-66,0,0),root=(-.30,RT-.04,.14))
def turn(k,buck=0.,ft=FT,fy=84):
    """right shoe stays where it is; the body swings round over it"""
    y=lp(90,20,k);P=dict(PLNT,rroot=(-4+4*k,y,-6*k),waist=(8+4*k+18*buck,-16*k,0),neck=(2+12*buck,14*k*(1-buck),0),hipR=(-34+24*k-20*buck,-34*k,2+6*k+8*buck),knR=(12+2*k+44*buck,-30*k,0),anR=(18-14*k,0,0),hipL=(26-52*k,8*k,-3-20*k),knL=(48+14*k,0,0),anL=(24-10*k,0,0),shL=(-46+30*k,0,-24-30*k+16*buck),shR=(26-34*k,0,24+26*k-14*buck),elL=(-60+14*k-30*buck,0,0),elR=(-66+16*k-30*buck,0,0),root=(ft[0]-lp(.30,.06,k),RT-.05-.09*buck,ft[1]+lp(-.03,-.06,k)))
    return plant(P,{'R':(ft[0],ft[1],fy)})
def kneehit(P,side='R'):s=-1 if side=='R' else 1;return poser(dict(dict(sc=.95,sx=.78),**P))(np.array([[s*.145,-.40,.045]]),'h_trou')[0]
def handpt(P,side):s=-1 if side=='R' else 1;return poser(dict(dict(sc=.95,sx=.78,twL=0.,twR=0.),**P))((PALM*np.array([s,1,1]))[None],'h_skinc')[0]
SITF=dict(root=(-.04,F0+.115,-.06),rroot=(0,46,0),waist=(30,0,0),neck=(14,0,0),hipL=(-86,0,-16),knL=(4,0,0),anL=(10,0,0),hipR=(-128,0,6),knR=(84,0,0),anR=(20,0,0),shL=(-50,0,-6),shR=(-50,0,6),elL=(-40,0,0),elR=(-40,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
def floorsit(rock=0.):
    f=A_+'sitf.pkl'
    if os.path.exists(f):P=pickle.load(open(f,'rb'))
    else:
        k=kneehit(SITF);P=hand(hand(SITF,'R',k+np.array([-.03,-.05,.055]),(.4,-.7,.5),(.3,.0,-1),n=5),'L',k+np.array([.055,.035,.02]),(-.6,-.3,.5),(-.4,-.7,-.4),n=5);pickle.dump(P,open(f,'wb'))
    return dict(P,neck=(14+5*rock,0,4*rock))
CWD=camera(0,8,214,(.03,.33,0));CMD=camera(0,8,300,(.05,.05,0));CSH=camera(-8,12,640,(FT[0],F0+.30,FT[1]))
CKN=camera(0,4,1000,(-.12,F0+.50,.1))
def coach(k=0.):
    return dress(dict(root=(-.52,RT-.01,-.30),rroot=(0,48,0),neck=(14,6,0),waist=(6+4*k,0,0),hipL=(-4,0,-4),hipR=(4,0,4),knL=(4,0,0),knR=(4,0,0),shL=(-52-14*k,0,-6),elL=(-30-10*k,0,0),shR=(6,0,30),elR=(-92,-40,0)),'C',tun=K.NAV,hij=K.PADC,tr=K.BLUE,skin=K.SKD,shoe=K.SOLE)
def walkp(ph):
    w=2*np.pi*ph;sL,sR=math.sin(w),math.sin(w+math.pi);kn=lambda a:5+36*max(0,math.sin(a+2.2))**1.6
    return dict(root=(FT[0]-.08,RT-.022+.010*math.cos(2*w),.1),rroot=(3,78,0),waist=(3,4*sL,0),neck=(2,-3*sL,0),hipL=(-6-24*sL,0,-2),hipR=(-6-24*sR,0,2),knL=(kn(w),0,0),knR=(kn(w+math.pi),0,0),anL=(-4+6*sL,0,0),anR=(-4+6*sR,0,0),shL=(4+20*sL,0,-12),shR=(4+20*sR,0,12),elL=(-24+8*sL,0,0),elR=(-24+8*sR,0,0))
# --------------------------------------------------- the couch and the test
CLA=camera(-68,14,290,(-.04,.16,.36));FLC=-.72
def flexed(a=32):
    """lying, right knee a little bent, foot resting on the couch"""
    P=dict(SUP,sc=.95,sx=.78);P['hipR']=(-a*.52,0,2);P['knR']=(a,0,0);P['anR']=(-6+a*.3,0,0);P['neck']=(20,0,0);return P
def onleg(P,q,n='h_trou'):return poser(P)(np.array([q],float),n)[0]
def exam(pull=0.,on=1.,ao_=8,faces=None):
    P=flexed();th=onleg(P,(-.150,-.265,.095));sh=onleg(P,(-.158,-.545,.045));th=th+[0,-.010+.13*(1-on),0];sh=sh+[0,-.004+.13*(1-on)+.022*pull,0]
    D=dict(root=(-.50,FLC+.885,.50),rroot=(10,90,0),waist=(40,0,0),neck=(-4,0,0),hipL=(-14,0,-6),hipR=(-14,0,6),knL=(2,0,0),knR=(2,0,0),shL=(-50,0,-6),shR=(-50,0,6),elL=(-30,0,0),elR=(-30,0,0),sc=.97,sx=.82,twL=0.,twR=0.)
    D=ik(D,th,'L',(1.,-.25,.15),(0,-1,0),key='exL');D=ik(D,sh,'R',(1.,-.25,-.15),(0,-1,0),key='exR')
    W=1.05;R=[V(K.PADC,BX(-6,6,FLC-.05,FLC,-4,4),'gloss','flr'),V(K.SLAT[1:],BX(-W-.2,-W,FLC,3,-4,4),'wall','wall'),V(K.COAT,cat(BX(-W,-W+.02,FLC+.95,FLC+1.0,-4,4),BX(-W,-W+.02,FLC,FLC+.1,-4,4)),'x','rail'),V(K.PADC,BX(-W-.02,-W+.012,FLC+.1,FLC+.95,-4,4),'wall','low')]
    R+=[V(K.COAT,cat(BX(-W,-W+.03,.50,1.25,.98,1.50),BX(-W,-W+.03,.55,1.15,-.75,-.25)),'x','pfr'),V(K.BLUE,cat(BX(-W+.03,-W+.034,.54,1.21,1.02,1.46)),'x','pic'),V(K.ORNG,BX(-W+.03,-W+.034,.59,1.11,-.71,-.29),'x','pic2'),V(K.COAT,cat(cyl((-W+.036,.86,1.24),(-W+.040,.86,1.24),.12,30)),'x','disc')]
    b=.31;R.append(V(K.BLUE[2:],rbox(-b,b,MT_-.10,MT_,-1.15,.98,.035,5),'cloth','pad'));R.append(V(K.STL,cat(rbox(-b+.03,b-.03,MT_-.15,MT_-.10,-1.1,.94,.01,2),*[cyl((x,MT_-.12,z),(x,FLC,z),.024) for x in(-b+.07,b-.07) for z in(-.86,.80)]),'gloss','leg'))
    def pill(u,v):x=lp(-.25,.25,u);z=lp(-1.08,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT_+.004+.075*max(0,e)**.6,z)
    R.append(V(K.COAT,grid(pill,60,50),'cloth','pill'))
    dr=dress(D,'D',tun=K.COAT,hij=K.NAV,tr=K.NAV,skin=K.SKD,shoe=K.SOLE)
    o=shotx(R+dress(P)+dr,CLA,[('fskin',dict(o=1.,brow=-.3)),('fskinD',dict(o=.8,brow=-.2))],aon=ao_,pls=[((2.2,2.4,.8),3.0,.35),((.4,1.9,-1.6),1.8,.2),((.6,1.5,2.2),1.6,.2)]);o['knee']=pt(CLA,[onleg(P,(-.146,-.41,.0))])[0];o['sh']=pt(CLA,[sh])[0];o['th']=pt(CLA,[th])[0];o['hip']=pt(CLA,[onleg(P,(-.11,-.12,.0))])[0];o['ank']=pt(CLA,[onleg(P,(-.168,-.78,-.02))])[0];return o
# --------------------------------------------------- rehab: small squats with a band round the thighs
CRH=camera(-18,8,232,(.0,.20,.05))
def squat(k,ao_=8):
    P=dict(root=(.02,RT-.012-.16*k,.05-.08*k),rroot=(6+6*k,24,0),waist=(8+16*k,0,0),neck=(-2-12*k,0,0),hipL=(-14-52*k,0,-13),hipR=(-14-52*k,0,13),knL=(18+62*k,0,0),knR=(18+62*k,0,0),anL=(-6-14*k,0,0),anR=(-6-14*k,0,0),shL=(-62-16*k,0,-6),shR=(-62-16*k,0,6),elL=(-24,0,0),elR=(-24,0,0))
    P=plant(P,{'R':(-.16,.16,14),'L':(.17,.05,34)});Q=dict(dict(sc=.95,sx=.78),**P)
    a=onleg(Q,(-.135,-.29,.0));c=onleg(Q,(.135,-.29,.0));ax=(c-a)/np.linalg.norm(c-a);up=onleg(Q,(-.12,-.20,0))-onleg(Q,(-.15,-.38,0));up/=np.linalg.norm(up);fw=np.cross(ax,up);r=.098;pts=[]
    for q in np.linspace(-np.pi/2,np.pi/2,16):pts.append(c+ax*r*.80*np.cos(q)*1.0-fw*r*1.02*np.sin(q))
    for q in np.linspace(np.pi/2,3*np.pi/2,16):pts.append(a+ax*r*.80*np.cos(q)-fw*r*1.02*np.sin(q))
    pts=np.array(pts+[pts[0]]);R_=[]
    for p in pts:R_.append(np.stack([p+up*.024,p-up*.024]))
    V_=np.array(R_).reshape(-1,3);n=len(pts);F=[]
    for i in range(n-1):F+=[[2*i,2*i+1,2*i+2],[2*i+1,2*i+3,2*i+2],[2*i,2*i+2,2*i+1],[2*i+1,2*i+2,2*i+3]]
    band=(trimesh.Trimesh(V_,F,process=False),None,K.PADC[2:],'gloss','band')
    T=dress(dict(root=(-.60,F0+.925*.92,-.45),rroot=(0,34,0),neck=(10,8,0),waist=(5+4*k,0,0),hipL=(-4,0,-4),hipR=(4,0,4),knL=(4,0,0),knR=(4,0,0),shL=(-46-8*k,0,-8),elL=(-46,0,0),shR=(-20,0,10),elR=(-60,20,0),sc=.92),'C',tun=K.COAT,hij=K.PADC,tr=K.NAV,skin=K.SKD,shoe=K.SOLE)
    mat=V(K.YEL,rbox(-.48,.50,F0,F0+.012,-.22,.42,.005,2),'cloth','mat')
    d=shotc(hall(False)+[mat]+dress(P)+T+[band],CRH,[('fskin',dict(o=1.,brow=.4)),('fskinC',dict(o=1.,brow=.5))],ao_);d['knee']=pt(CRH,[onleg(Q,(-.145,-.40,.04))])[0];return d
RUNP=lambda i:dict(run((.62,.80,.98,1.16)[i]),root=(FT[0]-(1.02,.78,.54,.34)[i],RT+(.0,.03,.04,.0)[i],.14))
if __name__=='__main__':
    A=sys.argv[1:];ao_=3 if 'q' in A else 8;A=[a for a in A if a!='q'];qk=ao_==3
    HF_=[('fskin',dict(o=1.,brow=-.2))]+[('fskinT%d'%i,dict(o=1.,brow=0.)) for i in range(3)]
    def sh(P,tm,fc=None,**k):
        d=shotc(hall()+tm+dress(P),CWD,[('fskin',fc)]+HF_[1:] if fc else HF_,ao_);P=dict(dict(sc=.95,sx=.78),**P);d['knee']=pt(CWD,[kneehit(P)])[0];d['hand']=pt(CWD,[handpt(P,'L')])[0];d['foot']=pt(CWD,[poser(P)(SOL,'h_boot').mean(0)])[0];return d
    if 'play' in A:
        tm=team();L=[sh(RUNP(i),tm) for i in((2,) if qk else range(4))]+[sh(turn(k),tm) for k in((0,.5,1) if qk else (0,.14,.28,.42,.56,.70,.85,1.))]+[sh(turn(1,b),tm,dict(o=.3,brow=-1.,mouth=.5)) for b in((1.,) if qk else (.5,1.))];(None if qk else dmp('play',L));prv('play',L,1 if qk else .5)
    if 'sit' in A:
        L=[sh(floorsit(r),team(1,1.),dict(o=.15,brow=-1.,mouth=.35)) for r in((0,) if qk else (0,1))];(None if qk else dmp('sit',L));prv('sit',L)
    if 'coach' in A:
        L=[]
        for r,k in(((0,1),) if qk else ((0,0),(.5,1.),(1,.4))):L.append(shotc(hall(False)+dress(floorsit(r))+coach(k),CWD,[('fskin',dict(o=1.,brow=-.6)),('fskinC',dict(o=1.,brow=.5,mouth=.4*k))],ao_))
        (None if qk else dmp('coach',L));prv('coach',L)
    if 'shoe' in A:
        L=[]
        for k in((0,1) if qk else np.linspace(0,1,8)):P=turn(k);d=shotc(hall(False)+dress(P),CSH,[],ao_);L.append(d)
        (None if qk else dmp('shoe',L));prv('shoe',L,1 if qk else .5)
    if 'walk' in A:
        L=[]
        for i in range(1 if qk else 8):P=walkp(i/8);d=shotc(hall(False)+dress(P),CWD,[('fskin',dict(o=1.,brow=.4))],ao_);d['knee']=pt(CWD,[kneehit(P)])[0];L.append(d)
        (None if qk else dmp('walk',L));prv('walk',L,1 if qk else .5)
    if 'knee' in A:
        P=dict(root=(.0,RT,0),rroot=(0,-4,0),hipL=(0,0,-3),hipR=(-6,0,3),knR=(10,0,0),knL=(3,0,0));d=shotc(hall(False)+dress(P),CKN,[],ao_);d['knee']=pt(CKN,[kneehit(P)])[0];(None if qk else dmp('kneec',[d]));prv('kneec',[d])
    if 'exam' in A:
        L=[exam(1,1,ao_)] if qk else [exam(0,0,ao_),exam(0,.5,ao_),exam(0,1,ao_),exam(.5,1,ao_),exam(1,1,ao_)];(None if qk else dmp('exam',L));prv('exam',L)
    if 'squat' in A:
        L=[squat(k,ao_) for k in((.5,) if qk else (0,.13,.26,.39,.5))];(None if qk else dmp('squat',L));prv('squat',L)
    if 'empty' in A:
        o=dict(wide=shotc(hall(False),CWD,[],8)['im'],shoe=shotc(hall(False),CSH,[],8)['im']);dmp('empty',o)
