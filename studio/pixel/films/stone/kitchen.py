"""night kitchen, the man on its floor, the scanner: ray traced in one camera"""
from body import *
import organ as O,time
def flat(m):v=np.asarray(m.vertices)[np.asarray(m.faces)].reshape(-1,3);return trimesh.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False)
BX=lambda x0,x1,y0,y1,z0,z1:flat(trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]))
def rbox(x0,x1,y0,y1,z0,z1,r,sub=3):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(sub):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
def cyl(a,b,r,s=16):return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=s)
def cat(*m):return trimesh.util.concatenate(list(m))
def lathe(prof,n=40):
    a=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.cos(a),np.full(n,y),r*np.sin(a)],1) for r,y in prof])
def mv(m,R,t):m=m.copy();m.vertices=np.asarray(m.vertices)@R.T+np.array(t);return m
G={};TS=.30
def tiles(par):
    o=[]
    for i in range(-8,8):
        for j in range(-6,9):
            if (i+j)%2==par:x,z=i*TS,j*TS;o.append(BX(x+.006,x+TS-.006,-.02,0,z+.006,z+TS-.006))
    return cat(*o)
G['k_ta']=tiles(0);G['k_tb']=tiles(1);G['k_gr']=BX(-2.6,2.6,-.05,-.006,-2,3)
WZ=-1.22
G['k_kick']=BX(-2.6,2.6,0,.10,WZ-.4,WZ-.05)
D=[];H_=[]
for i in range(-5,6):
    x=i*.46
    if i==0:continue
    D+=[rbox(x+.008,x+.452,.11,.60,WZ-.03,WZ,.008,2),BX(x+.05,x+.41,.16,.55,WZ,WZ+.006),rbox(x+.008,x+.452,.615,.80,WZ-.03,WZ,.008,2)]
    H_+=[cyl((x+.15,.71,WZ+.03),(x+.31,.71,WZ+.03),.010),cyl((x+.40,.40,WZ+.03),(x+.40,.54,WZ+.03),.010)]
G['k_door']=cat(*D);G['k_hand']=cat(*H_)
G['k_oven']=cat(rbox(.008,.452,.02,.80,WZ-.03,WZ+.005,.01,2),cyl((.07,.66,WZ+.04),(.39,.66,WZ+.04),.012))
G['k_glass']=BX(.07,.39,.20,.58,WZ+.005,WZ+.012)
G['k_knob']=cat(*[cyl((.08+i*.10,.735,WZ),(.08+i*.10,.735,WZ+.03),.022) for i in range(4)])
G['k_top']=rbox(-2.6,2.6,.81,.86,WZ-.7,WZ+.03,.012,3)
G['k_towel']=mv(rbox(-.09,.09,-.36,0,-.008,.008,.006,4),np.eye(3),(.29,.675,WZ+.062));v=G['k_towel'].vertices;v[:,2]+=.012*np.sin(v[:,0]*70)*np.clip((.68-v[:,1])*5,0,1)
# fallen chair
def chair():
    P=[rbox(-.21,.21,.43,.47,-.21,.21,.015,3)]
    for a in(-.18,.18):P+=[cyl((a,.43,.18),(a*1.08,0,.21),.017),cyl((a,0,-.23),(a,.95,-.23),.017)]
    for y in(.62,.74,.86):P.append(rbox(-.19,.19,y,y+.06,-.24,-.215,.008,2))
    P+=[cyl((-.18,.2,.19),(.18,.2,.19),.011),cyl((-.18,.2,-.23),(.18,.2,-.23),.011)];return cat(*P)
c=mv(chair(),rot(0,38,0)@rot(-90,0,0),(0,0,0));c.vertices-=[0,c.vertices[:,1].min(),0];c.vertices+=[-.60,0,-.70];G['k_chair']=c
bp=[(.004,.012),(.045,.012),(.05,.0),(.055,.012),(.095,.05),(.118,.10),(.112,.10),(.088,.052),(.05,.022),(.004,.02)]
b=mv(lathe(bp),rot(0,0,-62),(0,0,0));b.vertices-=[0,b.vertices[:,1].min(),0];b.vertices+=[.13,0,-.80];G['k_bowl']=b
r=np.random.default_rng(3);ico=trimesh.creation.icosphere(subdivisions=1);R_=[]
for i in range(130):
    q=r.random()**.6;a=r.uniform(-.5,1.0);x,z=.20+q*.30*np.cos(a),-.76+q*.30*np.sin(a)+.03;an=r.uniform(0,np.pi);v=ico.vertices*[.013,.006,.006];R_.append(trimesh.Trimesh(v@rot(0,np.degrees(an),0).T+[x,.005+.02*max(0,.3-q)*r.random(),z],ico.faces,process=False))
