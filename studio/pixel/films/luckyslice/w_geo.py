"""the trauma bay: two trolleys, two men, swing doors, medics; one camera family, everything ray traced"""
from w_body import *
import time,pickle
import organ as O
flat=lambda m:(lambda v:trimesh.Trimesh(v,np.arange(len(v)).reshape(-1,3),process=False))(np.asarray(m.vertices)[np.asarray(m.faces)].reshape(-1,3))
BX=lambda x0,x1,y0,y1,z0,z1:flat(trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]]))
def rbox(x0,x1,y0,y1,z0,z1,r,sub=3):
    m=trimesh.creation.box(bounds=[[x0,y0,z0],[x1,y1,z1]])
    for _ in range(sub):m=m.subdivide()
    c=np.array([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]);h=np.array([x1-x0,y1-y0,z1-z0])/2;v=m.vertices-c;i=np.clip(v,-(h-r),h-r);d=v-i;n=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;return trimesh.Trimesh(c+i+d/n*r,m.faces,process=False)
cyl=lambda a,b,r,s=12:trimesh.creation.cylinder(radius=r,segment=[a,b],sections=s)
cat=lambda *m:trimesh.util.concatenate(list(m))
lp_=lambda a,b,k:a+(b-a)*k
def grid(f,nu,nv):
    V=[f(i/(nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];F=[]
    for i in range(nu-1):
        for j in range(nv-1):a=i*nv+j;F+=[[a,a+1,a+nv],[a+1,a+nv+1,a+nv]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
FL=-.88;MT=-.115;WZ=-1.75;SX=.41;BW=.31;HZ=-.16      # floor, mattress top, wall z, trolley offset, half width, backrest hinge
G={}
G['r_floor']=BX(-3,3,FL-.05,FL,-3.6,3.4)
DW=.86;DH=1.20
G['r_wall']=cat(BX(-3,-DW,.10,3.4,WZ-.06,WZ),BX(DW,3,.10,3.4,WZ-.06,WZ),BX(-DW,DW,DH,3.4,WZ-.06,WZ))
G['r_dado']=cat(BX(-3,-DW,FL,.06,WZ-.06,WZ),BX(DW,3,FL,.06,WZ-.06,WZ))
G['r_rail']=cat(BX(-3,-DW-.05,.04,.12,WZ-.05,WZ+.03),BX(DW+.05,3,.04,.12,WZ-.05,WZ+.03))
G['r_frame']=cat(BX(-DW-.05,-DW,FL,DH+.05,WZ-.06,WZ+.04),BX(DW,DW+.05,FL,DH+.05,WZ-.06,WZ+.04),BX(-DW-.05,DW+.05,DH,DH+.06,WZ-.06,WZ+.04))
G['r_sign']=rbox(-.42,.42,DH+.14,DH+.36,WZ,WZ+.05,.015,2)
G['r_out']=BX(-DW-.6,DW+.6,FL-.02,DH+.2,WZ-1.7,WZ-1.68)
def doors(a):
    """two leaves swinging into the room by angle a (deg)"""
    o=[]
    for s in(-1,1):
        leaf=[rbox(-DW+.01,-.005,FL+.02,DH-.01,WZ-.03,WZ+.02,.008,2)];win=BX(-.40,-.12,.30,.95,WZ-.034,WZ+.026);kick=BX(-DW+.05,-.04,FL+.05,FL+.32,WZ-.034,WZ+.026);push=BX(-.34,-.06,.05,.16,WZ-.034,WZ+.034)
        R=rot(0,-a,0);h=np.array([-DW,0,WZ])
        for m in leaf+[win,kick,push]:
            v=(np.asarray(m.vertices)-h)@R.T+h;v=v*[1 if s<0 else -1,1,1];m.vertices=v
        o.append((leaf[0],win,cat(kick,push)))
    G2=dict(d_leaf=cat(o[0][0],o[1][0]),d_win=cat(o[0][1],o[1][1]),d_kick=cat(o[0][2],o[1][2]))
    for k,m in G2.items():O._C[k]=[(k,m)]
# trolley in its own frame (centre x=0)
def trolley(back):
    """back = degrees the head end is raised"""
    R=rot(back,0,0);h=np.array([0,MT-.02,HZ]);T=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-h)@R.T+h,m.faces,process=False);P={}
    P['t_matt']=cat(rbox(-BW,BW,MT-.09,MT,HZ+.005,.96,.03,4),T(rbox(-BW,BW,MT-.09,MT,-.99,HZ-.005,.03,4)))
    P['t_sheet']=grid(lambda u,v:(lambda x,z:(x,MT+.010+.004*np.sin(x*37+z*15+2*np.sin(z*9))+.003*np.sin(z*46+x*9),z))(lp_(-BW+.015,BW-.015,u),lp_(HZ+.02,.94,v)),50,90)
    P['t_sheet']=cat(P['t_sheet'],T(grid(lambda u,v:(lambda x,z:(x,MT+.010+.004*np.sin(x*31+z*17),z))(lp_(-BW+.015,BW-.015,u),lp_(-.97,HZ-.0,v)),50,70)))
    def pill(u,v):x=lp_(-.23,.23,u);z=lp_(-.97,-.70,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);d=.022*np.exp(-((x/.12)**2+((z+.82)/.12)**2));return (x,MT+.012+.075*max(0,e)**.6-d*1.6,z)
    P['t_pill']=T(grid(pill,46,30))
    P['t_frame']=cat(rbox(-BW+.02,BW-.02,MT-.15,MT-.095,-.95,.95,.01,1),*[cyl((sx*.24,MT-.14,sz*.55),(sx*.24,FL+.14,sz*.72),.02) for sx in(-1,1) for sz in(-1,1)],rbox(-.20,.20,FL+.24,FL+.32,-.70,.70,.02,2),*[cyl((sx*.24,FL+.16,-.74),(sx*.24,FL+.16,.74),.016) for sx in(-1,1)],
        cyl((-.24,MT-.06,.99),(.24,MT-.06,.99),.014),*[cyl((sx*.24,MT-.12,.93),(sx*.24,MT-.06,.99),.012) for sx in(-1,1)])
    P['t_wheel']=cat(*[trimesh.creation.cylinder(radius=.075,segment=[(sx*.25-.02,FL+.075,sz*.72),(sx*.25+.02,FL+.075,sz*.72)],sections=20) for sx in(-1,1) for sz in(-1,1)])
    P['t_rail']=cat(*[cat(*[cyl((sx*(BW+.03),MT-.10,z),(sx*(BW+.03),MT+.12,z),.009) for z in np.linspace(-.12,.42,5)],cyl((sx*(BW+.03),MT+.12,-.15),(sx*(BW+.03),MT+.12,.45),.014)) for sx in(-1,1)])
    return P
for k,m in G.items():O._C[k]=[(k,m)]
tors=lambda c:~isarm(c)
def shirt(y0,off=.0165,arm=.36):return shell(lambda c:(isarm(c)&(c[:,1]>arm))|(tors(c)&(c[:,1]>y0)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),off,5)
O._C['h_shirt']=[('h_shirt',shirt(.0))]
O._C['h_scrub']=[('h_scrub',shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.668-.05*np.clip(c[:,2]/.08,0,1)*(np.abs(c[:,0])<.07))),.015,5))]
O._C['h_mask']=[('h_mask',shell(lambda c:(c[:,1]>.695)&(c[:,1]<.782-.25*np.abs(c[:,0]))&(c[:,2]>.030)&(np.abs(c[:,0])<.066),.0075,3))]
O._C['h_apron']=[('h_apron',shell(lambda c:tors(c)&(c[:,1]>.02)&(c[:,1]<.55)&(c[:,2]>-.02),.028,6))]
O._C['h_haircap']=[('h_haircap',shell(lambda c:(c[:,1]>.815+.35*np.clip(c[:,2]+.02,0,1)-.10*(c[:,2]<-.03))&~((c[:,2]>.06)&(c[:,1]<.862)),.012,8))]
_ax=np.array([.11,-.24,0]);_ax/=np.linalg.norm(_ax)
O._C['h_glove']=[('h_glove',shell(lambda c:isarm(c)&(((np.abs(c[:,0])-.295)*_ax[0]+(c[:,1]-.31)*_ax[1])>.21),.0035,1))]
P_l=dict(floor=hx('0c1420 141e2e 1d2a3e 28384e 344860 425a74 547089 6c889e 8ca6b6 b4c8d2 dce8ec'),wall=hx('0e1a2c 16283e 1e3850 284a64 345e7a 447490 5a8ca6 78a6bc 9cc0d0 c4dce6 e8f4f8'),dado=hx('10142a 181e3a 222a4e 2c3864 38487c 465a94 5a70aa 768cc0 9aaed4 c4d2e8 e8f0fa'),
 steel=hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff'),plast=hx('20242e 363c48 525a66 707a86 909aa4 aeb6be c8ced4 dee2e6 eef0f2 f8fafa ffffff'),sheet=hx('28344c 3c4c68 566a88 7488a4 92a4bc aebed0 c8d4e2 dce6ee ecf2f8 f8fbfe ffffff'),pill=hx('384258 505c76 6e7c96 8e9cb4 acb8cc c6d0de dbe2ec eaeff5 f5f8fb ffffff ffffff'),
 matt=hx('1a0c08 30160c 4c2210 6e3014 924018 b4541e d06c2a e68a42 f4ac68 fcd09c fff0d8'),door=hx('2a1206 44200a 643210 86481a a66026 c27a38 d8944e e8b06e f4ca94 fce2bc fff4e0'),red=hx('30040a 540812 80101c a81a26 cc2c32 e64844 f46e60 fa9a86 fcc4b4 fee4da ffffff'),
 yel=hx('3a1c02 603206 8c500a b67210 d8941a f0b42c fcce4c ffe07a fff0ae fffadc ffffff'),blu=hx('0c1420 14202e 1e2e40 2a3e54 384f68 48627c 5c7892 7690a8 98aebe c0ced8 e6eef2'),jog=hx('0a0e18 121828 1c243a 28324c 364260 465476 5a6a8c 7484a2 96a4bc c0cad8 e6ecf2'),kha=hx('1a140c 2c2214 42341e 5a482c 74603c 8e784e a89266 c0ac82 d6c6a2 eae0c6 faf6e8'),sock=hx('30343c 4a505a 686e78 888e96 a6abb2 c0c4ca d6d9dd e8eaec f6f6f8 ffffff ffffff'),
 scrub=hx('04201c 083630 0e4e46 14685e 1c8478 2aa092 46baaa 72d0c0 a4e4d8 d2f4ee f4fffc'),glove=hx('0a1444 122066 1c308c 2a48b4 3e66d4 5c88ea 82aaf6 aacafc cfe2ff ecf5ff ffffff'),apr=hx('3a0a1c 5c1230 821e46 a62e5e c44878 da6a92 ea90ae f4b4c8 fad4e0 fdecf2 ffffff'),black=hx('060608 0c0c12 14141c 1e1e28 2a2a36 383846 4a4a58 62626e 80808a a4a4aa d0d0d4'))
