import sys;sys.path.insert(0,'/home/claude/px/vid/stone')
from kitchen import *
def dump(n,o):pickle.dump(o,open(HERE+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
t0=time.time();B={}
FLK=np.array([[.095,.27,-.09]]);BEL=np.array([[0,.24,.10]])
def shot(P,L=KIT+MAN,cm=CK,f=warm,floor=0.,aon=14,extra=None,**k):
    g,W_=place(P,floor);d=sprite(L,deform=(lambda v,n:g(v,n) if n[:2]=='h_' else (extra(v,n) if extra else v)),aol=.10,aon=aon,**cm);paintface(d,W_,**k);w=lambda q:[float(x[0]) for x in d['pix'](g(q,'h_skinc'))]
    nm=np.array(d['names']+['']);man=np.char.startswith(nm[d['pid']],'h_');return dict(im=f(d),m=d['m'],man=man,fl=w(FLK),be=w(BEL),hd=[float(x[0]) for x in d['pix'](g(np.array([[0,.78,.0]]),'h_hair'))])
A=dict(C0,lay=(-80,14,0),at=(-.17,.42))
A2=dict(C0,waist=(20,0,0),neck=(4,0,0),hipL=(-76,0,0),hipR=(-108,0,0),knL=(80,0,0),knR=(118,0,0),lay=(-88,20,0),at=(-.20,.42))
BK_=dict(C0,waist=(2,0,0),neck=(-16,0,0),hipL=(-84,0,-6),hipR=(-34,0,8),knL=(112,0,0),knR=(52,0,0),lay=(-4,2,0),at=(0,.36))
E_=dict(C0,waist=(36,0,0),lay=(72,-14,0),at=(.16,.42))
E2=dict(C0,waist=(16,0,0),neck=(0,0,0),hipL=(-112,0,0),hipR=(-70,0,0),knL=(124,0,0),knR=(72,0,0),lay=(80,-20,0),at=(.18,.42))
BK2=dict(BK_,hipL=(-46,0,-6),hipR=(-90,0,6),knL=(60,0,0),knR=(116,0,0),neck=(-10,0,0))
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(mix(p,q,k*k*(3-2*k)));break
    return o
LOOP=[(0,A),(.14,A2),(.30,BK_),(.46,E_),(.60,E2),(.78,BK2),(1,A)]
NF=26
def roll(lo,hi):return [shot(P,mouth=.55+.45*np.sin(i*1.9)) for i,P in list(enumerate(seq(LOOP,np.arange(NF)/NF)))[lo:hi]]
B["t0"]=lambda:[shot(P,aon=10) for P in(A,BK_)]
for j in range(2):B[f'roll{j}']=lambda j=j:roll(j*13,j*13+13)
RG=dict(waist=(0,0,0),neck=(6,0,0),hipL=(-38,0,-4),hipR=(-38,0,4),knL=(70,0,0),knR=(70,0,0),anL=(-20,0,0),anR=(-20,0,0),shL=(-6,0,2),elL=(-70,-52,0),shR=(-6,0,-2),elR=(-70,52,0),lay=(0,6,0),at=(0,.36))
B['rigid']=lambda:[shot(dict(RG,neck=(6+q,0,0)),mouth=.35) for q in(0,1.5)]
CS=dict(yaw=-24,pitch=20,ext=520/235.,cen=(.0,.70,.25),w=300,h=520)
FLT=dict(neck=(8,0,0),shL=(0,0,-13),shR=(0,0,13),elL=(-14,0,0),elR=(-14,0,0),lay=(0,0,0),at=(0,0))
def scan():
    o=[]
    for i in range(10):
        z=.95-.95*ss_(i/9,0,1);o.append(shot(dict(FLT,at=(0,z+.12)),SCN+MAN,CS,cool,.52,12,lambda v,n,z=z:v+np.array([0,0,z]) if n in('s_table','s_pillow') else v,mouth=.0,pain=.4))
    return o
B['scan']=scan
def bust(w=380,h=600,s=1100,cy=.68):
    L=[('h_skinc','.',TAN,'skin'),('h_hair','.',HAIR,'skin'),('h_shirt','.',P_l['must'],'bone')]
    d=sprite(L,w=w,h=h,ext=h/s,cen=(0,cy,0.),yaw=0,pitch=0,aon=24,aol=.03);X=d['P'];nm=np.array(d['names']+['']);x,y,z=X[...,0],X[...,1],X[...,2];sk=nm[d['pid']]=='h_skinc';im=d['im'];r=np.random.default_rng(4)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.4,.55));n/=n.std();k=hr&(n>.6);im[k]=np.clip(im[k]*1.5+12,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.5).astype(np.uint8)
    ax=np.abs(x);b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.763,.780,.800])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0125)**2)<1;b=np.where(lip,0,b)
    k=sk&(z>-.01)&(r.random(hr.shape)<b*.42);im[k]=np.clip(im[k]*.42+np.array([10,6,8]),0,255).astype(np.uint8)
    return {k:v for k,v in d.items() if k in('im','m','view')}