G['k_rice']=cat(*R_)
# scanner
tor=trimesh.creation.torus(.52,.17,major_sections=64,minor_sections=24);v=tor.vertices;v[:,2]*=1.25;G['s_ring']=mv(tor,np.eye(3),(0,.62,0));t2=trimesh.creation.torus(.355,.014,major_sections=64,minor_sections=10);G['s_glow']=mv(t2,np.eye(3),(0,.62,.09))
G['s_foot']=rbox(-.55,.55,0,.12,-.24,.24,.03,3);G['s_floor']=BX(-3,3,-.03,0,-2.5,3);G['s_wall']=BX(-3,3,0,3,-1.9,-1.85);G['s_wains']=cat(BX(-3,3,.95,1.0,-1.85,-1.83),*[BX(x,x+.012,0,3,-1.85,-1.84) for x in np.arange(-3,3,.6)])
def table(z0):return cat(rbox(-.23,.23,.47,.52,z0-1.05,z0+1.0,.02,3))
G['s_table']=table(0);G['s_base']=rbox(-.17,.17,0,.46,.55,1.7,.04,3);G['s_pillow']=rbox(-.16,.16,.52,.57,-.90,-.62,.022,3)
for k,m in G.items():O._C[k]=[(k,m)]
tors=lambda c:~isarm(c)
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>.092)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.0165+.016*ss_(v[:,1],.24,.10)*(np.abs(v[:,0])<.21),4))]
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.50)|(isarm(c))|(c[:,1]<-.72),0.))]
O._C['h_foot']=[('h_foot',shell(lambda c:(c[:,1]<-.72),.0025,2))]
P_l=dict(ta=hx('1c0a08 36140e 54221a 74342a 94483a b05e4a c6765c d89074 e8ac90 f4ccb4 ffece0'),tb=hx('28201e 443832 62544a 827264 a28f7e bca996 d0c0ac e0d4c2 ece4d6 f6f2ea ffffff'),gr=hx('0e0a0c 1a1416 262022 342c2e 423a3a 504848 605656 706666 827878 948a8a aca2a0'),
 teal=hx('02100f 05201e 0a3432 104a46 18625c 227a72 329288 4caa9e 74c4b8 a6dcd2 daf4ee'),brass=hx('2a1804 4e300a 764c12 9e6c1e c08c2e d8aa48 eac46a f6dc94 fdeec0 fffae6 ffffff'),steel=hx('10141c 1e2430 303846 465060 5e6a7c 7a8698 98a4b4 b6c0cc d2dae2 eaeff4 ffffff'),
 top=hx('2a1c12 46301e 644830 846244 a27e5c ba9a78 ceb496 e0ccb2 eee0cc f8f0e4 ffffff'),glass=hx('2a0e02 5a2404 8e4208 c06812 e68e22 f8b03c ffce62 ffe48e fff2ba fffbe2 ffffff'),wood=hx('1e0e06 38200e 543418 704a24 8c6232 a67c46 bc965e d0b07c e2ca9e f0e2c4 fcf6e6'),
 towel=hx('380c14 5a1622 7c2432 9e3646 ba4c5a d0686e e08886 eca8a2 f6c8c0 fce4de ffffff'),rice=hx('6a6458 8a8474 aaa492 c4beac d8d4c4 e8e4d8 f2f0e8 faf8f4 ffffff ffffff ffffff'),bowl=hx('0a1838 142a58 20407c 3058a0 4674be 648fd2 88ade2 aecaee d0e2f8 ecf4fd ffffff'),
 must=hx('2c1602 4e2a04 744406 9a600a be7e12 d89a20 eab238 f6ca5c fcde8c fff0c2 fffbea'),pj=hx('0a0c20 141834 20264a 2e3662 3e487a 525e92 6a78a8 8894be a8b2d2 cad0e4 eceff8'),plast=hx('20242e 363c48 525a66 707a86 909aa4 aeb6be c8ced4 dee2e6 eef0f2 f8fafa ffffff'),
 mint=hx('06201e 0c3430 164a44 22625a 327a70 468e84 60a498 80baae a4d0c6 cae6de eefaf6'),glow=hx('106a80 1c8ca4 2eb0c8 4eccde 78e0ec a0eef6 c4f8fc e2fdff ffffff ffffff ffffff'),mat=hx('0c1830 142848 1e3a62 2a4e7c 3a6496 4e7cae 6896c4 8ab0d6 b0cce6 d6e6f4 f6fafe'))
