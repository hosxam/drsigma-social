"""bedroom, ray traced: seen from above, from the foot side, and from his own pillow"""
from sp_help import *
import organ as O
G={};FL=-.72;MT=-.115;WZ=-1.36;W=.50;FZ=2.12;SX=1.52
# his pyjamas
tors=lambda c:~isarm(c)
cu=lambda c:(isarm(c)&(c[:,1]>.125))|(tors(c)&(c[:,1]>-.02)&(c[:,1]<.628-.085*np.clip(c[:,2]/.08,0,1)*np.exp(-(c[:,0]/.062)**2)))
_sh=shell(cu,lambda v:.013+.012*np.clip((.45-v[:,1])/.3,0,1)+.004*np.sin(v[:,1]*70+v[:,0]*30),6)
_tr=trousers(-.80,.016,.022)
def split(n,m,f):
    c=m.triangles_center;k=f(c);O._C[n]=[(n,trimesh.Trimesh(m.vertices,m.faces[~k],process=False))];O._C[n+'b']=[(n+'b',trimesh.Trimesh(m.vertices,m.faces[k],process=False))]
st_=lambda c:(np.mod(np.abs(c[:,0])+.006,.042)<.011)|(np.abs(c[:,1]-.14)<.014)*isarm(c)
split('h_shirt',_sh,lambda c:st_(c)|((np.abs(c[:,0])<.013)&(c[:,2]>0)));split('h_trou',_tr,st_)
#[('h_shirt',_sh)]
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.50)|isarm(c)|(c[:,1]<-.74),0.))]
A0=dict(shL=(2,0,-13),shR=(2,0,13),elL=(-10,0,0),elR=(-10,0,0))
LY=dict(A0,rroot=(-90,0,0),neck=(10,0,0),root=(0,0,0))
FL,MT,WZ,W,FZ,SX=-.72,-.115,-1.36,.50,2.12,1.52
from scipy.ndimage import maximum_filter,map_coordinates
def drape():
    HM=np.zeros((230,130));f=poser(LY)
    for n in('h_skinc','h_shirt','h_trou','h_shirtb','h_troub'):
        m=O._C[n][0][1]
        v=f(np.asarray(m.vertices,float),n);x=((v[:,0]+.65)*100).astype(int).clip(0,129);z=((v[:,2]+1.15)*100).astype(int).clip(0,229);np.maximum.at(HM,(z,x),v[:,1]-MT)
    HM=maximum_filter(HM,5);A=HM.copy()
    for _ in range(26):A=np.maximum(gaussian_filter(A,2.2),HM)
    return gaussian_filter(A,1.6)+.012