ROOM=[('r_floor','.',P_l['floor'],'x'),('r_wall','.',P_l['wall'],'x'),('r_dado','.',P_l['dado'],'x'),('r_rail','.',P_l['plast'],'x'),('r_frame','.',P_l['steel'],'x'),('r_sign','.',P_l['red'],'x'),('r_out','.',P_l['plast'],'x'),('d_leaf','.',P_l['door'],'x'),('d_win','.',P_l['yel'],'x'),('d_kick','.',P_l['steel'],'x')]
TROL=lambda k:[(k+'_matt','.',P_l['matt'],'x'),(k+'_sheet','.',P_l['sheet'],'bone'),(k+'_pill','.',P_l['pill'],'bone'),(k+'_frame','.',P_l['steel'],'cartilage'),(k+'_wheel','.',P_l['black'],'cartilage'),(k+'_rail','.',P_l['steel'],'cartilage')]
for k,b in(('tl',42),('tq',0)):
    for n,m in trolley(b).items():O._C[k+n[1:]]=[(k+n[1:],m)]
LSK=TAN;QSK=P_['skin'];BRN=hx('0a0604 140c08 20140e 2e1e14 3e2a1c 503826 644a34 7c6048 98806a b8a494 dcd0c6')
LOUD=[('h_skinc','.',LSK,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',P_l['jog'],'bone'),('h_boot','.',P_l['black'],'bone'),('h_shirt','.',P_l['yel'],'bone')]
QUIET=[('h_skinc','.',QSK,'skin'),('h_hair','.',BRN,'skin'),('h_brow','.',BRN,'x'),('h_trou','.',P_l['kha'],'bone'),('h_boot','.',P_l['black'],'bone'),('h_shirt','.',P_l['blu'],'bone')]
MED=lambda sk=LSK,pal='scrub':[('h_skinc','.',sk,'skin'),('h_glove','.',P_l['glove'],'skin'),('h_trou','.',P_l[pal],'bone'),('h_boot','.',P_l['plast'],'bone'),('h_scrub','.',P_l[pal],'bone'),('h_haircap','.',P_l[pal],'bone'),('h_mask','.',P_l['sheet'],'bone'),('h_brow','.',HAIR,'x')]
def mix(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(mix(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
def deff(P,k=0.,off=(0,0,0)):
    f=poser(P);off=np.array(off,float)
    def g(v,n):
        if n[:2]=='h_':
            if k and n in('h_skinc','h_shirt'):
                v=v.copy();w=np.exp(-((v[:,1]-.40)/.15)**2)*(~isarm(v))*np.clip(v[:,2]*12+.5,0,1);v[:,2]+=.020*k*w
            return f(v,n)+off
        if n[:2] in('tl','tq'):return v+off
        return v
    return g
def paint(d,P,off=(0,0,0),open=1.,mouth=0.,brow=0.,pale=0.,beard=False,lips=None):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float)-np.array(off);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);hc=poser(P)(np.array([[0,.765,.01]]),'h_hair')[0]+np.array(off);sk0=(nm[d['pid']]=='h_skinc');near=np.linalg.norm(d['P']-hc,axis=-1)<.155;sk=sk0&near&(X[...,2]>.03)&(X[...,1]>.66)&(X[...,1]<.87);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];px=1/d['view']['s'];r=np.random.default_rng(5)
    if beard:
        n=r.random(x.shape);b=np.clip((.758-y)/.012,0,1)*np.clip((y-.668)/.012,0,1);b=np.where(np.abs(x)>.040,np.clip((.800-y)/.02,0,1)*np.clip((y-.668)/.012,0,1),b);b*=~((np.abs(x)<.026)&(y>.722-.02*mouth)&(y<.7475));k=sk0&near&(z>.0)&(y>.66)&(y<.81)&(n<b*.9);im[k]=np.clip(im[k]*np.array([.24,.20,.22])+np.array([8,5,6]),0,255).astype(np.uint8)
    hr=nm[d['pid']]=='h_hair';n=gaussian_filter(r.standard_normal(hr.shape),(1.1,.55));n/=n.std();k=hr&(n>.75);im[k]=np.clip(im[k]*1.45+10,0,255).astype(np.uint8);k=hr&(n<-.8);im[k]=(im[k]*.55).astype(np.uint8)
    if pale>0:k=sk0;q=(im@np.array([.3,.59,.11]))[...,None]*np.array([.70,.80,.88]);im[k]=np.clip(im*(1-pale)+q*pale,0,255).astype(np.uint8)[k]
    for s in(-1,1):
        e=(x-s*.0325)*s;q=y-.8095+e*-.05;u=np.clip(1-(e/.0158)**2,0,1);h=.0085*u**.7*max(open,.001);lo=-.0052*u**.8
        if open>.08:
            op=sk&(np.abs(e)<.0158)&(q<lo+h*1.45)&(q>lo);im[op]=(240,232,224);ir=op&(np.abs(e+.001)<max(.0050,px*.7));im[ir]=(40,20,12);t=lo+h*1.45
        else:t=lo+.001
        k=sk&(np.abs(e)<.0165)&(q>=t-px*.3)&(q<t+max(.0028,px*.9));im[k]=(30,10,12)
        yb=.0165+.004*(1-(e/.018)**2)-brow*(.0065*np.clip(.004-e,0,.02)/.02);k=sk&(np.abs(e)<.021)&(np.abs(q-yb)<max(.0030,px*.5));im[k]=(24,12,14)
    w=.0245+.004*mouth;u=np.clip(1-(x/w)**2,0,1);q=y-.7345;op_=.030*mouth*u**.6;up=.0062*u+.006*mouth*u;lo=.0085*u
    k=sk&(q<up)&(q>-lo-op_);im[k]=(176,92,82) if lips is None else lips;k=sk&(q<max(.0006,px*.3)+.004*mouth)&(q>-op_-max(.0006,px*.3))&(np.abs(x)<w*1.02);im[k]=(44,8,14)
    if mouth>9:k=sk&(q<.004*mouth)&(q>-.0050)&(np.abs(x)<w*.45);im[k]=(250,244,234)
    for s in(-1,1):k=sk&(((x-s*.0085)/.0046)**2+((y-.7575)/.0028)**2<1);im[k]=(70,26,24)
    return d
def posed(P,q,off=(0,0,0),n='h_trou'):return poser(P)(np.atleast_2d(np.asarray(q,float)),n)[0]+np.array(off)
RT=np.array([.105,-.20,.075])     # right-in-picture thigh, front, rest position (x>0 = his left)
def wound(d,P,off,kind,rest=(-.13,-.31,.09),r=.075):
    """clean stylised tear in the trouser: kind 'cut' | 'pour' | 'dress'"""
    c=posed(P,rest,off);ax=posed(P,np.array(rest)+[0,-.1,0],off)-c;ax/=np.linalg.norm(ax);bx=posed(P,np.array(rest)+[.1,0,0],off)-c;bx/=np.linalg.norm(bx)
    nm=np.array(d['names']+['']);k0=nm[d['pid']]=='h_trou';V=d['P']-c;a=V@ax;b=V@bx;R=np.linalg.norm(V,axis=-1);im=d['im'];h,w=R.shape;nz=vn(d['P'].astype(float),40,3);l=(im@np.array([.3,.59,.11]))/255.;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    q=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*.8),0,len(p)-1).astype(int)]
    u_,w_=a*.94+b*.34,b*.94-a*.34;st=k0&(np.hypot(u_*.72,w_*1.45)<r*(1+.22*nz)*(1.5 if kind=='pour' else 1));im[st]=q(l*1.1+.08,hx('1e040a 380810 580c16 7c121c 9c1c24 b42c30 cc4a48'))[st]
    if kind=='dress':
        g=k0&(np.abs(a)<.085)&(b<.098)&(b>-.2);im[g]=q(.42+.5*l+.07*np.sin(a*330+b*60),P_l['sheet'][2:])[g];g=k0&(np.abs(np.abs(a)-.085)<.006)&(b<.098)&(b>-.2);im[g]=(70,84,110);return c
    sl=k0&(np.abs(w_+.006*np.sin(u_*70))<.019*np.clip(1-(u_/.078)**2,0,1)**.8);im[sl]=q(.35+.4*l+.12*nz,hx('2a0410 4e0814 780e1c 9c1a24 bc2e30 dc5a4c'))[sl]
    e=cv2.dilate(sl.astype(np.uint8),np.ones((3,3)))>0;e&=~sl&k0;im[e]=(20,6,14);return c
