"""the emergency cubicle: raised trolley, mint curtains, and the man on it (white cap, grey beard, blue shirt)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/earlynumber')
from room import *
import room,math,pickle
HERE='/home/claude/px/vid/earlynumber/'
Q=dict(wall=hx('5a5246 7c7262 9c917e b8ad98 d0c6b0 e2dac6 eee8d6 f6f2e4 fbf9f0 fefdf8 ffffff'),mint=hx('06231e 0c362e 144c40 1e6454 2c7e6a 409880 5cb098 80c6b0 a6dac8 caece0 ecfbf6'),
 floor=hx('1c2430 28323e 36424e 48545e 5c6870 727e84 8a959a a2acb0 bac3c6 d2d9da eaeeee'),pad=hx('0c1236 141c4e 1e2a68 2a3a84 3a4e9e 5066b4 6a80c6 8a9cd6 acbae4 ced6f0 eef1fb'),
 steel=hx('1c2230 2e3648 465064 606c82 7c8aa0 98a6ba b4c0d0 ced8e4 e4ecf4 f6fafc ffffff'),shirt=hx('050f36 0a1a52 10286e 183a8c 2450a8 3468c2 4c84d6 6ca2e4 92bef0 bcd8f8 e6f1fd'),
 trou=hx('0c0e14 141820 1e242e 2a323e 384250 485464 5c697a 748292 909daa b0bac4 d6dce2'),cap=hx('5c5a60 7a787e 98969a b2b0b2 c8c6c6 d8d6d4 e6e4e0 f0eeea f8f6f2 fdfcfa ffffff'),
 sheet=hx('5e5a56 7e7a74 9c978f b6b1a8 cbc6bc dcd8ce e8e5dc f1efe8 f8f7f2 fdfcfa ffffff'),amber=hx('2e1604 4e2a08 74440c 9a5e12 bc7a1a d6962a e8b044 f2c86a f8dc94 fcecc0 fffaea'),
 iron=hx('05060a 0a0c14 11141f 1a1e2c 252b3c 343b4f 485066 606a82 8490a6 b0bacc e6ecf4'),coral=hx('300a0a 521214 78201e a0302a c04638 d8604a e87e62 f29e80 f8bea4 fcdccb fff3ec'))
SKM=hx('30140e 4e2418 6e3826 8e4e36 aa6848 c2825e d49c76 e2b692 eeceb0 f8e4d0 fff6ec')
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',Q[p],s)
LAY={}
AL=36.;ca,sa=math.cos(math.radians(AL)),math.sin(math.radians(AL));FL=-.72;W=.37
HX=-.10                                             # hinge
def tilt(m):
    v=m.vertices.copy();x,y=v[:,0]-HX,v[:,1].copy();m.vertices=np.stack([HX+x*ca+y*sa,-x*sa+y*ca,v[:,2]],1);return m      # left (-x) goes up
add_('b_pad',cat(rbox(HX-.02,1.06,-.10,0,-W,W,.035,4),tilt(rbox(HX-.96,HX+.02,-.10,0,-W,W,.035,4))),'pad','bone')
def sh(u,v):
    x=lp_(HX-.9,HX,u);z=lp_(-W+.005,W-.005,v);return(x,.012+.003*np.sin(z*40+x*22)+.003*np.sin(x*35),z)
def sh2(u,v):
    x=lp_(HX,.98,u);z=lp_(-W-.005,W+.005,v);return(x,.012+.003*np.sin(z*40+x*22)-(.10*max(0,(abs(z)-W+.02)/.025) if abs(z)>W-.02 else 0),z)
add_('b_sheet',cat(tilt(grid(sh,90,60)),grid(sh2,110,70)),'sheet','bone')
def pil(u,v):x=lp_(-.96,-.62,u);z=lp_(-.27,.27,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**5);return(HX+x+.10,.012+.085*max(0,e)**.6+.004*np.sin(z*50+x*30),z)
add_('b_pill',tilt(grid(pil,40,60)),'cap','bone')
add_('b_frame',cat(rbox(-.80,1.06,-.17,-.115,-W+.03,W-.03,.01,1),cyl((.0,-.15,0),(.0,FL+.16,0),.05),cyl((.5,-.15,0),(.5,FL+.16,0),.05),rbox(-.62,1.0,FL+.12,FL+.19,-.22,.22,.02,2),*[cyl((x,FL+.15,z),(x,FL+.06,z),.018) for x in(-.55,.92) for z in(-.2,.2)],cyl((1.09,-.1,-.3),(1.09,.18,-.3),.013),cyl((1.09,-.1,.3),(1.09,.18,.3),.013),cyl((1.09,.18,-.3),(1.09,.18,.3),.013)),'steel','cartilage')
add_('b_wheel',cat(*[trimesh.creation.cylinder(radius=.075,segment=[(x,FL+.075,z-.02),(x,FL+.075,z+.02)],sections=22) for x in(-.55,.92) for z in(-.2,.2)]),'iron','cartilage')
add_('b_rail',cat(*[cyl((x,-.08,W+.03),(x,.12,W+.03),.010) for x in np.linspace(.10,.66,5)],cyl((.06,.12,W+.03),(.70,.12,W+.03),.014),cyl((.06,.02,W+.03),(.70,.02,W+.03),.009)),'steel','cartilage')
ZW=-.95
add_('r_floor',BX(-5,5,FL-.05,FL,ZW-.1,5),'floor');add_('r_wall',BX(-5,5,FL,4,ZW-.05,ZW),'wall')
def cur(x0,x1,z):
    def f(u,v):x=lp_(x0,x1,u);return(x,lp_(FL+.16,2.25,v),z+.045*np.sin(x*31+1.2*np.sin(x*5))+.02*np.sin(x*67)*(1-.4*v))
    return f
add_('r_curt',cat(grid(cur(-2.6,-1.02,-.55),260,14),grid(cur(1.10,3.0,-.55),300,14)),'mint','bone')
add_('r_crail',cyl((-3,2.27,-.55),(3,2.27,-.55),.018),'steel','cartilage')
add_('r_strip',cat(rbox(-1.0,1.05,.98,1.12,ZW,ZW+.05,.015,2)),'cap');add_('r_sock',cat(*[BX(x,x+.06,1.01,1.09,ZW+.05,ZW+.062) for x in(-.8,-.66,.5,.64)]),'steel')
add_('r_lamp',cat(rbox(-.42,.42,1.72,1.84,ZW,ZW+.10,.03,3)),'amber')
# ECG cart behind the bed end
KX,KZ=.82,-.62
add_('k_cart',cat(rbox(KX-.20,KX+.20,.10,.15,KZ-.16,KZ+.16,.015,2),cyl((KX,.1,KZ),(KX,FL+.1,KZ),.025),rbox(KX-.19,KX+.19,FL+.07,FL+.11,KZ-.15,KZ+.15,.01,1)),'steel','cartilage')
add_('k_box',cat(rbox(KX-.17,KX+.17,.15,.30,KZ-.12,KZ+.12,.02,3),rbox(KX-.15,KX+.15,.28,.54,KZ-.10,KZ-.05,.015,2)),'cap','cartilage');add_('k_scr',BX(KX-.125,KX+.125,.31,.51,KZ-.052,KZ-.045),'iron')
ROOMW=['r_floor','r_wall','r_curt','r_crail','r_strip','r_sock','r_lamp','k_cart','k_box','k_scr'];TRO=['b_pad','b_sheet','b_pill','b_frame','b_wheel','b_rail']
# ------------------------------------------------ him
add_('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.30))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.640-.055*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.06))),.0175,5),'shirt','bone')
add_('h_coll',shell(lambda c:tors(c)&(c[:,1]>.595)&(c[:,1]<.655)&~((c[:,2]>.0)&(np.abs(c[:,0])<.012+(.655-c[:,1])*.42)),.0225,2),'shirt','x')
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.555)&~isarm(c)|(c[:,1]>.67)|(isarm(c)&(c[:,1]<.36)),0.))]
add_('h_cap',shell(lambda c:(c[:,1]>.848-.055*np.clip((-c[:,2]+.03)/.1,0,1)),.013,10),'cap','bone')
HIM=[('h_skinc','.',SKM,'skin'),('h_hair','.',hx('3a3840 4a4850 5c5a62 706e76 86848a 9c9a9e b2b0b2 c6c4c4 d8d6d4 e8e6e4 f6f4f2'),'skin'),('h_brow','.',hx('26242a 34323a 46444c 58565e 6a6870 7e7c84 92909a a6a4ae bab8c2 ceccd4 e2e0e8'),'x'),('h_trou','.',Q['trou'],'bone'),('h_boot','.',Q['iron'],'bone'),LAY['h_shirt'],LAY['h_coll'],LAY['h_cap']]
from arms0 import KLA
_t=O._C['h_trou'][0][1];_v=_t.vertices.copy();_k=ss_(_v[:,1],.0,.06);_v[:,0]*=1-.14*_k;_v[:,2]=(_v[:,2]+.02)*(1-.26*_k)-.02;_t.vertices=_v
# weight
def lathe(P,c,n=40):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.sin(th),np.full(n,c[1]+y),c[2]+r*np.cos(th)],1) for r,y in P])
def weight(x,y,z,rot_=0.,s=1.):
    """a cast-iron ball weight with a thick handle; (x,y,z) = where its flat foot rests"""
    r=.135;ph=np.linspace(-1.18,1.57,26);body=lathe([(.001,.0)]+[(max(.001,r*np.cos(p)),r*np.sin(p)+.125) for p in ph],(0,0,0),48);a_=np.linspace(-.35,np.pi+.35,26);hp=[(.088*np.cos(p)*(1+.10*np.sin(p)),.300+.075*np.sin(p),0) for p in a_];hp=[(.070,.13,0),(.088,.17,0)]+hp+[(-.088,.17,0),(-.070,.13,0)]
    hp=np.array(hp);hp=np.stack([np.interp(np.linspace(0,1,60),np.linspace(0,1,len(hp)),hp[:,i]) for i in range(3)],1);hp=np.stack([gaussian_filter(hp[:,i],2.2,mode='nearest') for i in range(3)],1);tn=np.gradient(hp,axis=0);tn/=np.linalg.norm(tn,axis=1,keepdims=True);b_=np.array([0,0,1.]);th=np.linspace(0,2*np.pi,20,endpoint=False)
    m=cat(body,loft([p+.023*(np.cos(th)[:,None]*np.cross(b_,t)+np.sin(th)[:,None]*b_) for p,t in zip(hp,tn)]));v=m.vertices*s;c,s_=math.cos(rot_),math.sin(rot_);m.vertices=np.stack([v[:,0]*c-v[:,1]*s_+x,v[:,0]*s_+v[:,1]*c+y,v[:,2]+z],1);return m
def rec(k=0.,br=0.,hand=True,nk=10,ny=0.):
    """reclined on the raised back. k extra slump"""
    a=AL;P=dict(rroot=(-(90-a*.55),90,0),root=(-.04,.115,0),hipL=(-a*.55-9,0,-3),hipR=(-a*.55-3,0,3),knL=(16,0,0),knR=(6,0,0),anL=(18,0,0),anR=(22,0,0),waist=(a*.42+k,0,0),neck=(nk,ny,0),shL=(10,0,-15),elL=(-26,0,0),twL=70)
    P.update(KLA if hand else dict(shR=(10,0,15),elR=(-26,0,0),twR=70));return P
def beard_grey(d,P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']));x,y,z=X[...,0],X[...,1],X[...,2]
    nm=np.array(d['names']+['']);sk=nm[d['pid']]=='h_skinc';r=np.random.default_rng(5);n=r.random(x.shape)
    b=np.clip((.760-y)/.010,0,1)*np.clip((y-.664)/.010,0,1);b=np.where(np.abs(x)>.040,np.clip((.806-y)/.02,0,1)*np.clip((y-.664)/.012,0,1),b);b*=~((np.abs(x)<.027)&(y>.722)&(y<.7465));k=sk&(z>-.005)&(y>.66)&(y<.81)&(n<b*.97)
    l=(d['im'].astype(float)@np.array([.3,.59,.11]))/255;w=np.sin(x*2600+np.sin(y*900)*2)*.10+(n-.5)*.22;p=hx('3c3a42 56545c 74727a 92909a b0aeb4 cccad0 e6e4e8 ffffff');q=p[np.clip(((l*1.05+w-.02)*8).astype(int),0,7)];d['im'][k]=q[k]
    hs=nm[d['pid']]=='h_shirt';k=hs&(np.abs(x)<.0045)&(y>.10)&(z>0);d['im'][k]=(d['im'][k]*.62).astype(np.uint8);k=hs&(z>0)&(np.hypot(x-.010,((y-.02)%.085)-.042)<.0060)&(y>.1);d['im'][k]=(240,244,250)
    k=hs&((np.abs(((x+.004)/.034)%1-.5)<.055));d['im'][k]=np.clip(d['im'][k]*1.18+14,0,255).astype(np.uint8)
    c=nm[d['pid']]=='h_cap';k=c&(np.abs(((y*1000)/9)%1-.5)<.10);d['im'][k]=(d['im'][k]*.86).astype(np.uint8);k=c&(np.abs(y-.862+.055*np.clip((-z+.03)/.1,0,1))<.004)&(np.sin(x*400+z*400)>0);d['im'][k]=(120,150,170)
def lightw(d,mode):
    X=d['P'].astype(float);im=d['im'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];nm=np.array(d['names']+[''])[d['pid']]
    D=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None]
    k=nm=='r_floor';a=(np.floor(x/.42)+np.floor(z/.42))%2;im[k]*=np.where(a[k]>0,1.07,.90)[:,None];q=k&((((x/.42)%1)<.02)|(((z/.42)%1)<.03));im[q]*=.7
    k=nm=='r_wall';q=k&(y<.30);im[q]=im[q]*np.array([.56,.78,.74]);q=k&(np.abs(y-.30)<.012);im[q]=(250,250,244);q=k&(np.abs(y-.283)<.006);im[q]*=.6
    k=nm=='r_lamp';im[k]=np.clip(im[k]*1.3+40,0,255) if mode!='night' else im[k]*1.1
    if mode=='day':g=np.array([1.08,1.10,1.06])+(.34*D((0,1.6,-.7),.65))*np.array([1,.86,.55])
    elif mode=='night':g=np.array([.34,.40,.70])+1.0*D((-.3,1.5,-.6),.75)*np.array([1.0,.66,.26])
    else:g=np.ones(3)*.98
    d['im']=np.clip(im*g,0,255).astype(np.uint8);return d
def shot(P,cm,layers,mode='day',k=0.,aon=12,**f):
    d=sprite([LAY[n] if isinstance(n,str) else n for n in layers]+(HIM if P else []),deform=chest(P,k) if P else None,aol=.12,aon=aon,**cm)
    if P:paint(d,P,beard=False,**f);beard_grey(d,P)
    lightw(d,mode);o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=d['view'])
    fl=lambda q:[float(np.ravel(a)[0]) for a in d['pix'](np.array(q,float))]
    o['pts']=dict(scr=[fl((KX-.125,.51,KZ-.045)),fl((KX+.125,.51,KZ-.045)),fl((KX+.125,.31,KZ-.045)),fl((KX-.125,.31,KZ-.045))])
    if P:
        g=poser(P);pt=lambda q,n:[float(a) for a in d['pix'](g(np.array([q],float),n)[0])];o['pts'].update(chest=pt((.012,.44,.12),'h_shirt'),head=pt((0,.78,.05),'h_skinc'),heart=pt((.02,.47,.08),'h_shirt'),hand=pt((.0,.43,.13),'h_shirt'))
    return o
CW=dict(yaw=-26,pitch=12,ext=4.0,cen=(.06,.33,0),w=300,h=520)
CB=dict(yaw=-38,pitch=8,ext=1.30,cen=(-.49,.36,0),w=300,h=520)
CK=dict(yaw=-14,pitch=7,ext=1.70,cen=(-.44,.50,0),w=300,h=520)
OPN=dict(open=.62,brow=1.)
def b_bust():
    o=[]
    for i in range(6):a=2*np.pi*i/6;P=rec(1.2*np.cos(a),nk=9+2*np.sin(a),ny=6);o.append(shot(P,CB,ROOMW+TRO,k=.5+.5*np.cos(a),aon=16,mouth=.35+.3*np.cos(a),**OPN))
    return o
def b_wide():
    o=[shot(None,CW,ROOMW)]
    for i in range(4):a=2*np.pi*i/4;o.append(shot(rec(1.5*np.cos(a),nk=9+2*np.sin(a)),CW,TRO,k=.5+.5*np.cos(a),mouth=.4,**OPN))
    return o
def b_drop():
    o=[];u=np.array([math.sin(math.radians(35)),math.cos(math.radians(35)),0]);
    for i in range(18):
        if i<8:q=i/7;h=.72*(1-q*q);sq=0.
        elif i<12:h=0;sq=(.6,1.25,.9,1.)[i-8]
        else:h=0;sq=1.+.22*math.cos(2*np.pi*(i-12)/6)
        P=rec(-4*sq,hand=False,nk=lp_(6,20,min(1,sq)));
        if sq:P['shR']=np.array([10-20*sq,0,15+8*sq]);P['elR']=np.array([-26-50*min(1,sq),0,0]);P['shL']=np.array([10-20*sq,0,-15-8*sq]);P['elL']=np.array([-26-50*min(1,sq),0,0])
        f=chest(P,-2.0*sq);c=f(np.array([[.0,.42,.105]]),'h_shirt')[0];c=c+u*(.012+h*.0)+np.array([0,h,0]);O._C['w8']=[('w8',weight(*c,-math.radians(35)))]
        o.append(shot(P,CK,TRO+[('w8','.',Q['iron'],'cartilage')],k=-2.0*sq,mouth=.15+.75*min(1,sq)*(1 if i<13 else .6),open=.95 if i<8 else .35,brow=min(1,.2+sq)))
    return o
def b_night():
    o=[]
    for i in range(4):a=2*np.pi*i/4;P=rec(1.0*np.cos(a),hand=False,nk=4+1.*np.sin(a),ny=14);o.append(shot(P,CB,ROOMW+TRO,'night',k=.5+.5*np.cos(a),aon=16,open=.75,mouth=0.,brow=0.))
    return o
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t0=time.time();o=globals()['b_'+n]();pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));q=[]
        for d in o[::max(1,len(o)//6)]:x=d['im'].copy();x[~d['m']]=(20,50,60);q.append(x)
        cv2.imwrite(HERE+f'tmp/b_{n}.png',np.concatenate(q,1)[...,::-1]);print(n,time.time()-t0,flush=True)