DRP=drape()
G['r_floor']=BX(-2.6,SX,FL-.05,FL,WZ,FZ+.7)
G['r_rug']=grid(lambda u,v:(lp_(-1.45,-.40,u),FL+.012+.003*np.sin(u*90)*np.sin(v*70),lp_(-.5,1.25,v)),60,60)
wx0,wx1,wy0,wy1=.60,1.24,.36,1.26
G['r_wall']=cat(BX(-3,wx0,FL,3.2,WZ-.05,WZ),BX(wx1,3,FL,3.2,WZ-.05,WZ),BX(wx0,wx1,wy1,3.2,WZ-.05,WZ),BX(wx0,wx1,FL,wy0,WZ-.05,WZ))
G['r_side']=BX(SX,SX+.05,FL,3.2,WZ,FZ)
G['r_sky']=BX(wx0-.3,wx1+.3,wy0-.3,wy1+.3,WZ-.10,WZ-.08)
xm=(wx0+wx1)/2
G['r_win']=cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,WZ-.05,WZ+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,WZ-.05,WZ+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,WZ-.05,WZ+.03),BX(wx0-.09,wx1+.09,wy0-.06,wy0,WZ-.05,WZ+.07),BX(xm-.014,xm+.014,wy0,wy1,WZ-.05,WZ),BX(wx0,wx1,.80,.826,WZ-.05,WZ))
def cur(x0,x1):return grid(lambda u,v:(lp_(x0,x1,u)+.012*np.sin(v*7+u*20),lp_(-.55,1.42,v),WZ+.075+.026*np.sin(u*38)+.012*np.sin(u*17+v*3)),120,20)
G['r_curt']=cat(cur(.40,.70),cur(1.14,1.46));G['r_crail']=cyl((.36,1.43,WZ+.08),(1.50,1.43,WZ+.08),.014)
G['r_skirt']=cat(BX(-3,SX,FL,FL+.09,WZ,WZ+.02),BX(SX-.02,SX,FL,FL+.09,WZ,FZ))
G['f_skirt']=cat(BX(-1.6,-.02,FL,FL+.09,FZ-.02,FZ),BX(.76,SX,FL,FL+.09,FZ-.02,FZ))
G['r_pic']=cat(rbox(-1.16,-.72,.62,1.02,WZ,WZ+.03,.008,2));G['r_picin']=BX(-1.12,-.76,.66,.98,WZ+.02,WZ+.034)
# bed
G['b_matt']=rbox(-W,W,MT-.17,MT,-1.04,1.04,.045,4)
G['b_frame']=cat(rbox(-W-.03,W+.03,MT-.27,MT-.15,-1.10,1.10,.012,2),*[BX(sx*(W-.03)-.03,sx*(W-.03)+.03,FL,MT-.2,sz*1.04-.03,sz*1.04+.03) for sx in(-1,1) for sz in(-1,1)])
def slats(z,top):return cat(rbox(-W-.05,W+.05,top-.09,top,z-.03,z+.03,.02,3),rbox(-W-.05,W+.05,MT-.30,MT-.10,z-.025,z+.025,.012,2),*[rbox(x-.035,x+.035,MT-.2,top-.05,z-.014,z+.014,.008,1) for x in np.linspace(-W+.03,W-.03,7)],*[rbox(x-.035,x+.035,FL,top+.03,z-.035,z+.035,.015,2) for x in(-W-.02,W+.02)])
G['b_board']=slats(-1.12,.40);G['b_foot']=slats(1.12,.10)
def pill(u,v):
    x=lp_(-.34,.34,u);z=lp_(-1.05,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);d=.022*np.exp(-((x/.12)**2+((z+.82)/.12)**2));return (x,MT+.006+.090*max(0,e)**.6-d*1.7+.004*np.sin(x*50+z*30),z)
G['b_pill']=grid(pill,70,50)
def sheet(u,v):x,z=lp_(-W-.01,W+.01,u),lp_(-1.02,1.03,v);return (x,MT+.012+.003*np.sin(x*31+z*17+2*np.sin(z*9))+.002*np.sin(z*46+x*9)-(.13*max(0,(abs(x)-W+.02)/.03) if abs(x)>W-.02 else 0),z)
G['b_sheet']=grid(sheet,60,120)
def duvet(z0=-.36,br=0.,feet=1.,legs=1.):
    """draped over him from the chest to the feet"""
    def f(u,v):
        x=lp_(-W-.10,W+.10,u);z=lp_(z0+.03*np.sin(u*9),1.08,v)
        h=float(DRP[int(np.clip((z+1.15)*100,0,229)),int(np.clip((x+.65)*100,0,129))])*min(1,max(0,(1.05-z)/.06))+br*.016*np.exp(-((z+.30)/.25)**2)*(abs(x)<.3)+.022
        w=.007*np.sin(x*24+z*9+2.2*np.sin(z*5+x*3))+.006*np.sin(z*30+x*13+1.5*np.sin(x*9))+.006*np.sin(x*50-z*21)
        ov=max(0,abs(x)-W+.015);h=h+w-3.6*ov-1.2*max(0,z-1.0)
        r=.028*np.exp(-((v)/.035)**2)
        return (np.sign(x)*min(abs(x),W+.075+.012*np.sin(z*26)),MT+max(h+r,-.42),z)
    return grid(f,150,150)