def light(d,mode='day'):
    X=d['P'].astype(float);im=d['im'].astype(float);D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    lamp=D((0,.4,-.2),.95);amb=np.clip(1.2-np.linalg.norm((X-np.array([0,-.3,WZ]))*np.array([.8,.4,.8]),axis=-1)/1.3,0,1)[...,None]
    g=np.array([.70,.78,.92])+lamp*np.array([.48,.42,.30])+amb*np.array([.34,.16,-.06])
    return np.clip(im*g,0,255).astype(np.uint8)
PIT=40;YAW=-7
CW=dict(yaw=YAW,pitch=PIT,ext=520/156.,cen=(.0,.10,-.42),w=300,h=520)     # both trolleys and the doors
CH=dict(yaw=YAW,pitch=PIT,ext=520/214.,cen=(.0,.12,-.42),w=300,h=520)     # hook
def ren(L,P,cm,off=(0,0,0),k=0.,wnd=None,aon=14,li=True,**f):
    d=sprite(L,deform=deff(P,k,off) if P is not None else None,aol=.10,aon=aon,**cm)
    if P is not None and any(q[0]=='h_shirt' for q in L):paint(d,P,off,**f)
    elif P is not None:
        paint(d,P,off,open=1.);nm=np.array(d['names']+['']);X=d['P']-np.array(off)     # mask over nose and mouth
    if wnd:wound(d,P,off,wnd)
    v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99
    return mend(dict(im=light(d) if li else d['im'],m=d['m'],z=z,pid=d['pid'].astype(np.int8),names=d['names'],view=v,P=d['P']))
