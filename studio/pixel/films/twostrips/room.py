"""the bay: bed, chair, door, monitor, all ray traced in one camera with him in it"""
from body import *
import time
def flat(m):v=np.asarray(m.vertices)[np.asarray(m.faces)].reshape(-1,3);return trimesh.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False)
BX=lambda x0,x1,y0,y1,z0,z1:flat(trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]))
def rbox(x0,x1,y0,y1,z0,z1,r,sub=3):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(sub):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
def cyl(a,b,r):return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=14)
def cat(*m):return trimesh.util.concatenate(list(m))
FL=-.86;MT=-.115;WZ=-1.42
def grid(f,nu,nv):
    V=[f(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
G={}
G['r_floor']=BX(-3,3,FL-.05,FL,-2.2,3)
DX0,DX1,DY1=.62,1.34,1.02
G['r_wall']=cat(BX(-3,DX0,.02,3.2,WZ-.05,WZ),BX(DX1,3,.02,3.2,WZ-.05,WZ),BX(DX0,DX1,DY1,3.2,WZ-.05,WZ))
G['r_dado']=cat(BX(-3,DX0,FL,-.02,WZ-.05,WZ),BX(DX1,3,FL,-.02,WZ-.05,WZ))
G['r_rail']=cat(BX(-3,DX0-.05,-.02,.035,WZ-.05,WZ+.025),BX(DX1+.05,3,-.02,.035,WZ-.05,WZ+.025),BX(-3,DX0-.05,FL,FL+.09,WZ-.05,WZ+.012),BX(DX1+.05,3,FL,FL+.09,WZ-.05,WZ+.012))
G['r_frame']=cat(BX(DX0-.05,DX0,FL,DY1+.05,WZ-.05,WZ+.03),BX(DX1,DX1+.05,FL,DY1+.05,WZ-.05,WZ+.03),BX(DX0-.05,DX1+.05,DY1,DY1+.05,WZ-.05,WZ+.03))
G['r_light']=BX(DX0-.4,DX1+.5,FL-.02,DY1+.1,WZ-.12,WZ-.10)
G['r_panel']=cat(rbox(-.50,.50,.46,.62,WZ,WZ+.05,.015),)
G['r_sock']=cat(*[BX(x,x+.055,.505,.575,WZ+.05,WZ+.062) for x in(-.48,-.38,.18,.28)])
MON=(-.22,.32,.80,1.20,WZ+.16)
G['r_mon']=cat(rbox(MON[0]-.035,MON[1]+.035,MON[2]-.05,MON[3]+.035,WZ+.04,WZ+.155,.02),BX(.02,.09,.6,.8,WZ,WZ+.06))
G['r_screen']=BX(MON[0],MON[1],MON[2],MON[3],WZ+.15,WZ+.16)
def cur(u,v):x=-.98+.03*np.sin(u*40)+.02*np.sin(u*17+1);return (x-.02*v*np.sin(u*22),lp_(FL+.10,1.9,v),lp_(WZ+.03,.55,u))
lp_=lambda a,b,k:a+(b-a)*k
G['r_curt']=grid(cur,170,16);G['r_crail']=cyl((-.98,1.92,WZ),(-.98,1.92,.75),.016)
W=.40
G['b_matt']=rbox(-W,W,MT-.12,MT,-1.02,1.02,.035,4)
G['b_sheet']=grid(lambda u,v:(lambda x,z:(x,MT+.016+.004*np.sin(x*31+z*17+2*np.sin(z*9))+.003*np.sin(z*46+x*9)-(.13*max(0,(abs(x)-W+.02)/.03) if abs(x)>W-.02 else 0),z))(lp_(-W-.01,W+.01,u),lp_(-.99,1.0,v)),70,150)
G['b_frame']=cat(rbox(-W+.02,W-.02,MT-.19,MT-.125,-1.0,1.0,.01,1),*[cyl((sx*.33,MT-.19,sz*.78),(sx*.33,FL+.11,sz*.78),.018) for sx in(-1,1) for sz in(-1,1)],cyl((-.33,FL+.2,-.78),(-.33,FL+.2,.78),.013),cyl((.33,FL+.2,-.78),(.33,FL+.2,.78),.013),cyl((-.33,FL+.2,.78),(.33,FL+.2,.78),.013))
G['b_wheel']=cat(*[trimesh.creation.cylinder(radius=.065,segment=[(sx*.33-.02,FL+.065,sz*.78),(sx*.33+.02,FL+.065,sz*.78)],sections=20) for sx in(-1,1) for sz in(-1,1)])
G['b_board']=cat(rbox(-W-.01,W+.01,MT-.18,MT+.26,-1.075,-1.03,.02,3),rbox(-W-.01,W+.01,MT-.18,MT+.05,1.03,1.065,.02,3))
def railm(sx):return cat(*[cyl((sx*(W+.035),MT-.10,z),(sx*(W+.035),MT+.10,z),.010) for z in np.linspace(-.62,-.02,5)],cyl((sx*(W+.035),MT+.10,-.68),(sx*(W+.035),MT+.10,.04),.014))
G['b_rail']=railm(-1)
def pill(u,v):
    x=lp_(-.29,.29,u);z=lp_(-.97,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);d=.022*np.exp(-((x/.12)**2+((z+.80)/.12)**2));return (x,MT+.012+.085*max(0,e)**.6-d*1.6+.004*np.sin(x*50+z*30),z)
G['b_pill']=grid(pill,60,40)
CX,CZ=.98,-.30
G['n_clip']=rbox(CX-.42,CX-.40,FL+.66,FL+.93,CZ-.10,CZ+.10,.006,2)
G['c_seat']=cat(rbox(CX-.20,CX+.24,FL+.36,FL+.42,CZ-.23,CZ+.23,.02,3),rbox(CX+.19,CX+.25,FL+.52,FL+.92,CZ-.22,CZ+.22,.02,3))
G['c_leg']=cat(*[cyl((CX+a,FL+.36,CZ+b),(CX+a+(.03 if a>0 else -.03),FL,CZ+b),.013) for a in(-.17,.21) for b in(-.2,.2)],*[cyl((CX+.22,FL+.38,CZ+b),(CX+.23,FL+.55,CZ+b),.012) for b in(-.18,.18)])
IV=(-.62,-.80)
G['i_pole']=cat(cyl((IV[0],FL+.05,IV[1]),(IV[0],1.22,IV[1]),.012),cyl((IV[0]-.09,1.22,IV[1]),(IV[0]+.09,1.22,IV[1]),.009),cyl((IV[0]-.2,FL+.04,IV[1]),(IV[0]+.2,FL+.04,IV[1]),.013),cyl((IV[0],FL+.04,IV[1]-.2),(IV[0],FL+.04,IV[1]+.2),.013))
G['i_bag']=rbox(IV[0]+.02,IV[0]+.15,.86,1.13,IV[1]-.025,IV[1]+.025,.02,3)
import organ as O
tors=lambda c:~isarm(c)
_q=np.array([CX-.41,FL+.8,CZ]);_c=G['n_clip'];_c.vertices=(_c.vertices-_q)@rot(0,0,-50).T+_q+np.array([.03,-.04,.02])
for k,m in G.items():O._C[k]=[(k,m)]
O._C['h_shirt']=[('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>.0)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.0175,5))]
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.50)|(isarm(c)),0.))]
# scrubs: loose top, cap, mask
O._C['h_scrub']=[('h_scrub',shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.625-.09*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.07))),.017,6))]
_h=O._C['h_hair'][0][1];_n=_h.vertices-np.array([0,.80,-.01]);_n/=np.linalg.norm(_n,axis=1,keepdims=True)
O._C['h_haircap']=[('h_haircap',shell(lambda c:(c[:,1]>.815+.35*np.clip(c[:,2]+.02,0,1)-.10*(c[:,2]<-.03))&~((c[:,2]>.06)&(c[:,1]<.862)),.012,8))]
P_l=dict(wall=hx('10202a 183038 20424a 2a565c 366c6e 468280 5a9892 74b0a6 94c8bc b8dcd0 dcf0e6'),dado=hx('0c1420 121e2e 1a2c40 243c54 304e68 3e627e 507892 6a92aa 8aaec2 aecada d4e6ee'),floor=hx('14121c 201c2a 2e283a 3e364a 50465a 64586a 7a6c7c 948692 b0a2ac cabec6 e6dee2'),
 steel=hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff'),plast=hx('20242e 363c48 525a66 707a86 909aa4 aeb6be c8ced4 dee2e6 eef0f2 f8fafa ffffff'),sheet=hx('28344c 3c4c68 566a88 7488a4 92a4bc aebed0 c8d4e2 dce6ee ecf2f8 f8fbfe ffffff'),pill=hx('384258 505c76 6e7c96 8e9cb4 acb8cc c6d0de dbe2ec eaeff5 f5f8fb ffffff ffffff'),
 curt=hx('1c0c26 2e143a 441f50 5c2c66 763c7c 905092 aa68a6 c284ba d8a4ce ead0e2 f8e8f4'),chair=hx('2a1006 461c0a 682c0e 8c3e14 b0541c d06c28 e8883c f6a65c fcc488 fee2bc ffffff'),
 tee=hx('2c0a0c 481214 681c1c 8a2a24 aa3c2e c6523c da6e50 ea906e f4b294 fcd4be fff0e6'),jog=hx('0c1016 151b24 202834 2e3846 3e4a5a 505e70 667488 808ea0 9eaaba c0cad4 e2e8ee'),sock=hx('30343c 4a505a 686e78 888e96 a6abb2 c0c4ca d6d9dd e8eaec f6f6f8 ffffff ffffff'),
 scrub=hx('061432 0a2050 10306e 18448e 225aac 3074c6 4890d8 6cace6 96c8f0 c4e2f8 ecf8ff'))