G['b_duv']=duvet()
def foldf(z0,br=0.):
    d=duvet(z0,br);v=np.asarray(d.vertices).reshape(150,150,3)[:,:9]+np.array([0,.012,-.004]);V=v.reshape(-1,3);F=[]
    for i in range(149):
        for j in range(8):a=i*9+j;F+=[[a,a+1,a+9],[a+1,a+10,a+9]]
    return trimesh.Trimesh(V,np.array(F),process=False)
G['b_fold']=foldf(-.36)
def crump(u,v):       # kicked-off duvet at the foot end
    x=lp_(-W-.06,W+.06,u);z=lp_(.42,1.10,v);e=(1-abs(2*v-1)**3);h=.05+.15*e+.035*np.sin(x*17+z*8+2*np.sin(z*11))+.022*np.sin(z*34+x*15)+.014*np.sin(x*41-z*19);ov=max(0,abs(x)-W+.02);return (np.sign(x)*min(abs(x),W+.03+.012*np.sin(z*30)),MT+max(h-2.6*ov,-.30),z)
G['b_crump']=grid(crump,120,90)
# night table, lamp, clock, book
nx0,nx1,nz0,nz1=.64,1.08,-1.32,-.92
G['n_tab']=cat(rbox(nx0-.02,nx1+.02,-.12,-.085,nz0,nz1+.02,.01,2),rbox(nx0,nx1,FL+.10,-.11,nz0,nz1,.008,2),*[BX(x-.018,x+.018,FL,FL+.12,z-.018,z+.018) for x in(nx0+.03,nx1-.03) for z in(nz0+.03,nz1-.03)])
G['n_drw']=cat(rbox(nx0+.03,nx1-.03,-.33,-.15,nz1,nz1+.014,.006,2),rbox(nx0+.03,nx1-.03,-.58,-.36,nz1,nz1+.014,.006,2));G['n_knob']=cat(*[trimesh.creation.icosphere(radius=.016).apply_translation((.86,y,nz1+.025)) for y in(-.24,-.47)])
def lathe(pr,c,n=28):
    R=[np.stack([c[0]+r*np.cos(np.linspace(0,2*np.pi,n,endpoint=False)),np.full(n,c[1]+y),c[2]+r*np.sin(np.linspace(0,2*np.pi,n,endpoint=False))],1) for r,y in pr];return loft(R)
LMP=np.array([.90,-.085,-1.12]);G['l_base']=lathe([(.001,0),(.075,0),(.075,.012),(.03,.03),(.045,.09),(.055,.14),(.03,.20),(.012,.23),(.012,.30),(.001,.30)],LMP);G['l_shade']=lathe([(.135,.24),(.085,.44),(.001,.44)],LMP)
G['c_clk']=rbox(.66,.80,-.085,-.005,-1.02,-.95,.012,3);G['c_face']=BX(.672,.788,-.072,-.018,-.952,-.946)
# foot wall: door ajar, hook, long hooded coat, dresser
DX0,DX1,DY=.02,.72,1.24
G['f_wall']=cat(BX(-1.6,DX0,FL,3.2,FZ,FZ+.05),BX(DX1,SX,FL,3.2,FZ,FZ+.05),BX(DX0,DX1,DY,3.2,FZ,FZ+.05))
G['f_frame']=cat(BX(DX0-.06,DX0,FL,DY+.06,FZ-.03,FZ+.05),BX(DX1,DX1+.06,FL,DY+.06,FZ-.03,FZ+.05),BX(DX0-.06,DX1+.06,DY,DY+.06,FZ-.03,FZ+.05))
G['f_hall']=BX(DX0-.6,DX1+.6,FL-.02,DY+.4,FZ+.50,FZ+.52)
def leaf(an):
    w=DX1-DX0-.01;p=cat(rbox(0,w,FL+.01,DY-.01,-.04,0,.004,1),*[rbox(.08,w-.08,a,b,-.052,-.036,.008,2) for a,b in((-.58,.12),(.24,1.08))]);h=cat(cyl((w-.05,.16,-.055),(w-.05,.16,-.095),.012),cyl((w-.045,.16,-.092),(w-.15,.155,-.092),.011))
    T=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@rot(0,an,0).T+np.array([DX0+.005,0,FZ-.005]),m.faces,process=False);return T(p),T(h)