B['bust']=bust
# ---- x-ray body: skin ghost, bones, kidneys, ureters, bladder
def tube(P,r,n=14):
    P=np.array(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))])
def spl(p,n=60):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
URL=spl([(.056,.302,-.016),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.036,.155,-.004),(.047,.105,-.028),(.045,.062,-.034),(.021,.041,-.011)])
URR=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.036,.155,-.002),(-.047,.105,-.026),(-.046,.066,-.034),(-.027,.046,-.012)])
def vert(y):
    P=[lathe([(.002,-.0145),(.022,-.0145),(.0235,-.011),(.0195,0),(.0235,.011),(.022,.0145),(.002,.0145)],24)];P[0].vertices=P[0].vertices*[1.1,1,.85]+[0,y,-.052]
    for s in(1,-1):P+=[tube([(s*.016,y+.002,-.066),(s*.030,y+.004,-.076),(s*.046,y+.006,-.080)],[.006,.0045,.0035],8)]
    P+=[tube([(0,y,-.074),(0,y-.006,-.100)],[.006,.007],8)];return cat(*P)
O._C['m_spine']=[('m_spine',cat(*[vert(y) for y in np.arange(.1495,.62,.0355)]))]
RB_=[]
for i in range(6):
    y=.40+i*.034;w=[.085,.125,.145,.15,.15,.148][i]
    for s in(1,-1):RB_.append(tube(spl([(s*.022,y+.012,-.078),(s*w*.62,y-.004,-.098),(s*w,y-.045,-.035)]+([(s*w*.86,y-.075,.055)] if i>1 else []),26),np.r_[.0052*np.ones(22),.0046,.004,.003,.002],8))