# poses
LY=dict(rroot=(-90,0,0),neck=(10,0,0),shL=(3,0,-17),shR=(3,0,17),elL=(-8,0,0),elR=(-8,0,0))
LQ=dict(LY,neck=(-4,14,0),shR=(6,0,13),shL=(2,0,-21),hipL=(0,0,4),hipR=(0,0,-3),anL=(0,30,0),anR=(0,-30,0))
SC=dict(rroot=(-90,0,0),waist=(45,0,0),neck=(6,0,0),hipL=(-6,0,-3),knL=(10,0,0),hipR=(-22,0,3),knR=(36,0,0),shR=(-34,0,-2),elR=(-24,0,0),shL=(-96,0,-26),elL=(-46,0,0))
SC2=dict(SC,waist=(53,0,-3),neck=(-8,0,-5),shL=(-108,0,-8),elL=(-70,0,0),hipL=(-18,0,-3),knL=(30,0,0),shR=(-28,0,-2),elR=(-30,0,0))
def show_(L,f):
    o=[]
    for d in L:a=d['im'].copy();a[~d['m']]=(13,17,25);o.append(a)
    cv2.imwrite(f,cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
def comp(*L):
    a=L[0]['im'].copy();z=L[0]['z'].copy()
    for d in L[1:]:m=d['m']&(d['z']>z);a[m]=d['im'][m];z[m]=d['z'][m]
    return dict(im=a,m=np.ones(a.shape[:2],bool),z=z)
def mend(d,base='h_trou',by='h_shirt',mx=140):
    nm=list(d['names'])
    if base not in nm or by not in nm:return d
    k=(d['pid']==nm.index(base)).astype(np.uint8);sh=(d['pid']==nm.index(by)).astype(np.uint8);n,l,s_,_=cv2.connectedComponentsWithStats(k)
    mx=max(60,.0040*d['view']['s']**2)
    for i in range(1,n):
        c=(l==i).astype(np.uint8);ring=(cv2.dilate(c,np.ones((3,3),np.uint8))>0)&(c==0)
        if s_[i,4]<mx and sh[ring].mean()>.5:
            m=cv2.dilate(c,np.ones((3,3),np.uint8))>0;ys,xs=np.nonzero(sh);yy,xx=np.nonzero(m);r=np.random.default_rng(i);j=[int(r.choice(np.argsort((ys-a)**2+(xs-b)**2+9999*m[ys,xs])[:25])) for a,b in zip(yy,xx)];d['im'][yy,xx]=d['im'][ys[j],xs[j]]
    return d
def dump(n,o):pickle.dump(o,open(HERE+'a/'+n+'.pkl','wb'));print(n,flush=True)

HOLD=lambda x,z=-1.36,w=44,a=-70,i=-37:dict(root=(x,FL+.92,z),waist=(w,0,0),neck=(18,0,0),shL=(a,i,0),shR=(a,-i,0),elL=(-4,0,0),elR=(-4,0,0))
def LEAN(x,z,yaw,w=34,a=-60,e=-20,i=-30,nk=16):return dict(root=(x,FL+.92,z),rroot=(0,yaw,0),waist=(w,0,0),neck=(nk,0,0),shL=(a,i,0),shR=(a,-i,0),elL=(e,0,0),elR=(e,0,0))
CC=dict(yaw=YAW,pitch=52,ext=520/430.,cen=(SX,.10,-.66),w=300,h=520)     # close on the quiet head
CT=dict(yaw=YAW,pitch=50,ext=520/560.,cen=(-SX-.12,.0,.22),w=300,h=520)   # the thigh

def roomfx(d,li=True):
    """floor tiles, wet forecourt behind the doors, sign"""
    X=d['P'].astype(float);nm=list(d['names'])+[''];k=d['pid']==nm.index('r_floor');im=d['im'].astype(float);x,z=X[...,0],X[...,2];px=1/d['view']['s'];tl=.42
    fl=k&(z>WZ);g=fl&((np.abs((x/tl)%1-.5)>.5-px*.75/tl)|(np.abs((z/tl)%1-.5)>.5-px*1.1/tl));c=((np.floor(x/tl)+np.floor(z/tl))%2);im[fl]*=(1+.10*(c[fl]-.5))[:,None];im[g]*=.62
    st=fl&(np.abs(z-WZ-.18)<.045);im[st]=np.where((((x+z)*9)%1<.5)[...,None],(236,180,40),(40,36,44))[st]
    sh=fl&(np.abs(np.abs(x)-.42)<.30);im[sh]*=(1+.35*np.clip(1-(z-WZ)/1.5,0,1))[sh][:,None]
    o=(k&(z<=WZ))|(d['pid']==nm.index('r_out'));n=vn(X*[1,1,3.],14,5);b=.16+.10*n+.8*np.exp(-((np.abs(x)-.45)/.22)**2)*np.clip(1.1+(z-WZ)*.42,0,1);im[o]=ramp_(np.clip(b,0,.99),hx('060a18 0c1428 14203c 203258 34507c 6484a4 b4c4c4 fff2cc'))[o]
    d['im']=np.clip(im,0,255).astype(np.uint8);d['out']=o;return d
def ramp_(v,p):
    h,w=v.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];return p[np.clip(np.floor(v*len(p)+bb*.8),0,len(p)-1).astype(int)]