G['f_door'],G['f_knob']=leaf(34)
G['f_sidewall']=BX(-1.22,-1.17,FL,3.2,-1.3,FZ)
HK=np.array([-.68,1.02,FZ-.02])
G['f_hook']=cat(rbox(HK[0]-.16,HK[0]+.16,HK[1]-.04,HK[1]+.04,FZ-.03,FZ,.008,2),*[cyl((HK[0]+a,HK[1],FZ-.03),(HK[0]+a,HK[1]+.03,FZ-.10),.010) for a in(-.10,0,.10)])
def coat(gr=1.):
    th=np.linspace(0,2*np.pi,72,endpoint=False);R=[]
    pr=[(1.05,.012,.012),(1.03,.06,.05),(.98,.095,.075),(.90,.108,.085),(.82,.092,.078),(.775,.080,.07),(.74,.100,.075),(.70,.130,.08),(.62,.165,.09),(.50,.180,.095),(.30,.185,.10),(.05,.200,.105),(-.2,.222,.115),(-.42,.245,.125),(-.50,.250,.13)]
    yy=np.array([p[0] for p in pr])[::-1];Y=np.linspace(1.05,-.50,90)
    for y in Y:
        a=np.interp(y,yy,[p[1] for p in pr][::-1]);b=np.interp(y,yy,[p[2] for p in pr][::-1]);fo=1+.075*np.clip((.62-y)/.7,0,1)*np.sin(th*11+1.2*np.sin(y*3))+.03*np.sin(th*5+y*8);R.append(np.stack([HK[0]+a*np.cos(th)*fo,np.full(72,y),HK[2]-.12+b*np.sin(th)*fo],1))
    M=[loft(R)]
    for s in(-1,1):
        R=[]
        for q in np.linspace(0,1,50):
            y=.70-.80*q;x=HK[0]+s*(.095+.115*min(1,q*4)**.7+.012*np.sin(q*5));r=.054-.010*q+.004*np.sin(q*40);t2=np.linspace(0,2*np.pi,20,endpoint=False);R.append(np.stack([x+r*np.cos(t2)*(1+.05*np.sin(q*30+t2)),np.full(20,y),HK[2]-.13+r*np.sin(t2)*1.1],1))
        R.append(np.stack([np.full(20,x),np.full(20,y),np.full(20,HK[2]-.13)],1));M.append(loft(R))
    return cat(*M)
G['f_coat']=coat()
def hoodhole():   # dark opening of the hood, flat lens in front
    m=trimesh.creation.icosphere(subdivisions=3);m.apply_scale((.066,.088,.02));m.apply_translation((HK[0],.895,HK[2]-.12-.078));return m