O._C['m_ribs']=[('m_ribs',cat(*RB_))];O._C['m_urL']=[('m_urL',tube(URL,.0036))];O._C['m_urR']=[('m_urR',tube(URR,.0036))]
ves=lambda x:tube(spl([(x,.62,-.028),(x,.40,-.024),(x*1.02,.215,-.022)],30),.0085)
O._C['m_ao']=[('m_ao',cat(ves(.010),tube(spl([(.010,.215,-.022),(.030,.18,-.012),(.052,.13,-.02),(.062,.06,.02),(.066,-.02,.045)],30),.0052),tube(spl([(.010,.215,-.022),(-.010,.18,-.012),(-.045,.13,-.02),(-.060,.06,.02),(-.066,-.02,.045)],30),.0052),tube(spl([(.010,.315,-.024),(.03,.31,-.026),(.056,.306,-.022)],14),.0036),tube(spl([(.010,.305,-.030),(-.02,.30,-.034),(-.052,.294,-.004)],14),.0036)))]
O._C['m_vc']=[('m_vc',cat(ves(-.014),tube(spl([(-.014,.312,-.02),(.02,.313,-.012),(.054,.300,-.012)],14),.0042),tube(spl([(-.014,.29,-.02),(-.03,.288,-.01),(-.052,.286,.004)],14),.0042)))]
MP=dict(cen=(.012,.245,0),ext=.80,w=300,h=520,yaw=16,pitch=3,aol=.03,aon=18)
t_=lambda d:{a:b for a,b in d.items() if a in('im','m','view')}|{'z':(((d['P']-d['view']['c'])@d['view']['R'].T)[...,2]).astype(np.float16)}
def xmap():
    o={};KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
    o['skin']=t_(sprite([('h_skinc','.','skin','skin'),('h_shirt','.','skin','bone'),('h_trou','.','skin','bone')],**MP));print('skin',flush=True)
    o['bone']=t_(sprite([('pelvis','compact|sacrum|coccyx','bone','bone'),('m_spine','.','bone','bone'),('m_ribs','.','bone','bone')],**MP))
    K=lambda f,n:(f'{f}.glb',n,KID,'lobe')
    UR=hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff')
    o['org']=t_(sprite([K('k1','capsule'),K('kr','capsule'),('m_urL','.',UR,'tube'),('m_urR','.',UR,'tube'),('bladder','.','uterus','lobe'),('m_ao','.','artery','smooth'),('m_vc','.','vein','smooth')],**MP))
    d=sprite([('m_urL','.',UR,'tube')],**dict(MP,aon=1));pp=d['pix'];o['UL']=np.stack(pp(URL),1);o['UR']=np.stack(pp(URR),1);o['pain']=np.stack(pp(spl([(.105,.30,-.085),(.150,.22,-.04),(.135,.13,.045),(.085,.05,.075),(.045,-.03,.075)],40)),1);o['bl']=np.stack(pp(np.array([[-.005,.03,.02]])),1)[0];o['kL']=np.stack(pp(np.array([[.072,.303,-.02]])),1)[0];return o
B['xmap']=xmap
def bmap():
    MB=dict(cen=(.004,.062,0),ext=.30,w=300,h=520,yaw=16,pitch=3,aol=.02,aon=18);o={};UR=hx('4a2414 74401e 9c602e c08444 dca660 efc484 f8daa8 fdebc8 fff6e4 ffffff ffffff')
    c=np.array([-.005,.018,.018]);big=lambda v,n:(v-c)*[1.45,1.75,1.45]+c if 'bladder' in n else v
    o['bone']=t_(sprite([('pelvis','compact|sacrum|coccyx','bone','bone'),('m_spine','.','bone','bone')],**MB));d=sprite([('m_urL','.',UR,'tube'),('m_urR','.',UR,'tube'),('m_ao','.','artery','smooth')],**MB);o['org']=t_(d);o['UL']=np.stack(d['pix'](URL),1)
    o['bl']=t_(sprite([('bladder','fundus|trigone|neck','uterus','lobe')],deform=big,**MB));return o
B['bmap']=bmap
# ---- stone and rice
def stone(seed=4):
    m=trimesh.creation.icosphere(subdivisions=5);v=np.asarray(m.vertices).copy();r=np.random.default_rng(seed);d=r.standard_normal((58,3));d/=np.linalg.norm(d,axis=1,keepdims=True);R=.66+.10*vn(v,2.2,5)+.05*vn(v,6,7)
    for q in d:a=np.arccos(np.clip(v@q,-1,1));w=r.uniform(.17,.30);R=np.maximum(R,.60+r.uniform(.28,.52)*np.clip(1-a/w,0,1)**.85)
    return trimesh.Trimesh(v*R[:,None]*[1.05,.92,.95],m.faces,process=False)