ROOM=[('r_floor','.',P_l['floor'],'x'),('r_wall','.',P_l['wall'],'x'),('r_dado','.',P_l['dado'],'x'),('r_rail','.',P_l['plast'],'x'),('r_frame','.',P_l['steel'],'x'),('r_light','.',P_l['plast'],'x'),('r_panel','.',P_l['plast'],'x'),('r_sock','.',P_l['steel'],'x'),('r_mon','.',P_l['jog'],'cartilage'),('r_screen','.',P_l['jog'],'x'),('r_curt','.',P_l['curt'],'bone'),('r_crail','.',P_l['steel'],'x'),
 ('b_matt','.',P_l['jog'],'x'),('b_sheet','.',P_l['sheet'],'bone'),('b_frame','.',P_l['steel'],'cartilage'),('b_wheel','.',P_l['jog'],'cartilage'),('b_board','.',P_l['chair'],'cartilage'),('b_rail','.',P_l['steel'],'cartilage'),('b_pill','.',P_l['pill'],'bone'),('c_seat','.',P_l['chair'],'cartilage'),('c_leg','.',P_l['steel'],'cartilage'),('i_pole','.',P_l['steel'],'cartilage'),('i_bag','.',P_l['sheet'],'cartilage')]
SKN_=P_['skin'];HR_=HAIR
MAN=[('h_skinc','.',SKN_,'skin'),('h_hair','.',HR_,'skin'),('h_brow','.',HR_,'x'),('h_trou','.',P_l['jog'],'bone'),('h_boot','.',P_l['sock'],'bone'),('h_shirt','.',P_l['tee'],'bone')]
NUR=[('h_skinc','.',TAN,'skin'),('h_trou','.',P_l['scrub'],'bone'),('h_boot','.',P_l['plast'],'bone'),('h_scrub','.',P_l['scrub'],'bone'),('h_haircap','.',P_l['scrub'],'bone'),('h_brow','.',HR_,'x')]
def mix(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def paint(d,P,open=1.,mouth=0.,brow=0.,pale=0.,beard=True):
    """eyes, beard and mouth from rest-pose head coordinates; open 0..1, mouth 0..1, brow = anger 0..1"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);sk0=nm[d['pid']]=='h_skinc';sk=sk0&(X[...,2]>.03)&(X[...,1]>.66)&(X[...,1]<.87);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];px=1/d['view']['s'];r=np.random.default_rng(5)
    if beard:
        n=r.random(x.shape);b=np.clip((.758-y)/.012,0,1)*np.clip((y-.684-.02*(z<.05))/.012,0,1);b=np.where(np.abs(x)>.040,np.clip((.800-y)/.02,0,1)*np.clip((y-.684-.02*(z<.05))/.012,0,1),b);b*=~((np.abs(x)<.026)&(y>.722)&(y<.7475));b*=1-.75*((np.abs(x)<.03)&(y>.7475)&(np.abs(x)<.004));k=sk0&(z>.0)&(z<.104)&(y>.66)&(y<.81)&(n<b*1.25-.08);im[k]=np.clip(im[k]*np.array([.24,.21,.23])+np.array([8,5,6]),0,255).astype(np.uint8)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.1,.55));n/=n.std();k=hr&(n>.75);im[k]=np.clip(im[k]*1.45+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    if pale>0:
        k=sk0;q=(im@np.array([.3,.59,.11]))[...,None]*np.array([.94,.98,1.02]);im[k]=np.clip(im*(1-pale)+q*pale,0,255).astype(np.uint8)[k]
    big=px<.0027
    for s in(-1,1):
        e=(x-s*.0325)*s;q=y-.8095+e*-.05
        if not big:
            k=sk&(np.abs(e)<.012)&(np.abs(q)<max(.0032,px*.55));im[k]=(34,16,16)
            continue
        u=np.clip(1-(e/.0158)**2,0,1);h=.0085*u**.7*max(open,.001);lo=-.0052*u**.8
        if open>.08:
            op=sk&(np.abs(e)<.0158)&(q<lo+h*1.45)&(q>lo);im[op]=(236,226,218);ir=op&(np.abs(e+.001)<.0066);im[ir]=(70,38,20);im[ir&(np.abs(e+.001)<.0030)]=(10,6,8);im[ir&(np.abs(e+.0035)<.0014)&(np.abs(q-.002)<.0016)]=(255,250,240);t=lo+h*1.45
        else:t=lo+.001
        k=sk&(np.abs(e)<.0165)&(q>=t-px*.2)&(q<t+max(.0026,px*.9));im[k]=(30,10,12)
        k=sk&(np.abs(e)<.0135)&(np.abs(q-t-.0062)<max(.0010,px*.4));im[k]=(im[k]*.66).astype(np.uint8)
        yb=.0165+.004*(1-(e/.018)**2)-brow*(.0065*np.clip(.004-e,0,.02)/.02)*1.;k=sk&(np.abs(e)<.021)&(np.abs(q-yb)<.0030);im[k]=(24,12,14)
    if big:
        w=.0245;u=np.clip(1-(x/w)**2,0,1);q=y-.7345;op_=.0135*mouth*u**.6;up=.0055*u;lo=.0080*u
        k=sk&(q<up)&(q>-lo-op_);im[k]=(176,92,82);k=sk&(q<.0006)&(q>-op_-.0006)&(np.abs(x)<w*1.02);im[k]=(44,10,16)
        if mouth>.3:k=sk&(q<-.0002)&(q>-.0045)&(np.abs(x)<w*.8);im[k]=(240,232,220)
        for s in(-1,1):k=sk&(((x-s*.0085)/.0046)**2+((y-.7575)/.0025)**2<1);im[k]=(70,26,24)
    else:k=sk&(np.abs(x)<.020)&(np.abs(y-.736)<max(.003+.010*mouth,px*.5));im[k]=(70,20,24)
    return d
CW=dict(yaw=27,pitch=21,ext=520/152.,cen=(.30,.14,-.30),w=300,h=520)      # the whole bay
CC=dict(yaw=27,pitch=16,ext=520/405.,cen=(.06,.31,-.36),w=300,h=520)       # close on him
A0=dict(shL=(2,0,-15),shR=(2,0,15),elL=(-10,0,0),elR=(-10,0,0))
LY=dict(A0,rroot=(-90,0,0),neck=(12,0,0),root=(0,0,0))
S1=dict(A0,rroot=(-74,0,0),hipL=(-16,0,0),hipR=(-16,0,0),waist=(30,0,0),neck=(30,0,2),shL=(26,0,-16),shR=(26,0,16),elL=(-46,0,0),elR=(-46,0,0))
SI=dict(rroot=(-58,0,0),hipL=(-44,0,-5),hipR=(-40,0,5),knL=(24,0,0),knR=(16,0,0),waist=(58,0,0),neck=(-6,0,0),shL=(14,0,-11),shR=(14,0,11),elL=(-20,0,0),elR=(-20,0,0))
SI2=dict(SI,waist=(63,0,1),neck=(2,0,-3))
AN=dict(SI,waist=(66,0,-2),neck=(0,0,4),shR=(-62,0,24),elR=(-52,0,0),shL=(14,0,-22))
AN2=dict(AN,shR=(-48,0,30),elR=(-78,0,0),neck=(6,0,-5))
SLP=dict(SI,waist=(40,0,5),neck=(34,0,9),shL=(6,0,-16),shR=(8,0,18),elL=(-14,0,0),elR=(-14,0,0))
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(mix(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
def chest(P,k):
    f=poser(P)
    def g(v,n):
        if n[:2]!='h_':return v
        v=v.copy()
        if n in('h_skinc','h_shirt'):
            w=np.exp(-((v[:,1]-.40)/.15)**2)*(~isarm(v))*np.clip(v[:,2]*12+.5,0,1);v[:,2]+=.020*k*w
        return f(v,n)
    return g
def light(d,mode):
    """mode day / dim: relight from world position"""
    X=d['P'].astype(float);im=d['im'].astype(float);D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    door=np.array([.98,-.2,WZ+.1]);sp=np.clip(1.25-np.linalg.norm((X-door)*np.array([1,.45,.55]),axis=-1)/1.5,0,1)[...,None]
    lamp=D((-.05,.7,-1.2),.75)+.6*D((0,.2,-.6),.5)
    if mode=='day':g=np.array([.86,.92,1.0])+lamp*np.array([.42,.36,.22])+sp*np.array([.34,.22,.04])
    else:g=np.array([.30,.36,.60])+lamp*np.array([.10,.22,.26])+sp*np.array([.10,.06,.02])
    return np.clip(im*g,0,255).astype(np.uint8)
def cam(L,P,cm,k=0.,aon=16,**f):
    d=sprite(L,deform=chest(P,k) if P else None,aol=.10,aon=aon,**cm)
    nu=any(q[0]=='h_scrub' for q in L)
    if P:paint(d,P,**dict(f,beard=not nu))
    return d
def pack(d,cm,li=True):
    v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99;nm=d['names'];pid=d['pid'].astype(np.int8)
    return dict(day=light(d,'day'),dim=light(d,'dim'),m=d['m'],z=z,pid=pid,names=nm,view=v) if li else dict(im=d['im'],m=d['m'],z=z,view=v)