G['f_hole']=hoodhole()
G['f_btn']=cat(*[trimesh.creation.icosphere(radius=.013).apply_translation((HK[0]+.02,y,HK[2]-.225)) for y in(.56,.40,.24,.08)],*[BX(HK[0]+a-.055,HK[0]+a+.055,.02,.035,HK[2]-.235,HK[2]-.20) for a in(-.11,.12)])
G['f_shoe']=cat(*[rbox(HK[0]+a-.05,HK[0]+a+.05,FL,FL+.09,FZ-.36,FZ-.08,.04,3) for a in(-.10,.08)])
for k,m in G.items():O._C[k]=[(k,m)]
Pm=lambda s:hx(s)
PL=dict(wall=Pm('0e0c24 181438 241e4e 322a64 423878 564a8c 6e62a0 8a80b4 a8a0c8 c8c2dc e6e2f0'),floor=Pm('140a14 24121e 381c28 4e2a32 663a3e 7e4e4c 98665e b48276 cea292 e4c4b4 f6e6da'),rug=Pm('081c28 0e2e3c 164452 205a66 30747c 488e92 68a8a8 8ec0bc b4d6d0 d6e8e4 f0f8f6'),
 wood=Pm('1a0a10 2e141a 4a2222 66342c 844a38 a06448 bc8260 d4a27e e6c2a2 f4deca fff4ea'),white=Pm('22203c 38365a 545478 747698 9698b4 b4b6cc cccfde e0e2ec eef0f6 f8fafc ffffff'),duv=Pm('0a1238 122058 1c327a 2a489a 3e64b6 5a84cc 7ca2dc a0c0ea c2d8f4 e0ecfa ffffff'),
 pj=Pm('0a2a2a 124442 1e605a 2e8074 449c8c 62b8a4 86d0ba aae2ce ccf0e0 e8faf2 ffffff'),pjb=Pm('2a0c14 4c1420 74202c 9a303a bc484c d6686a e88e8c f2b2ac fad2cc feeae6 ffffff'),curt=Pm('140a2c 241246 381c60 4e2a78 683c90 8252a6 9c6cb8 b68aca cea8da e4cae8 f6ecf8'),brass=Pm('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff'),
 coat=Pm('0c1206 18240c 283a14 3c521e 526c2c 6a863c 84a050 a0b868 bcce88 d8e2b0 f0f4d8'),dark=Pm('04040a 08080f 0c0c16 12121e 181826 20202e 28283a 323246 3e3e54 4c4c64 5e5e78'),lamp=Pm('5a2c10 8a4a18 b87028 dc9840 f0b85c fad080 fee4a8 fff0c8 fff8e0 fffdf2 ffffff'),
 sock=Pm('30343c 4a505a 686e78 888e96 a6abb2 c0c4ca d6d9dd e8eaec f6f6f8 ffffff ffffff'))