O._C['st']=[('st',stone())];STN=hx('1c0c04 3a1c08 5e320e 844c16 a86a22 c68a34 dcaa50 ecc876 f8e2a4 fff4d2 ffffff')
def ricem():
    a=np.linspace(-1,1,60);th=np.linspace(0,2*np.pi,48,endpoint=False);R=[]
    for x in a:
        r=.30*np.clip(1-np.abs(x)**2.6,0,1)**.55*(1-.10*x);r=max(r,.004);n=1-.05*np.abs(np.sin(th*3+.4))-.22*(np.exp(-((x-.86)/.10)**2))*np.clip(np.sin(th),0,1);R.append(np.stack([np.full(48,x),r*n*np.sin(th),r*.82*n*np.cos(th)+.05*(1-x*x)],1))
    return loft(R)
O._C['ri']=[('ri',ricem())];RIC=hx('5e564c 827868 a69a86 c4b8a0 dacfb8 e8e0cc f2ecdc f9f5ea fdfcf6 ffffff ffffff')
def small():
    o={};s=lambda d:(d['im'],d['m'])
    for nm,px in(('big',128),('mid',72),('sml',34)):o[nm]=[s(sprite([('st','.',STN,'cartilage')],px,px,ext=2.30,cen=(0,0,0),yaw=30*i,pitch=18+8*np.sin(i),roll=30*i,aon=20,aol=.5,edge=.05)) for i in range(12)]
    o['rice']=[s(sprite([('ri','.',RIC,'cartilage')],250,250,ext=2.35,cen=(0,0,0),yaw=0,pitch=14+p,roll=ro,aon=20,aol=.4,edge=.05)) for ro,p in((-18,0),(-14,8),(-23,-6),(-9,14))]
    o['riceS']=s(sprite([('ri','.',RIC,'cartilage')],110,110,ext=2.35,cen=(0,0,0),yaw=0,pitch=14,roll=-18,aon=20,aol=.4,edge=.05));return o
B['small']=small
def vial():
    o={};s=lambda d:(d['im'],d['m'])
    GL=lathe([(.01,0),(.42,0),(.46,.05),(.46,1.15),(.40,1.30),(.24,1.42),(.22,1.62),(.02,1.62)],56);BA=lathe([(.462,.28),(.472,.28),(.472,.98),(.462,.98)],56);CA=lathe([(.02,1.52),(.27,1.52),(.285,1.56),(.285,1.82),(.25,1.86),(.02,1.86)],56);LQ=lathe([(.462,.03),(.466,.03),(.466,.24),(.462,.24)],56)
    O._C['v_g'],O._C['v_b'],O._C['v_c'],O._C['v_l']=[[('v',m)] for m in(GL,BA,CA,LQ)]
    for nm,g,b,c in(('mor',hx('24143a 3a2458 54387a 72529a 9070b8 ae92d0 c8b2e2 decff0 f0e6fa ffffff ffffff'),hx('6a6070 8c8292 aea6b2 cac4ce dedae2 ecEAf0 f6f5f8 ffffff ffffff ffffff ffffff'),hx('30060c 560c16 821624 ae2434 d23a48 ea5c64 f6888a fcb2b0 fed8d4 fff0ee ffffff')),('nsa',hx('06283a 0c4258 166078 26809a 40a2b8 66c0d0 90d8e2 b8eaf0 dcf7fa ffffff ffffff'),hx('6a6460 8c8680 aea8a0 cac6be dedcd6 eceae6 f6f6f2 ffffff ffffff ffffff ffffff'),hx('04241a 083e2e 105c44 1c7e5e 30a07a 54be98 84d6b6 b2e8d2 daf6ea f2fdf8 ffffff'))):
        o[nm]=s(sprite([('v_g','.',g,'cartilage'),('v_b','.',b,'x'),('v_c','.',c,'cartilage')],150,300,ext=2.12,cen=(0,.93,0),yaw=0,pitch=9,aon=22,aol=.4,edge=.02))
    return o
B['vial']=vial
if __name__=='__main__':
    for k in sys.argv[1:]:dump(k,B[k]())