KIT=[('k_ta','.',P_l['ta'],'cartilage'),('k_tb','.',P_l['tb'],'cartilage'),('k_gr','.',P_l['gr'],'x'),('k_kick','.',P_l['gr'],'x'),('k_door','.',P_l['teal'],'cartilage'),('k_hand','.',P_l['brass'],'cartilage'),('k_oven','.',P_l['steel'],'cartilage'),('k_glass','.',P_l['glass'],'x'),('k_knob','.',P_l['steel'],'cartilage'),('k_top','.',P_l['top'],'bone'),('k_towel','.',P_l['towel'],'bone'),('k_chair','.',P_l['wood'],'bone'),('k_bowl','.',P_l['bowl'],'cartilage'),('k_rice','.',P_l['rice'],'x')]
SCN=[('s_ring','.',P_l['plast'],'cartilage'),('s_glow','.',P_l['glow'],'x'),('s_foot','.',P_l['steel'],'cartilage'),('s_floor','.',P_l['mat'],'x'),('s_wall','.',P_l['mint'],'x'),('s_wains','.',P_l['mint'],'x'),('s_table','.',P_l['steel'],'cartilage'),('s_base','.',P_l['plast'],'cartilage'),('s_pillow','.',P_l['mat'],'bone')]
MAN=[('h_skinc','.',TAN,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',P_l['pj'],'bone'),('h_foot','.',TAN,'skin'),('h_shirt','.',P_l['must'],'bone')]
def mix(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def place(P,floor=0.,keep=None):
    """pose, then roll about his long axis (roll), lay him along yaw, rest him on the floor"""
    Q={k:v for k,v in P.items() if k not in('lay','at')};ro,ya,tilt=np.array(P['lay'],float);ax,az=np.array(P['at'],float)[:2];f=poser(Q);M=rot(0,ya,0)@rot(0,0,ro)@rot(-90+tilt,0,0)
    y=(f(SKN.vertices[::3],'h_skinc')@M.T);t=np.array([ax,floor-np.sort(y[:,1])[40]+.004,az])
    return (lambda v,n:f(v,n)@M.T+t if n[:2]=='h_' else v),(M,t,Q)
def paintface(d,W_,pain=1.,mouth=.6,open=0.):
    M,t,Q=W_;g=lambda k:np.array(Q.get(k,(0,0,0)),float);inv=lambda X,R,j:(X-j)@R+j
    X=(d['P'].astype(float)-t)@M;X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);sk0=nm[d['pid']]=='h_skinc';sk=sk0&(X[...,2]>.03)&(X[...,1]>.66)&(X[...,1]<.87);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];px=1/d['view']['s'];r=np.random.default_rng(5)
    n=r.random(x.shape);b=np.clip((.758-y)/.012,0,1)*np.clip((y-.668)/.012,0,1);b=np.where(np.abs(x)>.040,np.clip((.790-y)/.02,0,1)*np.clip((y-.668)/.012,0,1),b);b*=~((np.abs(x)<.024)&(y>.722)&(y<.7455));k=sk0&(z>0)&(y>.66)&(y<.80)&(n<b*.5);im[k]=np.clip(im[k]*.5+np.array([10,6,8]),0,255).astype(np.uint8)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.1,.55));n/=n.std();k=hr&(n>.75);im[k]=np.clip(im[k]*1.45+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    for s in(-1,1):
        e=(x-s*.0325)*s;q=y-.8095+e*-.05;k=sk&(np.abs(e)<.0165)&(np.abs(q+.001)<max(.0028,px*.6));im[k]=(34,12,14)
        yb=.0150+.004*(1-(e/.018)**2)-pain*(.0085*np.clip(.004-e,0,.02)/.02);k=sk&(np.abs(e)<.021)&(np.abs(q-yb)<max(.0032,px*.6));im[k]=(20,10,12)
    w=.0245;u=np.clip(1-(x/w)**2,0,1);k=sk&(np.abs(x)<w)&(np.abs(y-.734)<np.maximum(.003+.011*mouth*u**.5,px*.6));im[k]=(54,12,18)
    if mouth>.3:k&=(y>.735);im[k]=(232,222,210)
    return d
def warm(d,pool=(.05,0,.15)):
    X=d['P'].astype(float);im=d['im'].astype(float);D=lambda p,r:np.exp(-(((X-np.array(p))*np.array([1,.6,1]))**2).sum(-1)/(2*r*r))[...,None]
    g=np.array([.44,.45,.68])+D(pool,.78)*np.array([.86,.72,.36])+D((.23,.30,-1.0),.36)*np.array([.75,.36,.02]);nm=np.array(d['names']+['']);k=nm[d['pid']]=='k_glass';g=np.where(k[...,None],np.array([1.1,1.0,.9]),g);return np.clip(im*g,0,255).astype(np.uint8)
def cool(d):
    X=d['P'].astype(float);im=d['im'].astype(float);D=lambda p,r:np.exp(-(((X-np.array(p))*np.array([1,.8,.8]))**2).sum(-1)/(2*r*r))[...,None]
    g=np.array([.50,.60,.80])+D((0,.7,.2),.75)*np.array([.50,.48,.36]);nm=np.array(d['names']+['']);k=nm[d['pid']]=='s_glow';g=np.where(k[...,None],1.15,g);return np.clip(im*g,0,255).astype(np.uint8)
CK=dict(yaw=-16,pitch=45,ext=520/243.,cen=(.0,.10,-.10),w=300,h=520)
ARMF=dict(shL=(18,0,-6),elL=(-70,0,-40),shR=(-22,0,6),elR=(-84,58,0))
# his LEFT flank hurts: left hand presses the loin, right arm crosses to hold it
C0=dict(waist=(34,0,0),neck=(34,0,0),hipL=(-104,0,0),hipR=(-96,0,0),knL=(118,0,0),knR=(110,0,0),anL=(-20,0,0),anR=(-20,0,0),**ARMF)