HR=Pm('0a0508 140a0c 201012 2e181a 402424 563432 6e4a44 8a665c a88a7e c8b0a6 e6d8d2')
B1=[('r_floor','.',PL['floor'],'x'),('r_rug','.',PL['rug'],'bone')]
BED_=[('b_matt','.',PL['white'],'x'),('b_sheet','.',PL['white'],'bone'),('b_frame','.',PL['wood'],'cartilage'),('b_foot','.',PL['wood'],'cartilage'),('b_board','.',PL['wood'],'cartilage'),('b_pill','.',PL['white'],'bone')]
DUV=[('b_duv','.',PL['duv'],'bone'),('b_fold','.',PL['white'],'bone')]
NT=[('n_tab','.',PL['wood'],'cartilage'),('n_drw','.',PL['wood'],'cartilage'),('n_knob','.',PL['brass'],'cartilage'),('l_base','.',PL['brass'],'cartilage'),('l_shade','.',PL['lamp'],'x'),('c_clk','.',PL['dark'],'cartilage'),('c_face','.',PL['dark'],'x')]
WIDE=B1+[('r_wall','.',PL['wall'],'x'),('r_side','.',PL['wall'],'x'),('r_sky','.',PL['dark'],'x'),('r_win','.',PL['white'],'x'),('r_curt','.',PL['curt'],'bone'),('r_crail','.',PL['brass'],'cartilage'),('r_skirt','.',PL['white'],'x'),('r_pic','.',PL['wood'],'x'),('r_picin','.',PL['rug'],'x')]+BED_+NT
POV=B1+BED_[:4]+DUV+[('f_wall','.',PL['wall'],'x'),('f_sidewall','.',PL['wall'],'x'),('f_frame','.',PL['white'],'x'),('f_hall','.',PL['lamp'],'x'),('f_door','.',PL['white'],'x'),('f_knob','.',PL['brass'],'cartilage'),('f_skirt','.',PL['white'],'x'),('f_hook','.',PL['wood'],'x')]
COAT=[('f_coat','.',PL['coat'],'bone'),('f_hole','.',PL['dark'],'x'),('f_btn','.',PL['brass'],'x'),('f_shoe','.',PL['wood'],'cartilage')]
MAN=[('h_skinc','.','skin','skin'),('h_hair','.',HR,'skin'),('h_brow','.',HR,'x'),('h_trou','.',PL['pj'],'bone'),('h_shirt','.',PL['pj'],'bone'),('h_troub','.',PL['pjb'],'bone'),('h_shirtb','.',PL['pjb'],'bone')]
CW=dict(yaw=24,pitch=21,ext=520/152.,cen=(.17,.14,-.12),w=300,h=520)
CP=dict(yaw=194,pitch=17,ext=520/165.,cen=(-.12,.24,1.45),w=300,h=520)
CT=dict(yaw=0,pitch=90,ext=520/245.,cen=(0,0,-.02),w=300,h=520)
D_=lambda X,p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
def relight(d,mode,cm):
    X=d['P'].astype(float);im=d['im'].astype(float);nm=np.array(d['names']+['']);p=nm[d['pid']]
    moon=D_(X,(.75,.1,-.75),.62)+.7*D_(X,(.2,.0,-.3),.55);door=np.clip(1-np.linalg.norm((X-np.array([.10,-.3,1.75]))*np.array([1.5,.7,.6]),axis=-1),0,1)[...,None]
    if mode=='night':g=np.array([.36,.39,.70])+moon*np.array([.26,.36,.52])+door*np.array([.75,.42,.10])
    elif mode=='lamp':g=np.array([.44,.42,.62])+D_(X,(-.2,.6,1.4),1.0)*np.array([.62,.46,.20])+door*np.array([.4,.25,.05])
    else:g=np.array([.86,.84,.90])+moon*np.array([.52,.44,.18])
    if mode=='night':g=g+np.char.startswith(p,'h_')[...,None]*np.array([.34,.28,.16])
    o=im*g
    k=p=='r_sky'
    if k.any():
        u=(X[...,0]-wx0)/(wx1-wx0);v=(X[...,1]-wy0)/(wy1-wy0);h,w=u.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
        s=hx('0a0c30 141a4c 22306e 38508e') if mode!='day' else hx('ffe2a0 ffeec2 c8e6f6 8ccaf0');q=s[np.clip((v*4+bb*.9).astype(int),0,3)];r=np.random.default_rng(3)
        if mode!='day':q=q.copy();q[r.random((h,w))<.012]=(230,236,255);mo=np.hypot((u-.72)*.64,(v-.70)*.9)<.105;q[mo]=(244,242,224);q[np.hypot((u-.66)*.64,(v-.73)*.9)<.028]=(206,204,196)
        else:mo=np.hypot((u-.70)*.64,(v-.40)*.9)<.12;q=q.copy();q[mo]=(255,252,226)
        o[k]=q[k]
    k=p=='f_hall';o[k]=im[k]*np.array([1.12,.92,.60])
    k=p=='c_face';o[k]=(26,8,16)
    if mode=='lamp':k=np.isin(p,['l_shade']);o[k]=im[k]*1.1
    return np.clip(o,0,255).astype(np.uint8)
def shoot(L,P,cm,k=0.,modes=('night',),aon=14,**f):
    d=sprite(L,deform=chest(P,k) if P else None,aol=.10,aon=aon,**cm)
    if P:paint(d,P,beard=False,**f);stripes(d)
    v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99
    o=dict(m=d['m'],z=z,pid=d['pid'].astype(np.int8),names=d['names'],view=v)
    for m in modes:o[m]=relight(d,m,cm)
    if not modes:o['im']=d['im']
    return o
def stripes(d):pass
def sv(n,x):pickle.dump(x,open(HERE+'a/'+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
t0=time.time()
def pv(l,f,k=2):cv2.imwrite(f,cv2.resize(np.concatenate(l,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
if __name__=='__main__':
    a=shoot(WIDE+DUV+MAN,LY,CW,open=0,modes=('night','day'),aon=8);print(time.time()-t0)
    b=shoot(POV+COAT+[('h_trou','.',PL['pj'],'bone')][:0],None,CP,modes=('night','lamp'),aon=8);print(time.time()-t0)
    c=shoot(B1+BED_+NT,None,CT,modes=('night',),aon=8)
    pv([a['night'],a['day'],b['night'],b['lamp'],c['night']],'/tmp/sp/r.png',1)
